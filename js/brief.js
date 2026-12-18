/* brief.js — sends the "Start a project" brief to /api/brief (deploy/forms/tmh_forms.py),
   which emails it with the tech pack to the team and a copy to the visitor. */
(function () {
  var MAX = 10 * 1024 * 1024;
  var css = '.bf-grid{display:grid;grid-template-columns:1fr 1fr;gap:10px}' +
    '.bf-in{width:100%;box-sizing:border-box;background:transparent;border:1px solid rgba(255,255,255,.25);border-radius:2px;color:#fff;font:inherit;font-size:15px;padding:12px 14px}' +
    '.bf-in::placeholder{color:#8F8B83}.bf-in:focus{outline:none;border-color:#FF6B52}' +
    'textarea.bf-in{resize:vertical;min-height:84px}' +
    '.bf-send.busy{opacity:.6;cursor:wait}' +
    '@media(max-width:600px){.bf-grid{grid-template-columns:1fr}}';
  var st = document.createElement('style'); st.textContent = css; document.head.appendChild(st);

  function readFile(f) {
    return new Promise(function (res, rej) {
      var r = new FileReader();
      r.onload = function () { res(String(r.result).split(',')[1] || ''); };
      r.onerror = function () { rej(r.error); };
      r.readAsDataURL(f);
    });
  }

  window.tmhSendBrief = async function (comp, BR) {
    if (comp.state.sending) return;
    var box = document.getElementById('brief-details');
    var field = function (n) { return box && box.querySelector('[name="' + n + '"]'); };
    var val = function (n) { var el = field(n); return el ? el.value.trim() : ''; };
    var b = comp.state.brief || {};
    var d = { name: val('name'), email: val('email'), company: val('company'), phone: val('phone'),
      notes: val('notes'), website: val('website'), page: location.pathname };
    BR.forEach(function (r) { d[r[0]] = b[r[0]] != null ? r[2][b[r[0]]].replace(/&amp;/g, '&') : ''; });

    var bad = !d.name ? 'name' : (!/^[^\s@]+@[^\s@]+\.[^\s@]+$/.test(d.email) ? 'email' : '');
    if (bad) {
      comp.setState({ briefErr: true, sent: false, briefMsg: bad === 'name' ? 'Please add your name.' : 'Please add a valid email so we can reply.' });
      if (field(bad)) field(bad).focus();
      return;
    }
    var f = comp._file;
    if (f && f.size > MAX) {
      comp.setState({ briefErr: true, sent: false, briefMsg: 'That file is over 10 MB. Remove it and send the brief, then email or WhatsApp the file to us.' });
      return;
    }

    comp.setState({ sending: true, sent: false, briefErr: false, briefMsg: 'Sending your brief…' });
    var j = {};
    try {
      if (f) { d.file_name = f.name; d.file_type = f.type; d.file_b64 = await readFile(f); }
      var r = await fetch('/api/brief', { method: 'POST', headers: { 'Content-Type': 'application/json' }, body: JSON.stringify(d) });
      try { j = await r.json(); } catch (x) { j = {}; }
      if (!r.ok || !j.ok) throw new Error('send');
    } catch (x) {
      comp.setState({ sending: false, briefErr: true,
        briefMsg: (j.error ? j.error + ' ' : 'We could not send your brief just now. ') + 'You can also email contact@lal10.com or WhatsApp +91 85860 52969.' });
      return;
    }
    comp._file = null;
    if (box) Array.prototype.forEach.call(box.querySelectorAll('input,textarea'), function (i) { i.value = ''; });
    var fi = document.querySelector('.drop input[type=file]'); if (fi) fi.value = '';
    comp.setState({ sending: false, sent: true, brief: {}, file: null, briefErr: false,
      briefMsg: 'Thank you. Your brief is with our merchandising team' + (j.copy ? ' and a copy is on its way to ' + d.email : '') + '. We reply within one working day.' });
  };
})();
