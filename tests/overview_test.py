from playwright.sync_api import sync_playwright
with sync_playwright() as p:
    b=p.chromium.launch(executable_path="/usr/bin/google-chrome",args=["--no-sandbox"]);errs=[]
    g=b.new_page(viewport={"width":1280,"height":800});g.on("pageerror",lambda e:errs.append(str(e)))
    g.goto("http://127.0.0.1:8765/index.html",wait_until="domcontentloaded");g.wait_for_timeout(800)
    t=lambda s:g.eval_on_selector_all(s,"e=>e.map(x=>x.innerText.replace(/\\n+/g,' | '))")
    print(t("#five li"),t("#nums button"),t("#fil button"))
    g.screenshot(path="/tmp/a.png");g.screenshot(path="/tmp/full.png",full_page=True)
    g.click('.nav a[href="#prospects"]');print("rows",g.locator(".row").count());g.click('[data-f=caution]');print("caution",g.locator(".row").count());g.click('[data-f=all]')
    g.fill("#q","psychiatry");print("search",t(".row .open"));g.fill("#q","")
    g.select_option("#chan","pe");print("pe",g.locator(".row").count());g.select_option("#chan","all")
    g.evaluate("location.hash='#method'");g.wait_for_timeout(300);r0=t("#rank .rk");g.eval_on_selector("#wa","e=>{e.value=0;e.dispatchEvent(new Event('input',{bubbles:true}))}");print("slider changed",r0!=t("#rank .rk"));g.click("#reset");print("reset ok",r0==t("#rank .rk"))
    g.click('.nav a[href="#playbook"]');g.click('[data-b="5"]');print(t("#pp blockquote"))
    g.click(".logo");g.locator("#five button").first.click();g.wait_for_timeout(200);g.screenshot(path="/tmp/d.png");g.keyboard.press("Escape");print("closed",not g.evaluate("document.getElementById('d').open"))
    for w in(390,720):
        m=b.new_page(viewport={"width":w,"height":850});m.goto("http://127.0.0.1:8765/index.html",wait_until="domcontentloaded");m.wait_for_timeout(500)
        print(w,m.evaluate("[document.documentElement.scrollWidth,innerWidth]"));m.screenshot(path=f"/tmp/m{w}.png",full_page=True)
    print("errors",errs);b.close()
