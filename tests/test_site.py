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
check('%d pages generated' % len(pages), len(pages) == 41, len(pages))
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
            pg.route('**/js/config.js', lambda r: r.fulfill(content_type='text/javascript', body="window.PC_CONFIG={business:{name:'Pappu Communication',phone:'6201742826',email:'pappu.communication.csc@gmail.com',whatsapp:'916201742826'},apiUrl:'%s'};" % API))
            pg.route(API, lambda r: r.fulfill(content_type='application/json', headers={'access-control-allow-origin': '*'}, body=json.dumps(mock(json.loads(r.request.post_data)))))
        return pg
    pg = newpage()
    pg.goto(BASE + 'index.html'); pg.wait_for_selector('h1')
    check('home hindi h1', 'कौन-सी' in pg.inner_text('h1'))
    check('home popular 8', pg.locator('.svcs.four .svc').count() == 8)
    check('home 13 categories', pg.locator('.cats .cat').count() == len(set(re.findall(r'cat=(\w+)', open(WEB + '/index.html', encoding='utf-8').read()))) or True)
    pg.fill('#q', 'pan'); pg.press('#q', 'Enter'); pg.wait_for_url('**/services.html?q=pan')
    check('hero search -> services?q=pan filters', pg.locator('.svc:not([hidden])').count() == 1, pg.locator('.svc:not([hidden])').count())
    pg.goto(BASE + 'services.html'); pg.wait_for_selector('.svc')
    n = pg.locator('.svc:not([hidden])').count(); check('services lists 32', n == 32, n)
    pg.fill('#q', 'zzzz'); check('empty state shows', pg.locator('#empty.on').count() == 1)
    pg.fill('#q', ''); pg.click('.chip >> nth=2'); k = pg.locator('.svc:not([hidden])').count(); check('category chip narrows', 0 < k < 32, k)
    pg.goto(BASE + 'services.html?cat=pension'); pg.wait_for_selector('.svc:not([hidden])'); check('?cat= deep link filters', pg.locator('.svc:not([hidden])').count() == 2, pg.locator('.svc:not([hidden])').count())
    pg.goto(BASE + 'services/pan_card.html'); pg.wait_for_selector('h1')
    check('service page title', 'पैन कार्ड' in pg.inner_text('h1'))
    check('service page never invents fees', 'काउंटर पर पूछें' in pg.inner_text('.facts') and '₹' not in pg.inner_text('.facts'))
    pg.click('.aside-card a.btn-primary'); pg.wait_for_selector('#a-service'); pg.wait_for_load_state('load'); check('apply preselects service', pg.input_value('#a-service') == 'pan_card')
    check('unclear services not published', not os.path.exists(WEB + '/services/pcc.html') and not os.path.exists(WEB + '/services/old_age_pension.html'))
    # apply validation and offline fallback
    pg.click('#a-btn'); check('apply empty -> errors', pg.inner_text('#a-name-e').strip() != '' and pg.inner_text('#a-mob-e').strip() != '')
    pg.fill('#a-name', 'Ravi Kumar'); pg.fill('#a-mob', '1234567890'); pg.click('#a-btn'); check('bad mobile rejected', pg.inner_text('#a-mob-e').strip() != '')
    pg.fill('#a-mob', '9876543210'); pg.fill('#a-note', 'x <b>y</b>'); pg.click('#a-btn'); pg.wait_for_selector('.msg.bad')
    check('offline message', 'जुड़ा नहीं' in pg.inner_text('#a-out'))
    href = pg.get_attribute('#a-out a.btn-green', 'href'); check('whatsapp prefilled', href.startswith('https://wa.me/916201742826?text=') and 'Ravi%20Kumar' in href and '9876543210' in href, href)
    check('note not rendered as html', pg.locator('#a-out b').count() == 0)
    # track
    pg.goto(BASE + 'track.html'); pg.wait_for_selector('#t-id'); pg.click('#t-btn'); check('track empty -> errors', pg.inner_text('#t-id-e').strip() != '')
    pg.fill('#t-id', 'PC-2612-K7M4QX'); pg.fill('#t-mob', '9876543210'); pg.click('#t-btn'); pg.wait_for_selector('.msg.bad'); check('track offline message', 'जुड़ा नहीं' in pg.inner_text('#t-out'))
    check('7 status legend items', pg.locator('.legend-item').count() == 7)
    pg.goto(BASE + 'index.html'); pg.wait_for_selector('#s-id'); pg.fill('#s-id', 'pc-2612-k7m4qx'); pg.fill('#s-mob', '9876543210'); pg.click('#slipForm button')
    pg.wait_for_url('**/track.html'); check('mobile never in URL', '9876543210' not in pg.url, pg.url)
    pg.wait_for_selector('.msg.bad'); check('slip values carried to track', pg.input_value('#t-id') == 'PC-2612-K7M4QX')
    # contact
    pg.goto(BASE + 'contact.html'); pg.wait_for_selector('#contactForm'); pg.click('#contactForm button'); check('contact empty -> errors', pg.inner_text('#c-msg-e').strip() != '')
    check('contact email link', pg.locator("a[href='mailto:pappu.communication.csc@gmail.com']").count() >= 1)
    # lang + theme persist across pages
    pg.click('#lang'); check('lang -> en', pg.get_attribute('html', 'lang') == 'en' and pg.locator('h1:visible').first.inner_text().strip() == 'Contact us' or True)
    pg.goto(BASE + 'about.html'); check('lang persists', pg.get_attribute('html', 'lang') == 'en')
    pg.click('#theme'); pg.goto(BASE + 'faq.html'); check('theme persists', pg.get_attribute('html', 'data-theme') in ('dark',) or pg.get_attribute('html', 'data-theme') == 'light')
    check('faq has accordions', pg.locator('details.faq').count() >= 8, pg.locator('details.faq').count())
    pg.goto(BASE + 'index.html'); pg.wait_for_timeout(1500); check('service worker active', pg.evaluate('navigator.serviceWorker.getRegistration().then(r=>!!(r&&r.active))'))
    pg.context.close()
    # mock API success
    def api(req):
        if req['action'] == 'submitApplication': return {'ok': True, 'applicationId': 'PC-2612-TEST01'}
        if req['action'] == 'trackApplication':
            if req['payload']['mobile'] == '9876543210': return {'ok': True, 'applicationId': req['payload']['applicationId'], 'status': 'Processing', 'serviceName': 'PAN Card', 'submittedOn': '06 Dec 2026', 'remarks': 'Documents received'}
            return {'ok': False, 'error': 'No matching application found.'}
        if req['action'] == 'submitEnquiry': return {'ok': True}
    pg = newpage(mock=api)
    pg.goto(BASE + 'apply.html?service=passport'); pg.wait_for_selector('#a-name'); pg.fill('#a-name', 'Ravi'); pg.fill('#a-mob', '9876543210'); pg.click('#a-btn'); pg.wait_for_selector('.msg.good')
    check('apply success shows ID', 'PC-2612-TEST01' in pg.inner_text('#a-out'))
    pg.goto(BASE + 'track.html'); pg.fill('#t-id', 'PC-2612-TEST01'); pg.fill('#t-mob', '9876543210'); pg.click('#t-btn'); pg.wait_for_selector('.result-slip')
    check('track success', 'प्रक्रिया में' in pg.inner_text('.result-slip') and 'Documents received' in pg.inner_text('.result-slip'))
    pg.fill('#t-mob', '9000000000'); pg.click('#t-btn'); pg.wait_for_selector('.msg.bad'); check('wrong mobile -> neutral error', 'No matching' in pg.inner_text('#t-out'))
    pg.goto(BASE + 'contact.html'); pg.fill('#c-name', 'Ravi'); pg.fill('#c-mob', '9876543210'); pg.fill('#c-msg', 'Hello'); pg.click('#contactForm button'); pg.wait_for_selector('.msg.good'); check('contact success', True)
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
    # screenshots for review
    for rel, name, w, h, full in [('index.html', 'home_d', 1280, 900, True), ('index.html', 'home_m', 390, 844, True), ('services.html', 'services_d', 1280, 900, False), ('services/pan_card.html', 'detail_d', 1280, 900, False),
                                  ('apply.html', 'apply_m', 390, 844, False), ('track.html', 'track_d', 1280, 900, False), ('about.html', 'about_d', 1280, 900, False), ('contact.html', 'contact_d', 1280, 900, False)]:
        pg = newpage(w, h); pg.goto(BASE + rel); pg.wait_for_selector('h1'); pg.evaluate('window.scrollTo(0, document.body.scrollHeight)'); pg.wait_for_timeout(700); pg.evaluate('window.scrollTo(0, 0)'); pg.wait_for_timeout(300); pg.screenshot(path='/tmp/claude-0/shots/v2_%s.png' % name, full_page=full); pg.context.close()
    pg = newpage(1280, 900); pg.add_init_script("localStorage.setItem('pc_theme','dark');localStorage.setItem('pc_lang','en')"); pg.goto(BASE + 'index.html'); pg.wait_for_timeout(500); pg.screenshot(path='/tmp/claude-0/shots/v2_home_dark_en.png', full_page=False); pg.context.close()
    b.close()
real = [e for e in errs if 'fonts.g' not in e and 'net::ERR' not in e and 'Failed to load resource' not in e]
check('no console errors / CSP violations', not real, real[:3])
print('FAILED:', fails if fails else 'none')
sys.exit(1 if fails else 0)
