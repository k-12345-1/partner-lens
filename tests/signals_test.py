import os
from playwright.sync_api import sync_playwright
U="http://127.0.0.1:8765/index.html"
with sync_playwright() as p:
    b=p.chromium.launch(executable_path=os.getenv("CHROME_BIN","/usr/bin/google-chrome"),args=["--no-sandbox"]);errs=[]
    c=b.new_context(viewport={"width":1280,"height":900},permissions=["clipboard-read","clipboard-write"])
    c.add_init_script("window.claude={use:async n=>({save:async(...a)=>{window.__dl=a},download:async(...a)=>{window.__dl=a},downloadFile:async(...a)=>{window.__dl=a}})}")
    g=c.new_page();g.on("pageerror",lambda e:errs.append(str(e)));g.goto(U,wait_until="domcontentloaded");g.wait_for_timeout(700)
    T=lambda s:g.eval_on_selector_all(s,"e=>e.map(x=>x.innerText.replace(/\\n+/g,' | '))")
    print(T("#five button"));print(T("#nums button"));print(T("#scan"));print(T(".si")[:4]);print(T(".tr"));print(T(".hot div"))
    print("moves",T(".row small .mvv")[:12],T(".row .n")[:8])
    for t in ("2027-01-20","2027-04-28"):
        cx=b.new_context(viewport={"width":1280,"height":900});f=cx.new_page();f.clock.install(time=t+"T12:00:00");f.goto(U,wait_until="domcontentloaded");f.wait_for_timeout(300);f.clock.run_for(500);f.wait_for_timeout(300)
        print(t,f.eval_on_selector_all("#five button","e=>e.map(x=>x.innerText.replace(/\\s+/g,' ').slice(0,34))"),f.eval_on_selector_all("#nums b","e=>e.map(x=>x.innerText)"))
    g.locator("#signals").screenshot(path="/tmp/s1.png");g.click("#sm");print("all rows",g.locator(".si").count())
    g.locator('#sl [data-o="ECLAT Health and Advantum Health"]').first.click();print(T("#dc section h3"));assert g.get_by_text("Hold standard outreach", exact=False).count();g.keyboard.press("Escape");g.locator('#five [data-o="MGMA"]').click();g.click('[data-cp="msg"]');g.wait_for_timeout(200);print("clip:",g.evaluate("navigator.clipboard.readText()")[:80]);g.keyboard.press("Escape")
    if g.is_visible("#csv"):
        g.click("#csv");g.wait_for_timeout(300);print("csv",str(g.evaluate("JSON.stringify(window.__dl)"))[:420])
    g.goto(U+"#workspace");g.wait_for_timeout(500);g.screenshot(path="/tmp/w0.png")
    m=b.new_context(viewport={"width":390,"height":850}).new_page();m.on("pageerror",lambda e:errs.append(str(e)));m.goto(U,wait_until="domcontentloaded");m.wait_for_timeout(600);print("mobile",m.evaluate("document.documentElement.scrollWidth"));m.locator("#signals").screenshot(path="/tmp/s2.png")
    x=b.new_page();x.route("**/signals.json",lambda r:r.abort());x.goto(U,wait_until="domcontentloaded");x.wait_for_timeout(500);print("no file:",x.inner_text("#scan"),x.locator("#five li").count())
    print("errors",errs);b.close()

