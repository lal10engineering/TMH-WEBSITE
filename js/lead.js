/* Lead engine for The Manufacturing House.
 * - Remembers where a visitor came from (UTM tags, ad click ids, referrer, landing page) for this tab.
 * - Enquiry forms (form.lead, including the short .lead-quick form): validates, adds that context and the
 *   page language, then posts to the endpoint in js/lead-config.js or, with no endpoint, hands the visitor
 *   a pre-filled email / WhatsApp message.
 * - Delivery date calculator (.calc): sample, bulk and arrival dates for a destination country.
 * - Analytics: if a GA4 id is set in lead-config.js, asks for consent first and loads Google Analytics only
 *   after the visitor accepts. Sends generate_lead (and a Google Ads conversion, if configured).
 * - Every visible string can be translated through the #tmh-i18n JSON block on the page.
 */
(function () {
  var CFG = window.TMH_LEAD || {};
  var EMAIL = CFG.email || 'contact@lal10.com';
  var WA = CFG.wa || '918586052969';
  var LANG = (document.documentElement.lang || 'en').slice(0, 2);
  function json(id) { try { return JSON.parse(document.getElementById(id).textContent); } catch (e) { return {}; } }
  var DEST = json('tmh-dest');
  var T = Object.assign({
    err: 'Please add your name, a valid email and your country.',
    ok: 'Thank you. Your brief is with our merchandising team. Expect costing, MOQ and a sampling slot within one working day.',
    almost: 'Almost done. Send your brief to a merchandiser by email or WhatsApp. We reply within one working day.',
    send_email: 'Send by email', send_wa: 'Send on WhatsApp', ship_to: 'Ship to', brief_on: 'Brief sent on',
    approve: 'Days you need to approve the sample', c_sample: 'Sample in your hands*', c_bulk: 'Bulk ready to ship',
    c_sea: 'Arrives by sea', c_air: 'Arrives by air',
    c_note: '*Samples about 15 days; bulk about 25 days after approval; transit is typical port to port and excludes customs clearance. Estimates, not a commitment.',
    c_cta: 'Lock in this timeline: get a quote', choose_country: 'Choose a country', other_country: 'Other country',
    consent: 'We use analytics cookies only if you agree.', accept: 'Accept', decline: 'Decline'
  }, json('tmh-i18n'));

  /* ---------- visit context ---------- */
  var KEYS = ['utm_source', 'utm_medium', 'utm_campaign', 'utm_term', 'utm_content', 'gclid', 'gbraid', 'wbraid', 'fbclid', 'msclkid', 'li_fat_id'];
  var ctx = {};
  try {
    ctx = JSON.parse(sessionStorage.getItem('tmh_ctx') || '{}');
    var q = new URLSearchParams(location.search);
    KEYS.forEach(function (k) { if (q.get(k)) ctx[k] = q.get(k); });
    if (!ctx.landing) { ctx.landing = location.pathname; ctx.referrer = document.referrer || ''; }
    ctx.pages = (ctx.pages || 0) + 1;
    sessionStorage.setItem('tmh_ctx', JSON.stringify(ctx));
  } catch (e) {}

  /* ---------- country guess ---------- */
  var TZ = {
    'Europe/Berlin': 'germany', 'Europe/Paris': 'france', 'Europe/Amsterdam': 'netherlands', 'Europe/Brussels': 'belgium',
    'Europe/Madrid': 'spain', 'Europe/Rome': 'italy', 'Europe/Lisbon': 'portugal', 'Europe/Dublin': 'ireland',
    'Europe/Vienna': 'austria', 'Europe/Warsaw': 'poland', 'Europe/Prague': 'czech-republic', 'Europe/Athens': 'greece',
    'Europe/Copenhagen': 'denmark', 'Europe/Stockholm': 'sweden', 'Europe/Helsinki': 'finland', 'Europe/Zurich': 'switzerland',
    'Europe/Oslo': 'norway', 'Europe/Moscow': 'russia', 'Europe/Budapest': 'hungary', 'Europe/Bucharest': 'romania',
    'Europe/Sofia': 'bulgaria', 'Europe/Zagreb': 'croatia', 'Europe/Ljubljana': 'slovenia', 'Europe/Bratislava': 'slovakia',
    'Europe/Vilnius': 'lithuania', 'Europe/Riga': 'latvia', 'Europe/Tallinn': 'estonia', 'Europe/Luxembourg': 'luxembourg',
    'Asia/Nicosia': 'cyprus', 'Europe/Nicosia': 'cyprus', 'Europe/Malta': 'malta', 'Atlantic/Reykjavik': 'iceland',
    'Europe/Istanbul': 'turkey', 'Asia/Jerusalem': 'israel', 'Asia/Tel_Aviv': 'israel',
    'Asia/Riyadh': 'saudi-arabia', 'Asia/Qatar': 'qatar', 'Asia/Kuwait': 'kuwait', 'Asia/Muscat': 'oman', 'Asia/Bahrain': 'bahrain',
    'Asia/Dubai': 'middle-east', 'America/Toronto': 'canada', 'America/Vancouver': 'canada', 'America/Montreal': 'canada',
    'America/Halifax': 'canada', 'America/Edmonton': 'canada', 'America/Winnipeg': 'canada',
    'America/Mexico_City': 'mexico', 'America/Sao_Paulo': 'brazil', 'America/Santiago': 'chile', 'America/Bogota': 'colombia',
    'America/Lima': 'peru', 'America/Argentina/Buenos_Aires': 'argentina', 'America/Buenos_Aires': 'argentina',
    'Australia/Sydney': 'australia', 'Australia/Melbourne': 'australia', 'Australia/Brisbane': 'australia', 'Australia/Perth': 'australia',
    'Australia/Adelaide': 'australia', 'Pacific/Auckland': 'new-zealand', 'Asia/Singapore': 'singapore', 'Asia/Kuala_Lumpur': 'malaysia',
    'Asia/Seoul': 'south-korea', 'Asia/Hong_Kong': 'hong-kong', 'Asia/Taipei': 'taiwan', 'Asia/Bangkok': 'thailand',
    'Asia/Jakarta': 'indonesia', 'Asia/Manila': 'philippines', 'Africa/Johannesburg': 'south-africa', 'Africa/Nairobi': 'kenya',
    'Indian/Mauritius': 'mauritius', 'Asia/Tokyo': 'japan', 'Europe/London': 'uk',
    'America/New_York': 'us', 'America/Chicago': 'us', 'America/Denver': 'us', 'America/Los_Angeles': 'us', 'America/Phoenix': 'us'
  };
  function guessCountry() {
    var b = document.body.getAttribute('data-country');
    if (b) return b;
    try { return TZ[Intl.DateTimeFormat().resolvedOptions().timeZone] || ''; } catch (e) { return ''; }
  }
  function countryOptions(sel, chosen, withOther) {
    var keys = Object.keys(DEST).sort(function (a, b) { return DEST[a][0].localeCompare(DEST[b][0], LANG); });
    var h = '<option value="">' + T.choose_country + '</option>';
    keys.forEach(function (k) { h += '<option value="' + k + '"' + (k === chosen ? ' selected' : '') + '>' + DEST[k][0] + '</option>'; });
    if (withOther) h += '<option value="other">' + T.other_country + '</option>';
    sel.innerHTML = h;
  }

  /* ---------- analytics with consent ---------- */
  window.dataLayer = window.dataLayer || [];
  function gtag() { window.dataLayer.push(arguments); }
  var gaLoaded = false;
  function loadGA() {
    if (gaLoaded || !CFG.ga4) return;
    gaLoaded = true;
    window.gtag = gtag;
    gtag('js', new Date());
    gtag('config', CFG.ga4);
    if (CFG.adsId) gtag('config', CFG.adsId);
    var s = document.createElement('script');
    s.async = true;
    s.src = 'https://www.googletagmanager.com/gtag/js?id=' + encodeURIComponent(CFG.ga4);
    document.head.appendChild(s);
  }
  function consentBanner() {
    if (!CFG.ga4) return;
    var c = null;
    try { c = localStorage.getItem('tmh_consent'); } catch (e) {}
    if (c === 'yes') return loadGA();
    if (c === 'no') return;
    var b = document.createElement('div');
    b.className = 'consent';
    b.setAttribute('role', 'dialog');
    b.setAttribute('aria-label', T.consent);
    b.innerHTML = '<p>' + T.consent + ' <a href="privacy.html">' + (T.privacy || 'Privacy') + '</a></p>' +
      '<div><button type="button" class="btn btn-red" data-c="yes">' + T.accept + '</button>' +
      '<button type="button" class="btn btn-ghost" data-c="no">' + T.decline + '</button></div>';
    b.addEventListener('click', function (e) {
      var v = e.target.getAttribute && e.target.getAttribute('data-c');
      if (!v) return;
      try { localStorage.setItem('tmh_consent', v); } catch (err) {}
      b.remove();
      if (v === 'yes') loadGA();
    });
    document.body.appendChild(b);
  }
  function track(name, params) {
    try { window.dataLayer.push(Object.assign({ event: name }, params)); } catch (e) {}
    if (gaLoaded) {
      gtag('event', name, params);
      if (name === 'generate_lead' && CFG.adsConversion) gtag('event', 'conversion', { send_to: CFG.adsConversion });
    }
  }

  /* ---------- enquiry forms ---------- */
  function summary(d) {
    return [
      'Production enquiry from ' + (d.company || d.name || d.email),
      'Name: ' + (d.name || '-'), 'Company: ' + (d.company || '-'), 'Email: ' + d.email, 'Phone / WhatsApp: ' + (d.phone || '-'),
      'Country: ' + d.country_name, 'Making: ' + (d.category || '-'), 'Units per style: ' + (d.quantity || '-'),
      'Launch / delivery: ' + (d.launch || '-'), 'Language: ' + d.lang, '', d.message || '', '', 'Page: ' + d.page
    ].join('\n');
  }
  function escapeHtml(s) { return String(s).replace(/[&<>"']/g, function (c) { return '&#' + c.charCodeAt(0) + ';'; }); }
  function done(form, d) {
    var box = form.querySelector('.lead-done');
    var text = summary(d);
    var mail = 'mailto:' + EMAIL + '?subject=' + encodeURIComponent('Production enquiry - ' + (d.company || d.name || d.email) + ' (' + d.country_name + ')') +
      '&body=' + encodeURIComponent(text);
    var wa = 'https://wa.me/' + WA + '?text=' + encodeURIComponent(text);
    if (CFG.endpoint) {
      box.innerHTML = '<p>' + escapeHtml(T.ok) + '</p><p><a href="' + wa + '" target="_blank" rel="noopener">WhatsApp →</a></p>';
    } else {
      box.innerHTML = '<p>' + escapeHtml(T.almost) + '</p><div class="lead-btns"><a class="btn btn-red" href="' + mail + '">' + T.send_email + '</a>' +
        '<a class="btn btn-ghost" href="' + wa + '" target="_blank" rel="noopener">' + T.send_wa + '</a></div>';
    }
    box.hidden = false;
    form.querySelector('.lead-fields').hidden = true;
    box.setAttribute('tabindex', '-1');
    box.focus();
  }

  function initForm(form) {
    var sel = form.querySelector('select[name=country]');
    if (sel) countryOptions(sel, guessCountry(), true);
    var other = form.querySelector('[name=country_other]');
    if (sel && other) sel.addEventListener('change', function () { other.parentNode.hidden = sel.value !== 'other'; });
    form.addEventListener('submit', function (e) {
      e.preventDefault();
      var f = new FormData(form);
      if (f.get('website')) return; // spam trap
      var d = {};
      f.forEach(function (v, k) { d[k] = String(v).trim(); });
      var err = form.querySelector('.lead-err');
      var needName = !!form.querySelector('[name=name][required]');
      if ((needName && !d.name) || !/^[^@\s]+@[^@\s]+\.[^@\s]+$/.test(d.email || '') || !d.country) {
        err.textContent = T.err;
        err.hidden = false;
        return;
      }
      err.hidden = true;
      d.country_name = d.country === 'other' ? (d.country_other || 'Other') : ((DEST[d.country] || [d.country])[0]);
      d.form = form.classList.contains('lead-quick') ? 'quick' : 'full';
      d.lang = LANG;
      d.page = location.href.split('#')[0];
      Object.keys(ctx).forEach(function (k) { d[k] = ctx[k]; });
      d.submitted = new Date().toISOString();
      track('generate_lead', { lead_country: d.country_name, lead_category: d.category || '', lead_form: d.form, page_path: location.pathname });
      if (CFG.endpoint) {
        var btn = form.querySelector('button[type=submit]');
        btn.disabled = true;
        var same = CFG.endpoint.charAt(0) === '/';   // our own /api/lead: we can read the answer
        fetch(CFG.endpoint, same ? { method: 'POST', headers: { 'Content-Type': 'application/json' }, body: JSON.stringify(d) }
          : { method: 'POST', mode: 'no-cors', headers: { 'Content-Type': 'text/plain;charset=utf-8' }, body: JSON.stringify(d) })
          .then(function (r) { if (same && !r.ok) throw new Error('send'); done(form, d); })
          .catch(function () { CFG.endpoint = ''; btn.disabled = false; done(form, d); });
      } else {
        done(form, d);
      }
    });
  }

  /* ---------- delivery date calculator ---------- */
  function addDays(d, n) { var x = new Date(d); x.setDate(x.getDate() + n); return x; }
  function fmt(d) { return d.toLocaleDateString(LANG, { day: 'numeric', month: 'short', year: 'numeric' }); }
  function initCalc(el) {
    var chosen = el.getAttribute('data-calc') || guessCountry();
    var today = new Date().toISOString().slice(0, 10);
    el.innerHTML = '<div class="calc-in"><label>' + T.ship_to + '<select class="calc-c"></select></label>' +
      '<label>' + T.brief_on + '<input type="date" class="calc-d" value="' + today + '"></label>' +
      '<label>' + T.approve + '<input type="number" class="calc-a" min="0" max="60" value="5"></label></div>' +
      '<div class="calc-out" aria-live="polite"></div>';
    var c = el.querySelector('.calc-c');
    countryOptions(c, chosen, false);
    function run() {
      var out = el.querySelector('.calc-out');
      var dst = DEST[c.value];
      var start = new Date(el.querySelector('.calc-d').value || today);
      var appr = Math.max(0, parseInt(el.querySelector('.calc-a').value, 10) || 0);
      var sample = addDays(start, 15), ready = addDays(addDays(sample, appr), 25);
      var rows = '<tr><th>' + T.c_sample + '</th><td>' + fmt(sample) + '</td></tr>' +
        '<tr><th>' + T.c_bulk + '</th><td>' + fmt(ready) + '</td></tr>';
      if (dst) {
        rows += '<tr><th>' + T.c_sea + ' (' + dst[0] + ')</th><td>' + fmt(addDays(ready, dst[1] * 7)) + ' – ' + fmt(addDays(ready, dst[2] * 7)) + '</td></tr>';
        var air = String(dst[3]).split(/[–-]/).map(Number);
        rows += '<tr><th>' + T.c_air + '</th><td>' + fmt(addDays(ready, air[0])) + ' – ' + fmt(addDays(ready, air[1] || air[0])) + '</td></tr>';
      }
      out.innerHTML = '<table class="facts"><tbody>' + rows + '</tbody></table><p class="calc-note">' + T.c_note + '</p>' +
        '<a class="btn btn-red calc-go" href="#start">' + T.c_cta + '</a>';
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
    consentBanner();
    document.addEventListener('click', function (e) {
      var a = e.target.closest && e.target.closest('a[href^="https://wa.me"], a[href^="mailto:"], a[href^="tel:"]');
      if (a) track('contact_click', { method: a.href.split(':')[0].replace('https', 'whatsapp'), page_path: location.pathname });
    });
  }
  if (document.readyState === 'loading') document.addEventListener('DOMContentLoaded', init); else init();
})();
