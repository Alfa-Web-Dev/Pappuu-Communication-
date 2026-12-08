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
    e_rate: { hi: 'रेटिंग चुनें।', en: 'Choose a rating.' },
    e_text: { hi: 'अपना अनुभव लिखें (कम से कम 5 अक्षर)।', en: 'Write your experience (at least 5 characters).' },
    rev_sent: { hi: 'धन्यवाद! आपकी समीक्षा मंजूरी के बाद दिखेगी।', en: 'Thank you! Your review will appear after approval.' },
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
  var WA_ICON = '<svg class="i" viewBox="0 0 24 24" aria-hidden="true" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"><path d="M3 21l1.65-4.9A8.5 8.5 0 1 1 8 19.4L3 21z"/><path d="M9.2 8.6c-.3.9.2 2.3 1.4 3.6 1.2 1.3 2.6 2 3.7 1.8l.9-.9-1.8-1.1-.8.6c-.7-.3-1.5-1-1.9-1.8l.6-.8L10.2 7.9z" fill="currentColor" stroke="none"/></svg>';
  function waLink(t) { return 'https://wa.me/' + B.whatsapp + '?text=' + encodeURIComponent(t); }
  var MOBILE = /^[6-9][0-9]{9}$/;

  /* ----- language, menu ----- */
  function paintToggles() {
    var l = $('#lang'); if (!l) return;
    l.textContent = lang() === 'hi' ? 'EN' : 'हि'; l.title = lang() === 'hi' ? 'English' : 'हिन्दी';
    $$('[data-ph-hi]').forEach(function (n) { n.setAttribute('placeholder', n.getAttribute('data-ph-' + lang())); });
    $$('option[data-hi]').forEach(function (o) { o.textContent = o.getAttribute('data-' + lang()); });
    var c = $('#count'); if (c) updateCount();
  }
  var langBtn = $('#lang'); if (langBtn) langBtn.addEventListener('click', function () {
    var n = lang() === 'hi' ? 'en' : 'hi'; root.lang = n; try { localStorage.setItem('pc_lang', n); } catch (e) {} paintToggles();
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
      (function () { var a = h('a', { 'class': 'btn btn-wa btn-ic', href: waLink(text), target: '_blank', rel: 'noopener', 'aria-label': 'WhatsApp', title: 'WhatsApp' }); a.innerHTML = WA_ICON; return a; })(),
      h('a', { 'class': 'btn btn-ghost btn-sm', href: 'tel:' + B.phone, text: B.phone })));
  }

  /* ----- contact ----- */
  var cf = $('#contactForm');
  if (cf) {
    var csel = $('#c-service'), pre = new URLSearchParams(location.search).get('service');
    if (pre && csel) csel.value = pre;
    cf.addEventListener('submit', function (e) {
      e.preventDefault(); var o = $('#c-out'), btn = $('#c-btn'); o.textContent = '';
      var nm = $('#c-name'), mb = $('#c-mob'), ms = $('#c-msg');
      var ok = err(nm, nm.value.trim().length >= 2 ? '' : m('e_name')); ok = err(mb, MOBILE.test(mb.value.trim()) ? '' : m('e_mobile')) && ok; ok = err(ms, ms.value.trim() ? '' : m('e_msg')) && ok;
      if (!ok) return;
      var svc = csel && csel.value ? csel.options[csel.selectedIndex].textContent : '';
      var wa = 'Pappu Communication enquiry' + (svc ? '\nService: ' + svc : '') + '\nName: ' + nm.value.trim() + '\nMobile: ' + mb.value.trim() + '\n' + ms.value.trim();
      btn.disabled = true;
      api('submitEnquiry', { name: nm.value.trim(), mobile: mb.value.trim(), service: csel ? csel.value : '', message: ms.value.trim(), website: $('#c-web').value }).then(function (r) {
        btn.disabled = false;
        if (r && r.ok) { o.appendChild(h('div', { 'class': 'msg good', text: m('sent') })); cf.reset(); } else { o.appendChild(h('div', { 'class': 'msg bad', text: (r && r.error) || m('net') })); }
      }).catch(function (x) { btn.disabled = false; o.appendChild(h('div', { 'class': 'msg bad', text: x && x.offline ? m('offline') : m('net') })); fallbackActions(o, wa); });
    });
  }

  /* ----- reviews ----- */
  var rf = $('#reviewForm');
  if (rf) rf.addEventListener('submit', function (e) {
    e.preventDefault(); var o = $('#r-out'), btn = $('#r-btn'); o.textContent = '';
    var nm = $('#r-name'), tx = $('#r-text'), rate = $('input[name="r-rate"]:checked', rf), re = $('#r-rate-e');
    var ok = err(nm, nm.value.trim().length >= 2 ? '' : m('e_name')); ok = err(tx, tx.value.trim().length >= 5 ? '' : m('e_text')) && ok;
    re.textContent = rate ? '' : m('e_rate'); ok = !!rate && ok;
    if (!ok) return;
    var wa = 'Pappu Communication review\nName: ' + nm.value.trim() + '\nRating: ' + rate.value + '/5\n' + tx.value.trim();
    btn.disabled = true;
    api('submitReview', { name: nm.value.trim(), rating: Number(rate.value), text: tx.value.trim(), website: $('#r-web').value }).then(function (r) {
      btn.disabled = false;
      if (r && r.ok) { o.appendChild(h('div', { 'class': 'msg good', text: m('rev_sent') })); rf.reset(); } else { o.appendChild(h('div', { 'class': 'msg bad', text: (r && r.error) || m('net') })); }
    }).catch(function (x) { btn.disabled = false; o.appendChild(h('div', { 'class': 'msg bad', text: x && x.offline ? m('offline') : m('net') })); fallbackActions(o, wa); });
  });
  function reviewCard(r) {
    var n = Math.max(1, Math.min(5, Number(r.rating) || 5)), s = h('span', { 'class': 'stars', role: 'img', 'aria-label': n + ' / 5' });
    s.textContent = '\u2605'.repeat(n);
    return h('figure', { 'class': 'rev-card' }, h('div', { 'class': 'rev-top' }, h('span', { 'class': 'rev-av', 'aria-hidden': 'true', text: String(r.name || '?').charAt(0) }), h('div', null, h('b', { text: String(r.name || '') }), r.place ? h('small', { text: String(r.place) }) : null)), h('blockquote', { text: String(r.text || '') }), s);
  }
  var rvBox = $('[data-reviews]');
  if (rvBox && CFG.apiUrl) {
    fetch(CFG.apiUrl + '?action=reviews', { redirect: 'follow' }).then(function (r) { return r.json(); }).then(function (d) {
      if (!d || !d.ok || !d.reviews || !d.reviews.length) return;
      var box = $('.car-track', rvBox) || $('.car-track-fallback', rvBox); if (!box) return;
      box.textContent = ''; d.reviews.slice(0, 12).forEach(function (r) { box.appendChild(reviewCard(r)); });
    }).catch(function () {});
  }

  /* ----- hero banners: scroll-snap slider, autoplay with pause button, dots ----- */
  $$('[data-banner]').forEach(function (bn) {
    var track = $('.bn-track', bn), slides = $$('.bn', track), dots = $$('.bn-dot', bn), pauseBtn = $('.bn-pause', bn), idx = 0, hover = false, userPaused = false, reduceB = !!(window.matchMedia && matchMedia('(prefers-reduced-motion: reduce)').matches);
    function paint() { dots.forEach(function (d, i) { d.setAttribute('aria-current', i === idx ? 'true' : 'false'); }); }
    function go(i, instant) { idx = (i + slides.length) % slides.length; track.scrollTo({ left: idx * track.clientWidth, behavior: (instant || reduceB) ? 'auto' : 'smooth' }); paint(); }
    track.addEventListener('scroll', function () { var n = Math.round(track.scrollLeft / Math.max(1, track.clientWidth)); if (n !== idx && n >= 0 && n < slides.length) { idx = n; paint(); } }, { passive: true });
    $$('.bn-arrow', bn).forEach(function (b) { b.addEventListener('click', function () { go(idx + Number(b.getAttribute('data-dir'))); }); });
    dots.forEach(function (d) { d.addEventListener('click', function () { go(Number(d.getAttribute('data-i'))); }); });
    window.addEventListener('resize', function () { go(idx, true); });
    bn.addEventListener('mouseenter', function () { hover = true; }); bn.addEventListener('mouseleave', function () { hover = false; });
    bn.addEventListener('focusin', function () { hover = true; }); bn.addEventListener('focusout', function () { hover = false; });
    if (pauseBtn) pauseBtn.addEventListener('click', function () { userPaused = !userPaused; pauseBtn.setAttribute('aria-pressed', String(userPaused)); pauseBtn.innerHTML = userPaused ? '&#9654;' : '&#10073;&#10073;'; pauseBtn.setAttribute('aria-label', userPaused ? 'Play banners' : 'Pause banners'); });
    if (reduceB) userPaused = true;
    setInterval(function () { if (userPaused || hover || document.hidden) return; var r = bn.getBoundingClientRect(); if (r.bottom < 0 || r.top > window.innerHeight) return; go(idx + 1); }, 5200);
    paint();
  });

  /* ----- motion: header shadow, scroll reveal, floating parallax, carousel (all skipped for reduced motion) ----- */
  var reduce = !!(window.matchMedia && matchMedia('(prefers-reduced-motion: reduce)').matches);
  var topBar = $('.top');
  function onScroll() { if (topBar) topBar.classList.toggle('scrolled', window.scrollY > 8); }
  var fabEl = $('.fab');
  function onScrollFab() { if (fabEl) fabEl.classList.toggle('show', window.scrollY > 320); }
  window.addEventListener('scroll', onScrollFab, { passive: true }); onScrollFab();
  window.addEventListener('scroll', onScroll, { passive: true }); onScroll();
  if (!reduce) {
    var targets = $$('.section-head, .stagger .big, .svc, .slide, .owner, .map-card, .faq, .contact-split > *, .why-card, .fact, .contact-card, .aside-card, .phead .container > *');
    var seen = 0;
    targets.forEach(function (n) { n.classList.add('rv'); n.style.transitionDelay = ((seen++ % 4) * 70) + 'ms'; });
    if ('IntersectionObserver' in window) {
      var io = new IntersectionObserver(function (es) { es.forEach(function (e) { if (e.isIntersecting) { e.target.classList.add('in'); io.unobserve(e.target); } }); }, { threshold: 0.1, rootMargin: '0px 0px -5% 0px' });
      targets.forEach(function (n) { io.observe(n); });
    } else targets.forEach(function (n) { n.classList.add('in'); });
    var floats = $$('[data-speed]'), ticking = false;
    function par() { var y = window.scrollY; floats.forEach(function (f) { f.style.transform = 'translate3d(0,' + (y * parseFloat(f.getAttribute('data-speed'))).toFixed(1) + 'px,0)'; }); ticking = false; }
    if (floats.length) window.addEventListener('scroll', function () { if (!ticking) { ticking = true; requestAnimationFrame(par); } }, { passive: true });
  }
  $$('[data-carousel]').forEach(function (car) {
    var track = $('.car-track', car), sec = car.parentNode, prev = $('[data-dir="-1"]', sec), next = $('[data-dir="1"]', sec), timer = null, paused = false;
    function step() { var s = $('.slide, .rev-card', track); return s ? s.getBoundingClientRect().width + 18 : 300; }
    function edges() { if (prev) prev.disabled = track.scrollLeft < 4; if (next) next.disabled = track.scrollLeft + track.clientWidth >= track.scrollWidth - 4; }
    function go(d) { track.scrollBy({ left: d * step(), behavior: reduce ? 'auto' : 'smooth' }); }
    if (prev) prev.addEventListener('click', function () { go(-1); });
    if (next) next.addEventListener('click', function () { go(1); });
    track.addEventListener('scroll', edges, { passive: true }); edges();
    track.addEventListener('keydown', function (e) { if (e.key === 'ArrowRight') { go(1); e.preventDefault(); } if (e.key === 'ArrowLeft') { go(-1); e.preventDefault(); } });
    if (!reduce) {
      ['mouseenter', 'focusin', 'touchstart', 'pointerdown'].forEach(function (ev) { car.addEventListener(ev, function () { paused = true; }, { passive: true }); });
      ['mouseleave', 'focusout'].forEach(function (ev) { car.addEventListener(ev, function () { paused = false; }); });
      timer = setInterval(function () {
        if (paused || document.hidden) return;
        var r = car.getBoundingClientRect(); if (r.bottom < 0 || r.top > window.innerHeight) return;
        if (track.scrollLeft + track.clientWidth >= track.scrollWidth - 4) track.scrollTo({ left: 0, behavior: 'smooth' }); else go(1);
      }, 4500);
    }
  });

  paintToggles();
  if ('serviceWorker' in navigator && location.protocol !== 'file:') window.addEventListener('load', function () { navigator.serviceWorker.register((document.body.getAttribute('data-root') || '') + 'sw.js').catch(function () {}); });
})();
