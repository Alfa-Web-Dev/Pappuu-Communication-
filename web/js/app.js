(function () {
  'use strict';
  var CFG = window.PC_CONFIG;
  var B = CFG.business;

  /* ---------- Text (Hindi / English) ---------- */
  var T = {
    skip: ['मुख्य सामग्री पर जाएं', 'Skip to content'],
    place: ['गढ़वा चौक', 'Gadwa Chowk'],
    tagline: ['सेवा ही हमारा संकल्प है', 'Fast service, better service'],
    nav_services: ['सेवाएं', 'Services'], nav_apply: ['आवेदन करें', 'Apply'], nav_track: ['स्थिति देखें', 'Track'],
    nav_faq: ['सवाल-जवाब', 'FAQ'], nav_contact: ['संपर्क', 'Contact'],
    call: ['कॉल करें', 'Call us'], phone: ['फ़ोन', 'Phone'], email: ['ईमेल', 'Email'],
    loading: ['लोड हो रहा है…', 'Loading…'],
    legal: ['Pappu Communication एक निजी सेवा केंद्र है, सरकारी कार्यालय नहीं। हमारी रसीद व्यावसायिक रसीद है, सरकारी रसीद नहीं।',
            'Pappu Communication is a private service centre, not a government office. Our receipts are business receipts, not government receipts.'],
    h_home: ['कौन-सी सेवा चाहिए?', 'Which service do you need?'],
    lead_home: ['सेवा का नाम लिखें। हम बताएंगे कौन-से कागज़ लाने हैं और आवेदन कैसे होगा।', 'Type the service name. We will tell you which papers to bring and how to apply.'],
    search_ph: ['जैसे: पैन कार्ड, पासपोर्ट, राशन कार्ड', 'For example: PAN card, passport, ration card'],
    search_lbl: ['सेवा खोजें', 'Search services'], search_btn: ['खोजें', 'Search'],
    all: ['सभी', 'All'], track_h: ['आवेदन की स्थिति देखें', 'Track your application'],
    appid: ['आवेदन आईडी', 'Application ID'], mobile: ['पंजीकृत मोबाइल नंबर', 'Registered mobile number'],
    check: ['स्थिति देखें', 'Check status'],
    common: ['आम सेवाएं', 'Common services'], all_services: ['सभी सेवाएं देखें', 'See all services'],
    how_h: ['कैसे काम होता है', 'How it works'], how_sub: ['तीन कदम, बिना रजिस्ट्रेशन के।', 'Three steps, no registration.'],
    s1h: ['सेवा चुनें', 'Choose a service'], s1p: ['जरूरी कागज़ देखें और आवेदन भेजें।', 'See the papers you need and send your request.'],
    s2h: ['आईडी पाएं', 'Get your ID'], s2p: ['हर आवेदन को एक अलग आईडी मिलती है।', 'Every request gets its own application ID.'],
    s3h: ['स्थिति देखें', 'Track it'], s3p: ['आईडी और मोबाइल नंबर से कभी भी देखें।', 'Check any time with your ID and mobile number.'],
    why_h: ['हमें क्यों चुनें', 'Why choose us'],
    w1h: ['रजिस्ट्रेशन नहीं', 'No registration'], w1p: ['आवेदन भेजने के लिए खाता बनाना जरूरी नहीं।', 'You do not need an account to send a request.'],
    w2h: ['हिंदी और English', 'Hindi and English'], w2p: ['पूरी वेबसाइट दोनों भाषाओं में।', 'The whole website in both languages.'],
    w3h: ['आपकी जानकारी सुरक्षित', 'Your details stay private'], w3p: ['आईडी और मोबाइल नंबर के बिना कोई आवेदन नहीं दिखता।', 'No request is shown without the ID and mobile number.'],
    fee_ask: ['काउंटर पर पूछें', 'Ask at the counter'],
    services_h: ['हमारी सेवाएं', 'Our services'], services_sub: ['शुल्क की पुष्टि होने तक “काउंटर पर पूछें” दिखेगा।', 'Until a fee is verified, it shows “Ask at the counter”.'],
    none_found: ['कोई सेवा नहीं मिली। दूसरा शब्द लिखें या 6201742826 पर कॉल करें।', 'No service found. Try another word or call 6201742826.'],
    back: ['सभी सेवाएं', 'All services'],
    d_about: ['जानकारी', 'About this service'], d_docs: ['जरूरी कागज़', 'Papers you need'],
    d_elig: ['पात्रता', 'Who can apply'], d_fee: ['सरकारी शुल्क', 'Government fee'],
    d_charge: ['हमारा सेवा शुल्क', 'Our service charge'], d_time: ['समय', 'Time needed'],
    d_how: ['प्रक्रिया', 'Instructions'],
    soon: ['यह जानकारी जल्द जोड़ी जाएगी। अभी दुकान पर पूछें या कॉल करें।', 'This will be added soon. Ask at the shop or call us.'],
    apply_this: ['इस सेवा के लिए आवेदन करें', 'Apply for this service'], wa_ask: ['WhatsApp पर पूछें', 'Ask on WhatsApp'],
    apply_h: ['आवेदन भेजें', 'Send a request'], apply_sub: ['सिर्फ़ बुनियादी जानकारी। कागज़ दुकान पर दिखाएं।', 'Basic details only. Show your papers at the shop.'],
    never: ['हम आपसे ओटीपी, बैंक पिन, पासवर्ड या फिंगरप्रिंट कभी नहीं मांगते। इन्हें यहाँ न लिखें।', 'We never ask for an OTP, bank PIN, password or fingerprint. Do not type them here.'],
    f_name: ['आपका नाम', 'Your name'], f_mobile: ['मोबाइल नंबर', 'Mobile number'],
    f_mobile_hint: ['स्थिति देखने के लिए यही नंबर चाहिए होगा।', 'You will need this number to track your request.'],
    f_service: ['सेवा', 'Service'], f_choose: ['सेवा चुनें', 'Choose a service'], f_note: ['कोई और बात', 'Anything else'],
    send: ['आवेदन भेजें', 'Send request'], sending: ['भेज रहे हैं…', 'Sending…'],
    e_name: ['नाम लिखें (कम से कम 2 अक्षर)।', 'Enter your name (at least 2 letters).'],
    e_mobile: ['10 अंकों का मोबाइल नंबर लिखें, जो 6 से 9 से शुरू हो।', 'Enter a 10-digit mobile number starting with 6 to 9.'],
    e_service: ['सेवा चुनें।', 'Choose a service.'],
    e_id: ['आवेदन आईडी लिखें।', 'Enter the application ID.'],
    offline: ['ऑनलाइन आवेदन अभी जुड़ा नहीं है। कृपया WhatsApp पर भेजें या 6201742826 पर कॉल करें।', 'Online requests are not connected yet. Please send it on WhatsApp or call 6201742826.'],
    offline_track: ['ऑनलाइन स्थिति देखना अभी जुड़ा नहीं है। 6201742826 पर कॉल करें।', 'Online tracking is not connected yet. Call 6201742826.'],
    wa_send: ['WhatsApp पर भेजें', 'Send on WhatsApp'],
    net_err: ['अभी जुड़ नहीं पाया। थोड़ी देर बाद फिर कोशिश करें या कॉल करें।', 'Could not connect. Try again shortly or call us.'],
    submitted: ['आवेदन मिल गया। आपकी आईडी:', 'Request received. Your ID:'], keep_id: ['इसे सुरक्षित रखें।', 'Keep it safe.'],
    track_h2: ['आवेदन की स्थिति', 'Application status'], track_sub: ['आईडी और पंजीकृत मोबाइल नंबर डालें।', 'Enter the ID and registered mobile number.'],
    faq_h: ['सवाल-जवाब', 'Questions and answers'],
    contact_h: ['संपर्क', 'Contact us'], contact_sub: ['दुकान: गढ़वा चौक। समय जानने के लिए कॉल करें।', 'Shop: Gadwa Chowk. Call to confirm opening times.'],
    nf_h: ['पेज नहीं मिला', 'Page not found'], home: ['होम पर जाएं', 'Go to home'],
    c_phone: ['फ़ोन', 'Phone'], c_wa: ['WhatsApp', 'WhatsApp'], c_mail: ['ईमेल', 'Email'], c_place: ['स्थान', 'Location']
  };
  var FAQ = [
    [['क्या आवेदन के लिए रजिस्ट्रेशन चाहिए?', 'Do I need to register to apply?'], ['नहीं। नाम और मोबाइल नंबर से आवेदन भेजा जा सकता है।', 'No. You can send a request with your name and mobile number.']],
    [['आवेदन की स्थिति कैसे देखूं?', 'How do I track my request?'], ['स्थिति देखें पेज पर आवेदन आईडी और वही मोबाइल नंबर डालें जो आवेदन में दिया था।', 'Open the Track page and enter your application ID and the same mobile number you gave in the request.']],
    [['क्या आप ओटीपी या पिन मांगते हैं?', 'Do you ask for an OTP or PIN?'], ['नहीं। हम ओटीपी, बैंक पिन, पासवर्ड या बायोमेट्रिक वेबसाइट पर कभी नहीं मांगते। इन्हें किसी को न बताएं।', 'No. We never ask for an OTP, bank PIN, password or biometrics on this website. Do not share them with anyone.']],
    [['शुल्क कितना लगेगा?', 'What will it cost?'], ['हर सेवा का शुल्क अलग है। जिन सेवाओं का शुल्क अभी जांचा नहीं गया, उनके लिए दुकान पर पूछें या कॉल करें।', 'Each service has its own fee. For services where the fee is not yet verified, ask at the shop or call us.']],
    [['क्या यह सरकारी वेबसाइट है?', 'Is this a government website?'], ['नहीं। यह एक निजी सेवा केंद्र की वेबसाइट है। हमारी रसीद व्यावसायिक रसीद है।', 'No. This is the website of a private service centre. Our receipt is a business receipt.']],
    [['मेरी सेवा सूची में नहीं है।', 'My service is not listed.'], ['कॉल करें या WhatsApp पर पूछें। हम बताएंगे कि सेवा उपलब्ध है या नहीं।', 'Call or message us on WhatsApp and we will tell you whether we offer it.']]
  ];
  var CAT_COLOR = { identity: 'identity', certificates: 'certificates', travel_police: 'travel', transport: 'travel', labour_pf: 'labour', pension: 'labour', farmer: 'labour', land_revenue: 'land', printing: 'print', banking: 'money', bills_travel: 'print', online_forms: 'other', other: 'other' };
  var STATUS = {
    Submitted: ['submitted', 'जमा हुआ', 'Submitted'], 'Under Review': ['review', 'जांच में', 'Under review'],
    'Documents Required': ['docs', 'कागज़ चाहिए', 'Documents required'], Processing: ['processing', 'प्रक्रिया में', 'Processing'],
    Completed: ['completed', 'पूरा हुआ', 'Completed'], Rejected: ['rejected', 'अस्वीकृत', 'Rejected'], Cancelled: ['cancelled', 'रद्द', 'Cancelled']
  };

  /* ---------- State and helpers ---------- */
  var lang = 0; /* 0 = Hindi, 1 = English */
  var DATA = null;
  var $ = function (s) { return document.querySelector(s); };
  var view = $('#view');
  var pendingTrack = null; /* ID and mobile from the home slip stay in memory only, never in the URL */

  function t(k) { return T[k] ? T[k][lang] : k; }
  function h(tag, attrs) {
    var n = document.createElement(tag);
    if (attrs) Object.keys(attrs).forEach(function (k) {
      if (k === 'text') n.textContent = attrs[k];
      else if (k === 'class') n.className = attrs[k];
      else if (k.indexOf('on') === 0) n.addEventListener(k.slice(2), attrs[k]);
      else n.setAttribute(k, attrs[k]);
    });
    for (var i = 2; i < arguments.length; i++) {
      var c = arguments[i];
      if (c == null || c === false) continue;
      n.appendChild(typeof c === 'string' ? document.createTextNode(c) : c);
    }
    return n;
  }
  function sname(s, second) { var hi = s.name_hi, en = s.name_en; return (lang === 0) !== !!second ? hi : en; }
  function catOf(id) { return DATA.categories.filter(function (c) { return c.id === id; })[0]; }
  function pub() { return DATA.services.filter(function (s) { return s.published; }); }
  function byId(id) { return DATA.services.filter(function (s) { return s.id === id && s.published; })[0]; }
  function toast(m) { var r = $('#toast'); r.textContent = ''; setTimeout(function () { r.textContent = m; }, 30); }
  function waLink(text) { return 'https://wa.me/' + B.whatsapp + '?text=' + encodeURIComponent(text); }
  function icon(path) {
    var s = document.createElementNS('http://www.w3.org/2000/svg', 'svg');
    s.setAttribute('viewBox', '0 0 24 24'); s.setAttribute('aria-hidden', 'true');
    var p = document.createElementNS('http://www.w3.org/2000/svg', 'path');
    p.setAttribute('d', path); p.setAttribute('fill', 'none'); p.setAttribute('stroke', 'currentColor');
    p.setAttribute('stroke-width', '2.4'); p.setAttribute('stroke-linecap', 'round'); p.setAttribute('stroke-linejoin', 'round');
    s.appendChild(p); return s;
  }

  function applyStatic() {
    document.documentElement.lang = lang === 0 ? 'hi' : 'en';
    Array.prototype.forEach.call(document.querySelectorAll('[data-i18n]'), function (n) { n.textContent = t(n.getAttribute('data-i18n')); });
    $('#lang').textContent = lang === 0 ? 'English' : 'हिन्दी';
    var dark = document.documentElement.getAttribute('data-theme') === 'dark';
    $('#theme').textContent = lang === 0 ? (dark ? 'हल्का' : 'गहरा') : (dark ? 'Light' : 'Dark');
  }

  /* ---------- API ---------- */
  function api(action, payload) {
    if (!CFG.apiUrl) return Promise.reject({ offline: true });
    var ctl = new AbortController(); var to = setTimeout(function () { ctl.abort(); }, 20000);
    return fetch(CFG.apiUrl, {
      method: 'POST', signal: ctl.signal, redirect: 'follow',
      headers: { 'Content-Type': 'text/plain;charset=utf-8' },
      body: JSON.stringify({ action: action, payload: payload })
    }).then(function (r) { clearTimeout(to); if (!r.ok) throw new Error('http'); return r.json(); });
  }

  /* ---------- Shared pieces ---------- */
  function tile(s) {
    var a = h('a', { 'class': 'tile', href: '#/service/' + s.id },
      h('span', { 'class': 'n1', text: sname(s) }),
      h('span', { 'class': 'n2', text: sname(s, true) }),
      h('span', { 'class': 'fee', text: s.government_fee == null && s.service_charge == null ? t('fee_ask') : t('fee_ask') }));
    a.style.setProperty('--c', 'var(--cat-' + CAT_COLOR[s.category] + ')');
    return a;
  }
  function tiles(list) {
    var box = h('div', { 'class': 'tiles' });
    list.forEach(function (s) { box.appendChild(tile(s)); });
    return box;
  }
  function pageHead(title, sub) {
    var wrap = h('div', { 'class': 'wrap page' }, h('h1', { tabindex: '-1', id: 'pg', text: title }));
    if (sub) wrap.appendChild(h('p', { 'class': 'lead', text: sub }));
    return wrap;
  }
  function field(id, label, input, hint) {
    return h('div', { 'class': 'field' }, h('label', { 'for': id, text: label }), input, hint ? h('div', { 'class': 'hint', text: hint }) : null, h('div', { 'class': 'err', id: id + '-e', role: 'alert' }));
  }
  function setErr(input, msg) {
    var e = document.getElementById(input.id + '-e'); e.textContent = msg || '';
    if (msg) input.setAttribute('aria-invalid', 'true'); else input.removeAttribute('aria-invalid');
    return !msg;
  }
  var MOBILE_RE = /^[6-9][0-9]{9}$/;

  /* ---------- Views ---------- */
  function vHome() {
    var q = h('input', { id: 'q', type: 'search', autocomplete: 'off', placeholder: t('search_ph') });
    var search = h('form', { 'class': 'search', role: 'search', onsubmit: function (e) { e.preventDefault(); location.hash = '#/services?q=' + encodeURIComponent(q.value.trim()); } },
      h('label', { 'class': 'sr', 'for': 'q', text: t('search_lbl') }), q,
      h('button', { 'class': 'btn btn-primary', type: 'submit', text: t('search_btn') }));

    var id = h('input', { id: 'appid', autocomplete: 'off', maxlength: '20', placeholder: 'PC-2612-K7M4QX' });
    var mob = h('input', { id: 'mob', inputmode: 'numeric', maxlength: '10', autocomplete: 'tel-national', placeholder: '9876543210' });
    var slip = h('aside', { 'class': 'slip', 'aria-labelledby': 'track-h' },
      h('h2', { id: 'track-h', text: t('track_h') }), h('div', { 'class': 'perf', 'aria-hidden': 'true' }),
      h('form', { novalidate: '', onsubmit: function (e) {
        e.preventDefault();
        var ok = setErr(id, id.value.trim() ? '' : t('e_id'));
        ok = setErr(mob, MOBILE_RE.test(mob.value.trim()) ? '' : t('e_mobile')) && ok;
        if (!ok) return;
        pendingTrack = { id: id.value.trim().toUpperCase(), mobile: mob.value.trim() };
        location.hash = '#/track';
      } },
        field('appid', t('appid'), id), field('mob', t('mobile'), mob),
        h('button', { 'class': 'btn btn-primary', type: 'submit', text: t('check') })));

    var hero = h('section', { 'class': 'hero' }, h('div', { 'class': 'wrap hero-grid' },
      h('div', null, h('h1', { tabindex: '-1', id: 'pg', text: t('h_home') }), h('p', { 'class': 'lead', text: t('lead_home') }), search), slip));

    var common = pub().slice(0, 8);
    var sec1 = h('section', { 'class': 'block' }, h('div', { 'class': 'wrap' },
      h('h2', { text: t('common') }), tiles(common),
      h('div', { 'class': 'actions' }, h('a', { 'class': 'btn btn-ghost', href: '#/services', text: t('all_services') }))));

    var steps = h('ol', { 'class': 'steps' },
      h('li', null, h('h3', { text: t('s1h') }), h('p', { text: t('s1p') })),
      h('li', null, h('h3', { text: t('s2h') }), h('p', { text: t('s2p') })),
      h('li', null, h('h3', { text: t('s3h') }), h('p', { text: t('s3p') })));
    var sec2 = h('section', { 'class': 'block', id: 'how' }, h('div', { 'class': 'wrap' }, h('h2', { text: t('how_h') }), h('p', { 'class': 'sub', text: t('how_sub') }), steps));

    var why = h('div', { 'class': 'facts' },
      h('div', { 'class': 'fact' }, h('h2', { text: t('w1h') }), h('p', { text: t('w1p') })),
      h('div', { 'class': 'fact' }, h('h2', { text: t('w2h') }), h('p', { text: t('w2p') })),
      h('div', { 'class': 'fact' }, h('h2', { text: t('w3h') }), h('p', { text: t('w3p') })));
    var sec3 = h('section', { 'class': 'block' }, h('div', { 'class': 'wrap' }, h('h2', { text: t('why_h') }), why));
    return [hero, sec1, sec2, sec3];
  }

  function vServices(params) {
    var state = { q: (params.get('q') || '').trim(), cat: params.get('cat') || '' };
    var wrap = pageHead(t('services_h'), t('services_sub'));
    var q = h('input', { id: 'q', type: 'search', autocomplete: 'off', value: state.q, placeholder: t('search_ph') });
    var chips = h('div', { 'class': 'chips', role: 'group', 'aria-label': 'Categories' });
    var box = h('div'); var empty = h('div', { 'class': 'empty', text: t('none_found') });
    var used = {}; pub().forEach(function (s) { used[s.category] = true; });

    function draw() {
      chips.textContent = '';
      var all = h('button', { 'class': 'chip', type: 'button', 'aria-pressed': String(!state.cat), text: t('all'), onclick: function () { state.cat = ''; draw(); } });
      chips.appendChild(all);
      DATA.categories.forEach(function (c) {
        if (!used[c.id]) return;
        chips.appendChild(h('button', { 'class': 'chip', type: 'button', 'aria-pressed': String(state.cat === c.id), text: lang === 0 ? c.name_hi : c.name_en, onclick: function () { state.cat = state.cat === c.id ? '' : c.id; draw(); } }));
      });
      var term = q.value.trim().toLowerCase();
      var list = pub().filter(function (s) {
        if (state.cat && s.category !== state.cat) return false;
        return !term || (s.name_en + ' ' + s.name_hi).toLowerCase().indexOf(term) !== -1;
      });
      box.textContent = ''; box.appendChild(tiles(list));
      empty.classList.toggle('on', list.length === 0);
    }
    q.addEventListener('input', draw);
    wrap.appendChild(h('form', { 'class': 'search', role: 'search', onsubmit: function (e) { e.preventDefault(); } }, h('label', { 'class': 'sr', 'for': 'q', text: t('search_lbl') }), q));
    wrap.appendChild(chips); wrap.appendChild(h('div', { 'class': 'gap' })); wrap.appendChild(box); wrap.appendChild(empty);
    draw(); return [wrap];
  }

  function vService(id) {
    var s = byId(id);
    if (!s) return vNotFound();
    var wrap = pageHead(sname(s), sname(s, true));
    wrap.insertBefore(h('div', { 'class': 'crumb' }, h('a', { href: '#/services', text: t('back') })), wrap.firstChild);
    function row(label, val, money) {
      var body = val == null || val === '' ? t('soon') : (Array.isArray(val) ? val.join(', ') : String(val));
      if (money && val != null) body = '₹' + val;
      if (money && val == null) body = t('fee_ask');
      return h('div', { 'class': 'fact' }, h('h2', { text: label }), h('p', { text: body }));
    }
    var d = lang === 0 ? s.description_hi : s.description_en;
    wrap.appendChild(h('div', { 'class': 'facts' },
      row(t('d_about'), d), row(t('d_docs'), s.required_documents), row(t('d_elig'), s.eligibility),
      row(t('d_fee'), s.government_fee, true), row(t('d_charge'), s.service_charge, true),
      row(t('d_time'), s.processing_estimate), row(t('d_how'), s.instructions)));
    wrap.appendChild(h('div', { 'class': 'actions' },
      h('a', { 'class': 'btn btn-primary', href: '#/apply/' + s.id, text: t('apply_this') }),
      h('a', { 'class': 'btn btn-wa', href: waLink(sname(s) + ' / ' + sname(s, true)), target: '_blank', rel: 'noopener', text: t('wa_ask') }),
      h('a', { 'class': 'btn btn-call', href: 'tel:' + B.phone, text: B.phone })));
    return [wrap];
  }

  function vApply(pre) {
    var wrap = pageHead(t('apply_h'), t('apply_sub'));
    var name = h('input', { id: 'f1', autocomplete: 'name', maxlength: '80' });
    var mob = h('input', { id: 'f2', inputmode: 'numeric', maxlength: '10', autocomplete: 'tel-national' });
    var sel = h('select', { id: 'f3' }, h('option', { value: '', text: t('f_choose') }));
    pub().forEach(function (s) { var o = h('option', { value: s.id, text: sname(s) }); if (s.id === pre) o.selected = true; sel.appendChild(o); });
    var note = h('textarea', { id: 'f4', rows: '3', maxlength: '300' });
    var out = h('div', { 'aria-live': 'polite' });
    var btn = h('button', { 'class': 'btn btn-primary', type: 'submit', text: t('send') });

    var form = h('form', { 'class': 'form', novalidate: '', onsubmit: function (e) {
      e.preventDefault(); out.textContent = '';
      var nm = name.value.trim(), mb = mob.value.trim();
      var ok = setErr(name, nm.length >= 2 ? '' : t('e_name'));
      ok = setErr(mob, MOBILE_RE.test(mb) ? '' : t('e_mobile')) && ok;
      ok = setErr(sel, sel.value ? '' : t('e_service')) && ok;
      if (!ok) return;
      var svc = byId(sel.value);
      var wa = waLink('Pappu Communication: ' + sname(svc, true) + ' (' + sname(svc) + ')\nName: ' + nm + '\nMobile: ' + mb + (note.value.trim() ? '\nNote: ' + note.value.trim() : ''));
      btn.disabled = true; btn.textContent = t('sending');
      api('submitApplication', { name: nm, mobile: mb, serviceId: svc.id, note: note.value.trim() }).then(function (r) {
        btn.disabled = false; btn.textContent = t('send');
        if (r && r.ok && r.applicationId) {
          out.appendChild(h('div', { 'class': 'msg good' }, t('submitted') + ' ', h('b', { text: r.applicationId }), ' ' + t('keep_id')));
          form.reset();
        } else { out.appendChild(h('div', { 'class': 'msg bad', text: (r && r.error) || t('net_err') })); }
      }).catch(function (err) {
        btn.disabled = false; btn.textContent = t('send');
        out.appendChild(h('div', { 'class': 'msg bad', text: err && err.offline ? t('offline') : t('net_err') }));
        out.appendChild(h('div', { 'class': 'actions' }, h('a', { 'class': 'btn btn-wa', href: wa, target: '_blank', rel: 'noopener', text: t('wa_send') }), h('a', { 'class': 'btn btn-call', href: 'tel:' + B.phone, text: B.phone })));
      });
    } },
      h('div', { 'class': 'notice' }, icon('M12 3l10 18H2zM12 10v5M12 18h.01'), h('span', { text: t('never') })),
      field('f1', t('f_name'), name), field('f2', t('f_mobile'), mob, t('f_mobile_hint')),
      field('f3', t('f_service'), sel), field('f4', t('f_note'), note), btn, out);
    wrap.appendChild(form); return [wrap];
  }

  function vTrack() {
    var wrap = pageHead(t('track_h2'), t('track_sub'));
    var id = h('input', { id: 'appid', autocomplete: 'off', maxlength: '20', placeholder: 'PC-2612-K7M4QX' });
    var mob = h('input', { id: 'mob', inputmode: 'numeric', maxlength: '10', autocomplete: 'tel-national' });
    var out = h('div', { 'aria-live': 'polite' });
    var btn = h('button', { 'class': 'btn btn-primary', type: 'submit', text: t('check') });
    function run() {
      out.textContent = '';
      var ok = setErr(id, id.value.trim() ? '' : t('e_id'));
      ok = setErr(mob, MOBILE_RE.test(mob.value.trim()) ? '' : t('e_mobile')) && ok;
      if (!ok) return;
      btn.disabled = true;
      api('trackApplication', { applicationId: id.value.trim().toUpperCase(), mobile: mob.value.trim() }).then(function (r) {
        btn.disabled = false;
        if (!r || !r.ok) { out.appendChild(h('div', { 'class': 'msg bad', text: (r && r.error) || t('net_err') })); return; }
        var st = STATUS[r.status] || ['submitted', r.status, r.status];
        var slip = h('div', { 'class': 'slip result-slip' },
          h('div', { 'class': 'id', text: r.applicationId }),
          h('div', { 'class': 'meta', text: (r.serviceName || '') + (r.submittedOn ? ', ' + r.submittedOn : '') }),
          h('span', { 'class': 'stamp' }, h('span', { text: st[1 + lang] })));
        if (r.remarks) slip.appendChild(h('p', { text: r.remarks }));
        out.appendChild(slip);
      }).catch(function (err) {
        btn.disabled = false;
        out.appendChild(h('div', { 'class': 'msg bad', text: err && err.offline ? t('offline_track') : t('net_err') }));
      });
    }
    var form = h('form', { 'class': 'form', novalidate: '', onsubmit: function (e) { e.preventDefault(); run(); } },
      field('appid', t('appid'), id), field('mob', t('mobile'), mob), btn);
    wrap.appendChild(form); wrap.appendChild(out);
    if (pendingTrack) { id.value = pendingTrack.id; mob.value = pendingTrack.mobile; pendingTrack = null; run(); }
    return [wrap];
  }

  function vFaq() {
    var wrap = pageHead(t('faq_h'));
    FAQ.forEach(function (f) { wrap.appendChild(h('details', { 'class': 'faq' }, h('summary', { text: f[0][lang] }), h('p', { text: f[1][lang] }))); });
    return [wrap];
  }

  function vContact() {
    var wrap = pageHead(t('contact_h'), t('contact_sub'));
    wrap.appendChild(h('div', { 'class': 'contact-list' },
      h('a', { 'class': 'row', href: 'tel:' + B.phone }, h('b', { text: t('c_phone') }), h('span', { text: B.phone })),
      h('a', { 'class': 'row', href: waLink(''), target: '_blank', rel: 'noopener' }, h('b', { text: t('c_wa') }), h('span', { text: '+' + B.whatsapp })),
      h('a', { 'class': 'row', href: 'mailto:' + B.email }, h('b', { text: t('c_mail') }), h('span', { text: B.email })),
      h('div', { 'class': 'row' }, h('b', { text: t('c_place') }), h('span', { text: lang === 0 ? 'पप्पू कम्युनिकेशन, गढ़वा चौक' : 'Pappu Communication, Gadwa Chowk' }))));
    return [wrap];
  }

  function vNotFound() {
    var wrap = pageHead(t('nf_h'));
    wrap.appendChild(h('a', { 'class': 'btn btn-primary', href: '#/', text: t('home') }));
    return [wrap];
  }

  /* ---------- Router ---------- */
  var current = null;
  function route() {
    if (!DATA) return;
    var raw = location.hash.replace(/^#/, '') || '/';
    var qi = raw.indexOf('?'); var path = qi === -1 ? raw : raw.slice(0, qi);
    var params = new URLSearchParams(qi === -1 ? '' : raw.slice(qi + 1));
    var parts = path.split('/').filter(Boolean), nodes;
    if (!parts.length) nodes = vHome();
    else if (parts[0] === 'services') nodes = vServices(params);
    else if (parts[0] === 'service' && parts[1]) nodes = vService(decodeURIComponent(parts[1]));
    else if (parts[0] === 'apply') nodes = vApply(parts[1] ? decodeURIComponent(parts[1]) : '');
    else if (parts[0] === 'track') nodes = vTrack();
    else if (parts[0] === 'faq') nodes = vFaq();
    else if (parts[0] === 'contact') nodes = vContact();
    else nodes = vNotFound();
    view.textContent = ''; nodes.forEach(function (n) { view.appendChild(n); });
    var heading = document.getElementById('pg');
    var changed = current !== path; current = path;
    document.title = (heading ? heading.textContent + ' | ' : '') + 'Pappu Communication';
    if (changed) { window.scrollTo(0, 0); if (heading) heading.focus({ preventScroll: true }); }
  }

  /* ---------- Boot ---------- */
  $('#lang').addEventListener('click', function () {
    lang = lang === 0 ? 1 : 0;
    try { localStorage.setItem('pc_lang', lang === 0 ? 'hi' : 'en'); } catch (e) {}
    applyStatic(); route();
  });
  $('#theme').addEventListener('click', function () {
    var d = document.documentElement.getAttribute('data-theme') === 'dark' ? 'light' : 'dark';
    document.documentElement.setAttribute('data-theme', d);
    try { localStorage.setItem('pc_theme', d); } catch (e) {}
    applyStatic();
  });
  window.addEventListener('hashchange', route);

  try {
    var l = localStorage.getItem('pc_lang'); if (l === 'en') lang = 1;
    var th = localStorage.getItem('pc_theme');
    if (th === 'dark' || th === 'light') document.documentElement.setAttribute('data-theme', th);
    else if (window.matchMedia && matchMedia('(prefers-color-scheme: dark)').matches) document.documentElement.setAttribute('data-theme', 'dark');
  } catch (e) {}
  applyStatic();

  fetch('data/services.json', { cache: 'no-cache' }).then(function (r) { if (!r.ok) throw new Error('catalogue'); return r.json(); })
    .then(function (d) { DATA = d; route(); })
    .catch(function () {
      view.textContent = '';
      view.appendChild(h('div', { 'class': 'wrap page' }, h('div', { 'class': 'msg bad', text: t('net_err') }), h('a', { 'class': 'btn btn-call', href: 'tel:' + B.phone, text: B.phone })));
    });

  if ('serviceWorker' in navigator && location.protocol !== 'file:') {
    window.addEventListener('load', function () { navigator.serviceWorker.register('sw.js').catch(function () {}); });
  }
})();
