"""Browser + link tests for the multi-page site. Needs Playwright and Chrome.
Run: (cd web && python3 -m http.server 8765 &) ; python3 -I tests/test_site.py"""
import json, os, re, sys, glob, urllib.parse
from playwright.sync_api import sync_playwright
ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), '..')); WEB = os.path.join(ROOT, 'web')
BASE = 'http://127.0.0.1:8765/'; API = 'https://script.google.com/macros/s/TEST/exec'
fails = []; errs = []
def check(name, cond, extra=''):
    print(('PASS ' if cond else 'FAIL ') + name + ((' ' + str(extra)) if (extra and not cond) else ''))
    if not cond: fails.append(name)

# ---- static: every local href/src resolves, no inline style/script, only the official email ----
pages = sorted(f for f in glob.glob(WEB + '/**/*.html', recursive=True) if '/assets/' not in f)
broken = []; inline = []; emails = set()
for f in pages:
    t = open(f, encoding='utf-8').read(); d = os.path.dirname(f)
    if re.search(r'\sstyle="', t) or re.search(r'<script(?![^>]*\ssrc=)[^>]*>', t): inline.append(f)
    emails.update(e.rstrip('.') for e in re.findall(r'[\w.+-]+@[\w-]+\.[\w.]+', t))
    for u in re.findall(r'(?:href|src)="([^"#?]+)', t):
        if re.match(r'(https?:|mailto:|tel:|data:)', u): continue
        if not os.path.exists(os.path.normpath(os.path.join(d, u))): broken.append((os.path.relpath(f, WEB), u))
check('%d pages generated' % len(pages), len(pages) == 54, len(pages))
check('no broken local links/images', not broken, broken[:5])
check('no inline style/script (CSP-safe)', not inline, inline[:3])
check('only the official email appears', emails == {'pappu.communication.csc@gmail.com'}, emails)

with sync_playwright() as p:
    b = p.chromium.launch(executable_path='/usr/bin/google-chrome', args=['--no-sandbox'])
    def newpage(w=1280, h=900, mock=None):
        ctx = b.new_context(viewport={'width': w, 'height': h}, service_workers='block' if mock else 'allow'); pg = ctx.new_page()
        pg.on('console', lambda m: errs.append(m.text) if m.type == 'error' else None)
        pg.on('pageerror', lambda e: errs.append('PAGEERR ' + str(e)))
        pg.route('**/fonts.g*/**', lambda r: r.abort())
        if mock:
            pg.route(API + '?action=reviews', lambda r: r.fulfill(content_type='application/json', headers={'access-control-allow-origin': '*'}, body=json.dumps(REV)))
            pg.route('**/js/config.js', lambda r: r.fulfill(content_type='text/javascript', body="window.PC_CONFIG={business:{name:'Pappu Communication',phone:'6201742826',email:'pappu.communication.csc@gmail.com',whatsapp:'916201742826'},apiUrl:'%s'};" % API))
            pg.route(API, lambda r: r.fulfill(content_type='application/json', headers={'access-control-allow-origin': '*'}, body=json.dumps(mock(json.loads(r.request.post_data)))))
        return pg
    pg = newpage()
    pg.goto(BASE + 'index.html'); pg.wait_for_selector('h1')
    check('home hindi h1', 'तेज़ सेवा' in pg.inner_text('h1'))
    check('no dark mode toggle / theme', pg.locator('#theme').count() == 0 and 'data-theme' not in open(WEB + '/index.html', encoding='utf-8').read())
    check('no apply/track pages', not os.path.exists(WEB + '/apply.html') and not os.path.exists(WEB + '/track.html'))
    check('home popular carousel 8 slides', pg.locator('.slide').count() == 8)
    check('hero banner carousel has 10 slides + 10 dots', pg.locator('.bn').count() == 10 and pg.locator('.bn-dot').count() == 10)
    pg.click('.bn-next'); pg.wait_for_timeout(900); check('banner next moves to slide 2', pg.get_attribute('.bn-dot >> nth=1', 'aria-current') == 'true')
    pg.click('.bn-pause'); check('banner pause toggles', pg.get_attribute('.bn-pause', 'aria-pressed') == 'true')
    pg.click('.bn-dot >> nth=9'); pg.wait_for_timeout(2200); check('banner dot jumps to last slide', pg.get_attribute('.bn-dot >> nth=9', 'aria-current') == 'true')
    check('ticker strip present', pg.locator('.ticker .tk').count() >= 6)
    check('floating whatsapp + call icons', pg.locator('.fab-wa svg').count() == 1 and pg.locator('.fab-call svg').count() == 1)
    check('no plain WhatsApp/Call text buttons', pg.locator('a.btn:has-text("WhatsApp")').count() == 0)
    check('reviews section honest empty state (no invented reviews)', pg.locator('.rev-sec .rev-empty').count() == 1 and pg.locator('.rev-sec figure.rev-card').count() == 0)
    check('how-it-works steps on home', pg.locator('.steps .step').count() == 4)
    check('home 12 compact category cards', pg.locator('.cats .cat-c').count() == 12, pg.locator('.cats .cat-c').count())
    check('map link present', pg.locator("a[href='https://maps.app.goo.gl/gNX7qYaoFH3Tvsyg7']").count() >= 1)
    pg.goto(BASE + 'services.html'); pg.wait_for_selector('.svc')
    n = pg.locator('.svc:not([hidden])').count(); check('services lists 32', n == 32, n)
    pg.fill('#q', 'pan'); check('search filters', pg.locator('.svc:not([hidden])').count() == 1, pg.locator('.svc:not([hidden])').count())
    pg.fill('#q', 'zzzz'); check('empty state shows', pg.locator('#empty.on').count() == 1)
    pg.fill('#q', ''); pg.click('.chip >> nth=2'); k = pg.locator('.svc:not([hidden])').count(); check('category chip narrows', 0 < k < 32, k)
    pg.goto(BASE + 'services.html?cat=pension'); pg.wait_for_selector('.svc:not([hidden])'); check('?cat= deep link filters', pg.locator('.svc:not([hidden])').count() == 2)
    pg.goto(BASE + 'services/pan_card.html'); pg.wait_for_selector('h1')
    check('service page title', 'पैन कार्ड' in pg.inner_text('h1'))
    check('service page never invents fees', 'काउंटर पर पूछें' in pg.inner_text('.facts') and '₹' not in pg.inner_text('.facts'))
    pg.click('.aside-card a.btn-line'); pg.wait_for_selector('#c-service'); pg.wait_for_load_state('load'); check('enquiry preselects service', pg.input_value('#c-service') == 'pan_card')
    check('unclear services not published', not os.path.exists(WEB + '/services/pcc.html') and not os.path.exists(WEB + '/services/old_age_pension.html'))
    pg.click('#c-btn'); check('contact empty -> errors', pg.inner_text('#c-name-e').strip() != '' and pg.inner_text('#c-mob-e').strip() != '' and pg.inner_text('#c-msg-e').strip() != '')
    pg.fill('#c-name', 'Ravi Kumar'); pg.fill('#c-mob', '1234567890'); pg.fill('#c-msg', 'x <b>y</b>'); pg.click('#c-btn'); check('bad mobile rejected', pg.inner_text('#c-mob-e').strip() != '')
    pg.fill('#c-mob', '9876543210'); pg.click('#c-btn'); pg.wait_for_selector('.msg.bad')
    check('offline message', 'जुड़ा नहीं' in pg.inner_text('#c-out'))
    href = pg.get_attribute('#c-out a.btn-wa', 'href'); check('whatsapp prefilled', href.startswith('https://wa.me/916201742826?text=') and 'Ravi%20Kumar' in href and '9876543210' in href, href)
    check('message not rendered as html', pg.locator('#c-out b').count() == 0)
    check('contact email link', pg.locator("a[href='mailto:pappu.communication.csc@gmail.com']").count() >= 1)
    pg.click('#lang'); pg.goto(BASE + 'about.html'); check('lang persists', pg.get_attribute('html', 'lang') == 'en')
    pg.goto(BASE + 'reviews.html'); pg.wait_for_selector('#reviewForm'); pg.click('#r-btn')
    check('review empty -> errors', pg.inner_text('#r-name-e').strip() != '' and pg.inner_text('#r-rate-e').strip() != '' and pg.inner_text('#r-text-e').strip() != '')
    pg.goto(BASE + 'category/pension.html'); pg.wait_for_selector('.svc'); check('category page lists its 2 services', pg.locator('.svc').count() == 2, pg.locator('.svc').count())
    pg.goto(BASE + 'safety.html'); check('safety page tips', pg.locator('.why-card').count() == 6)
    pg.goto(BASE + 'how-it-works.html'); check('how-it-works page steps', pg.locator('.step').count() == 4)
    pg.goto(BASE + 'faq.html'); check('faq has accordions', pg.locator('details.faq').count() >= 7, pg.locator('details.faq').count())
    pg.goto(BASE + 'index.html'); pg.wait_for_timeout(1500); check('service worker active', pg.evaluate('navigator.serviceWorker.getRegistration().then(r=>!!(r&&r.active))'))
    pg.context.close()
    def api(req):
        sent.append(req)
        return {'ok': True}
    REV = {'ok': True, 'reviews': [{'name': 'Asha', 'rating': 4, 'text': 'Test <b>review</b>'}]}
    sent = []
    pg = newpage(mock=api)
    pg.goto(BASE + 'contact.html?service=passport'); pg.wait_for_selector('#c-name'); pg.fill('#c-name', 'Ravi'); pg.fill('#c-mob', '9876543210'); pg.fill('#c-msg', 'Hello'); pg.click('#c-btn'); pg.wait_for_selector('.msg.good')
    check('contact success + payload', sent and sent[0]['action'] == 'submitEnquiry' and sent[0]['payload']['service'] == 'passport' and sent[0]['payload']['website'] == '', sent)
    pg.goto(BASE + 'reviews.html'); pg.wait_for_selector('#reviewForm .stars-in'); pg.fill('#r-name', 'Asha'); pg.click('label[for=rate4]'); pg.fill('#r-text', 'Achha laga'); pg.click('#r-btn'); pg.wait_for_selector('#r-out .msg.good')
    check('review submit payload', sent[-1]['action'] == 'submitReview' and sent[-1]['payload']['rating'] == 4 and sent[-1]['payload']['website'] == '', sent[-1])
    pg.goto(BASE + 'index.html'); pg.wait_for_selector('.rev-sec figure.rev-card'); check('approved reviews load from API, text not HTML', pg.locator('.rev-sec figure.rev-card').count() == 1 and pg.locator('.rev-sec blockquote b').count() == 0)
    pg.context.close()
    # tone contrast (white text on card colours)
    def lum(h):
        c = [int(h[i:i + 2], 16) / 255 for i in (1, 3, 5)]; c = [x / 12.92 if x <= .03928 else ((x + .055) / 1.055) ** 2.4 for x in c]; return .2126 * c[0] + .7152 * c[1] + .0722 * c[2]
    tok = open(WEB + '/css/tokens.css').read(); cols = re.findall(r'--p[1-6]:\s*(#[0-9a-f]{6})', tok); ink = '#14183a'
    check('6 pastel tones, ink text >= 4.5:1', len(cols) == 6 and all((lum(c) + .05) / (lum(ink) + .05) >= 4.5 for c in cols), cols)
    pg = newpage(); pg.goto(BASE + 'index.html'); pg.wait_for_selector('.slide')
    check('header is black', pg.evaluate("getComputedStyle(document.querySelector('.top')).backgroundColor") == 'rgb(11, 18, 38)')
    check('no language button in header', pg.locator('.top #lang').count() == 0 and pg.locator('footer #lang').count() == 1)
    check('full brand name in header', 'Pappu' in pg.inner_text('.top .brand') and 'Communication' in pg.inner_text('.top .brand'))
    x0 = pg.evaluate("document.querySelector('.car-track').scrollLeft"); pg.click('.car-btn[data-dir="1"]'); pg.wait_for_timeout(900)
    check('carousel next scrolls', pg.evaluate("document.querySelector('.car-track').scrollLeft") > x0)
    pg.context.close()
    # every page: console clean, no horizontal scroll at phone and desktop
    allp = [os.path.relpath(f, WEB) for f in pages]
    for w in (390, 1280):
        bad = []
        for rel in allp:
            pg = newpage(w, 900); pg.goto(BASE + rel); pg.wait_for_selector('h1'); pg.wait_for_timeout(120)
            sw = pg.evaluate('document.documentElement.scrollWidth')
            if sw > w: bad.append((rel, sw))
            pg.context.close()
        check('no horizontal scroll at %dpx (%d pages)' % (w, len(allp)), not bad, bad[:4])
    # mobile menu
    pg = newpage(390, 800); pg.goto(BASE + 'index.html'); pg.wait_for_selector('#menu'); pg.click('#menu'); check('mobile menu opens', pg.locator('#drawer.open').count() == 1 and pg.get_attribute('#menu', 'aria-expanded') == 'true'); pg.context.close()
    os.makedirs('/tmp/claude-0/shots', exist_ok=True)
    for rel, name, w, h, full in [('index.html', 'home_d', 1280, 900, True), ('index.html', 'home_m', 390, 844, True), ('services.html', 'services_d', 1280, 900, False), ('services/pan_card.html', 'detail_d', 1280, 900, False), ('contact.html', 'contact_m', 390, 844, True)]:
        pg = newpage(w, h); pg.goto(BASE + rel); pg.wait_for_selector('h1'); pg.evaluate('(async()=>{for(let y=0;y<document.body.scrollHeight;y+=400){window.scrollTo(0,y);await new Promise(r=>setTimeout(r,120));}window.scrollTo(0,0);})()'); pg.wait_for_timeout(1200); pg.screenshot(path='/tmp/claude-0/shots/v4_%s.png' % name, full_page=full); pg.context.close()
    b.close()
real = [e for e in errs if 'fonts.g' not in e and 'net::ERR' not in e and 'Failed to load resource' not in e]
check('no console errors / CSP violations', not real, real[:3])
print('FAILED:', fails if fails else 'none')
sys.exit(1 if fails else 0)
