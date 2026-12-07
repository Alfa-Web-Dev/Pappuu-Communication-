#!/usr/bin/env python3
"""Generates the static, bilingual public website into web/ (premium white theme).
Run: python3 tools/build_site.py   (after tools/build_assets.py and tools/build_logo.py)
Pages: home, services, one page per confirmed service, about, FAQ, contact, privacy, 404."""
import os, json, html, glob

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), '..'))
WEB = os.path.join(ROOT, 'web')
seed = json.load(open(os.path.join(ROOT, 'data', 'services.seed.json'), encoding='utf-8'))
CATS = {c['id']: c for c in seed['categories']}
SERVICES = [s for s in seed['services'] if s['certainty'] == 'clear']   # only confirmed services are published
BY_ID = {s['id']: s for s in SERVICES}
PHONE, EMAIL, WA = '6201742826', 'pappu.communication.csc@gmail.com', '916201742826'
MAP = 'https://maps.app.goo.gl/gNX7qYaoFH3Tvsyg7'   # supplied by the owner
E = html.escape
CATS_USED = [c for c in CATS if any(s['category'] == c for s in SERVICES)]
# card colours (white text on each is >= 4.5:1; checked in tests)
TONES = ['tn1', 'tn2', 'tn3', 'tn4', 'tn5', 'tn6']
_ORDER = [c for c in ('identity', 'certificates', 'travel_police', 'banking') if c in CATS_USED]
_ORDER += [c for c in CATS_USED if c not in _ORDER]
TONE = {c: TONES[i % len(TONES)] for i, c in enumerate(_ORDER)}

def bi(hi, en): return '<span data-l="hi">%s</span><span data-l="en">%s</span>' % (hi, en)
def sname(s): return bi(E(s['name_hi']), E(s['name_en']))
def cname(c): return bi(E(CATS[c]['name_hi']), E(CATS[c]['name_en']))
def img(R, path, w=None, alt='', cls='', eager=False):
    return '<img src="%sassets/svg/%s.svg" alt="%s"%s%s%s decoding="async">' % (R, path, E(alt), (' width="%d" height="%d"' % (w, w)) if w else '', (' class="%s"' % cls) if cls else '', '' if eager else ' loading="lazy"')
def brand_img(R, name, w, alt='', cls=''):
    return '<img src="%sbrand/%s" alt="%s" width="%d" height="%d"%s>' % (R, name, E(alt), w, w, (' class="%s"' % cls) if cls else '')

NAV = [('index.html', 'होम', 'Home'), ('services.html', 'सेवाएं', 'Services'), ('about.html', 'हमारे बारे में', 'About'), ('faq.html', 'सवाल-जवाब', 'FAQ'), ('contact.html', 'संपर्क', 'Contact')]

def head(R, title_hi, title_en, desc):
    return ('<!doctype html>\n<html lang="hi">\n<head>\n<meta charset="utf-8">\n<meta name="viewport" content="width=device-width, initial-scale=1">\n'
            '<meta http-equiv="Content-Security-Policy" content="default-src \'self\'; script-src \'self\'; style-src \'self\' https://fonts.googleapis.com; font-src https://fonts.gstatic.com; img-src \'self\' data:; connect-src \'self\' https://script.google.com https://script.googleusercontent.com; base-uri \'none\'; form-action \'self\'; object-src \'none\'">\n'
            '<title>%s | %s | Pappu Communication</title>\n<meta name="description" content="%s">\n<meta name="theme-color" content="#0b1226">\n'
            '<meta property="og:title" content="%s | Pappu Communication"><meta property="og:description" content="%s"><meta property="og:image" content="%sbrand/og-image.png">\n'
            '<link rel="manifest" href="%smanifest.webmanifest"><link rel="icon" href="%sbrand/logo-mark.svg" type="image/svg+xml"><link rel="apple-touch-icon" href="%sbrand/icon-192.png">\n'
            '<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>\n'
            '<link href="https://fonts.googleapis.com/css2?family=Kalam:wght@400;700&family=Poppins:wght@400;500;600;700&display=swap" rel="stylesheet">\n'
            '<link rel="stylesheet" href="%scss/tokens.css"><link rel="stylesheet" href="%scss/site.css">\n<script src="%sjs/boot.js"></script>\n</head>\n'
            % (E(title_hi), E(title_en), E(desc), E(title_en), E(desc), R, R, R, R, R, R, R))

def header(R, current):
    links = ''.join('<a href="%s%s"%s>%s</a>' % (R, p, ' aria-current="page"' if p == current else '', bi(hi, en)) for p, hi, en in NAV)
    drawer = ''.join('<a href="%s%s">%s</a>' % (R, p, bi(hi, en)) for p, hi, en in NAV)
    return ('<body data-root="%s">\n<a class="skip" href="#main">%s</a>\n'
            '<header class="top"><div class="container bar">'
            '<a class="brand" href="%sindex.html" aria-label="Pappu Communication">%s<b>Pappu <i>Communication</i></b></a>'
            '<nav class="main" aria-label="Main">%s</nav>'
            '<div class="bar-end"><a class="btn btn-white btn-sm call-top" href="tel:%s" aria-label="Call 6201742826"><span aria-hidden="true">&#9742;</span><span class="call-t">%s</span></a>'
            '<button class="pill-btn menu-btn" id="menu" type="button" aria-expanded="false" aria-controls="drawer" aria-label="Menu / मेनू"><span></span><span></span></button></div>'
            '</div><nav class="drawer" id="drawer" aria-label="Menu">%s</nav></header>\n<main id="main">\n'
            % (R, bi('मुख्य सामग्री पर जाएं', 'Skip to content'), R, brand_img(R, 'logo-mark.svg', 56), links, PHONE, bi('कॉल करें', 'Call') , drawer))

def footer(R):
    cl = ''.join('<a href="%sservices.html?cat=%s">%s</a>' % (R, c, cname(c)) for c in CATS_USED[:6])
    ql = ''.join('<a href="%s%s">%s</a>' % (R, p, bi(hi, en)) for p, hi, en in NAV[1:]) + '<a href="%sprivacy.html">%s</a>' % (R, bi('गोपनीयता', 'Privacy'))
    return ('</main>\n<footer><div class="container"><div class="foot-card"><div class="f-grid">'
            '<div><div class="f-brand">%s<b>Pappu Communication</b></div><p class="script">%s</p><p>%s</p></div>'
            '<div><h2>%s</h2>%s</div><div><h2>%s</h2>%s</div>'
            '<div><h2>%s</h2><a href="tel:%s">%s</a><a href="https://wa.me/%s">WhatsApp</a><a href="mailto:%s">%s</a><a href="%s" target="_blank" rel="noopener">%s</a></div></div>'
            '<div class="f-bottom"><div class="f-row"><span>&copy; 2026 Pappu Communication, %s</span><button class="pill-btn dark" id="lang" type="button" aria-label="Language / भाषा"></button></div><p class="f-legal">%s</p></div></div></div></footer>\n'
            '<script src="%sjs/config.js"></script><script src="%sjs/site.js"></script>\n</body>\n</html>\n'
            % (brand_img(R, 'logo-mark.svg', 56), bi('सेवा ही हमारा संकल्प है।', 'Service is our promise.'), bi('गढ़वा चौक', 'Gadwa Chowk'),
               bi('सेवाएं', 'Services'), cl, bi('लिंक', 'Quick links'), ql, bi('संपर्क', 'Contact'), PHONE, PHONE, WA, EMAIL, EMAIL, MAP, bi('Google Maps पर खोलें', 'Open in Google Maps'),
               bi('गढ़वा चौक', 'Gadwa Chowk'),
               bi('Pappu Communication एक निजी सेवा केंद्र है, सरकारी कार्यालय नहीं। यह वेबसाइट किसी सरकारी संस्था से संबद्ध या अधिकृत होने का दावा नहीं करती।',
                  'Pappu Communication is a private service centre, not a government office. This website does not claim to be affiliated with or authorised by any government body.'),
               R, R))

def page(path, R, title_hi, title_en, desc, body, current=None):
    out = head(R, title_hi, title_en, desc) + header(R, current or os.path.basename(path)) + body + footer(R)
    full = os.path.join(WEB, path); os.makedirs(os.path.dirname(full), exist_ok=True)
    open(full, 'w', encoding='utf-8').write(out)

def svc_card(R, s):
    return ('<a class="svc %s" href="%sservices/%s.html" data-c="%s" data-s="%s"><span class="ico">%s</span><span class="t"><b>%s</b><span class="t2">%s</span></span></a>'
            % (TONE[s['category']], R, s['id'], s['category'], E((s['name_en'] + ' ' + s['name_hi'] + ' ' + CATS[s['category']]['name_en']).lower()),
               img(R, 'service-3d/' + s['id'], 56), bi(E(s['name_hi']), E(s['name_en'])), bi(E(s['name_en']), E(s['name_hi']))))

def slide(R, s):
    return ('<a class="slide %s" href="%sservices/%s.html"><span class="slide-ico">%s</span><b>%s</b><span class="t2">%s</span><span class="slide-go">%s <i aria-hidden="true">&#8594;</i></span></a>'
            % (TONE[s['category']], R, s['id'], img(R, 'service-3d/' + s['id'], 64), bi(E(s['name_hi']), E(s['name_en'])), bi(E(s['name_en']), E(s['name_hi'])), bi('जानकारी देखें', 'View details')))

def big_card(R, c, eager=False):
    n = sum(1 for s in SERVICES if s['category'] == c)
    return ('<a class="big %s" href="%sservices.html?cat=%s"><span class="big-t"><b>%s</b><small>%d %s</small></span><span class="big-art">%s</span><span class="big-go" aria-hidden="true">&#8599;</span></a>'
            % (TONE[c], R, c, cname(c), n, bi('सेवाएं', 'services'), img(R, 'category-3d/' + c, 220, '', '', eager)))

FAQ_ALL = [
    ('services', 'सेवाएं', 'Services', [
        ('कौन-से कागज़ लाने होंगे?', 'Which papers should I bring?', 'हर सेवा के लिए कागज़ अलग होते हैं। सेवा का पेज देखें, कॉल करें या दुकान पर पूछें।', 'Papers differ for each service. Open the service page, call us or ask at the shop.'),
        ('मेरी सेवा सूची में नहीं है।', 'My service is not listed.', 'कॉल करें या WhatsApp पर पूछें। हम बताएंगे कि सेवा उपलब्ध है या नहीं।', 'Call or message us on WhatsApp and we will tell you whether we offer it.'),
        ('क्या फ़ॉर्म भरने के लिए खाता बनाना होगा?', 'Do I need an account?', 'नहीं। संपर्क फ़ॉर्म में नाम, मोबाइल नंबर और संदेश भेजना काफ़ी है।', 'No. Send your name, mobile number and message through the contact form.'),
    ]),
    ('money', 'शुल्क और रसीद', 'Fees and receipts', [
        ('शुल्क कितना लगेगा?', 'What will it cost?', 'हर सेवा का शुल्क अलग है। शुल्क जानने के लिए दुकान पर पूछें या कॉल करें।', 'Each service has its own fee. Ask at the shop or call us to know it.'),
        ('क्या आपकी रसीद सरकारी रसीद है?', 'Is your receipt a government receipt?', 'नहीं। हमारी रसीद व्यावसायिक रसीद है। सरकारी रसीद संबंधित विभाग से अलग मिलती है।', 'No. Our receipt is a business receipt. Any official receipt comes separately from the relevant department.'),
    ]),
    ('safety', 'सुरक्षा', 'Safety and privacy', [
        ('क्या आप ओटीपी या पिन मांगते हैं?', 'Do you ask for an OTP or PIN?', 'नहीं। हम ओटीपी, बैंक पिन, पासवर्ड या बायोमेट्रिक वेबसाइट पर कभी नहीं मांगते। इन्हें किसी को न बताएं।', 'No. We never ask for an OTP, bank PIN, password or biometrics on this website. Do not share them with anyone.'),
        ('क्या यह सरकारी वेबसाइट है?', 'Is this a government website?', 'नहीं। यह एक निजी सेवा केंद्र की वेबसाइट है।', 'No. This is the website of a private service centre.'),
    ]),
]

def faq_html(limit=None):
    out, n = '', 0
    for gid, ghi, gen, items in FAQ_ALL:
        if not limit: out += '<h2 class="faq-g">%s</h2>' % bi(ghi, gen)
        for qhi, qen, ahi, aen in items:
            if limit and n >= limit: return out
            out += '<details class="faq"><summary>%s</summary><p>%s</p></details>' % (bi(qhi, qen), bi(ahi, aen)); n += 1
    return out

def contact_form(R, preselect=True):
    opts = '<option value="" data-hi="सेवा (वैकल्पिक)" data-en="Service (optional)">सेवा (वैकल्पिक)</option>' + ''.join(
        '<option value="%s" data-hi="%s" data-en="%s">%s</option>' % (s['id'], E(s['name_hi']), E(s['name_en']), E(s['name_hi'])) for s in SERVICES)
    return ('<form class="card-form" id="contactForm" novalidate><div class="form-grid">'
            '<div class="field"><label for="c-name">%s</label><input id="c-name" autocomplete="name" maxlength="80"><div class="err" id="c-name-e" role="alert"></div></div>'
            '<div class="field"><label for="c-mob">%s</label><input id="c-mob" inputmode="numeric" maxlength="10" autocomplete="tel-national"><div class="err" id="c-mob-e" role="alert"></div></div>'
            '<div class="field"><label for="c-service">%s</label><select id="c-service">%s</select></div>'
            '<div class="field"><label for="c-msg">%s</label><textarea id="c-msg" rows="4" maxlength="500"></textarea><div class="err" id="c-msg-e" role="alert"></div></div>'
            '<div class="hp" aria-hidden="true"><label for="c-web">Website</label><input id="c-web" tabindex="-1" autocomplete="off"></div>'
            '<button class="btn btn-dark btn-block" id="c-btn" type="submit">%s</button><div id="c-out" aria-live="polite"></div>'
            '<p class="fine">%s</p></div></form>'
            % (bi('आपका नाम', 'Your name'), bi('मोबाइल नंबर', 'Mobile number'), bi('सेवा', 'Service'), opts, bi('आपका संदेश', 'Your message'), bi('संदेश भेजें', 'Send message'),
               bi('संदेश में ओटीपी, पिन या पासवर्ड न लिखें।', 'Do not put an OTP, PIN or password in your message.')))

def map_card(R):
    return ('<div class="map-card"><div class="map-art">%s</div><div class="map-body"><h3>%s</h3><p>%s</p>'
            '<div class="row-actions"><a class="btn btn-dark" href="%s" target="_blank" rel="noopener">%s</a><a class="btn btn-line" href="tel:%s">%s</a></div></div></div>'
            % (img(R, 'illustration/scene-shop-counter', None, 'Pappu Communication shop'), bi('गढ़वा चौक पर आइए', 'Visit us at Gadwa Chowk'),
               bi('रास्ता देखने के लिए Google Maps खोलें।', 'Open Google Maps for directions.'), MAP, bi('Google Maps पर खोलें', 'Open in Google Maps'), PHONE, bi('पहले कॉल करें', 'Call first')))

# ---------------- Pages ----------------
POPULAR = ['pan_card', 'passport', 'birth_certificate', 'driving_licence', 'police_verification', 'obc_ncl', 'ews', 'aeps_withdrawal']
FEATURED = [c for c in ('identity', 'certificates', 'travel_police', 'banking') if c in CATS_USED]

def sec_head(hi, en, shi, sen, right=''):
    return '<div class="section-head"><div><h2>%s</h2><p class="script sub">%s</p></div>%s</div>' % (bi(hi, en), bi(shi, sen), right)

def cat_c(R, c):
    n = sum(1 for s in SERVICES if s['category'] == c)
    return ('<a class="cat-c %s" href="%sservices.html?cat=%s"><span class="cat-ico">%s</span><b>%s</b><small>%d %s</small></a>' % (TONE[c], R, c, img(R, 'category-3d/' + c, 72), cname(c), n, bi('सेवाएं', 'services')))

def p_home():
    R = ''
    trust = ''.join('<li>%s<span>%s</span></li>' % (img(R, 'glyph-navy-gold/' + g, 26, '', '', True), bi(a, b)) for g, a, b in (
        ('lock', 'ओटीपी या पिन कभी नहीं मांगते', 'We never ask for OTP or PIN'), ('globe', 'हिंदी और English में', 'In Hindi and English'), ('pin', 'गढ़वा चौक पर दुकान', 'Shop at Gadwa Chowk')))
    hero = ('<section class="hero"><div class="container hero-grid"><div class="hero-text">'
            '<p class="script hero-script">%s</p><h1>%s</h1><p class="lead">%s</p>'
            '<div class="row-actions"><a class="btn btn-dark btn-lg" href="tel:%s">&#9742; %s</a><a class="btn btn-line btn-lg" href="services.html">%s</a></div><ul class="trust">%s</ul></div>'
            '<div class="hero-photo"><div class="blob" aria-hidden="true"></div>%s'
            '<div class="fl fl1" data-speed="-0.06"><div class="chip-card"><b>Pappu Kumar</b><small>%s</small></div></div>'
            '<div class="fl fl2" data-speed="0.07"><div class="chip-card"><b>&#9742; %s</b><small>%s</small></div></div></div></div></section>'
            % (bi('सेवा ही हमारा संकल्प है', 'Service is our promise'), bi('तेज़ सेवा।<br>बेहतर सेवा।', 'Fast service.<br>Better service.'),
               bi('पैन कार्ड, पासपोर्ट, प्रमाणपत्र, पेंशन, प्रिंटिंग, बैंकिंग और टिकट। सब एक जगह।', 'PAN card, passport, certificates, pension, printing, banking and tickets. All in one place.'),
               PHONE, PHONE, bi('सेवाएं देखें', 'See services'), trust, brand_img(R, 'pappu-kumar.jpg', 420, 'Pappu Kumar, Pappu Communication', 'hero-img'),
               bi('मैनेजर', 'Manager'), PHONE, bi('अभी कॉल करें', 'Call now')))
    cats = '<section class="section"><div class="container">%s<div class="cats">%s</div></div></section>' % (
        sec_head('सेवाओं की श्रेणियां', 'Service categories', 'आपकी हर ज़रूरत, एक जगह', 'Everything you need, in one place', '<a class="btn btn-line btn-sm" href="services.html">%s</a>' % bi('सभी सेवाएं', 'All services')), ''.join(cat_c(R, c) for c in CATS_USED))
    pop = ('<section class="section band-lav"><div class="container">%s'
           '<div class="carousel" data-carousel><div class="car-track" tabindex="0" role="group" aria-label="Popular services">%s</div></div></div></section>'
           % (sec_head('लोकप्रिय सेवाएं', 'Popular services', 'सबसे ज़्यादा पूछी जाने वाली', 'Most asked for', '<div class="car-ctl"><button class="car-btn" type="button" data-dir="-1" aria-label="Previous">&#8249;</button><button class="car-btn" type="button" data-dir="1" aria-label="Next">&#8250;</button></div>'),
              ''.join(slide(R, BY_ID[i]) for i in POPULAR)))
    owner = ('<section class="section"><div class="container"><div class="owner"><div class="owner-photo">%s</div><div class="owner-body"><p class="script sub">%s</p><h2>%s</h2><p>%s</p><p class="sign"><b class="script">Pappu Kumar</b><span>%s</span></p>'
             '<div class="row-actions"><a class="btn btn-dark" href="tel:%s">%s</a><a class="btn btn-line" href="https://wa.me/%s">WhatsApp</a></div></div></div></div></section>'
             % (brand_img(R, 'pappu-kumar.jpg', 300, 'Pappu Kumar, Pappu Communication'), bi('हमारे बारे में', 'About us'), bi('आप दुकान पर आएं या फ़ोन करें', 'Visit the shop or give us a call'),
                bi('हम बताएंगे कि कौन-सा काम कैसे होगा और कौन-से कागज़ लाने हैं।', 'We will tell you how the work is done and which papers to bring.'),
                bi('मैनेजर, Pappu Communication', 'Manager, Pappu Communication'), PHONE, bi('कॉल करें', 'Call'), WA))
    mp = '<section class="section"><div class="container">%s%s</div></section>' % (sec_head('हमारी दुकान', 'Find the shop', 'आइए, मिलते हैं', 'Come say hello'), map_card(R))
    faq = '<section class="section"><div class="container narrow">%s%s</div></section>' % (sec_head('आम सवाल', 'Common questions', 'जो अक्सर पूछा जाता है', 'Quick answers', '<a class="btn btn-line btn-sm" href="faq.html">%s</a>' % bi('सभी सवाल', 'All questions')), faq_html(limit=4))
    con = ('<section class="section band-lav" id="contact"><div class="container"><div class="contact-split"><div><h2>%s</h2><p class="script sub">%s</p><p>%s</p><ul class="mini-contacts"><li><a href="tel:%s">%s</a></li><li><a href="https://wa.me/%s">WhatsApp +%s</a></li><li><a href="mailto:%s">%s</a></li></ul></div>%s</div></div></section>'
           % (bi('हमें संदेश भेजें', 'Send us a message'), bi('हम आपकी बात सुनेंगे', "We're happy to help"), bi('नाम, मोबाइल नंबर और संदेश लिखें। हम आपसे संपर्क करेंगे।', 'Write your name, mobile number and message. We will get back to you.'), PHONE, PHONE, WA, WA, EMAIL, EMAIL, contact_form(R)))
    page('index.html', R, 'गढ़वा चौक का सेवा केंद्र', 'Service centre at Gadwa Chowk', 'Pappu Communication, Gadwa Chowk: PAN card, passport, certificates, pension, printing, tickets and more. Call 6201742826.',
         hero + cats + pop + owner + mp + faq + con, 'index.html')

def phead(hi, en, sub_hi, sub_en, crumbs=''):
    return '<section class="phead"><div class="container">%s<h1>%s</h1><p>%s</p></div></section>' % (crumbs, bi(hi, en), bi(sub_hi, sub_en))

def p_services():
    R = ''
    chips = '<button class="chip" type="button" data-cat="" aria-pressed="true">%s</button>' % bi('सभी', 'All') + ''.join(
        '<button class="chip" type="button" data-cat="%s" aria-pressed="false">%s <small>%d</small></button>' % (c, cname(c), sum(1 for s in SERVICES if s['category'] == c)) for c in CATS_USED)
    body = (phead('हमारी सेवाएं', 'Our services', 'सेवा खोजें या श्रेणी चुनें।', 'Search a service or pick a category.')
            + '<div class="container main-pad"><form class="filters" id="filterForm" role="search"><div class="search-big"><label class="sr" for="q">%s</label><input id="q" type="search" autocomplete="off" maxlength="60" placeholder="जैसे: पैन कार्ड" data-ph-hi="जैसे: पैन कार्ड, पासपोर्ट, राशन कार्ड" data-ph-en="For example: PAN card, passport, ration card"></div><div class="chips" role="group" aria-label="Categories">%s</div></form>'
              '<p class="count" id="count" aria-live="polite"></p><div class="svcs" id="grid">%s</div><div class="empty" id="empty">%s<p>%s</p><a class="btn btn-dark" href="tel:%s">%s</a></div></div>'
              % (bi('सेवा खोजें', 'Search services'), chips, ''.join(svc_card(R, s) for s in SERVICES), img(R, 'badge-state/empty-search', 88), bi('कोई सेवा नहीं मिली। दूसरा शब्द लिखें या कॉल करें।', 'No service found. Try another word or call us.'), PHONE, PHONE))
    page('services.html', R, 'सेवाएं', 'Services', 'All services at Pappu Communication, Gadwa Chowk: identity, certificates, passport, pension, printing, banking and more.', body)

def fact(R, g, hi, en, vhi, ven, wide=False):
    return '<div class="fact%s"><div class="ic">%s</div><div><h2>%s</h2><p>%s</p></div></div>' % (' wide' if wide else '', img(R, 'glyph-navy-gold/' + g, 28), bi(hi, en), bi(vhi, ven))

def p_service(s):
    R = '../'
    soon = ('यह जानकारी जल्द जोड़ी जाएगी। अभी दुकान पर पूछें या कॉल करें।', 'This will be added soon. Ask at the shop or call us.')
    ask = ('काउंटर पर पूछें', 'Ask at the counter')
    related = [x for x in SERVICES if x['category'] == s['category'] and x['id'] != s['id']][:3]
    if len(related) < 3: related += [x for x in SERVICES if x['id'] not in [r['id'] for r in related] + [s['id']]][:3 - len(related)]
    crumbs = '<div class="crumbs"><a href="%sindex.html">%s</a> / <a href="%sservices.html">%s</a> / %s</div>' % (R, bi('होम', 'Home'), R, bi('सेवाएं', 'Services'), sname(s))
    msg = E('Pappu Communication: %s / %s' % (s['name_en'], s['name_hi'])).replace(' ', '%20').replace('/', '%2F')
    body = ('<section class="phead"><div class="container">%s<div class="s-hero"><span class="ico big-ico %s">%s</span><div><h1>%s</h1><div class="t2">%s</div><span class="tagc">%s%s</span></div></div></div></section>'
            % (crumbs, TONE[s['category']], img(R, 'service-3d/' + s['id'], 112, s['name_en'], '', True), bi(E(s['name_hi']), E(s['name_en'])), bi(E(s['name_en']), E(s['name_hi'])), img(R, 'category-flat/' + s['category'], 20), cname(s['category'])))
    body += ('<div class="container main-pad"><div class="detail"><div><div class="facts">%s%s%s%s%s%s</div><div class="disclaimer">%s</div></div>'
             '<aside class="aside-card"><h2>%s</h2><p>%s</p><a class="btn btn-dark btn-block" href="tel:%s">%s %s</a><a class="btn btn-green btn-block" href="https://wa.me/%s?text=%s">WhatsApp</a><a class="btn btn-line btn-block" href="%scontact.html?service=%s#contact">%s</a></aside></div>'
             '<div class="section"><div class="section-head"><h2>%s</h2></div><div class="svcs">%s</div></div></div>'
             % (fact(R, 'doc', 'जरूरी कागज़', 'Papers you need', *soon, wide=True), fact(R, 'user', 'पात्रता', 'Who can apply', *soon), fact(R, 'form', 'प्रक्रिया', 'Instructions', *soon),
                fact(R, 'coins', 'सरकारी शुल्क', 'Government fee', *ask), fact(R, 'wallet', 'हमारा सेवा शुल्क', 'Our service charge', *ask), fact(R, 'clock', 'समय', 'Time needed', *soon),
                bi('ऊपर दी गई जानकारी की पुष्टि होना बाकी है। शुल्क, कागज़ और समय बदल सकते हैं, इसलिए दुकान पर पूछ लें। सरकारी शुल्क सरकार तय करती है, हमारा सेवा शुल्क अलग होता है।',
                   'The details above are still being verified. Fees, papers and timelines can change, so please confirm at the shop. The government fee is set by the government; our service charge is separate.'),
                bi('इस सेवा के बारे में पूछें', 'Ask about this service'), bi('कॉल करें, WhatsApp करें या संदेश भेजें।', 'Call, message on WhatsApp or send an enquiry.'), PHONE, '&#9742;', PHONE, WA, msg, R, s['id'], bi('संदेश भेजें', 'Send enquiry'),
                bi('इससे जुड़ी सेवाएं', 'Related services'), ''.join(svc_card(R, x) for x in related)))
    page('services/%s.html' % s['id'], R, s['name_hi'] + ' ' + s['name_en'], s['name_en'], 'Pappu Communication, Gadwa Chowk: %s (%s). Visit the shop or call 6201742826.' % (s['name_en'], s['name_hi']), body, 'services.html')

def p_about():
    R = ''
    cards = ''.join('<div class="why-card"><div class="ic">%s</div><h3>%s</h3><p>%s</p></div>' % (img(R, 'glyph-navy-gold/' + g, 34), bi(a, b), bi(c, d)) for g, a, b, c, d in (
        ('clock', 'तेज़ सेवा', 'Fast service', 'काम समय पर और साफ़ तरीके से।', 'Work done on time and in a clear way.'),
        ('heart', 'बेहतर सेवा', 'Better service', 'हम बताते हैं क्या लाना है और आगे क्या होगा।', 'We tell you what to bring and what happens next.'),
        ('shield', 'भरोसा', 'Trust', 'ओटीपी, पिन या पासवर्ड कभी नहीं मांगते।', 'We never ask for OTP, PIN or password.')))
    body = (phead('हमारे बारे में', 'About us', 'Pappu Communication, गढ़वा चौक का सेवा केंद्र।', 'Pappu Communication, the service centre at Gadwa Chowk.')
            + '<div class="container main-pad"><div class="owner"><div class="owner-photo">%s</div><div class="owner-body"><h2>%s</h2><p>%s</p><p class="sign"><b class="script">Pappu Kumar</b><span>%s</span></p></div></div>'
              '<div class="section"><div class="section-head"><h2>%s</h2></div><div class="why">%s</div></div>'
              '<div class="section">%s</div></div>'
              % (brand_img(R, 'pappu-kumar.jpg', 360, 'Pappu Kumar'), bi('हम क्या करते हैं', 'What we do'),
                 bi('हम पहचान पत्र, प्रमाणपत्र, पासपोर्ट, पेंशन, प्रिंटिंग, बैंकिंग, बिल और टिकट जैसी कई सेवाओं में मदद करते हैं। दुकान गढ़वा चौक पर है।', 'We help with identity cards, certificates, passports, pension, printing, banking, bills and tickets. The shop is at Gadwa Chowk.'),
                 bi('मैनेजर, Pappu Communication', 'Manager, Pappu Communication'), bi('हमारे मूल्य', 'Our values'), cards, map_card(R)))
    page('about.html', R, 'हमारे बारे में', 'About', 'About Pappu Communication, the service centre at Gadwa Chowk.', body)

def p_faq():
    body = phead('सवाल-जवाब', 'Questions and answers', 'सेवाओं, शुल्क और सुरक्षा के बारे में आम सवाल।', 'Common questions about services, fees and safety.') + '<div class="container main-pad"><div class="narrow">%s</div></div>' % faq_html()
    page('faq.html', '', 'सवाल-जवाब', 'FAQ', 'Frequently asked questions about Pappu Communication services and privacy.', body)

def p_contact():
    R = ''
    cards = ''.join('<%s class="contact-card"%s>%s<b>%s</b><span>%s</span></%s>' % (t, (' href="%s"' % hr) + (' target="_blank" rel="noopener"' if hr.startswith(MAP) else '') if hr else '', img(R, 'badge-contact/' + ic, 52), bi(a, b), v, t) for t, hr, ic, a, b, v in (
        ('a', 'tel:' + PHONE, 'call', 'फ़ोन', 'Phone', PHONE), ('a', 'https://wa.me/' + WA, 'whatsapp', 'WhatsApp', 'WhatsApp', '+' + WA), ('a', 'mailto:' + EMAIL, 'email', 'ईमेल', 'Email', EMAIL),
        ('a', MAP, 'location', 'दुकान', 'Shop', bi('Google Maps पर खोलें', 'Open in Google Maps'))))
    body = (phead('संपर्क', 'Contact us', 'कॉल, WhatsApp या ईमेल करें। या यहाँ से संदेश भेजें।', 'Call, WhatsApp or email us. Or send a message from here.')
            + '<div class="container main-pad"><div class="cards-4">%s</div><div class="section" id="contact"><div class="contact-split"><div><h2>%s</h2><p>%s</p></div>%s</div></div><div class="section">%s</div></div>'
              % (cards, bi('संदेश भेजें', 'Send a message'), bi('नाम, मोबाइल नंबर और संदेश लिखें। हम आपसे संपर्क करेंगे।', 'Write your name, mobile number and message. We will get back to you.'), contact_form(R), map_card(R)))
    page('contact.html', R, 'संपर्क', 'Contact', 'Contact Pappu Communication, Gadwa Chowk. Phone 6201742826, email pappu.communication.csc@gmail.com.', body)

def p_privacy():
    body = (phead('गोपनीयता', 'Privacy', 'हम आपकी जानकारी का क्या करते हैं, सरल भाषा में।', 'What we do with your information, in plain language.')
            + '<div class="container main-pad"><div class="prose"><h2>%s</h2><p>%s</p><h2>%s</h2><p>%s</p><h2>%s</h2><p>%s</p><h2>%s</h2><p>%s</p><p>%s</p></div></div>'
              % (bi('हम क्या लेते हैं', 'What we collect'), bi('संपर्क फ़ॉर्म में आप जो लिखते हैं: नाम, मोबाइल नंबर, चुनी हुई सेवा और संदेश।', 'What you write in the contact form: name, mobile number, the service you picked and your message.'),
                 bi('हम क्या कभी नहीं लेते', 'What we never collect'), bi('ओटीपी, बैंक पिन, पासवर्ड और फिंगरप्रिंट जैसा बायोमेट्रिक डेटा इस वेबसाइट पर कभी नहीं मांगा जाता।', 'OTPs, bank PINs, passwords and biometric data such as fingerprints are never requested on this website.'),
                 bi('कौन देख सकता है', 'Who can see it'), bi('आपका संदेश दुकान के स्टाफ़ तक पहुंचता है ताकि वे आपसे संपर्क कर सकें।', 'Your message reaches the shop staff so they can contact you.'),
                 bi('संपर्क', 'Contact'), bi('अपनी जानकारी हटवाने या सुधारने के लिए 6201742826 पर कॉल करें या pappu.communication.csc@gmail.com पर लिखें।', 'To correct or remove your information, call 6201742826 or write to pappu.communication.csc@gmail.com.'),
                 bi('यह सरल सारांश है और मालिक द्वारा जांचा जाना बाकी है।', 'This is a plain-language summary and is yet to be reviewed by the owner.')))
    page('privacy.html', '', 'गोपनीयता', 'Privacy', 'Privacy summary for Pappu Communication website.', body)

def p_404():
    R = ''
    body = ('<div class="container not-found">%s<h1>%s</h1><p>%s</p><div class="row-actions"><a class="btn btn-dark" href="index.html">%s</a><a class="btn btn-line" href="services.html">%s</a></div></div>'
            % (img(R, 'illustration/scene-not-found', None, ''), bi('पेज नहीं मिला', 'Page not found'), bi('यह लिंक सही नहीं है। होम पर जाएं या सेवाएं खोजें।', 'This link is not right. Go home or search the services.'), bi('होम पर जाएं', 'Go to home'), bi('सेवाएं देखें', 'See services')))
    page('404.html', R, 'पेज नहीं मिला', 'Not found', 'Page not found.', body)

def write_support():
    json.dump({'categories': seed['categories'], 'services': [dict(id=s['id'], category=s['category'], name_en=s['name_en'], name_hi=s['name_hi'], published=True, description_en=None, description_hi=None, required_documents=None, eligibility=None, government_fee=None, service_charge=None, processing_estimate=None, instructions=None) for s in SERVICES]},
              open(os.path.join(WEB, 'data', 'services.json'), 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
    open(os.path.join(WEB, 'manifest.webmanifest'), 'w', encoding='utf-8').write(json.dumps({
        'name': 'Pappu Communication', 'short_name': 'Pappu Comm.', 'description': 'Pappu Communication, Gadwa Chowk: services and contact', 'start_url': './index.html', 'scope': './', 'display': 'standalone',
        'background_color': '#ffffff', 'theme_color': '#ffffff', 'lang': 'hi',
        'icons': [{'src': 'brand/icon-192.png', 'sizes': '192x192', 'type': 'image/png', 'purpose': 'any'}, {'src': 'brand/icon-512.png', 'sizes': '512x512', 'type': 'image/png', 'purpose': 'any'},
                  {'src': 'brand/icon-maskable-512.png', 'sizes': '512x512', 'type': 'image/png', 'purpose': 'maskable'}, {'src': 'brand/logo-mark.svg', 'sizes': 'any', 'type': 'image/svg+xml'}]}, indent=1))
    pages = ['index.html', 'services.html', 'about.html', 'faq.html', 'contact.html', 'privacy.html', '404.html'] + ['services/%s.html' % s['id'] for s in SERVICES]
    open(os.path.join(WEB, 'sw.js'), 'w', encoding='utf-8').write(
        "/* Offline shell. Same-origin GET only; API calls (cross-origin) are never cached. Generated by tools/build_site.py */\n"
        "var VERSION = 'pc-v3';\nvar SHELL = %s;\n"
        "self.addEventListener('install', function (e) { e.waitUntil(caches.open(VERSION).then(function (c) { return c.addAll(SHELL); }).then(function () { return self.skipWaiting(); })); });\n"
        "self.addEventListener('activate', function (e) { e.waitUntil(caches.keys().then(function (ks) { return Promise.all(ks.filter(function (k) { return k !== VERSION; }).map(function (k) { return caches.delete(k); })); }).then(function () { return self.clients.claim(); })); });\n"
        "self.addEventListener('fetch', function (e) {\n  var req = e.request, url = new URL(req.url);\n  if (req.method !== 'GET' || url.origin !== self.location.origin) return;\n"
        "  var page = req.mode === 'navigate' || /\\.html$/.test(url.pathname);\n"
        "  e.respondWith(page ? fetch(req).then(function (r) { var cp = r.clone(); caches.open(VERSION).then(function (c) { c.put(req, cp); }); return r; }).catch(function () { return caches.match(req).then(function (h) { return h || caches.match('404.html'); }); })\n"
        "    : caches.match(req).then(function (hit) { return hit || fetch(req).then(function (r) { var cp = r.clone(); caches.open(VERSION).then(function (c) { c.put(req, cp); }); return r; }); }));\n});\n"
        % json.dumps(['./'] + pages + ['css/tokens.css', 'css/site.css', 'js/boot.js', 'js/config.js', 'js/site.js', 'brand/logo-mark.svg']))
    open(os.path.join(WEB, 'robots.txt'), 'w').write('User-agent: *\nAllow: /\n')

if __name__ == '__main__':
    for f in glob.glob(os.path.join(WEB, 'services', '*.html')): os.remove(f)
    for old in ('apply.html', 'track.html'):
        if os.path.exists(os.path.join(WEB, old)): os.remove(os.path.join(WEB, old))
    p_home(); p_services(); p_about(); p_faq(); p_contact(); p_privacy(); p_404()
    for s in SERVICES: p_service(s)
    write_support()
    print('pages:', 7 + len(SERVICES))
