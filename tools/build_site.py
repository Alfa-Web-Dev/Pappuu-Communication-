#!/usr/bin/env python3
"""Generates the static, bilingual, multi-page public website into web/.
Run: python3 tools/build_site.py   (after tools/build_assets.py)"""
import os, json, html, glob

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), '..'))
WEB = os.path.join(ROOT, 'web')
seed = json.load(open(os.path.join(ROOT, 'data', 'services.seed.json'), encoding='utf-8'))
CATS = {c['id']: c for c in seed['categories']}
SERVICES = [s for s in seed['services'] if s['certainty'] == 'clear']   # only confirmed services are published
BY_ID = {s['id']: s for s in SERVICES}
PHONE, EMAIL, WA = '6201742826', 'pappu.communication.csc@gmail.com', '916201742826'
E = html.escape

CAT_ICON = {}   # category -> asset name (same ids)
CATS_USED = []
for cid in CATS:
    if any(s['category'] == cid for s in SERVICES): CATS_USED.append(cid)

def bi(hi, en):
    return '<span data-l="hi">%s</span><span data-l="en">%s</span>' % (hi, en)

def sname(s): return bi(E(s['name_hi']), E(s['name_en']))
def cname(c): return bi(E(CATS[c]['name_hi']), E(CATS[c]['name_en']))

def img(R, path, w=None, alt='', cls=''):
    return '<img src="%sassets/svg/%s.svg" alt="%s"%s%s loading="lazy" decoding="async">' % (R, path, E(alt), (' width="%d"' % w) if w else '', (' class="%s"' % cls) if cls else '')

def logo(R): return '<img src="%sassets/svg/logo/mark.svg" alt="" width="44" height="44">' % R

NAV = [('index.html', 'होम', 'Home'), ('services.html', 'सेवाएं', 'Services'), ('apply.html', 'आवेदन करें', 'Apply'), ('track.html', 'स्थिति देखें', 'Track'),
       ('about.html', 'हमारे बारे में', 'About'), ('faq.html', 'सवाल-जवाब', 'FAQ'), ('contact.html', 'संपर्क', 'Contact')]

def head(R, title_hi, title_en, desc, extra=''):
    return ('<!doctype html>\n<html lang="hi" data-theme="light">\n<head>\n<meta charset="utf-8">\n<meta name="viewport" content="width=device-width, initial-scale=1">\n'
            '<meta http-equiv="Content-Security-Policy" content="default-src \'self\'; script-src \'self\'; style-src \'self\' https://fonts.googleapis.com; font-src https://fonts.gstatic.com; img-src \'self\' data:; connect-src \'self\' https://script.google.com https://script.googleusercontent.com; base-uri \'none\'; form-action \'self\'; object-src \'none\'">\n'
            '<title>%s | %s | Pappu Communication</title>\n<meta name="description" content="%s">\n<meta name="theme-color" content="#12295c">\n'
            '<meta property="og:title" content="%s | Pappu Communication"><meta property="og:description" content="%s"><meta property="og:image" content="%sassets/png/logo/og-image.png">\n'
            '<link rel="manifest" href="%smanifest.webmanifest"><link rel="icon" href="%sassets/svg/logo/mark.svg" type="image/svg+xml"><link rel="apple-touch-icon" href="%sassets/png/logo/mark-192.png">\n'
            '<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>\n'
            '<link href="https://fonts.googleapis.com/css2?family=Baloo+2:wght@600;700;800&family=Hind:wght@400;500;600&display=swap" rel="stylesheet">\n'
            '<link rel="stylesheet" href="%scss/tokens.css"><link rel="stylesheet" href="%scss/site.css">\n<script src="%sjs/boot.js"></script>\n%s</head>\n'
            % (E(title_hi), E(title_en), E(desc), E(title_en), E(desc), R, R, R, R, R, R, R, extra))

def header(R, current):
    links = ''.join('<a href="%s%s"%s>%s</a>' % (R, p, ' aria-current="page"' if p == current else '', bi(hi, en)) for p, hi, en in NAV if p != 'index.html' or True)
    drawer = ''.join('<a href="%s%s">%s</a>' % (R, p, bi(hi, en)) for p, hi, en in NAV)
    return ('<body data-root="%s">\n<a class="skip" href="#main">%s</a>\n'
            '<div class="util"><div class="container"><div class="u-left"><a href="tel:%s">%s</a><a class="u-mail" href="mailto:%s">%s</a></div><span>%s</span></div></div>\n'
            '<header class="top"><div class="container bar">'
            '<a class="brand" href="%sindex.html" aria-label="Pappu Communication">%s<span><b>Pappu Communication</b><small>%s</small></span></a>'
            '<nav class="main" aria-label="Main">%s</nav>'
            '<button class="btn btn-ghost" id="lang" type="button" aria-label="Language / भाषा"></button>'
            '<button class="btn btn-ghost" id="theme" type="button" aria-label="Theme / थीम"></button>'
            '<a class="btn btn-gold btn-sm cta-apply" href="%sapply.html">%s</a>'
            '<button class="btn btn-ghost menu-btn" id="menu" type="button" aria-expanded="false" aria-controls="drawer" aria-label="Menu / मेनू">&#9776;</button>'
            '</div><nav class="drawer" id="drawer" aria-label="Menu">%s</nav></header>\n<main id="main">\n'
            % (R, bi('मुख्य सामग्री पर जाएं', 'Skip to content'), PHONE, '&#9742; ' + PHONE, EMAIL, EMAIL, bi('गढ़वा चौक', 'Gadwa Chowk'), R, logo(R), bi('गढ़वा चौक', 'Gadwa Chowk'), links, R, bi('आवेदन करें', 'Apply'), drawer))

def footer(R):
    cl = ''.join('<a href="%sservices.html?cat=%s">%s</a>' % (R, c, cname(c)) for c in CATS_USED[:6])
    ql = ''.join('<a href="%s%s">%s</a>' % (R, p, bi(hi, en)) for p, hi, en in NAV[1:]) + '<a href="%sprivacy.html">%s</a>' % (R, bi('गोपनीयता', 'Privacy'))
    return ('</main>\n<footer><div class="container"><div class="f-grid">'
            '<div><div class="f-brand">%s<b>Pappu Communication</b></div><p>%s</p><p>%s</p></div>'
            '<div><h2>%s</h2>%s</div><div><h2>%s</h2>%s</div>'
            '<div><h2>%s</h2><a href="tel:%s">%s</a><a href="https://wa.me/%s">WhatsApp</a><a href="mailto:%s">%s</a><p>%s</p></div></div>'
            '<div class="f-bottom">&copy; 2026 Pappu Communication, %s<p class="f-legal">%s</p></div></div></footer>\n'
            '<script src="%sjs/config.js"></script><script src="%sjs/site.js"></script>\n</body>\n</html>\n'
            % (logo(R), bi('सेवा ही हमारा संकल्प है।', 'Service is our promise.'), bi('गढ़वा चौक', 'Gadwa Chowk'),
               bi('सेवाएं', 'Services'), cl, bi('लिंक', 'Quick links'), ql, bi('संपर्क', 'Contact'), PHONE, PHONE, WA, EMAIL, EMAIL, bi('पूरा पता जल्द जोड़ा जाएगा।', 'Full address will be added soon.'),
               bi('गढ़वा चौक', 'Gadwa Chowk'),
               bi('Pappu Communication एक निजी सेवा केंद्र है, सरकारी कार्यालय नहीं। यह वेबसाइट किसी सरकारी संस्था से संबद्ध या अधिकृत होने का दावा नहीं करती। हमारी रसीद व्यावसायिक रसीद है, सरकारी रसीद नहीं।',
                  'Pappu Communication is a private service centre, not a government office. This website does not claim to be affiliated with or authorised by any government body. Our receipts are business receipts, not government receipts.'),
               R, R))

def page(path, R, title_hi, title_en, desc, body, current=None):
    out = head(R, title_hi, title_en, desc) + header(R, current or os.path.basename(path)) + body + footer(R)
    full = os.path.join(WEB, path); os.makedirs(os.path.dirname(full), exist_ok=True)
    open(full, 'w', encoding='utf-8').write(out)

def svc_card(R, s, four=False):
    return ('<a class="svc c-%s" href="%sservices/%s.html" data-c="%s" data-s="%s">%s<span class="t"><b>%s</b><span class="t2">%s</span><span class="fee">%s</span></span></a>'
            % (s['category'], R, s['id'], s['category'], E((s['name_en'] + ' ' + s['name_hi'] + ' ' + CATS[s['category']]['name_en']).lower()),
               img(R, 'service-3d/' + s['id'], 64), E(s['name_hi']) if False else bi(E(s['name_hi']), E(s['name_en'])), bi(E(s['name_en']), E(s['name_hi'])), bi('शुल्क: काउंटर पर पूछें', 'Fee: ask at the counter')))

def cat_card(R, c):
    n = sum(1 for s in SERVICES if s['category'] == c)
    return ('<a class="cat c-%s" href="%sservices.html?cat=%s">%s<b>%s</b><span>%d %s</span></a>' % (c, R, c, img(R, 'category-3d/' + c, 64), cname(c), n, bi('सेवाएं', 'services')))

FAQ_ALL = [
    ('apply', 'आवेदन', 'Applying', [
        ('क्या आवेदन के लिए रजिस्ट्रेशन चाहिए?', 'Do I need to register to apply?', 'नहीं। नाम, मोबाइल नंबर और सेवा चुन कर आवेदन भेजा जा सकता है।', 'No. You can send a request with your name, mobile number and the service you want.'),
        ('कौन-से कागज़ लाने होंगे?', 'Which papers should I bring?', 'हर सेवा के लिए कागज़ अलग होते हैं। सेवा का पेज देखें या दुकान पर पूछें। जिन सेवाओं की सूची अभी जांची नहीं गई, उनके लिए कॉल करें।', 'Papers differ for each service. Open the service page or ask at the shop. For services whose list is not yet verified, please call us.'),
        ('मेरी सेवा सूची में नहीं है।', 'My service is not listed.', 'कॉल करें या WhatsApp पर पूछें। हम बताएंगे कि सेवा उपलब्ध है या नहीं।', 'Call or message us on WhatsApp and we will tell you whether we offer it.'),
    ]),
    ('track', 'स्थिति देखना', 'Tracking', [
        ('आवेदन की स्थिति कैसे देखूं?', 'How do I track my request?', 'स्थिति देखें पेज पर आवेदन आईडी और वही मोबाइल नंबर डालें जो आवेदन में दिया था।', 'Open the Track page and enter your application ID and the same mobile number you gave in the request.'),
        ('आईडी खो गई तो क्या करूं?', 'I lost my application ID.', '6201742826 पर कॉल करें। पहचान की पुष्टि के बाद हम आपकी मदद करेंगे।', 'Call 6201742826. We will help you after confirming who you are.'),
    ]),
    ('money', 'शुल्क और रसीद', 'Fees and receipts', [
        ('शुल्क कितना लगेगा?', 'What will it cost?', 'हर सेवा का शुल्क अलग है। जिन सेवाओं का शुल्क अभी जांचा नहीं गया, उनके लिए दुकान पर पूछें या कॉल करें।', 'Each service has its own fee. For services where the fee is not yet verified, ask at the shop or call us.'),
        ('क्या आपकी रसीद सरकारी रसीद है?', 'Is your receipt a government receipt?', 'नहीं। हमारी रसीद व्यावसायिक रसीद है। सरकारी रसीद संबंधित विभाग से अलग मिलती है।', 'No. Our receipt is a business receipt. Any official receipt comes separately from the relevant department.'),
    ]),
    ('safety', 'सुरक्षा', 'Safety and privacy', [
        ('क्या आप ओटीपी या पिन मांगते हैं?', 'Do you ask for an OTP or PIN?', 'नहीं। हम ओटीपी, बैंक पिन, पासवर्ड या बायोमेट्रिक वेबसाइट पर कभी नहीं मांगते। इन्हें किसी को न बताएं।', 'No. We never ask for an OTP, bank PIN, password or biometrics on this website. Do not share them with anyone.'),
        ('क्या यह सरकारी वेबसाइट है?', 'Is this a government website?', 'नहीं। यह एक निजी सेवा केंद्र की वेबसाइट है।', 'No. This is the website of a private service centre.'),
        ('मेरी जानकारी कौन देख सकता है?', 'Who can see my details?', 'आपका आवेदन सिर्फ़ आईडी और आपके मोबाइल नंबर से खुलता है। विवरण के लिए गोपनीयता पेज देखें।', 'Your request opens only with the ID and your mobile number. See the Privacy page for details.'),
    ]),
]

def faq_html(groups=None, limit=None):
    out = ''
    n = 0
    for gid, ghi, gen, items in FAQ_ALL:
        if groups and gid not in groups: continue
        if len(FAQ_ALL) and not limit: out += '<h2 class="faq-g">%s</h2>' % bi(ghi, gen)
        for qhi, qen, ahi, aen in items:
            if limit and n >= limit: return out
            out += '<details class="faq"><summary>%s</summary><p>%s</p></details>' % (bi(qhi, qen), bi(ahi, aen)); n += 1
    return out

def trust_strip(R):
    items = [('secure', 'सुरक्षित फ़ॉर्म', 'Secure forms', 'ओटीपी या पिन कभी नहीं मांगते', 'We never ask for OTP or PIN'),
             ('no-register', 'रजिस्ट्रेशन नहीं', 'No registration', 'सीधे आवेदन भेजें', 'Send a request directly'),
             ('bilingual', 'हिंदी और English', 'Hindi and English', 'पूरी साइट दोनों भाषाओं में', 'Whole site in both languages'),
             ('local', 'गढ़वा चौक', 'Gadwa Chowk', 'दुकान पर भी मिलें', 'Visit us at the shop')]
    return '<section class="trust"><div class="container"><div class="trust-grid">%s</div></div></section>' % ''.join(
        '<div class="trust-item">%s<div><b>%s</b><span>%s</span></div></div>' % (img(R, 'badge-trust/' + k, 48), bi(a, b), bi(c, d)) for k, a, b, c, d in items)

# ---------------- Pages ----------------
POPULAR = ['pan_card', 'passport', 'birth_certificate', 'driving_licence', 'police_verification', 'obc_ncl', 'ews', 'aeps_withdrawal']

def p_home():
    R = ''
    quick = ''.join('<a class="c-%s" href="services/%s.html">%s%s</a>' % (BY_ID[i]['category'], i, img(R, 'service-flat/' + i, 28), bi(E(BY_ID[i]['name_hi']), E(BY_ID[i]['name_en']))) for i in ('pan_card', 'passport', 'birth_certificate', 'ration_card'))
    hero = ('<section class="hero"><div class="container hero-grid"><div>'
            '<span class="pill">%s%s</span><h1>%s</h1><p class="lead">%s</p>'
            '<form class="search-big" action="services.html" method="get" role="search"><label class="sr" for="q">%s</label>'
            '<input id="q" name="q" type="search" autocomplete="off" maxlength="60" placeholder="जैसे: पैन कार्ड, पासपोर्ट, राशन कार्ड" data-ph-hi="जैसे: पैन कार्ड, पासपोर्ट, राशन कार्ड" data-ph-en="For example: PAN card, passport, ration card">'
            '<button class="btn btn-primary" type="submit">%s</button></form><div class="quick"><span>%s</span>%s</div></div>'
            '<div class="hero-art">%s<a class="hero-note" href="tel:%s">%s<span><b>%s</b><span>%s</span></span></a></div></div></section>'
            % (img(R, 'badge-trust/local', 24), bi('गढ़वा चौक का डिजिटल सेवा केंद्र', 'Digital service centre at Gadwa Chowk'),
               bi('कौन-सी सेवा चाहिए?', 'Which service do you need?'),
               bi('सेवा का नाम लिखें। हम बताएंगे कौन-से कागज़ लाने हैं और आवेदन कैसे होगा।', 'Type the service name. We will tell you which papers to bring and how to apply.'),
               bi('सेवा खोजें', 'Search services'), bi('खोजें', 'Search'), bi('लोकप्रिय:', 'Popular:'), quick,
               img(R, 'illustration/scene-shop-counter', None, 'Pappu Communication service counter'), PHONE, img(R, 'badge-contact/call', 40), PHONE, bi('अभी कॉल करें', 'Call now')))
    cats = '<section class="section"><div class="container"><div class="section-head"><div><h2>%s</h2><p>%s</p></div><a class="btn btn-ghost" href="services.html">%s</a></div><div class="cats">%s</div></div></section>' % (
        bi('श्रेणी से चुनें', 'Browse by category'), bi('सभी सेवाएं श्रेणियों में बंटी हैं।', 'Every service is grouped by category.'), bi('सभी सेवाएं देखें', 'See all services'), ''.join(cat_card(R, c) for c in CATS_USED))
    pop = '<section class="section"><div class="container"><div class="section-head"><div><h2>%s</h2><p>%s</p></div></div><div class="svcs four">%s</div></div></section>' % (
        bi('लोकप्रिय सेवाएं', 'Popular services'), bi('शुल्क की पुष्टि होने तक “काउंटर पर पूछें” दिखेगा।', 'Until a fee is verified, it shows “Ask at the counter”.'), ''.join(svc_card(R, BY_ID[i]) for i in POPULAR))
    steps_data = [('1', 'सेवा चुनें', 'Choose a service', 'जरूरी कागज़ देखें और आवेदन भेजें।', 'See the papers you need and send your request.'),
                  ('2', 'आईडी पाएं', 'Get your ID', 'हर आवेदन को एक अलग आईडी मिलती है।', 'Every request gets its own application ID.'),
                  ('3', 'स्थिति देखें', 'Track it', 'आईडी और मोबाइल नंबर से कभी भी देखें।', 'Check any time with your ID and mobile number.')]
    steps = ''.join('<li class="step">%s<div><h3>%s</h3><p>%s</p></div></li>' % (img(R, 'badge-step/step-' + n, 52), bi(a, b), bi(c, d)) for n, a, b, c, d in steps_data)
    how = '<section class="section"><div class="container split"><div><div class="section-head"><div><h2>%s</h2><p>%s</p></div></div><ol class="steps">%s</ol></div><div class="split-art">%s</div></div></section>' % (
        bi('कैसे काम होता है', 'How it works'), bi('तीन कदम, बिना रजिस्ट्रेशन के।', 'Three steps, no registration.'), steps, img(R, 'illustration/scene-track-phone', None, 'Tracking an application on a phone'))
    band = ('<section class="band"><div class="container"><div><h2>%s</h2><p>%s</p><a class="btn btn-gold" href="apply.html">%s</a></div>'
            '<form class="slip" id="slipForm" novalidate><h3>%s</h3><div class="perf"></div><div class="form-grid"><div class="field"><label for="s-id">%s</label><input id="s-id" autocomplete="off" maxlength="20" placeholder="PC-2612-K7M4QX"><div class="err" id="s-id-e" role="alert"></div></div>'
            '<div class="field"><label for="s-mob">%s</label><input id="s-mob" inputmode="numeric" maxlength="10" autocomplete="tel-national" placeholder="9876543210"><div class="err" id="s-mob-e" role="alert"></div></div>'
            '<button class="btn btn-primary btn-block" type="submit">%s</button></div></form></div></section>'
            % (bi('अपने आवेदन की स्थिति देखें', 'Check where your request stands'), bi('आवेदन आईडी और मोबाइल नंबर डालें। कोई और आपका आवेदन नहीं देख सकता।', 'Enter your application ID and mobile number. No one else can open your request.'), bi('अभी आवेदन करें', 'Apply now'),
               bi('आवेदन की स्थिति', 'Application status'), bi('आवेदन आईडी', 'Application ID'), bi('पंजीकृत मोबाइल नंबर', 'Registered mobile number'), bi('स्थिति देखें', 'Check status')))
    why_items = [('lock', 'आपकी जानकारी सुरक्षित', 'Your details stay private', 'आईडी और मोबाइल नंबर के बिना कोई आवेदन नहीं दिखता।', 'No request is shown without the ID and mobile number.'),
                 ('globe', 'हिंदी और English', 'Hindi and English', 'पूरी वेबसाइट दोनों भाषाओं में।', 'The whole website in both languages.'),
                 ('user', 'रजिस्ट्रेशन नहीं', 'No registration', 'आवेदन भेजने के लिए खाता बनाना जरूरी नहीं।', 'You do not need an account to send a request.'),
                 ('clock', 'तेज़ और साफ़ प्रक्रिया', 'Quick, clear process', 'हर आवेदन की स्थिति आप खुद देख सकते हैं।', 'You can check the status of every request yourself.'),
                 ('pin', 'दुकान पर भी मिलें', 'Visit the shop too', 'गढ़वा चौक पर आकर कागज़ दिखाएं।', 'Bring your papers to the shop at Gadwa Chowk.'),
                 ('heart', 'सेवा ही हमारा संकल्प है', 'Service is our promise', 'हम बताते हैं क्या लाना है और आगे क्या होगा।', 'We tell you what to bring and what happens next.')]
    why = '<section class="section"><div class="container"><div class="section-head"><div><h2>%s</h2></div></div><div class="why">%s</div></div></section>' % (
        bi('हमें क्यों चुनें', 'Why choose us'), ''.join('<div class="why-card"><div class="ic">%s</div><h3>%s</h3><p>%s</p></div>' % (img(R, 'glyph-navy-gold/' + g, 34), bi(a, b), bi(c, d)) for g, a, b, c, d in why_items))
    tick = lambda a, b: '<li>%s%s</li>' % (img(R, 'glyph-emerald-mint/check', 24), bi(a, b))
    f1 = ('<section class="section"><div class="container split feature"><div><h2>%s</h2><p>%s</p><ul class="ticks">%s%s%s</ul><a class="btn btn-primary" href="services.html?cat=certificates">%s</a></div><div class="split-art">%s</div></div></section>'
          % (bi('प्रमाणपत्र और दस्तावेज़', 'Certificates and documents'), bi('जन्म, ओबीसी एनसीएल, ईडब्ल्यूएस जैसे प्रमाणपत्रों के आवेदन में मदद।', 'Help with applications for certificates such as birth, OBC NCL and EWS.'),
             tick('जरूरी कागज़ की जानकारी', 'Know the papers needed'), tick('आवेदन की स्थिति ऑनलाइन', 'Track the status online'), tick('हिंदी में मदद', 'Help in Hindi'), bi('प्रमाणपत्र देखें', 'See certificates'), img(R, 'illustration/scene-certificates', None, 'Certificates')))
    f2 = ('<section class="section"><div class="container split rev feature"><div><h2>%s</h2><p>%s</p><ul class="ticks">%s%s%s</ul><a class="btn btn-primary" href="services.html?cat=banking">%s</a></div><div class="split-art">%s</div></div></section>'
          % (bi('पैसा, बिल और टिकट', 'Money, bills and tickets'), bi('आधार से निकासी, मनी ट्रांसफर, बिजली बिल और रेलवे टिकट।', 'Aadhaar-based withdrawal, money transfer, electricity bill and railway tickets.'),
             tick('सभी बैंकों से आधार द्वारा निकासी', 'Withdrawal with Aadhaar from all banks'), tick('मनी ट्रांसफर', 'Money transfer'), tick('बिजली बिल और रेलवे टिकट', 'Electricity bill and railway tickets'), bi('बैंकिंग सेवाएं देखें', 'See banking services'), img(R, 'illustration/scene-banking', None, 'Banking services')))
    faq = '<section class="section"><div class="container"><div class="section-head"><div><h2>%s</h2></div><a class="btn btn-ghost" href="faq.html">%s</a></div>%s</div></section>' % (bi('अक्सर पूछे जाने वाले सवाल', 'Common questions'), bi('सभी सवाल', 'All questions'), faq_html(limit=4))
    cta = ('<section class="cta"><div class="container"><div class="cta-card"><div><h2>%s</h2><p>%s</p><div class="cta-actions"><a class="btn btn-green" href="tel:%s">%s %s</a><a class="btn btn-gold" href="https://wa.me/%s">%s WhatsApp</a><a class="btn btn-ghost" href="mailto:%s">%s %s</a></div></div><div class="cta-art">%s</div></div></div></section>'
           % (bi('कोई सवाल है? हमसे बात करें', 'Have a question? Talk to us'), bi('कॉल या WhatsApp करें। हम बताएंगे कौन-सी सेवा, कौन-से कागज़।', 'Call or message us. We will tell you the service and the papers.'),
              PHONE, img(R, 'badge-contact/call', 22), PHONE, WA, img(R, 'badge-contact/whatsapp', 22), EMAIL, img(R, 'badge-contact/email', 22), bi('ईमेल भेजें', 'Send email'), img(R, 'illustration/scene-support', None, 'Support')))
    page('index.html', R, 'गढ़वा चौक का डिजिटल सेवा केंद्र', 'Digital service centre at Gadwa Chowk', 'Pappu Communication, Gadwa Chowk: PAN card, passport, certificates, pension, printing, tickets and more. Call 6201742826.',
         hero + trust_strip(R) + cats + pop + how + band + why + f1 + f2 + faq + cta, 'index.html')

def phead(R, hi, en, sub_hi, sub_en, art=None, crumbs=''):
    return '<section class="phead"><div class="container"><div>%s<h1>%s</h1><p>%s</p></div>%s</div></section>' % (crumbs, bi(hi, en), bi(sub_hi, sub_en), ('<div class="art">%s</div>' % art) if art else '')

def p_services():
    R = ''
    chips = '<button class="chip" type="button" data-cat="" aria-pressed="true">%s</button>' % bi('सभी', 'All') + ''.join(
        '<button class="chip" type="button" data-cat="%s" aria-pressed="false">%s <small>%d</small></button>' % (c, cname(c), sum(1 for s in SERVICES if s['category'] == c)) for c in CATS_USED)
    body = (phead(R, 'हमारी सेवाएं', 'Our services', 'सेवा खोजें या श्रेणी चुनें। शुल्क की पुष्टि होने तक “काउंटर पर पूछें” दिखेगा।', 'Search or pick a category. Until a fee is verified, it shows “Ask at the counter”.', img(R, 'illustration/scene-passport', None, ''))
            + '<div class="container main-pad"><form class="filters" id="filterForm" role="search"><div class="search-big"><label class="sr" for="q">%s</label><input id="q" type="search" autocomplete="off" maxlength="60" placeholder="जैसे: पैन कार्ड" data-ph-hi="जैसे: पैन कार्ड, पासपोर्ट, राशन कार्ड" data-ph-en="For example: PAN card, passport, ration card"></div><div class="chips" role="group" aria-label="Categories">%s</div></form>'
              '<p class="count" id="count" aria-live="polite"></p><div class="svcs" id="grid">%s</div><div class="empty" id="empty">%s<p>%s</p><a class="btn btn-green" href="tel:%s">%s</a></div></div>'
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
    body = ('<section class="phead"><div class="container"><div>%s<div class="s-hero c-%s">%s<div><h1>%s</h1><div class="t2">%s</div><span class="tagc">%s%s</span></div></div></div></div></section>'
            % (crumbs, s['category'], img(R, 'service-3d/' + s['id'], 112, s['name_en']), bi(E(s['name_hi']), E(s['name_en'])), bi(E(s['name_en']), E(s['name_hi'])), img(R, 'category-flat/' + s['category'], 20), cname(s['category'])))
    body += ('<div class="container main-pad"><div class="detail"><div>'
             '<div class="facts">%s%s%s%s%s%s</div>'
             '<div class="disclaimer">%s</div></div>'
             '<aside class="aside-card c-%s"><h2>%s</h2><p>%s</p><a class="btn btn-primary btn-block" href="%sapply.html?service=%s">%s</a><a class="btn btn-green btn-block" href="https://wa.me/%s?text=%s">%s WhatsApp</a><a class="btn btn-ghost btn-block" href="tel:%s">%s %s</a></aside></div>'
             '<div class="section"><div class="section-head"><div><h2>%s</h2></div></div><div class="svcs">%s</div></div></div>'
             % (fact(R, 'doc', 'जरूरी कागज़', 'Papers you need', *soon, wide=True),
                fact(R, 'user', 'पात्रता', 'Who can apply', *soon),
                fact(R, 'form', 'प्रक्रिया', 'Instructions', *soon),
                fact(R, 'coins', 'सरकारी शुल्क', 'Government fee', *ask),
                fact(R, 'wallet', 'हमारा सेवा शुल्क', 'Our service charge', *ask),
                fact(R, 'clock', 'समय', 'Time needed', *soon),
                bi('ऊपर दी गई जानकारी की पुष्टि होना बाकी है। शुल्क, कागज़ और समय बदल सकते हैं, इसलिए आवेदन से पहले दुकान पर पूछ लें। सरकारी शुल्क सरकार तय करती है, हमारा सेवा शुल्क अलग होता है।',
                   'The details above are still being verified. Fees, papers and timelines can change, so please confirm at the shop before applying. The government fee is set by the government; our service charge is separate.'),
                s['category'], bi('इस सेवा के लिए आवेदन', 'Apply for this service'), bi('सिर्फ़ नाम और मोबाइल नंबर चाहिए। रजिस्ट्रेशन नहीं।', 'Only your name and mobile number. No registration.'),
                R, s['id'], bi('आवेदन करें', 'Apply'), WA, E('Pappu Communication: %s / %s' % (s['name_en'], s['name_hi'])).replace(' ', '%20').replace('/', '%2F'), img(R, 'badge-contact/whatsapp', 22), PHONE, img(R, 'badge-contact/call', 22), PHONE,
                bi('इससे जुड़ी सेवाएं', 'Related services'), ''.join(svc_card(R, x) for x in related)))
    page('services/%s.html' % s['id'], R, s['name_hi'] + ' ' + s['name_en'], s['name_en'], 'Pappu Communication, Gadwa Chowk: %s (%s). Apply online or visit the shop. Call 6201742826.' % (s['name_en'], s['name_hi']), body, 'services.html')

def p_apply():
    R = ''
    opts = '<option value="">%s</option>' % '' + ''.join('<option value="%s" data-hi="%s" data-en="%s">%s</option>' % (s['id'], E(s['name_hi']), E(s['name_en']), E(s['name_hi'])) for s in SERVICES)
    opts = '<option value="" data-hi="सेवा चुनें" data-en="Choose a service">सेवा चुनें</option>' + opts.split('</option>', 1)[1]
    form = ('<form class="card-form" id="applyForm" novalidate><div class="form-grid">'
            '<div class="notice">%s<span>%s</span></div>'
            '<div class="field"><label for="a-service">%s</label><select id="a-service">%s</select><div class="err" id="a-service-e" role="alert"></div></div>'
            '<div class="field"><label for="a-name">%s</label><input id="a-name" autocomplete="name" maxlength="80"><div class="err" id="a-name-e" role="alert"></div></div>'
            '<div class="field"><label for="a-mob">%s</label><input id="a-mob" inputmode="numeric" maxlength="10" autocomplete="tel-national"><div class="hint">%s</div><div class="err" id="a-mob-e" role="alert"></div></div>'
            '<div class="field"><label for="a-note">%s</label><textarea id="a-note" rows="3" maxlength="300"></textarea></div>'
            '<button class="btn btn-primary btn-block" id="a-btn" type="submit">%s</button><div id="a-out" aria-live="polite"></div></div></form>'
            % (img(R, 'glyph-navy-gold/lock', 28), bi('हम आपसे ओटीपी, बैंक पिन, पासवर्ड या फिंगरप्रिंट कभी नहीं मांगते। इन्हें यहाँ न लिखें।', 'We never ask for an OTP, bank PIN, password or fingerprint. Do not type them here.'),
               bi('सेवा', 'Service'), opts, bi('आपका नाम', 'Your name'), bi('मोबाइल नंबर', 'Mobile number'), bi('स्थिति देखने के लिए यही नंबर चाहिए होगा।', 'You will need this number to track your request.'), bi('कोई और बात', 'Anything else'), bi('आवेदन भेजें', 'Send request')))
    side = ('<div class="side-stack"><ol class="steps">%s</ol>%s</div>' % (
        ''.join('<li class="step">%s<div><h3>%s</h3><p>%s</p></div></li>' % (img(R, 'badge-step/step-' + n, 52), bi(a, b), bi(c, d)) for n, a, b, c, d in (
            ('1', 'आवेदन भेजें', 'Send the request', 'नाम, मोबाइल नंबर और सेवा चुनें।', 'Give your name, mobile number and the service.'),
            ('2', 'आईडी सहेजें', 'Save your ID', 'आपको एक अलग आवेदन आईडी मिलेगी।', 'You will get a unique application ID.'),
            ('3', 'कागज़ लेकर आएं', 'Bring your papers', 'दुकान पर कागज़ दिखाएं और आगे की प्रक्रिया पूरी करें।', 'Show your papers at the shop to complete the process.'))),
        img(R, 'illustration/scene-digital-id', None, '')))
    body = phead(R, 'आवेदन भेजें', 'Send a request', 'सिर्फ़ बुनियादी जानकारी। कागज़ दुकान पर दिखाएं।', 'Basic details only. Show your papers at the shop.') + '<div class="container main-pad"><div class="two-col">%s%s</div></div>' % (form, side)
    page('apply.html', R, 'आवेदन करें', 'Apply', 'Send a service request to Pappu Communication, Gadwa Chowk. No registration needed.', body)

def p_track():
    R = ''
    stat = [('submitted', 'जमा हुआ', 'Submitted', 'आपका आवेदन हमें मिल गया है।', 'We have received your request.'), ('under-review', 'जांच में', 'Under review', 'हम जानकारी जांच रहे हैं।', 'We are checking the details.'),
            ('documents-required', 'कागज़ चाहिए', 'Documents required', 'कुछ कागज़ और चाहिए।', 'We need some more papers.'), ('processing', 'प्रक्रिया में', 'Processing', 'काम चल रहा है।', 'Your request is being processed.'),
            ('completed', 'पूरा हुआ', 'Completed', 'काम पूरा हो गया है।', 'Your request is complete.'), ('rejected', 'अस्वीकृत', 'Rejected', 'आवेदन आगे नहीं बढ़ सका। कारण देखें।', 'The request could not go ahead. See the remarks.'),
            ('cancelled', 'रद्द', 'Cancelled', 'आवेदन रद्द कर दिया गया।', 'The request was cancelled.')]
    form = ('<form class="card-form" id="trackForm" novalidate><div class="form-grid"><div class="field"><label for="t-id">%s</label><input id="t-id" autocomplete="off" maxlength="20" placeholder="PC-2612-K7M4QX"><div class="err" id="t-id-e" role="alert"></div></div>'
            '<div class="field"><label for="t-mob">%s</label><input id="t-mob" inputmode="numeric" maxlength="10" autocomplete="tel-national"><div class="err" id="t-mob-e" role="alert"></div></div>'
            '<button class="btn btn-primary btn-block" id="t-btn" type="submit">%s</button></div><div id="t-out" aria-live="polite"></div></form>' % (bi('आवेदन आईडी', 'Application ID'), bi('पंजीकृत मोबाइल नंबर', 'Registered mobile number'), bi('स्थिति देखें', 'Check status')))
    legend = '<div class="legend">%s</div>' % ''.join('<div class="legend-item">%s<div><b>%s</b><span>%s</span></div></div>' % (img(R, 'badge-status/' + k, 44), bi(a, b), bi(c, d)) for k, a, b, c, d in stat)
    body = (phead(R, 'आवेदन की स्थिति', 'Track your application', 'आईडी और पंजीकृत मोबाइल नंबर डालें। कोई और आपका आवेदन नहीं देख सकता।', 'Enter the ID and registered mobile number. No one else can open your request.', img(R, 'illustration/scene-track-phone', None, ''))
            + '<div class="container main-pad"><div class="two-col">%s<div class="side-stack"><h2>%s</h2>%s</div></div></div>' % (form, bi('स्थितियों का मतलब', 'What each status means'), legend))
    page('track.html', R, 'स्थिति देखें', 'Track', 'Track your Pappu Communication application with your application ID and mobile number.', body)

def p_about():
    R = ''
    cards = ''.join('<div class="why-card"><div class="ic">%s</div><h3>%s</h3><p>%s</p></div>' % (img(R, 'glyph-navy-gold/' + g, 34), bi(a, b), bi(c, d)) for g, a, b, c, d in (
        ('clock', 'तेज़ सेवा', 'Fast service', 'काम समय पर और साफ़ तरीके से।', 'Work done on time and in a clear way.'),
        ('heart', 'बेहतर सेवा', 'Better service', 'हम बताते हैं क्या लाना है और आगे क्या होगा।', 'We tell you what to bring and what happens next.'),
        ('shield', 'भरोसा', 'Trust', 'ओटीपी, पिन या पासवर्ड कभी नहीं मांगते।', 'We never ask for OTP, PIN or password.')))
    body = (phead(R, 'हमारे बारे में', 'About us', 'Pappu Communication, गढ़वा चौक का सेवा केंद्र। सेवा ही हमारा संकल्प है।', 'Pappu Communication, the service centre at Gadwa Chowk. Service is our promise.', img(R, 'illustration/scene-shop-counter', None, ''))
            + '<div class="container main-pad"><div class="prose"><h2>%s</h2><p>%s</p><p>%s</p></div>'
              '<div class="section"><div class="section-head"><div><h2>%s</h2></div></div><div class="why">%s</div></div>'
              '<div class="section"><div class="section-head"><div><h2>%s</h2></div></div><div class="team">%s<div><b>Pappu Kumar</b><span>%s</span></div></div></div></div>'
              % (bi('हम क्या करते हैं', 'What we do'),
                 bi('हम पहचान पत्र, प्रमाणपत्र, पासपोर्ट, पेंशन, प्रिंटिंग, बैंकिंग, बिल और टिकट जैसी कई सेवाओं में मदद करते हैं। दुकान गढ़वा चौक पर है।', 'We help with identity cards, certificates, passports, pension, printing, banking, bills and tickets. The shop is at Gadwa Chowk.'),
                 bi('अब आप अपना आवेदन ऑनलाइन भेज सकते हैं और उसकी स्थिति देख सकते हैं।', 'You can now send your request online and check its status.'),
                 bi('हमारे मूल्य', 'Our values'), cards, bi('हमारी टीम', 'Our team'), img(R, 'avatar-people/person-07', 84, ''), bi('मैनेजर', 'Manager')))
    page('about.html', R, 'हमारे बारे में', 'About', 'About Pappu Communication, the service centre at Gadwa Chowk.', body)

def p_faq():
    R = ''
    body = phead(R, 'सवाल-जवाब', 'Questions and answers', 'आवेदन, स्थिति, शुल्क और सुरक्षा के बारे में आम सवाल।', 'Common questions about applying, tracking, fees and safety.') + '<div class="container main-pad"><div class="prose">%s</div></div>' % faq_html()
    page('faq.html', R, 'सवाल-जवाब', 'FAQ', 'Frequently asked questions about Pappu Communication services, tracking and privacy.', body)

def p_contact():
    R = ''
    cards = ''.join('<%s class="contact-card"%s>%s<b>%s</b><span>%s</span></%s>' % (t, (' href="%s"' % hr) if hr else '', img(R, 'badge-contact/' + ic, 52), bi(a, b), v, t) for t, hr, ic, a, b, v in (
        ('a', 'tel:' + PHONE, 'call', 'फ़ोन', 'Phone', PHONE), ('a', 'https://wa.me/' + WA, 'whatsapp', 'WhatsApp', 'WhatsApp', '+' + WA), ('a', 'mailto:' + EMAIL, 'email', 'ईमेल', 'Email', EMAIL),
        ('div', '', 'location', 'दुकान', 'Shop', bi('Pappu Communication, गढ़वा चौक। पूरा पता और समय जल्द जोड़ा जाएगा।', 'Pappu Communication, Gadwa Chowk. Full address and opening hours will be added soon.'))))
    form = ('<form class="card-form" id="contactForm" novalidate><div class="form-grid"><div class="field"><label for="c-name">%s</label><input id="c-name" autocomplete="name" maxlength="80"><div class="err" id="c-name-e" role="alert"></div></div>'
            '<div class="field"><label for="c-mob">%s</label><input id="c-mob" inputmode="numeric" maxlength="10" autocomplete="tel-national"><div class="err" id="c-mob-e" role="alert"></div></div>'
            '<div class="field"><label for="c-msg">%s</label><textarea id="c-msg" rows="4" maxlength="500"></textarea><div class="err" id="c-msg-e" role="alert"></div></div>'
            '<button class="btn btn-primary btn-block" type="submit">%s</button><div id="c-out" aria-live="polite"></div></div></form>' % (bi('आपका नाम', 'Your name'), bi('मोबाइल नंबर', 'Mobile number'), bi('आपका संदेश', 'Your message'), bi('संदेश भेजें', 'Send message')))
    body = (phead(R, 'संपर्क', 'Contact us', 'कॉल, WhatsApp या ईमेल करें। या यहाँ से संदेश भेजें।', 'Call, WhatsApp or email us. Or send a message from here.', img(R, 'illustration/scene-support', None, ''))
            + '<div class="container main-pad"><div class="cards-3">%s</div><div class="section"><div class="two-col">%s<div class="side-stack"><div class="notice">%s<span>%s</span></div></div></div></div></div>'
              % (cards, form, img(R, 'glyph-navy-gold/lock', 28), bi('संदेश में ओटीपी, पिन या पासवर्ड न लिखें।', 'Do not put an OTP, PIN or password in your message.')))
    page('contact.html', R, 'संपर्क', 'Contact', 'Contact Pappu Communication, Gadwa Chowk. Phone 6201742826, email pappu.communication.csc@gmail.com.', body)

def p_privacy():
    R = ''
    body = (phead(R, 'गोपनीयता', 'Privacy', 'हम आपकी जानकारी का क्या करते हैं, सरल भाषा में।', 'What we do with your information, in plain language.')
            + '<div class="container main-pad"><div class="prose"><h2>%s</h2><p>%s</p><h2>%s</h2><p>%s</p><h2>%s</h2><p>%s</p><h2>%s</h2><p>%s</p><p>%s</p></div></div>'
              % (bi('हम क्या लेते हैं', 'What we collect'), bi('सिर्फ़ आपका नाम, मोबाइल नंबर, चुनी हुई सेवा और आपका लिखा नोट।', 'Only your name, mobile number, the service you chose and any note you write.'),
                 bi('हम क्या कभी नहीं लेते', 'What we never collect'), bi('ओटीपी, बैंक पिन, पासवर्ड और फिंगरप्रिंट जैसा बायोमेट्रिक डेटा इस वेबसाइट पर कभी नहीं मांगा जाता।', 'OTPs, bank PINs, passwords and biometric data such as fingerprints are never requested on this website.'),
                 bi('कौन देख सकता है', 'Who can see it'), bi('आपका आवेदन सिर्फ़ सही आवेदन आईडी और आपके मोबाइल नंबर से खुलता है। दुकान का स्टाफ़ काम करने के लिए इसे देखता है।', 'Your request opens only with the correct application ID and your mobile number. Shop staff see it to do the work.'),
                 bi('संपर्क', 'Contact'), bi('अपनी जानकारी हटवाने या सुधारने के लिए 6201742826 पर कॉल करें या pappu.communication.csc@gmail.com पर लिखें।', 'To correct or remove your information, call 6201742826 or write to pappu.communication.csc@gmail.com.'),
                 bi('यह सरल सारांश है और मालिक द्वारा जांचा जाना बाकी है।', 'This is a plain-language summary and is yet to be reviewed by the owner.')))
    page('privacy.html', R, 'गोपनीयता', 'Privacy', 'Privacy summary for Pappu Communication website.', body)

def p_404():
    R = ''
    body = ('<div class="container not-found">%s<h1>%s</h1><p>%s</p><div class="cta-actions"><a class="btn btn-primary" href="index.html">%s</a><a class="btn btn-ghost" href="services.html">%s</a></div></div>'
            % (img(R, 'illustration/scene-not-found', None, ''), bi('पेज नहीं मिला', 'Page not found'), bi('यह लिंक सही नहीं है। होम पर जाएं या सेवाएं खोजें।', 'This link is not right. Go home or search the services.'), bi('होम पर जाएं', 'Go to home'), bi('सेवाएं देखें', 'See services')))
    page('404.html', R, 'पेज नहीं मिला', 'Not found', 'Page not found.', body)

def write_support():
    json.dump({'categories': seed['categories'], 'services': [dict(id=s['id'], category=s['category'], name_en=s['name_en'], name_hi=s['name_hi'], published=True, description_en=None, description_hi=None, required_documents=None, eligibility=None, government_fee=None, service_charge=None, processing_estimate=None, instructions=None) for s in SERVICES]},
              open(os.path.join(WEB, 'data', 'services.json'), 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
    open(os.path.join(WEB, 'manifest.webmanifest'), 'w', encoding='utf-8').write(json.dumps({
        'name': 'Pappu Communication', 'short_name': 'Pappu Comm.', 'description': 'Pappu Communication, Gadwa Chowk: services, applications and tracking', 'start_url': './index.html', 'scope': './', 'display': 'standalone',
        'background_color': '#f5f8fe', 'theme_color': '#12295c', 'lang': 'hi',
        'icons': [{'src': 'assets/png/logo/mark-192.png', 'sizes': '192x192', 'type': 'image/png', 'purpose': 'any'}, {'src': 'assets/png/logo/mark.png', 'sizes': '512x512', 'type': 'image/png', 'purpose': 'any'},
                  {'src': 'assets/png/logo/mark-maskable.png', 'sizes': '512x512', 'type': 'image/png', 'purpose': 'maskable'}, {'src': 'assets/svg/logo/mark.svg', 'sizes': 'any', 'type': 'image/svg+xml'}]}, indent=1))
    pages = ['index.html', 'services.html', 'apply.html', 'track.html', 'about.html', 'faq.html', 'contact.html', 'privacy.html', '404.html'] + ['services/%s.html' % s['id'] for s in SERVICES]
    open(os.path.join(WEB, 'sw.js'), 'w', encoding='utf-8').write(
        "/* Offline shell. Same-origin GET only; API calls (cross-origin) are never cached. Generated by tools/build_site.py */\n"
        "var VERSION = 'pc-v2';\nvar SHELL = %s;\n"
        "self.addEventListener('install', function (e) { e.waitUntil(caches.open(VERSION).then(function (c) { return c.addAll(SHELL); }).then(function () { return self.skipWaiting(); })); });\n"
        "self.addEventListener('activate', function (e) { e.waitUntil(caches.keys().then(function (ks) { return Promise.all(ks.filter(function (k) { return k !== VERSION; }).map(function (k) { return caches.delete(k); })); }).then(function () { return self.clients.claim(); })); });\n"
        "self.addEventListener('fetch', function (e) {\n  var req = e.request, url = new URL(req.url);\n  if (req.method !== 'GET' || url.origin !== self.location.origin) return;\n"
        "  var page = req.mode === 'navigate' || /\\.html$/.test(url.pathname);\n"
        "  e.respondWith(page ? fetch(req).then(function (r) { var cp = r.clone(); caches.open(VERSION).then(function (c) { c.put(req, cp); }); return r; }).catch(function () { return caches.match(req).then(function (h) { return h || caches.match('404.html'); }); })\n"
        "    : caches.match(req).then(function (hit) { return hit || fetch(req).then(function (r) { var cp = r.clone(); caches.open(VERSION).then(function (c) { c.put(req, cp); }); return r; }); }));\n});\n"
        % json.dumps(['./'] + pages + ['css/tokens.css', 'css/site.css', 'js/boot.js', 'js/config.js', 'js/site.js', 'assets/svg/logo/mark.svg']))
    open(os.path.join(WEB, 'robots.txt'), 'w').write('User-agent: *\nAllow: /\n')

if __name__ == '__main__':
    for f in glob.glob(os.path.join(WEB, 'services', '*.html')): os.remove(f)
    p_home(); p_services(); p_apply(); p_track(); p_about(); p_faq(); p_contact(); p_privacy(); p_404()
    for s in SERVICES: p_service(s)
    write_support()
    print('pages:', 9 + len(SERVICES))
