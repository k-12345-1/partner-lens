from playwright.sync_api import sync_playwright
U="http://127.0.0.1:8765/index.html"
with sync_playwright() as p:
    b=p.chromium.launch(executable_path="/usr/bin/google-chrome",args=["--no-sandbox"]);errs=[]
    c=b.new_context(viewport={"width":1280,"height":850});g=c.new_page();g.on("pageerror",lambda e:errs.append(str(e)))
    T=lambda s:g.eval_on_selector_all(s,"e=>e.map(x=>x.innerText.replace(/\\n+/g,' | '))")
    g.goto(U,wait_until="domcontentloaded");g.wait_for_timeout(500)
    print(T("#five strong"),T("#pre div"));g.screenshot(path="/tmp/o.png")
    g.click("a.cta");g.wait_for_timeout(200);print("ws shown",g.is_visible("#vw"),g.is_visible("#vo"))
    print("\n".join(T(".it")));g.screenshot(path="/tmp/w0.png",full_page=True)
    g.click('[data-go="Sample EHR company"]');print("toast",T("#toast"));print(T(".big"));g.click("[data-undo]");print("undo",T(".big"))
    g.locator(".it [data-s]").first.click();print("added next",T(".big"),T("#toast"))
    g.click('[data-wt="1"]');print(T(".col h3"));g.screenshot(path="/tmp/w1.png")
    g.click('[data-m="MGMA"][data-i="1"]');g.wait_for_timeout(300);print("blocked",g.is_visible("#d"),T("#toast"));[g.check(f"#dc [data-ck='{i}']") for i in range(3)];g.keyboard.press("Escape");g.click('[data-m="MGMA"][data-i="1"]');print(T(".col h3"));g.click('[data-m="MGMA"][data-i="-1"]');print("back",T(".col h3"))
    g.click('.pc [data-o="MGMA"]');g.evaluate("document.querySelectorAll('#dc details').forEach(d=>d.open=true)");g.fill("#cnt2","call Tuesday");g.select_option("#cow","Channel lead");g.click('[data-mm="2"]');print("m3",T("#msg")[0][:60],"| note:",g.input_value("#cnt2"),"| owner:",g.input_value("#cow"));g.screenshot(path="/tmp/w1d.png");g.keyboard.press("Escape")
    g.click('[data-wt="2"]');g.screenshot(path="/tmp/w2.png");g.fill("#nmt","Test deck");g.click('[data-form=mat] button');print("mats",g.locator(".mt").count())
    g.click('[data-wt="3"]');g.screenshot(path="/tmp/w3.png");g.fill("#net","Spring event");g.click('[data-form=ev] button');print("evs",g.locator(".ev").count());g.locator(".ck input:not(:checked)").first.click()
    g.click("[data-add]");g.fill("#an","<b>Acme</b> Health");g.fill("#aw","Fast growing");g.fill("#ae","you opened three clinics.");g.screenshot(path="/tmp/add.png");g.click('[data-form=new] button');g.wait_for_timeout(100);g.evaluate("document.querySelectorAll('#dc details').forEach(d=>d.open=true)");print("new",T("#dn"),T("#msg"));g.keyboard.press("Escape")
    g.click("[data-add]");g.fill("#an","mgma");g.fill("#aw","x");g.click('[data-form=new] button');print("dup",T("#er"));g.keyboard.press("Escape")
    g.click('[data-wt="4"]');print(T(".big"),T("tbody tr"));print(T("#wk")[0]);g.screenshot(path="/tmp/w4.png",full_page=True)
    g.reload(wait_until="domcontentloaded");g.wait_for_timeout(300);print("persist",g.evaluate("Object.keys(JSON.parse(localStorage['partner-lens-work']).cards).length"),g.is_visible("#vw"))
    g.click("[data-clr]");print("cleared",T(".big"),T("tbody tr"));g.click('.nav a[href="#prospects"]');g.wait_for_timeout(700);print("overview",g.is_visible("#vo"),g.locator(".chip",has_text="Acme").count())
    for w in(390,720):
        m=b.new_context(viewport={"width":w,"height":850}).new_page();m.on("pageerror",lambda e:errs.append(str(e)));m.goto(U+"#workspace",wait_until="domcontentloaded");m.wait_for_timeout(300)
        for i in range(5):
            m.click(f'[data-wt="{i}"]');print(w,i,m.evaluate("document.documentElement.scrollWidth"),end=" ");m.screenshot(path=f"/tmp/m{w}_{i}.png",full_page=True)
    print("\nerrors",errs);b.close()
