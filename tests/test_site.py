import json, sys
from playwright.sync_api import sync_playwright
BASE="http://127.0.0.1:8765/index.html"
API="https://script.google.com/macros/s/TEST/exec"
fails=[]; errs=[]
def check(name, cond, extra=""):
    print(("PASS " if cond else "FAIL ")+name+(" "+str(extra) if extra and not cond else ""))
    if not cond: fails.append(name)
with sync_playwright() as p:
    b=p.chromium.launch(executable_path="/usr/bin/google-chrome",args=["--no-sandbox"])
    def newpage(w=1280,h=900,api=False,mockapi=None):
        ctx=b.new_context(viewport={"width":w,"height":h})
        pg=ctx.new_page()
        pg.on("console", lambda m: errs.append(m.text) if m.type=="error" else None)
        pg.on("pageerror", lambda e: errs.append("PAGEERR "+str(e)))
        pg.route("**/fonts.g*/**", lambda r: r.abort())
        if api:
            pg.route("**/js/config.js", lambda r: r.fulfill(content_type="text/javascript", body="window.PC_CONFIG={business:{name:'Pappu Communication',phone:'6201742826',email:'pappu.communication.csc@gmail.com',whatsapp:'916201742826'},apiUrl:'%s'};"%API))
            pg.route(API, lambda r: r.fulfill(content_type="application/json", headers={"access-control-allow-origin":"*"}, body=json.dumps(mockapi(json.loads(r.request.post_data)))))
        return pg
    pg=newpage()
    pg.goto(BASE); pg.wait_for_selector("h1")
    check("home h1 hindi", "कौन-सी" in pg.inner_text("h1"))
    check("home 8 common tiles", pg.locator("#view .tiles .tile").count()==8, pg.locator("#view .tiles .tile").count())
    # search from home
    pg.fill("#q","pan"); pg.press("#q","Enter"); pg.wait_for_selector(".chips")
    check("search routes to services", "services" in pg.url and pg.locator(".tile").count()==1, pg.locator(".tile").count())
    pg.fill("#q","zzzz"); check("empty state", pg.locator(".empty.on").count()==1)
    pg.fill("#q",""); n=pg.locator(".tile").count(); check("32 published tiles", n==32, n)
    pg.click(".chip >> nth=1"); check("category filter narrows", 0<pg.locator(".tile").count()<32)
    # service detail
    pg.goto(BASE+"#/service/pan_card"); pg.wait_for_selector("h1")
    check("detail name", "पैन कार्ड" in pg.inner_text("h1"))
    check("detail shows 'soon' for null docs", pg.locator(".fact p", has_text="जल्द").count()>=4)
    check("detail fee asks counter", "काउंटर" in pg.inner_text(".facts"))
    check("detail wa link", "wa.me/916201742826" in pg.get_attribute(".btn-wa","href"))
    pg.goto(BASE+"#/service/unclear_thing"); pg.wait_for_selector("h1"); check("unknown service -> not found", "नहीं मिला" in pg.inner_text("h1"))
    pg.goto(BASE+"#/service/pcc"); pg.wait_for_selector("h1"); check("unpublished (unclear) service hidden", "नहीं मिला" in pg.inner_text("h1"))
    # apply, offline
    pg.goto(BASE+"#/apply/pan_card"); pg.wait_for_selector("#f1")
    check("apply preselects service", pg.input_value("#f3")=="pan_card")
    pg.click("form.form button[type=submit]")
    pg.fill("#f1","A"); pg.fill("#f2","12345"); pg.select_option("#f3","")
    pg.click("form.form button[type=submit]")
    check("apply shows 3 errors", sum(1 for i in ("f1-e","f2-e","f3-e") if pg.inner_text("#"+i).strip())==3)
    pg.fill("#f1","Ravi Kumar"); pg.fill("#f2","9876543210"); pg.select_option("#f3","pan_card"); pg.fill("#f4","test <b>x</b>")
    pg.click("form.form button[type=submit]"); pg.wait_for_selector(".msg.bad")
    check("offline message", "जुड़ा नहीं" in pg.inner_text(".msg.bad"))
    href=pg.get_attribute(".btn-wa","href")
    check("whatsapp prefilled", href.startswith("https://wa.me/916201742826?text=") and "Ravi%20Kumar" in href and "9876543210" in href, href)
    # track offline
    pg.goto(BASE+"#/track"); pg.wait_for_selector("#appid")
    pg.fill("#appid","PC-2612-K7M4QX"); pg.fill("#mob","123"); pg.click("form.form button[type=submit]")
    check("track mobile error", pg.inner_text("#mob-e").strip()!="")
    pg.fill("#mob","9876543210"); pg.click("form.form button[type=submit]"); pg.wait_for_selector(".msg.bad")
    check("track offline msg", "जुड़ा नहीं" in pg.inner_text(".msg.bad"))
    # home slip -> track, mobile not in URL
    pg.goto(BASE+"#/"); pg.wait_for_selector("#mob"); pg.fill("#appid","pc-2612-k7m4qx"); pg.fill("#mob","9876543210"); pg.click(".slip button")
    pg.wait_for_selector(".msg.bad"); check("mobile never in URL", "9876543210" not in pg.url and "track" in pg.url, pg.url)
    # faq/contact
    pg.goto(BASE+"#/faq"); pg.wait_for_selector("details.faq"); check("faq 6", pg.locator("details.faq").count()==6)
    pg.goto(BASE+"#/contact"); pg.wait_for_selector(".contact-list")
    check("contact email link", pg.locator("a[href='mailto:pappu.communication.csc@gmail.com']").count()>=1)
    check("only official email anywhere", "@" not in pg.inner_text("body").replace("pappu.communication.csc@gmail.com",""))
    # language + theme
    pg.click("#lang"); check("lang en", pg.get_attribute("html","lang")=="en" and "Contact us" in pg.inner_text("h1"))
    pg.click("#theme"); check("theme toggles", pg.get_attribute("html","data-theme") in ("dark","light"))
    # sw
    pg.goto(BASE); pg.wait_for_selector("h1"); pg.wait_for_timeout(1200)
    check("service worker active", pg.evaluate("navigator.serviceWorker.getRegistration().then(r=>!!(r&&r.active))"))
    pg.context.close()
    # mock API success paths
    def api(req):
        if req["action"]=="submitApplication":
            return {"ok":True,"applicationId":"PC-2612-TEST01"}
        if req["action"]=="trackApplication":
            if req["payload"]["mobile"]=="9876543210": return {"ok":True,"applicationId":req["payload"]["applicationId"],"status":"Processing","serviceName":"PAN Card","submittedOn":"06 Dec 2026","remarks":"Documents received"}
            return {"ok":False,"error":"No matching application found."}
    pg=newpage(api=True,mockapi=api)
    pg.goto(BASE+"#/apply/pan_card"); pg.wait_for_selector("#f1")
    pg.fill("#f1","Ravi Kumar"); pg.fill("#f2","9876543210"); pg.click("form.form button[type=submit]"); pg.wait_for_selector(".msg.good")
    check("apply success shows ID", "PC-2612-TEST01" in pg.inner_text(".msg.good"))
    pg.goto(BASE+"#/track"); pg.wait_for_selector("#appid"); pg.fill("#appid","PC-2612-TEST01"); pg.fill("#mob","9876543210"); pg.click("form.form button[type=submit]"); pg.wait_for_selector(".result-slip")
    check("track success", "प्रक्रिया में" in pg.inner_text(".result-slip") and "Documents received" in pg.inner_text(".result-slip"))
    pg.fill("#mob","9000000000"); pg.click("form.form button[type=submit]"); pg.wait_for_selector(".msg.bad")
    check("track wrong mobile neutral error", "No matching" in pg.inner_text(".msg.bad"))
    pg.context.close()
    # mobile overflow on every route + screenshots
    for route,name in [("#/","home"),("#/services","services"),("#/service/pan_card","detail"),("#/apply","apply"),("#/track","track"),("#/faq","faq"),("#/contact","contact")]:
        pg=newpage(390,844); pg.goto(BASE+route); pg.wait_for_selector("h1"); pg.wait_for_timeout(200)
        sw=pg.evaluate("document.documentElement.scrollWidth"); check("no h-scroll "+name, sw<=390, sw)
        pg.screenshot(path=f"/tmp/claude-0/shots/site_m_{name}.png", full_page=(name in ("home",)))
        pg.context.close()
    pg=newpage(1280,900); pg.goto(BASE); pg.wait_for_selector("h1"); pg.wait_for_timeout(300); pg.screenshot(path="/tmp/claude-0/shots/site_d_home.png", full_page=True); pg.context.close()
    b.close()
real=[e for e in errs if "fonts.g" not in e and "ERR_FAILED" not in e and "net::ERR" not in e]
print("console errors:", real)
print("FAILED:", fails if fails else "none")
