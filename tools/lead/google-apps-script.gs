/**
 * Lead inbox for themanufacturinghouse.com.
 * Every enquiry form submission:
 *   1. becomes a row in a Google Sheet ("Leads"), with a score (HOT / WARM / COLD) and a status column;
 *   2. sends an alert to the sales inbox, with the score in the subject line;
 *   3. sends the buyer an instant acknowledgement in their page language (en, de, fr, es, it, nl, pt, ar, he, ru).
 *
 * Setup (about 5 minutes):
 *  1. Create a Google Sheet, e.g. "TMH website leads".
 *  2. Extensions > Apps Script. Delete the sample code, paste this whole file, Save.
 *  3. Deploy > New deployment > type "Web app". Execute as: Me. Who has access: Anyone.
 *     Authorise when asked (it needs Sheets and Gmail send). Copy the Web app URL (ends in /exec).
 *  4. Paste that URL into js/lead-config.js as `endpoint`, then deploy the website.
 *  5. Test: submit the form on any page. A row appears, the alert arrives, and the test address gets the auto-reply.
 * The auto-reply is sent from the Google account that deploys the script; use the sales account
 * (or set AUTO_REPLY = false). Edit SCORE rules below to match what a good lead means for you.
 */
var SHEET_NAME = 'Leads';
var NOTIFY = 'contact@lal10.com';
var AUTO_REPLY = true;
var REPLY_NAME = 'The Manufacturing House by Lal10';
var COLS = ['submitted', 'score', 'grade', 'status', 'name', 'company', 'email', 'phone', 'country_name', 'category', 'quantity',
            'launch', 'message', 'lang', 'form', 'page', 'landing', 'referrer', 'pages', 'utm_source', 'utm_medium',
            'utm_campaign', 'utm_term', 'utm_content', 'gclid', 'gbraid', 'wbraid', 'fbclid', 'msclkid', 'li_fat_id'];
var FREE_MAIL = /@(gmail|googlemail|yahoo|ymail|hotmail|outlook|live|msn|icloud|me|aol|proton|protonmail|gmx|web|mail|yandex|qq|163)\./i;

function score(d) {
  var s = 0;
  var qty = { '25–100': 5, '100–500': 15, '500–2,000': 25, '2,000–10,000': 35, '10,000+': 40 };
  s += qty[d.quantity] || 0;
  if (d.company) s += 10;
  if (d.email && !FREE_MAIL.test(d.email)) s += 15;      // business domain
  if (d.phone) s += 10;
  if (d.message && d.message.length > 40) s += 10;
  if (d.launch) s += 5;
  if (d.category) s += 5;
  if (d.utm_source || d.gclid || d.fbclid || d.msclkid || d.li_fat_id) s += 5;   // came from a campaign
  if ((+d.pages || 0) >= 3) s += 5;                     // read several pages before asking
  var grade = s >= 60 ? 'HOT' : s >= 30 ? 'WARM' : 'COLD';
  return [s, grade];
}

var REPLY = {
  en: ['We received your enquiry', 'Thank you for contacting The Manufacturing House. A merchandiser will reply within one working day with costing, MOQ and a sampling slot.\n\nTo speed things up, reply to this email with a tech pack, reference photos or a target price.\n\nUseful reading: https://themanufacturinghouse.com/guides.html'],
  de: ['Wir haben Ihre Anfrage erhalten', 'Vielen Dank für Ihre Anfrage bei The Manufacturing House. Ein Merchandiser meldet sich innerhalb eines Werktags mit Kalkulation, MOQ und Musterslot.\n\nAntworten Sie gern mit Tech Pack, Referenzfotos oder Zielpreis auf diese E-Mail.'],
  fr: ['Nous avons bien reçu votre demande', 'Merci d’avoir contacté The Manufacturing House. Un merchandiser vous répondra sous un jour ouvré avec chiffrage, MOQ et créneau de prototype.\n\nVous pouvez répondre à cet e-mail avec une fiche technique, des photos de référence ou un prix cible.'],
  es: ['Hemos recibido su solicitud', 'Gracias por contactar con The Manufacturing House. Un merchandiser le responderá en un día hábil con costes, MOQ y fecha de muestra.\n\nPuede responder a este email con su ficha técnica, fotos de referencia o precio objetivo.'],
  it: ['Abbiamo ricevuto la vostra richiesta', 'Grazie per aver contattato The Manufacturing House. Un merchandiser risponderà entro un giorno lavorativo con costi, MOQ e slot campione.\n\nPotete rispondere a questa email con scheda tecnica, foto di riferimento o prezzo obiettivo.'],
  nl: ['We hebben uw aanvraag ontvangen', 'Bedankt voor uw aanvraag bij The Manufacturing House. Een merchandiser antwoordt binnen één werkdag met calculatie, MOQ en sampleslot.\n\nU kunt op deze e-mail reageren met een tech pack, referentiefoto’s of doelprijs.'],
  pt: ['Recebemos o seu pedido', 'Obrigado por contactar a The Manufacturing House. Um merchandiser responderá num dia útil com custos, MOQ e data de amostra.\n\nPode responder a este email com ficha técnica, fotos de referência ou preço-alvo.'],
  ar: ['تلقينا طلبك', 'شكرًا لتواصلك مع The Manufacturing House. سيرد عليك مسؤول تجاري خلال يوم عمل بالتكلفة والحد الأدنى للطلب وموعد العينة.\n\nيمكنك الرد على هذه الرسالة بملف المواصفات أو صور مرجعية أو السعر المستهدف.'],
  he: ['קיבלנו את פנייתכם', 'תודה שפניתם ל-The Manufacturing House. מרצ׳נדייזר יחזור אליכם תוך יום עבודה עם תמחור, מינימום ומועד דוגמה.\n\nאפשר להשיב למייל זה עם Tech Pack, תמונות רפרנס או מחיר יעד.'],
  ru: ['Мы получили ваш запрос', 'Спасибо за обращение в The Manufacturing House. Мерчандайзер ответит в течение рабочего дня с расчётом, MOQ и датой образца.\n\nВы можете ответить на это письмо, приложив техзадание, фото-референсы или целевую цену.']
};

function doPost(e) {
  var d = {};
  try { d = JSON.parse(e.postData.contents); } catch (err) { return ok(); }
  if (d.website) return ok();                                   // spam trap filled in
  if (!d.email || !/^[^@\s]+@[^@\s]+\.[^@\s]+$/.test(d.email)) return ok();
  var sg = score(d);
  d.score = sg[0];
  d.grade = sg[1];
  d.status = 'New';

  var lock = LockService.getScriptLock();
  lock.waitLock(10000);
  try {
    var ss = SpreadsheetApp.getActiveSpreadsheet();
    var sh = ss.getSheetByName(SHEET_NAME) || ss.insertSheet(SHEET_NAME);
    if (sh.getLastRow() === 0) { sh.appendRow(COLS); sh.setFrozenRows(1); }
    sh.appendRow(COLS.map(function (c) { return String(d[c] === undefined ? '' : d[c]).slice(0, 2000); }));
    var row = sh.getLastRow();
    var colour = d.grade === 'HOT' ? '#F8D7D3' : d.grade === 'WARM' ? '#FFF1C9' : '#FFFFFF';
    sh.getRange(row, 1, 1, COLS.length).setBackground(colour);
  } finally {
    lock.releaseLock();
  }

  MailApp.sendEmail({
    to: NOTIFY,
    replyTo: d.email,
    subject: '[' + d.grade + ' ' + d.score + '] Website lead: ' + (d.company || d.name || d.email) + ' (' + (d.country_name || '?') + ', ' + (d.quantity || 'qty ?') + ')',
    body: COLS.map(function (c) { return c + ': ' + (d[c] === undefined ? '' : d[c]); }).join('\n')
  });

  // At most one auto-reply per address every 6 hours, so the form can't be used to flood someone's inbox.
  var cache = CacheService.getScriptCache();
  var key = 'r:' + d.email.toLowerCase();
  if (AUTO_REPLY && !cache.get(key)) {
    cache.put(key, '1', 21600);
    var r = REPLY[d.lang] || REPLY.en;
    MailApp.sendEmail({ to: d.email, replyTo: NOTIFY, name: REPLY_NAME, subject: r[0] + ' | The Manufacturing House',
                        body: (d.name ? d.name + ',\n\n' : '') + r[1] + '\n\nThe Manufacturing House by Lal10\ncontact@lal10.com · WhatsApp +91 85860 52969' });
  }
  return ok();
}

function doGet() { return ok(); }

function ok() { return ContentService.createTextOutput('ok'); }
