(function () {
  'use strict';
  var CFG = window.PC_CONFIG, B = CFG.business;
  var $ = function (s, r) { return (r || document).querySelector(s); };
  var $$ = function (s, r) { return Array.prototype.slice.call((r || document).querySelectorAll(s)); };
  var root = document.documentElement;
  function lang() { return root.lang === 'en' ? 'en' : 'hi'; }
  var M = {
    e_name: { hi: 'नाम लिखें (कम से कम 2 अक्षर)।', en: 'Enter your name (at least 2 letters).' },
    e_mobile: { hi: '10 अंकों का मोबाइल नंबर लिखें, जो 6 से 9 से शुरू हो।', en: 'Enter a 10-digit mobile number starting with 6 to 9.' },
    e_service: { hi: 'सेवा चुनें।', en: 'Choose a service.' },
    e_id: { hi: 'आवेदन आईडी लिखें।', en: 'Enter the application ID.' },
    e_msg: { hi: 'अपना संदेश लिखें।', en: 'Write your message.' },
    offline: { hi: 'ऑनलाइन आवेदन अभी जुड़ा नहीं है। कृपया WhatsApp पर भेजें या 6201742826 पर कॉल करें।', en: 'Online requests are not connected yet. Please send it on WhatsApp or call 6201742826.' },
    offline_track: { hi: 'ऑनलाइन स्थिति देखना अभी जुड़ा नहीं है। 6201742826 पर कॉल करें।', en: 'Online tracking is not connected yet. Call 6201742826.' },
    net: { hi: 'अभी जुड़ नहीं पाया। थोड़ी देर बाद फिर कोशिश करें या कॉल करें।', en: 'Could not connect. Try again shortly or call us.' },
    wa: { hi: 'WhatsApp पर भेजें', en: 'Send on WhatsApp' },
    sending: { hi: 'भेज रहे हैं…', en: 'Sending…' },
    submitted: { hi: 'आवेदन मिल गया। आपकी आईडी:', en: 'Request received. Your ID:' },
    keep: { hi: 'इसे सुरक्षित रखें।', en: 'Keep it safe.' },
    sent: { hi: 'संदेश मिल गया। हम जल्द संपर्क करेंगे।', en: 'Message received. We will contact you soon.' },
    cnt: { hi: 'सेवाएं', en: 'services' },
    st: { Submitted: ['जमा हुआ', 'Submitted'], 'Under Review': ['जांच में', 'Under review'], 'Documents Required': ['कागज़ चाहिए', 'Documents required'], Processing: ['प्रक्रिया में', 'Processing'], Completed: ['पूरा हुआ', 'Completed'], Rejected: ['अस्वीकृत', 'Rejected'], Cancelled: ['रद्द', 'Cancelled'] }
  };
  function m(k) { return M[k][lang()]; }
  function h(tag, attrs) {
    var n = document.createElement(tag);
    if (attrs) Object.keys(attrs).forEach(function (k) { if (k === 'text') n.textContent = attrs[k]; else if (k === 'class') n.className = attrs[k]; else n.setAttribute(k, attrs[k]); });
    for (var i = 2; i < arguments.length; i++) { var c = arguments[i]; if (c != null) n.appendChild(typeof c === 'string' ? document.createTextNode(c) : c); }
    return n;
  }
  function waLink(t) { return 'https://wa.me/' + B.whatsapp + '?text=' + encodeURIComponent(t); }
  var MOBILE = /^[6-9][0-9]{9}$/;

  /* ----- language, theme, menu ----- */
  function paintToggles() {
    var l = $('#lang'), t = $('#theme'); if (!l || !t) return;
    l.textContent = lang() === 'hi' ? 'EN' : 'हि'; l.title = lang() === 'hi' ? 'English' : 'हिन्दी';
    var dark = root.getAttribute('data-theme') === 'dark';
    t.textContent = dark ? '\u2600' : '\u263E'; t.title = lang() === 'hi' ? (dark ? 'हल्की थीम' : 'गहरी थीम') : (dark ? 'Light theme' : 'Dark theme');
    $$('[data-ph-hi]').forEach(function (n) { n.setAttribute('placeholder', n.getAttribute('data-ph-' + lang())); });
    $$('option[data-hi]').forEach(function (o) { o.textContent = o.getAttribute('data-' + lang()); });
    var c = $('#count'); if (c) updateCount();
  }
  var langBtn = $('#lang'); if (langBtn) langBtn.addEventListener('click', function () {
    var n = lang() === 'hi' ? 'en' : 'hi'; root.lang = n; try { localStorage.setItem('pc_lang', n); } catch (e) {} paintToggles();
  });
  var themeBtn = $('#theme'); if (themeBtn) themeBtn.addEventListener('click', function () {
    var d = root.getAttribute('data-theme') === 'dark' ? 'light' : 'dark'; root.setAttribute('data-theme', d); try { localStorage.setItem('pc_theme', d); } catch (e) {} paintToggles();
  });
  var menu = $('#menu'), drawer = $('#drawer');
  if (menu && drawer) menu.addEventListener('click', function () {
    var open = drawer.classList.toggle('open'); menu.setAttribute('aria-expanded', String(open));
  });

  /* ----- services filter ----- */
  var grid = $('#grid'), state = { q: '', cat: '' };
  function updateCount() {
    var n = $$('.svc', grid).filter(function (x) { return !x.hidden; }).length;
    $('#count').textContent = n + ' ' + m('cnt');
    $('#empty').classList.toggle('on', n === 0);
  }
  function applyFilter() {
    var q = state.q.trim().toLowerCase();
    $$('.svc', grid).forEach(function (c) {
      var ok = (!state.cat || c.getAttribute('data-c') === state.cat) && (!q || c.getAttribute('data-s').indexOf(q) !== -1);
      c.hidden = !ok;
    });
    $$('.chip').forEach(function (b) { b.setAttribute('aria-pressed', String((b.getAttribute('data-cat') || '') === state.cat)); });
    updateCount();
  }
  if (grid) {
    var p = new URLSearchParams(location.search);
    state.q = (p.get('q') || '').slice(0, 60); state.cat = p.get('cat') || '';
    var qi = $('#q'); if (qi) { qi.value = state.q; qi.addEventListener('input', function () { state.q = qi.value; applyFilter(); }); }
    $$('.chip').forEach(function (b) { b.addEventListener('click', function () { var c = b.getAttribute('data-cat') || ''; state.cat = state.cat === c ? '' : c; applyFilter(); }); });
    var fq = $('#filterForm'); if (fq) fq.addEventListener('submit', function (e) { e.preventDefault(); });
    applyFilter();
  }

  /* ----- API ----- */
  function api(action, payload) {
    if (!CFG.apiUrl) return Promise.reject({ offline: true });
    var ctl = new AbortController(), to = setTimeout(function () { ctl.abort(); }, 20000);
    return fetch(CFG.apiUrl, { method: 'POST', signal: ctl.signal, redirect: 'follow', headers: { 'Content-Type': 'text/plain;charset=utf-8' }, body: JSON.stringify({ action: action, payload: payload }) })
      .then(function (r) { clearTimeout(to); if (!r.ok) throw new Error('http'); return r.json(); });
  }
  function err(input, msg) {
    var e = document.getElementById(input.id + '-e'); if (e) e.textContent = msg || '';
    if (msg) input.setAttribute('aria-invalid', 'true'); else input.removeAttribute('aria-invalid');
    return !msg;
  }
  function fallbackActions(out, text) {
    out.appendChild(h('div', { 'class': 'msg-actions' },
      h('a', { 'class': 'btn btn-green btn-sm', href: waLink(text), target: '_blank', rel: 'noopener', text: m('wa') }),
      h('a', { 'class': 'btn btn-ghost btn-sm', href: 'tel:' + B.phone, text: B.phone })));
  }

  /* ----- home slip -> track (values kept in session memory, never in the URL) ----- */
  var slip = $('#slipForm');
  if (slip) slip.addEventListener('submit', function (e) {
    e.preventDefault();
    var id = $('#s-id'), mb = $('#s-mob');
    var ok = err(id, id.value.trim() ? '' : m('e_id')); ok = err(mb, MOBILE.test(mb.value.trim()) ? '' : m('e_mobile')) && ok;
    if (!ok) return;
    try { sessionStorage.setItem('pc_track', JSON.stringify({ id: id.value.trim().toUpperCase(), mobile: mb.value.trim() })); } catch (x) {}
    location.href = 'track.html';
  });

  /* ----- apply ----- */
  var af = $('#applyForm');
  if (af) {
    var sel = $('#a-service'), pre = new URLSearchParams(location.search).get('service');
    if (pre) sel.value = pre;
    var out = $('#a-out'), btn = $('#a-btn');
    af.addEventListener('submit', function (e) {
      e.preventDefault(); out.textContent = '';
      var nm = $('#a-name'), mb = $('#a-mob'), note = $('#a-note');
      var ok = err(nm, nm.value.trim().length >= 2 ? '' : m('e_name'));
      ok = err(mb, MOBILE.test(mb.value.trim()) ? '' : m('e_mobile')) && ok;
      ok = err(sel, sel.value ? '' : m('e_service')) && ok;
      if (!ok) return;
      var label = sel.options[sel.selectedIndex].textContent;
      var wa = 'Pappu Communication: ' + label + '\nName: ' + nm.value.trim() + '\nMobile: ' + mb.value.trim() + (note.value.trim() ? '\nNote: ' + note.value.trim() : '');
      btn.disabled = true;
      api('submitApplication', { name: nm.value.trim(), mobile: mb.value.trim(), serviceId: sel.value, note: note.value.trim() }).then(function (r) {
        btn.disabled = false;
        if (r && r.ok && r.applicationId) { out.appendChild(h('div', { 'class': 'msg good' }, m('submitted') + ' ', h('b', { text: r.applicationId }), ' ' + m('keep'))); af.reset(); }
        else { out.appendChild(h('div', { 'class': 'msg bad', text: (r && r.error) || m('net') })); }
      }).catch(function (x) {
        btn.disabled = false;
        out.appendChild(h('div', { 'class': 'msg bad', text: x && x.offline ? m('offline') : m('net') })); fallbackActions(out, wa);
      });
    });
  }

  /* ----- track ----- */
  var tf = $('#trackForm');
  if (tf) {
    var tid = $('#t-id'), tmb = $('#t-mob'), tout = $('#t-out'), tbtn = $('#t-btn');
    function run() {
      tout.textContent = '';
      var ok = err(tid, tid.value.trim() ? '' : m('e_id')); ok = err(tmb, MOBILE.test(tmb.value.trim()) ? '' : m('e_mobile')) && ok;
      if (!ok) return; tbtn.disabled = true;
      api('trackApplication', { applicationId: tid.value.trim().toUpperCase(), mobile: tmb.value.trim() }).then(function (r) {
        tbtn.disabled = false;
        if (!r || !r.ok) { tout.appendChild(h('div', { 'class': 'msg bad', text: (r && r.error) || m('net') })); return; }
        var st = M.st[r.status] || [r.status, r.status];
        var box = h('div', { 'class': 'result-slip' }, h('div', { 'class': 'id', text: r.applicationId }), h('div', { 'class': 'meta', text: (r.serviceName || '') + (r.submittedOn ? ', ' + r.submittedOn : '') }),
          h('span', { 'class': 'stamp', text: st[lang() === 'hi' ? 0 : 1] }));
        if (r.remarks) box.appendChild(h('p', { text: r.remarks }));
        tout.appendChild(h('div', { 'class': 'result' }, box));
      }).catch(function (x) { tbtn.disabled = false; tout.appendChild(h('div', { 'class': 'msg bad', text: x && x.offline ? m('offline_track') : m('net') })); });
    }
    tf.addEventListener('submit', function (e) { e.preventDefault(); run(); });
    try { var saved = JSON.parse(sessionStorage.getItem('pc_track') || 'null'); if (saved) { sessionStorage.removeItem('pc_track'); tid.value = saved.id; tmb.value = saved.mobile; run(); } } catch (x) {}
  }

  /* ----- contact ----- */
  var cf = $('#contactForm');
  if (cf) cf.addEventListener('submit', function (e) {
    e.preventDefault(); var o = $('#c-out'); o.textContent = '';
    var nm = $('#c-name'), mb = $('#c-mob'), ms = $('#c-msg');
    var ok = err(nm, nm.value.trim().length >= 2 ? '' : m('e_name')); ok = err(mb, MOBILE.test(mb.value.trim()) ? '' : m('e_mobile')) && ok; ok = err(ms, ms.value.trim() ? '' : m('e_msg')) && ok;
    if (!ok) return;
    var wa = 'Pappu Communication enquiry\nName: ' + nm.value.trim() + '\nMobile: ' + mb.value.trim() + '\n' + ms.value.trim();
    api('submitEnquiry', { name: nm.value.trim(), mobile: mb.value.trim(), message: ms.value.trim() }).then(function (r) {
      if (r && r.ok) { o.appendChild(h('div', { 'class': 'msg good', text: m('sent') })); cf.reset(); } else { o.appendChild(h('div', { 'class': 'msg bad', text: (r && r.error) || m('net') })); }
    }).catch(function (x) { o.appendChild(h('div', { 'class': 'msg bad', text: x && x.offline ? m('offline') : m('net') })); fallbackActions(o, wa); });
  });

  paintToggles();
  if ('serviceWorker' in navigator && location.protocol !== 'file:') window.addEventListener('load', function () { navigator.serviceWorker.register((document.body.getAttribute('data-root') || '') + 'sw.js').catch(function () {}); });
})();
