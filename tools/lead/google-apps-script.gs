/**
 * Lead inbox for themanufacturinghouse.com: every enquiry form submission becomes a row
 * in a Google Sheet, and an email alert goes to the sales inbox.
 *
 * Setup (about 5 minutes):
 *  1. Create a Google Sheet, e.g. "TMH website leads".
 *  2. Extensions > Apps Script. Delete the sample code and paste this whole file. Save.
 *  3. Deploy > New deployment > type "Web app".
 *       Execute as: Me     Who has access: Anyone
 *     Authorise when asked. Copy the Web app URL (ends in /exec).
 *  4. Paste that URL into js/lead-config.js as `endpoint`, then deploy the website.
 *  5. Test: submit the form on any page; a row appears and an email arrives.
 */
var SHEET_NAME = 'Leads';
var NOTIFY = 'contact@lal10.com';
var COLS = ['submitted', 'name', 'company', 'email', 'phone', 'country_name', 'category', 'quantity', 'launch', 'message',
            'page', 'landing', 'referrer', 'utm_source', 'utm_medium', 'utm_campaign', 'utm_term', 'utm_content',
            'gclid', 'fbclid', 'msclkid', 'li_fat_id'];

function doPost(e) {
  var d = {};
  try { d = JSON.parse(e.postData.contents); } catch (err) { return ok(); }
  if (d.website) return ok();                       // spam trap filled in: ignore
  if (!d.email || !d.name) return ok();

  var lock = LockService.getScriptLock();
  lock.waitLock(10000);
  try {
    var ss = SpreadsheetApp.getActiveSpreadsheet();
    var sh = ss.getSheetByName(SHEET_NAME) || ss.insertSheet(SHEET_NAME);
    if (sh.getLastRow() === 0) { sh.appendRow(COLS); sh.setFrozenRows(1); }
    sh.appendRow(COLS.map(function (c) { return String(d[c] || '').slice(0, 2000); }));
  } finally {
    lock.releaseLock();
  }

  MailApp.sendEmail({
    to: NOTIFY,
    replyTo: d.email,
    subject: 'New website lead: ' + (d.company || d.name) + ' (' + (d.country_name || 'country not given') + ')',
    body: COLS.map(function (c) { return c + ': ' + (d[c] || ''); }).join('\n')
  });
  return ok();
}

function doGet() { return ok(); }

function ok() { return ContentService.createTextOutput('ok'); }
