from playwright.sync_api import sync_playwright
import json
U="http://127.0.0.1:8765/index.html"
with sync_playwright() as p:
    b=p.chromium.launch(executable_path="/usr/bin/google-chrome",args=["--no-sandbox"]);errs=[]
    c=b.new_context(viewport={"width":1280,"height":900},permissions=["clipboard-read","clipboard-write"],accept_downloads=True);g=c.new_page();g.on("pageerror",lambda e:errs.append(str(e)))
    T=lambda s:g.eval_on_selector_all(s,"e=>e.map(x=>x.innerText.replace(/\\n+/g,' | '))")
    g.goto(U,wait_until="domcontentloaded");g.wait_for_timeout(600);print(T("#five button"),T("#nums b"));g.screenshot(path="/tmp/t0.png")
    g.click('.nav a[href="#prospects"]');print(len(T(".row")));g.click("#ra");print("all",len(T(".row")));g.select_option("#rsk","High");print("high risk",T(".row .open"));g.select_option("#rsk","")
    
    g.click(".logo");g.click('#five button >> nth=0');print(T("#dc section"),T("#dc summary"));g.screenshot(path="/tmp/dr.png");g.evaluate("document.querySelectorAll('#dc details').forEach(d=>d.open=true)");g.locator("#who").scroll_into_view_if_needed();g.screenshot(path="/tmp/t1.png")
    g.click("[data-lk]");g.wait_for_timeout(100);L=g.evaluate("navigator.clipboard.readText()");print(L)
    g.fill("#cpn","Test Person");g.fill("#cpt","Director");g.fill("#cpu","https://example.com/x");g.click("[data-form=ppl] button");print("ppl",g.locator(".ct").count());g.click(".ct [data-pd]");print("ppl",g.locator(".ct").count())
    g.click('[data-ce="1"]');g.fill("#dfms","New milestone <b>");g.click("[data-form=case] button");print(T(".cs dd")[3])
    g.click("[data-br]");g.wait_for_timeout(200);print("brief",g.is_visible("#vb"),T("#sheet h1"));g.screenshot(path="/tmp/t2.png",full_page=True);g.pdf(path="/tmp/brief.pdf",format="Letter",prefer_css_page_size=True)
    g.select_option("#bsel","Enhanced Healthcare Partners");g.screenshot(path="/tmp/t3.png",full_page=True);print("gen",T("#sheet")[0][:300]);print("opts",T("#bsel option"))
    q=c.new_page();q.goto(L,wait_until="domcontentloaded");q.wait_for_timeout(500);print("deep link",q.inner_text("#dn"));q.close()
    q=c.new_page();q.goto(U+"#p-plutus-health",wait_until="domcontentloaded");q.wait_for_timeout(700);print("deep link json",q.inner_text("#dn"));q.close()
    g.goto(U+"#workspace");g.wait_for_timeout(400);g.click('[data-wt="5"]');g.fill("#tm0","Jordan");g.click("[data-form=team] button");g.screenshot(path="/tmp/t4.png")
    with g.expect_download() as d: g.click("[data-sv]")
    d.value.save_as("/tmp/ws.json");w=json.load(open("/tmp/ws.json"));print("file",w["team"],list(w["deal"]))
    g.click('[data-wt="0"]');print("owner",T(".it small")[4:6])
    w["team"]={"Associate":"Loaded"};json.dump(w,open("/tmp/ws2.json","w"));open("/tmp/bad.json","w").write("{}")
    g.click('[data-wt="5"]');g.set_input_files("#lf","/tmp/bad.json");g.wait_for_timeout(200);print(T("#lfe"));g.set_input_files("#lf","/tmp/ws2.json");g.wait_for_timeout(300);print("loaded",g.input_value("#tm0"));g.click("[data-undo]");print("undone",g.input_value("#tm0"))
    g.click('.nav a[href="#prospects"]');g.wait_for_timeout(300)
    with g.expect_download() as d: g.click("#csv")
    d.value.save_as("/tmp/x.csv");print(open("/tmp/x.csv").read()[:700])
    g.goto(U);g.wait_for_timeout(500);g.click(".hero [data-tr]")
    for i in range(4):
        g.wait_for_timeout(350);print("tour",T("#tour b"),g.is_visible("#d"),g.evaluate("location.hash"));g.screenshot(path=f"/tmp/tour{i}.png");g.click("#tour .go")
    print("ended",g.is_hidden("#tour"))
    g.goto(U);g.wait_for_timeout(300);g.click(".hero [data-tr]");g.keyboard.press("Escape");g.wait_for_timeout(200);print("esc: tour visible",g.is_visible("#tour"));g.click('#tour .go');g.wait_for_timeout(200);print(T("#tour b"))
    m=b.new_context(viewport={"width":390,"height":844}).new_page();m.on("pageerror",lambda e:errs.append(str(e)));m.goto(U,wait_until="domcontentloaded");m.wait_for_timeout(500);print("m",m.evaluate("document.documentElement.scrollWidth"));m.screenshot(path="/tmp/n0.png");pass
    m.click(".hero [data-tr]");m.wait_for_timeout(300);m.screenshot(path="/tmp/n2.png");m.click('[data-tr="-1"]');m.keyboard.press("Escape")
    for h in("#brief","#prospects","#signals","#playbook","#method","#about","#map","#workspace"):
        m.goto(U+h);m.wait_for_timeout(400);print(h,m.evaluate("document.documentElement.scrollWidth"));m.screenshot(path=f"/tmp/n{h[1:]}.png")
    m.click('[data-wt="5"]');print("team",m.evaluate("document.documentElement.scrollWidth"))
    print("errors",errs);b.close()
