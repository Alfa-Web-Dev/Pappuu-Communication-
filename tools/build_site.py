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
_RV = json.load(open(os.path.join(ROOT, 'data', 'reviews.json'), encoding='utf-8')).get('reviews', [])
REVIEWS = [r for r in _RV if r.get('approved')]
_I = {
 'call': '<path d="M22 16.92v3a2 2 0 0 1-2.18 2 19.79 19.79 0 0 1-8.63-3.07 19.5 19.5 0 0 1-6-6 19.79 19.79 0 0 1-3.07-8.67A2 2 0 0 1 4.11 2h3a2 2 0 0 1 2 1.72 12.84 12.84 0 0 0 .7 2.81 2 2 0 0 1-.45 2.11L8.09 9.91a16 16 0 0 0 6 6l1.27-1.27a2 2 0 0 1 2.11-.45 12.84 12.84 0 0 0 2.81.7A2 2 0 0 1 22 16.92z"/>',
 'mail': '<path d="M4 4h16a2 2 0 0 1 2 2v12a2 2 0 0 1-2 2H4a2 2 0 0 1-2-2V6a2 2 0 0 1 2-2z"/><path d="M22 6l-10 7L2 6"/>',
 'pin': '<path d="M21 10c0 7-9 13-9 13s-9-6-9-13a9 9 0 0 1 18 0z"/><circle cx="12" cy="10" r="3"/>',
 'wa': '<path d="M3 21l1.65-4.9A8.5 8.5 0 1 1 8 19.4L3 21z"/><path d="M9.2 8.6c-.3.9.2 2.3 1.4 3.6 1.2 1.3 2.6 2 3.7 1.8l.9-.9-1.8-1.1-.8.6c-.7-.3-1.5-1-1.9-1.8l.6-.8L10.2 7.9z" fill="currentColor" stroke="none"/>',
 'star': '<path d="M12 2l2.9 6.9 7.1.6-5.4 4.7 1.7 7.1L12 17.6 5.7 21.3l1.7-7.1L2 9.5l7.1-.6z" fill="currentColor" stroke="none"/>',
 'spark': '<path d="M12 2l2 7 7 3-7 3-2 7-2-7-7-3 7-3z" fill="currentColor" stroke="none"/>',
 'arrow': '<path d="M5 12h14M13 6l6 6-6 6"/>',
}
def ic(n, cls='i'):
    return '<svg class="%s" viewBox="0 0 24 24" aria-hidden="true" focusable="false" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round">%s</svg>' % (cls, _I[n])
def tokens(s):
    for k, v in (('@CALL@', 'call'), ('@WA@', 'wa'), ('@MAIL@', 'mail'), ('@PIN@', 'pin'), ('@STAR@', 'star'), ('@SPARK@', 'spark'), ('@ARROW@', 'arrow')):
        s = s.replace(k, ic(v))
    return s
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

NAV = [('index.html', 'होम', 'Home'), ('services.html', 'सेवाएं', 'Services'), ('how-it-works.html', 'प्रक्रिया', 'How it works'), ('reviews.html', 'समीक्षाएं', 'Reviews'), ('about.html', 'हमारे बारे में', 'About'), ('contact.html', 'संपर्क', 'Contact')]
NAV_MORE = [('faq.html', 'सवाल-जवाब', 'FAQ'), ('safety.html', 'सुरक्षित रहें', 'Stay safe')]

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

def ticker():
    items = [bi('तेज़ सेवा। बेहतर सेवा।', 'Fast service. Better service.'), '@CALL@ ' + PHONE, bi('गढ़वा चौक पर दुकान', 'Shop at Gadwa Chowk'),
             bi('%d सेवाएं, एक जगह' % len(SERVICES), '%d services, one place' % len(SERVICES)), bi('ओटीपी या पिन कभी नहीं मांगते', 'We never ask for OTP or PIN'), bi('हिंदी और English में', 'In Hindi and English')]
    one = ''.join('<span class="tk">@SPARK@<span>%s</span></span>' % i for i in items)
    return '<div class="ticker" role="region" aria-label="Highlights"><div class="ticker-track"><div class="tk-set">%s</div><div class="tk-set" aria-hidden="true">%s</div></div></div>\n' % (one, one)

def fab():
    return ('<div class="fab"><a class="fab-call" href="tel:%s" aria-label="Call %s">@CALL@</a><a class="fab-wa" href="https://wa.me/%s?text=Hello%%20Pappu%%20Communication" target="_blank" rel="noopener" aria-label="WhatsApp">@WA@</a></div>' % (PHONE, PHONE, WA))

def header(R, current):
    links = ''.join('<a href="%s%s"%s>%s</a>' % (R, p, ' aria-current="page"' if p == current else '', bi(hi, en)) for p, hi, en in NAV)
    drawer = ''.join('<a href="%s%s">%s</a>' % (R, p, bi(hi, en)) for p, hi, en in NAV + NAV_MORE)
    return ('<body data-root="%s">\n<a class="skip" href="#main">%s</a>\n'
            '%s<header class="top"><div class="container bar">'
            '<a class="brand" href="%sindex.html" aria-label="Pappu Communication">%s<b>Pappu <i>Communication</i></b></a>'
            '<nav class="main" aria-label="Main">%s</nav>'
            '<div class="bar-end">'
            '<button class="pill-btn menu-btn" id="menu" type="button" aria-expanded="false" aria-controls="drawer" aria-label="Menu / मेनू"><span></span><span></span></button></div>'
            '</div><nav class="drawer" id="drawer" aria-label="Menu">%s</nav></header>\n<main id="main">\n'
            % (R, bi('मुख्य सामग्री पर जाएं', 'Skip to content'), ticker(), R, brand_img(R, 'logo-mark.svg', 56), links, drawer))

def footer(R):
    cl = ''.join('<a href="%scategory/%s.html">%s</a>' % (R, c, cname(c)) for c in CATS_USED[:6])
    ql = ''.join('<a href="%s%s">%s</a>' % (R, p, bi(hi, en)) for p, hi, en in NAV[1:] + NAV_MORE) + '<a href="%sprivacy.html">%s</a>' % (R, bi('गोपनीयता', 'Privacy'))
    return ('</main>\n<footer><div class="container"><div class="foot-card"><div class="f-grid">'
            '<div><div class="f-brand">%s<b>Pappu Communication</b></div><p class="script">%s</p><p>%s</p></div>'
            '<div><h2>%s</h2>%s</div><div><h2>%s</h2>%s</div>'
            '<div><h2>%s</h2><a class="ic-link" href="tel:%s">@CALL@ %s</a><a class="ic-link" href="https://wa.me/%s">@WA@ +%s</a><a class="ic-link" href="mailto:%s">@MAIL@ %s</a><a class="ic-link" href="%s" target="_blank" rel="noopener">@PIN@ %s</a></div></div>'
            '<div class="f-bottom"><div class="f-row"><span>&copy; 2026 Pappu Communication, %s</span><button class="pill-btn dark" id="lang" type="button" aria-label="Language / भाषा"></button></div><p class="f-legal">%s</p></div></div></div></footer>\n'
            '%s<script src="%sjs/config.js"></script><script src="%sjs/site.js"></script>\n</body>\n</html>\n'
            % (brand_img(R, 'logo-mark.svg', 56), bi('सेवा ही हमारा संकल्प है।', 'Service is our promise.'), bi('गढ़वा चौक', 'Gadwa Chowk'),
               bi('सेवाएं', 'Services'), cl, bi('लिंक', 'Quick links'), ql, bi('संपर्क', 'Contact'), PHONE, PHONE, WA, WA, EMAIL, EMAIL, MAP, bi('Google Maps पर खोलें', 'Open in Google Maps'),
               bi('गढ़वा चौक', 'Gadwa Chowk'),
               bi('Pappu Communication एक निजी सेवा केंद्र है, सरकारी कार्यालय नहीं। यह वेबसाइट किसी सरकारी संस्था से संबद्ध या अधिकृत होने का दावा नहीं करती।',
                  'Pappu Communication is a private service centre, not a government office. This website does not claim to be affiliated with or authorised by any government body.'),
               fab(), R, R))

def page(path, R, title_hi, title_en, desc, body, current=None):
    out = tokens(head(R, title_hi, title_en, desc) + header(R, current or os.path.basename(path)) + body + footer(R))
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
            '<div class="row-actions"><a class="btn btn-dark" href="%s" target="_blank" rel="noopener">@PIN@ %s</a><a class="btn btn-line" href="tel:%s">@CALL@ %s</a></div></div></div>'
            % (img(R, 'illustration/scene-shop-counter', None, 'Pappu Communication shop'), bi('गढ़वा चौक पर आइए', 'Visit us at Gadwa Chowk'),
               bi('रास्ता देखने के लिए Google Maps खोलें।', 'Open Google Maps for directions.'), MAP, bi('Google Maps पर खोलें', 'Open in Google Maps'), PHONE, PHONE))

# ---------------- Pages ----------------
POPULAR = ['pan_card', 'passport', 'birth_certificate', 'driving_licence', 'police_verification', 'obc_ncl', 'ews', 'aeps_withdrawal']
FEATURED = [c for c in ('identity', 'certificates', 'travel_police', 'banking') if c in CATS_USED]

def sec_head(hi, en, shi, sen, right=''):
    return '<div class="section-head"><div><h2>%s</h2><p class="script sub">%s</p></div>%s</div>' % (bi(hi, en), bi(shi, sen), right)

def cat_c(R, c):
    n = sum(1 for s in SERVICES if s['category'] == c)
    return ('<a class="cat-c %s" href="%scategory/%s.html"><span class="cat-ico">%s</span><b>%s</b><small>%d %s</small></a>' % (TONE[c], R, c, img(R, 'category-3d/' + c, 72), cname(c), n, bi('सेवाएं', 'services')))

BANNER_SVC = ['pan_card', 'passport', 'aadhaar_service', 'birth_certificate', 'driving_licence', 'police_verification', 'aeps_withdrawal']

def banner_html(R):
    slides = []
    for i, sid in enumerate(BANNER_SVC):
        s = BY_ID[sid]
        slides.append(('<a class="bn bn%d" href="%sservices/%s.html"><div class="bn-text"><p class="script">%s</p><p class="bn-h">%s</p><p class="bn-p">%s</p><span class="btn btn-dark btn-sm">%s</span></div><div class="bn-art">%s</div></a>'
                       % (i + 1, R, sid, cname(s['category']), sname(s), bi('जरूरी कागज़ और प्रक्रिया के लिए हमसे पूछें।', 'Ask us about the papers and the process.'), bi('जानकारी देखें', 'View details'), img(R, 'service-3d/' + sid, 240, '', '', i == 0))))
    for j, (cid, hi, en) in enumerate((('printing', 'प्रिंटिंग और दस्तावेज़', 'Printing and documents'), ('bills_travel', 'बिल, रिचार्ज और टिकट', 'Bills, recharge and tickets'))):
        k = len(slides) + 1
        slides.append(('<a class="bn bn%d" href="%scategory/%s.html"><div class="bn-text"><p class="script">%s</p><p class="bn-h">%s</p><p class="bn-p">%s</p><span class="btn btn-dark btn-sm">%s</span></div><div class="bn-art">%s</div></a>'
                       % (k, R, cid, bi('सेवाओं की श्रेणी', 'Service category'), bi(hi, en), bi('इस श्रेणी की सभी सेवाएं देखें।', 'See every service in this category.'), bi('सेवाएं देखें', 'See services'), img(R, 'category-3d/' + cid, 240))))
    slides.append(('<a class="bn bn10" href="%ssafety.html"><div class="bn-text"><p class="script">%s</p><p class="bn-h">%s</p><p class="bn-p">%s</p><span class="btn btn-white btn-sm">%s</span></div><div class="bn-art"><img src="%sassets/svg/object-3d/sphere-shield.svg" alt="" width="240" height="240" loading="lazy"></div></a>'
                   % (R, bi('सावधान रहें', 'Stay alert'), bi('ओटीपी, पिन या पासवर्ड किसी को न बताएं', 'Never share your OTP, PIN or password'), bi('हम कभी नहीं मांगते।', 'We never ask for them.'), bi('सुरक्षा सुझाव', 'Safety tips'), R)))
    dots = ''.join('<button class="bn-dot" type="button" data-i="%d" aria-label="Banner %d"></button>' % (i, i + 1) for i in range(len(slides)))
    return ('<div class="banner" data-banner role="region" aria-roledescription="carousel" aria-label="Highlights"><div class="bn-track">%s</div>'
            '<button class="bn-arrow bn-prev" type="button" data-dir="-1" aria-label="Previous banner">&#8249;</button><button class="bn-arrow bn-next" type="button" data-dir="1" aria-label="Next banner">&#8250;</button>'
            '<div class="bn-bar"><div class="bn-dots">%s</div><button class="bn-pause" type="button" aria-pressed="false" aria-label="Pause banners">&#10073;&#10073;</button></div></div>' % (''.join(slides), dots))

def p_home():
    R = ''
    trust = ''.join('<li>%s<span>%s</span></li>' % (img(R, 'glyph-navy-gold/' + g, 26, '', '', True), bi(a, b)) for g, a, b in (
        ('lock', 'ओटीपी या पिन कभी नहीं मांगते', 'We never ask for OTP or PIN'), ('globe', 'हिंदी और English में', 'In Hindi and English'), ('pin', 'गढ़वा चौक पर दुकान', 'Shop at Gadwa Chowk')))
    hero = ('<section class="hero"><div class="container">@BANNER@</div><div class="container hero-grid"><div class="hero-text">'
            '<p class="script hero-script">%s</p><h1>%s</h1><p class="lead">%s</p>'
            '<div class="row-actions"><a class="btn btn-dark btn-lg" href="tel:%s">@CALL@ %s</a><a class="btn btn-line btn-lg" href="services.html">%s</a></div><ul class="trust">%s</ul></div>'
            '<div class="hero-photo"><div class="blob" aria-hidden="true"></div>%s'
            '<div class="fl fl1" data-speed="-0.06"><div class="chip-card"><b>Pappu Kumar</b><small>%s</small></div></div>'
            '<div class="fl fl2" data-speed="0.07"><div class="chip-card"><b>@CALL@ %s</b><small>%s</small></div></div></div></div></section>'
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
             '<div class="row-actions"><a class="btn btn-dark" href="tel:%s">@CALL@ %s</a><a class="btn btn-wa btn-ic" href="https://wa.me/%s" aria-label="WhatsApp" title="WhatsApp">@WA@</a></div></div></div></div></section>'
             % (brand_img(R, 'pappu-kumar.jpg', 300, 'Pappu Kumar, Pappu Communication'), bi('हमारे बारे में', 'About us'), bi('आप दुकान पर आएं या फ़ोन करें', 'Visit the shop or give us a call'),
                bi('हम बताएंगे कि कौन-सा काम कैसे होगा और कौन-से कागज़ लाने हैं।', 'We will tell you how the work is done and which papers to bring.'),
                bi('मैनेजर, Pappu Communication', 'Manager, Pappu Communication'), PHONE, PHONE, WA))
    mp = '<section class="section"><div class="container">%s%s</div></section>' % (sec_head('हमारी दुकान', 'Find the shop', 'आइए, मिलते हैं', 'Come say hello'), map_card(R))
    faq = '<section class="section"><div class="container narrow">%s%s</div></section>' % (sec_head('आम सवाल', 'Common questions', 'जो अक्सर पूछा जाता है', 'Quick answers', '<a class="btn btn-line btn-sm" href="faq.html">%s</a>' % bi('सभी सवाल', 'All questions')), faq_html(limit=4))
    con = ('<section class="section band-lav" id="contact"><div class="container"><div class="contact-split"><div><h2>%s</h2><p class="script sub">%s</p><p>%s</p><ul class="mini-contacts"><li><a href="tel:%s">@CALL@ %s</a></li><li><a href="https://wa.me/%s">@WA@ +%s</a></li><li><a href="mailto:%s">@MAIL@ %s</a></li></ul></div>%s</div></div></section>'
           % (bi('हमें संदेश भेजें', 'Send us a message'), bi('हम आपकी बात सुनेंगे', "We're happy to help"), bi('नाम, मोबाइल नंबर और संदेश लिखें। हम आपसे संपर्क करेंगे।', 'Write your name, mobile number and message. We will get back to you.'), PHONE, PHONE, WA, WA, EMAIL, EMAIL, contact_form(R)))
    page('index.html', R, 'गढ़वा चौक का सेवा केंद्र', 'Service centre at Gadwa Chowk', 'Pappu Communication, Gadwa Chowk: PAN card, passport, certificates, pension, printing, tickets and more. Call 6201742826.',
         hero.replace('@BANNER@', banner_html(R)) + stats_strip() + cats + pop + '<section class="section"><div class="container">%s%s</div></section>' % (sec_head('काम कैसे होता है', 'How it works', 'चार आसान कदम', 'Four simple steps', '<a class="btn btn-line btn-sm" href="how-it-works.html">%s</a>' % bi('पूरी जानकारी', 'Learn more')), steps_html()) + owner + safety_banner(R) + reviews_section(R) + mp + faq + con, 'index.html')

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
             '<aside class="aside-card"><h2>%s</h2><p>%s</p><div class="aside-actions"><a class="btn btn-white btn-block" href="tel:%s">@CALL@ %s</a><a class="btn btn-wa btn-ic" href="https://wa.me/%s?text=%s" aria-label="WhatsApp" title="WhatsApp">@WA@</a></div><a class="btn btn-line btn-block" href="%scontact.html?service=%s#contact">%s</a></aside></div>'
             '<div class="section"><div class="section-head"><h2>%s</h2></div><div class="svcs">%s</div></div></div>'
             % (fact(R, 'doc', 'जरूरी कागज़', 'Papers you need', *soon, wide=True), fact(R, 'user', 'पात्रता', 'Who can apply', *soon), fact(R, 'form', 'प्रक्रिया', 'Instructions', *soon),
                fact(R, 'coins', 'सरकारी शुल्क', 'Government fee', *ask), fact(R, 'wallet', 'हमारा सेवा शुल्क', 'Our service charge', *ask), fact(R, 'clock', 'समय', 'Time needed', *soon),
                bi('ऊपर दी गई जानकारी की पुष्टि होना बाकी है। शुल्क, कागज़ और समय बदल सकते हैं, इसलिए दुकान पर पूछ लें। सरकारी शुल्क सरकार तय करती है, हमारा सेवा शुल्क अलग होता है।',
                   'The details above are still being verified. Fees, papers and timelines can change, so please confirm at the shop. The government fee is set by the government; our service charge is separate.'),
                bi('इस सेवा के बारे में पूछें', 'Ask about this service'), bi('कॉल करें, WhatsApp करें या संदेश भेजें।', 'Call, message on WhatsApp or send an enquiry.'), PHONE, PHONE, WA, msg, R, s['id'], bi('संदेश भेजें', 'Send enquiry'),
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
        ('a', 'tel:' + PHONE, 'call', '', '', PHONE), ('a', 'https://wa.me/' + WA, 'whatsapp', '', '', '+' + WA), ('a', 'mailto:' + EMAIL, 'email', '', '', EMAIL),
        ('a', MAP, 'location', '', '', bi('Google Maps पर खोलें', 'Open in Google Maps'))))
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

# ---------------- reviews, steps, safety, categories ----------------
def stars(n):
    return '<span class="stars" role="img" aria-label="%d / 5">%s</span>' % (n, '@STAR@' * n + '<span class="off">' + '@STAR@' * (5 - n) + '</span>')

def review_card(r):
    place = ('<small>%s</small>' % E(r['place'])) if r.get('place') else ''
    return ('<figure class="rev-card"><div class="rev-top"><span class="rev-av" aria-hidden="true">%s</span><div><b>%s</b>%s</div></div><blockquote>%s</blockquote>%s</figure>'
            % (E(r['name'][:1]), E(r['name']), place, E(r['text']), stars(int(r.get('rating', 5)))))

def review_empty():
    return ('<div class="rev-card rev-empty"><b>%s</b><p>%s</p><a class="btn btn-gold btn-sm" href="reviews.html#write">%s</a></div>'
            % (bi('अभी कोई समीक्षा प्रकाशित नहीं है', 'No reviews published yet'), bi('आपका अनुभव दूसरों की मदद करेगा। समीक्षा मंजूरी के बाद यहाँ दिखेगी।', 'Your experience helps others. Reviews appear here after approval.'), bi('अपनी राय लिखें', 'Write a review')))

def reviews_section(R):
    cards = ''.join(review_card(r) for r in REVIEWS) or review_empty()
    return ('<section class="section rev-sec"><div class="container"><div class="section-head"><div><h2>%s</h2><p class="script sub">%s</p></div>'
            '<div class="car-ctl"><button class="car-btn dark" type="button" data-dir="-1" aria-label="Previous">&#8249;</button><button class="car-btn dark" type="button" data-dir="1" aria-label="Next">&#8250;</button></div></div>'
            '<div class="carousel" data-carousel data-reviews><div class="car-track" tabindex="0" role="group" aria-label="Customer reviews">%s</div></div>'
            '%s</div></section>'
            % (bi('हमारे ग्राहक क्या कहते हैं', 'What our customers say'), bi('आपकी राय हमारे लिए मायने रखती है', 'Your opinion matters to us'), cards,
               ('<p class="center"><a class="btn btn-gold btn-sm" href="%sreviews.html#write">%s</a></p>' % (R, bi('अपनी राय लिखें', 'Write a review'))) if REVIEWS else ''))

STEPS = [('सेवा चुनें', 'Choose a service', 'सेवाएं पेज पर अपनी सेवा खोजें।', 'Find your service on the Services page.'),
         ('हमसे पूछें', 'Ask us', 'कॉल करें, WhatsApp करें या दुकान पर आएं। हम बताएंगे कौन-से कागज़ चाहिए।', 'Call, message on WhatsApp or visit the shop. We will tell you which papers are needed.'),
         ('कागज़ लेकर आएं', 'Bring your papers', 'गढ़वा चौक पर दुकान में अपने कागज़ दिखाएं।', 'Show your papers at the shop in Gadwa Chowk.'),
         ('काम पूरा कराएं', 'Get it done', 'हम काम पूरा करने में मदद करेंगे और बताएंगे कि आगे क्या होगा।', 'We help complete the work and tell you what happens next.')]

def steps_html():
    return '<ol class="steps">%s</ol>' % ''.join('<li class="step"><span class="num">%d</span><h3>%s</h3><p>%s</p></li>' % (i + 1, bi(a, b), bi(c, d)) for i, (a, b, c, d) in enumerate(STEPS))

def stats_strip():
    items = [(str(len(SERVICES)), 'सेवाएं', 'Services'), (str(len(CATS_USED)), 'श्रेणियां', 'Categories'), ('2', 'भाषाएं', 'Languages'), ('1', 'दुकान, गढ़वा चौक', 'Shop, Gadwa Chowk')]
    return '<section class="stats"><div class="container"><ul>%s</ul></div></section>' % ''.join('<li><b>%s</b><span>%s</span></li>' % (n, bi(a, b)) for n, a, b in items)

def safety_banner(R):
    return ('<section class="section"><div class="container"><div class="safe-banner"><div><p class="script sub light">%s</p><h2>%s</h2><p>%s</p></div><a class="btn btn-white" href="%ssafety.html">%s @ARROW@</a></div></div></section>'
            % (bi('सावधान रहें', 'Stay alert'), bi('ओटीपी, पिन या पासवर्ड किसी को न बताएं', 'Never share your OTP, PIN or password'), bi('हम कभी नहीं मांगते। ठगी से बचने के आसान तरीके देखें।', 'We never ask for them. See simple ways to avoid fraud.'), R, bi('सुरक्षा सुझाव', 'Safety tips')))

def p_how():
    R = ''
    body = (phead('काम कैसे होता है', 'How it works', 'चार आसान कदम।', 'Four simple steps.')
            + '<div class="container main-pad">%s<div class="section"><div class="cta-band"><div><h2>%s</h2><p>%s</p></div><div class="row-actions"><a class="btn btn-white" href="tel:%s">@CALL@ %s</a><a class="btn btn-wa btn-ic" href="https://wa.me/%s" aria-label="WhatsApp" title="WhatsApp">@WA@</a></div></div></div><div class="narrow">%s</div></div>'
              % (steps_html(), bi('शुरू करने के लिए हमसे बात करें', 'Talk to us to get started'), bi('कौन-सी सेवा और कौन-से कागज़, हम बताएंगे।', 'We will tell you the service and papers.'), PHONE, PHONE, WA, faq_html(limit=3)))
    page('how-it-works.html', R, 'काम कैसे होता है', 'How it works', 'How to get a service at Pappu Communication, Gadwa Chowk, in four simple steps.', body)

def p_safety():
    R = ''
    tips = [('lock', 'ओटीपी, पिन, पासवर्ड कभी साझा न करें', 'Never share OTP, PIN or password', 'बैंक, सरकार या हम, कोई भी सही संस्था फ़ोन या मैसेज पर ये नहीं मांगती। हम भी नहीं मांगते।', 'No genuine bank, office or business asks for these over phone or message. We never do.'),
            ('phone', 'अनजान कॉल और लिंक से बचें', 'Avoid unknown calls and links', 'इनाम, KYC या खाता बंद होने की धमकी वाले कॉल और मैसेज पर भरोसा न करें।', 'Do not trust calls or messages about prizes, KYC or account closure threats.'),
            ('globe', 'वेबसाइट का पता ध्यान से जांचें', 'Check the website address', 'किसी भी सरकारी सेवा के लिए सही वेबसाइट का पता जांचें। संदेह हो तो हमसे पूछें।', 'Check the exact web address for any government service. If in doubt, ask us.'),
            ('receipt', 'रसीद और कागज़ अपने पास रखें', 'Keep receipts and papers', 'काम के बाद रसीद लें और अपने कागज़ वापस लेना न भूलें।', 'Take your receipt after the work and do not forget to collect your papers.'),
            ('shield', 'पैसा देने से पहले पूछें', 'Ask before you pay', 'शुल्क कितना है और किस बात का है, पहले साफ़ पूछ लें।', 'Ask clearly what the fee is and what it is for before you pay.'),
            ('heart', 'शक हो तो हमें बताएं', 'Tell us if you doubt something', 'कोई संदिग्ध कॉल या मैसेज आए तो हमें फ़ोन करें।', 'If you receive a suspicious call or message, phone us.')]
    cards = ''.join('<div class="why-card rv-none"><div class="ic">%s</div><h3>%s</h3><p>%s</p></div>' % (img(R, 'glyph-navy-gold/' + g, 34), bi(a, b), bi(c, d)) for g, a, b, c, d in tips)
    body = phead('सुरक्षित रहें', 'Stay safe', 'ठगी से बचने के आसान सुझाव।', 'Simple tips to avoid fraud.') + '<div class="container main-pad"><div class="why">%s</div></div>' % cards
    page('safety.html', R, 'सुरक्षित रहें', 'Stay safe', 'Simple safety tips to avoid fraud: never share OTP, PIN or password.', body)

def review_form():
    st = ''.join('<input type="radio" name="r-rate" id="rate%d" value="%d"><label for="rate%d" title="%d"><span class="sr">%d</span>@STAR@</label>' % (n, n, n, n, n) for n in (5, 4, 3, 2, 1))
    return ('<form class="card-form" id="reviewForm" novalidate><div class="form-grid">'
            '<div class="field"><label for="r-name">%s</label><input id="r-name" autocomplete="name" maxlength="60"><div class="err" id="r-name-e" role="alert"></div></div>'
            '<fieldset class="field rate"><legend>%s</legend><div class="stars-in">%s</div><div class="err" id="r-rate-e" role="alert"></div></fieldset>'
            '<div class="field"><label for="r-text">%s</label><textarea id="r-text" rows="4" maxlength="400"></textarea><div class="err" id="r-text-e" role="alert"></div></div>'
            '<div class="hp" aria-hidden="true"><label for="r-web">Website</label><input id="r-web" tabindex="-1" autocomplete="off"></div>'
            '<button class="btn btn-dark btn-block" id="r-btn" type="submit">%s</button><div id="r-out" aria-live="polite"></div><p class="fine">%s</p></div></form>'
            % (bi('आपका नाम', 'Your name'), bi('आपकी रेटिंग', 'Your rating'), st, bi('आपका अनुभव', 'Your experience'), bi('समीक्षा भेजें', 'Send review'),
               bi('आपकी समीक्षा मालिक की मंजूरी के बाद ही दिखेगी। हम मोबाइल नंबर नहीं मांगते।', 'Your review is shown only after the owner approves it. We do not ask for a mobile number.')))

def p_reviews():
    R = ''
    grid = ''.join(review_card(r) for r in REVIEWS) or review_empty()
    body = (phead('ग्राहकों की राय', 'Customer reviews', 'हमारे ग्राहकों का अनुभव।', 'What our customers experienced.')
            + '<div class="container main-pad"><div class="rev-grid" data-reviews><div class="car-track-fallback">%s</div></div><div class="section" id="write"><div class="contact-split"><div><h2>%s</h2><p class="script sub">%s</p><p>%s</p></div>%s</div></div></div>'
              % (grid, bi('अपनी राय लिखें', 'Write a review'), bi('आपके दो शब्द मायने रखते हैं', 'Your words matter'), bi('सच्चा अनुभव लिखें। इसमें ओटीपी, पिन या मोबाइल नंबर न लिखें।', 'Write your honest experience. Do not include an OTP, PIN or mobile number.'), review_form()))
    page('reviews.html', R, 'ग्राहकों की राय', 'Customer reviews', 'Customer reviews of Pappu Communication, Gadwa Chowk.', body)

def p_category(c):
    R = '../'
    svs = [s for s in SERVICES if s['category'] == c]
    others = ''.join('<a class="chip-link" href="%s.html">%s%s</a>' % (o, img(R, 'category-flat/' + o, 26), cname(o)) for o in CATS_USED if o != c)
    crumbs = '<div class="crumbs"><a href="%sindex.html">%s</a> / <a href="%sservices.html">%s</a> / %s</div>' % (R, bi('होम', 'Home'), R, bi('सेवाएं', 'Services'), cname(c))
    body = ('<section class="phead"><div class="container">%s<div class="s-hero"><span class="ico big-ico %s">%s</span><div><h1>%s</h1><p>%s</p></div></div></div></section>'
            % (crumbs, TONE[c], img(R, 'category-3d/' + c, 104, '', '', True), cname(c), bi('इस श्रेणी में %d सेवाएं।' % len(svs), '%d services in this category.' % len(svs))))
    body += ('<div class="container main-pad"><div class="svcs">%s</div><div class="section"><div class="section-head"><h2>%s</h2></div><div class="chip-row">%s</div></div>'
             '<div class="cta-band"><div><h2>%s</h2><p>%s</p></div><div class="row-actions"><a class="btn btn-white" href="tel:%s">@CALL@ %s</a><a class="btn btn-wa btn-ic" href="https://wa.me/%s" aria-label="WhatsApp" title="WhatsApp">@WA@</a></div></div></div>'
             % (''.join(svc_card(R, s) for s in svs), bi('अन्य श्रेणियां', 'Other categories'), others, bi('सेवा नहीं मिली?', "Can't find a service?"), bi('हमसे पूछें, हम बताएंगे कि सेवा उपलब्ध है या नहीं।', 'Ask us and we will tell you whether it is available.'), PHONE, PHONE, WA))
    page('category/%s.html' % c, R, CATS[c]['name_hi'] + ' ' + CATS[c]['name_en'], CATS[c]['name_en'], 'Pappu Communication, Gadwa Chowk: %s services.' % CATS[c]['name_en'], body, 'services.html')

def write_support():
    json.dump({'categories': seed['categories'], 'services': [dict(id=s['id'], category=s['category'], name_en=s['name_en'], name_hi=s['name_hi'], published=True, description_en=None, description_hi=None, required_documents=None, eligibility=None, government_fee=None, service_charge=None, processing_estimate=None, instructions=None) for s in SERVICES]},
              open(os.path.join(WEB, 'data', 'services.json'), 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
    open(os.path.join(WEB, 'manifest.webmanifest'), 'w', encoding='utf-8').write(json.dumps({
        'name': 'Pappu Communication', 'short_name': 'Pappu Comm.', 'description': 'Pappu Communication, Gadwa Chowk: services and contact', 'start_url': './index.html', 'scope': './', 'display': 'standalone',
        'background_color': '#ffffff', 'theme_color': '#ffffff', 'lang': 'hi',
        'icons': [{'src': 'brand/icon-192.png', 'sizes': '192x192', 'type': 'image/png', 'purpose': 'any'}, {'src': 'brand/icon-512.png', 'sizes': '512x512', 'type': 'image/png', 'purpose': 'any'},
                  {'src': 'brand/icon-maskable-512.png', 'sizes': '512x512', 'type': 'image/png', 'purpose': 'maskable'}, {'src': 'brand/logo-mark.svg', 'sizes': 'any', 'type': 'image/svg+xml'}]}, indent=1))
    pages = ['index.html', 'services.html', 'how-it-works.html', 'reviews.html', 'safety.html', 'about.html', 'faq.html', 'contact.html', 'privacy.html', '404.html'] + ['services/%s.html' % s['id'] for s in SERVICES] + ['category/%s.html' % c for c in CATS_USED]
    open(os.path.join(WEB, 'sw.js'), 'w', encoding='utf-8').write(
        "/* Offline shell. Same-origin GET only; API calls (cross-origin) are never cached. Generated by tools/build_site.py */\n"
        "var VERSION = 'pc-v4';\nvar SHELL = %s;\n"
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
    for f in glob.glob(os.path.join(WEB, 'category', '*.html')): os.remove(f)
    p_home(); p_services(); p_how(); p_reviews(); p_safety(); p_about(); p_faq(); p_contact(); p_privacy(); p_404()
    for s in SERVICES: p_service(s)
    for c in CATS_USED: p_category(c)
    write_support()
    print('pages:', 10 + len(SERVICES) + len(CATS_USED))
