/* Lead engine for The Manufacturing House.
 * - Remembers where a visitor came from (UTM tags, ad click ids, referrer, landing page) for this tab.
 * - Enquiry forms (form.lead): validates, adds that context, then either posts to the endpoint in
 *   js/lead-config.js or, with no endpoint, hands the visitor a pre-filled email / WhatsApp message.
 * - Delivery date calculator (.calc): sample, bulk and arrival dates for a destination country.
 * - Sends a generate_lead event to Google Analytics / Tag Manager if either is installed.
 */
(function () {
  var CFG = window.TMH_LEAD || {};
  var EMAIL = CFG.email || 'contact@lal10.com';
  var WA = CFG.wa || '919167106930';
  var DEST = {};
  try { DEST = JSON.parse(document.getElementById('tmh-dest').textContent); } catch (e) {}

  /* ---------- visit context ---------- */
  var KEYS = ['utm_source', 'utm_medium', 'utm_campaign', 'utm_term', 'utm_content', 'gclid', 'fbclid', 'msclkid', 'li_fat_id'];
  var ctx = {};
  try {
    ctx = JSON.parse(sessionStorage.getItem('tmh_ctx') || '{}');
    var q = new URLSearchParams(location.search);
    KEYS.forEach(function (k) { if (q.get(k)) ctx[k] = q.get(k); });
    if (!ctx.landing) { ctx.landing = location.pathname; ctx.referrer = document.referrer || ''; }
    sessionStorage.setItem('tmh_ctx', JSON.stringify(ctx));
  } catch (e) {}

  /* ---------- country guess ---------- */
  var TZ = {
    'Europe/Berlin': 'germany', 'Europe/Paris': 'france', 'Europe/Amsterdam': 'netherlands', 'Europe/Brussels': 'belgium',
    'Europe/Madrid': 'spain', 'Europe/Rome': 'italy', 'Europe/Lisbon': 'portugal', 'Europe/Dublin': 'ireland',
    'Europe/Vienna': 'austria', 'Europe/Warsaw': 'poland', 'Europe/Prague': 'czech-republic', 'Europe/Athens': 'greece',
    'Europe/Copenhagen': 'denmark', 'Europe/Stockholm': 'sweden', 'Europe/Helsinki': 'finland', 'Europe/Zurich': 'switzerland',
    'Europe/Oslo': 'norway', 'Europe/Moscow': 'russia', 'Asia/Jerusalem': 'israel', 'Asia/Tel_Aviv': 'israel',
    'Asia/Riyadh': 'saudi-arabia', 'Asia/Qatar': 'qatar', 'Asia/Kuwait': 'kuwait', 'Asia/Muscat': 'oman', 'Asia/Bahrain': 'bahrain',
    'Asia/Dubai': 'middle-east', 'America/Toronto': 'canada', 'America/Vancouver': 'canada', 'America/Montreal': 'canada',
    'America/Mexico_City': 'mexico', 'America/Sao_Paulo': 'brazil', 'Australia/Sydney': 'australia', 'Australia/Melbourne': 'australia',
    'Australia/Brisbane': 'australia', 'Australia/Perth': 'australia', 'Pacific/Auckland': 'new-zealand', 'Asia/Singapore': 'singapore',
    'Asia/Kuala_Lumpur': 'malaysia', 'Asia/Seoul': 'south-korea', 'Africa/Johannesburg': 'south-africa', 'Asia/Tokyo': 'japan',
    'Europe/London': 'uk', 'America/New_York': 'us', 'America/Chicago': 'us', 'America/Denver': 'us', 'America/Los_Angeles': 'us'
  };
  function guessCountry() {
    var b = document.body.getAttribute('data-country');
    if (b) return b;
    try { return TZ[Intl.DateTimeFormat().resolvedOptions().timeZone] || ''; } catch (e) { return ''; }
  }
  function countryOptions(sel, chosen) {
    var keys = Object.keys(DEST).sort(function (a, b) { return DEST[a][0].localeCompare(DEST[b][0]); });
    var h = '<option value="">Choose a country</option>';
    keys.forEach(function (k) { h += '<option value="' + k + '"' + (k === chosen ? ' selected' : '') + '>' + DEST[k][0] + '</option>'; });
    h += '<option value="other">Other country</option>';
    sel.innerHTML = h;
  }

  function track(name, params) {
    try { (window.dataLayer = window.dataLayer || []).push(Object.assign({ event: name }, params)); } catch (e) {}
    try { if (typeof window.gtag === 'function') window.gtag('event', name, params); } catch (e) {}
  }

  /* ---------- enquiry forms ---------- */
  function summary(d) {
    var lines = [
      'Production enquiry from ' + (d.company || d.name),
      'Name: ' + d.name, 'Company: ' + (d.company || '-'), 'Email: ' + d.email, 'Phone / WhatsApp: ' + (d.phone || '-'),
      'Country: ' + d.country_name, 'Making: ' + (d.category || '-'), 'Units per style: ' + (d.quantity || '-'),
      'Launch / delivery: ' + (d.launch || '-'), '', d.message || '', '', 'Page: ' + d.page
    ];
    return lines.join('\n');
  }
  function done(form, d) {
    var box = form.querySelector('.lead-done');
    var text = summary(d);
    var mail = 'mailto:' + EMAIL + '?subject=' + encodeURIComponent('Production enquiry - ' + (d.company || d.name) + ' (' + d.country_name + ')') +
      '&body=' + encodeURIComponent(text);
    var wa = 'https://wa.me/' + WA + '?text=' + encodeURIComponent(text);
    if (CFG.endpoint) {
      box.innerHTML = '<p><strong>Thank you, ' + escapeHtml(d.name.split(' ')[0]) + '.</strong> Your brief is with our merchandising team. ' +
        'Expect costing, MOQ and a sampling slot within one working day.</p>' +
        '<p>Need us sooner? <a href="' + wa + '" target="_blank" rel="noopener">Send it on WhatsApp too</a>.</p>';
    } else {
      box.innerHTML = '<p><strong>Almost done.</strong> Send your brief to a merchandiser by email or WhatsApp. ' +
        'We reply within one working day.</p><div class="lead-btns"><a class="btn btn-red" href="' + mail + '">Send by email</a>' +
        '<a class="btn btn-ghost" href="' + wa + '" target="_blank" rel="noopener">Send on WhatsApp</a></div>';
    }
    box.hidden = false;
    form.querySelector('.lead-fields').hidden = true;
    box.setAttribute('tabindex', '-1');
    box.focus();
  }
  function escapeHtml(s) { return String(s).replace(/[&<>"']/g, function (c) { return '&#' + c.charCodeAt(0) + ';'; }); }

  function initForm(form) {
    var sel = form.querySelector('select[name=country]');
    if (sel) countryOptions(sel, guessCountry());
    form.addEventListener('submit', function (e) {
      e.preventDefault();
      var f = new FormData(form);
      if (f.get('website')) return; // spam trap
      var d = {};
      f.forEach(function (v, k) { d[k] = String(v).trim(); });
      var err = form.querySelector('.lead-err');
      if (!d.name || !/^[^@\s]+@[^@\s]+\.[^@\s]+$/.test(d.email) || !d.country) {
        err.textContent = 'Please add your name, a valid email and your country.';
        err.hidden = false;
        return;
      }
      err.hidden = true;
      d.country_name = d.country === 'other' ? (d.country_other || 'Other') : ((DEST[d.country] || [d.country])[0]);
      d.page = location.href.split('#')[0];
      Object.keys(ctx).forEach(function (k) { d[k] = ctx[k]; });
      d.submitted = new Date().toISOString();
      track('generate_lead', { lead_country: d.country_name, lead_category: d.category || '', page_path: location.pathname });
      if (CFG.endpoint) {
        var btn = form.querySelector('button[type=submit]');
        btn.disabled = true;
        fetch(CFG.endpoint, { method: 'POST', mode: 'no-cors', headers: { 'Content-Type': 'text/plain;charset=utf-8' }, body: JSON.stringify(d) })
          .then(function () { done(form, d); })
          .catch(function () { CFG.endpoint = ''; done(form, d); });
      } else {
        done(form, d);
      }
    });
    var other = form.querySelector('[name=country_other]');
    if (sel && other) sel.addEventListener('change', function () { other.parentNode.hidden = sel.value !== 'other'; });
  }

  /* ---------- delivery date calculator ---------- */
  function addDays(d, n) { var x = new Date(d); x.setDate(x.getDate() + n); return x; }
  function fmt(d) { return d.toLocaleDateString(undefined, { day: 'numeric', month: 'short', year: 'numeric' }); }
  function initCalc(el) {
    var chosen = el.getAttribute('data-calc') || guessCountry();
    var today = new Date().toISOString().slice(0, 10);
    el.innerHTML = '<div class="calc-in"><label>Ship to<select class="calc-c"></select></label>' +
      '<label>Brief sent on<input type="date" class="calc-d" value="' + today + '"></label>' +
      '<label>Days you need to approve the sample<input type="number" class="calc-a" min="0" max="60" value="5"></label></div>' +
      '<div class="calc-out" aria-live="polite"></div>';
    var c = el.querySelector('.calc-c');
    countryOptions(c, chosen);
    c.querySelector('option[value=other]').remove();
    function run() {
      var out = el.querySelector('.calc-out');
      var dst = DEST[c.value];
      var start = new Date(el.querySelector('.calc-d').value || today);
      var appr = Math.max(0, parseInt(el.querySelector('.calc-a').value, 10) || 0);
      var sample = addDays(start, 15), approved = addDays(sample, appr), ready = addDays(approved, 25);
      var rows = '<tr><th>Sample in your hands*</th><td>' + fmt(sample) + '</td></tr>' +
        '<tr><th>Bulk ready to ship</th><td>' + fmt(ready) + '</td></tr>';
      if (dst) {
        rows += '<tr><th>Arrives by sea (' + dst[0] + ')</th><td>' + fmt(addDays(ready, dst[1] * 7)) + ' – ' + fmt(addDays(ready, dst[2] * 7)) + '</td></tr>';
        var air = String(dst[3]).split(/[–-]/).map(Number);
        rows += '<tr><th>Arrives by air</th><td>' + fmt(addDays(ready, air[0])) + ' – ' + fmt(addDays(ready, air[1] || air[0])) + '</td></tr>';
      }
      out.innerHTML = '<table class="facts"><tbody>' + rows + '</tbody></table>' +
        '<p class="calc-note">*Samples about 15 days; bulk about 25 days after approval; transit is typical port to port and excludes customs clearance. Estimates, not a commitment.</p>' +
        '<a class="btn btn-red calc-go" href="#start">Lock in this timeline: get a quote</a>';
      out.querySelector('.calc-go').addEventListener('click', function () {
        document.querySelectorAll('form.lead select[name=country]').forEach(function (s) { if (c.value) s.value = c.value; });
        track('calculator_cta', { lead_country: dst ? dst[0] : '' });
      });
    }
    el.addEventListener('input', run);
    el.addEventListener('change', run);
    run();
  }

  function init() {
    document.querySelectorAll('form.lead').forEach(initForm);
    document.querySelectorAll('.calc').forEach(initCalc);
    document.addEventListener('click', function (e) {
      var a = e.target.closest && e.target.closest('a[href^="https://wa.me"], a[href^="mailto:"], a[href^="tel:"]');
      if (a) track('contact_click', { method: a.href.split(':')[0].replace('https', 'whatsapp'), page_path: location.pathname });
    });
  }
  if (document.readyState === 'loading') document.addEventListener('DOMContentLoaded', init); else init();
})();
