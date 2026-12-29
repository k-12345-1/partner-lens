from playwright.sync_api import sync_playwright
U="http://127.0.0.1:8765/index.html"
with sync_playwright() as p:
    b=p.chromium.launch(executable_path="/usr/bin/google-chrome",args=["--no-sandbox"]);errs=[]
    for w in(1465,1024,390):
        g=b.new_context(viewport={"width":w,"height":900}).new_page();g.on("pageerror",lambda e:errs.append(str(e)));g.goto(U+"#investors");g.wait_for_timeout(1500)
        print(w,"overflow",g.evaluate("document.documentElement.scrollWidth"),"rows",g.locator(".ir").count());g.screenshot(path=f"/tmp/i{w}.png",full_page=True)
    g=b.new_context(viewport={"width":1465,"height":900},permissions=["clipboard-read","clipboard-write"]).new_page();g.on("pageerror",lambda e:errs.append(str(e)));g.goto(U+"#investors");g.wait_for_timeout(900)
    g.locator(".ir summary").first.click();g.locator(".ir .btn").first.click();g.wait_for_timeout(300);print(g.evaluate("navigator.clipboard.readText()"))
    g.locator(".ir [data-o]").nth(2).click();g.wait_for_timeout(500);print("opens",g.inner_text("#dn"),"|",g.inner_text("#dc .cs").replace("\n"," / "));g.click("[data-x]")
    g.evaluate("scrollTo(0,0)");g.locator(".ir .fld").first.select_option("1");g.wait_for_timeout(400);print("gate",g.inner_text("#toast"),"| still",g.locator(".ir .fld").first.input_value())
    [g.locator(".ir").first.locator(f"[data-ck='{i}']").check() for i in range(3)];g.locator(".ir .fld").first.select_option("2");g.wait_for_timeout(300);print("set",g.inner_text("#toast"),g.locator(".ir").first.locator("details").get_attribute("open") is not None);g.screenshot(path="/tmp/ivopen.png")
    g.goto(U+"#workspace");g.wait_for_timeout(400);g.click("[data-wt='1']");g.wait_for_timeout(300);print("tracker",g.locator(".tk").count(),g.locator(".tk").first.inner_text().split("\n")[:3]);g.screenshot(path="/tmp/trk.png",full_page=True)
    g.locator(".tk select").nth(3).select_option("1");g.wait_for_timeout(500);print("gate from workspace",g.evaluate("location.hash"),g.evaluate("document.activeElement.closest('[data-cn]')?.dataset.cn"))
    g.goto(U+"#workspace");g.wait_for_timeout(400);g.click("[data-wt='1']");g.locator(".tk select").nth(6).select_option("1");print("vendor",g.inner_text("#toast"))
    g.click("[data-wt='4']");g.wait_for_timeout(1300);print("score",g.locator(".big").all_inner_texts());g.screenshot(path="/tmp/score.png",full_page=True)
    g.goto(U+"#p-eclat-health-and-advantum-health");g.wait_for_timeout(500);print("eclat",g.locator("#msg").count(),g.inner_text("#dc .v"));g.screenshot(path="/tmp/eclat.png");g.click("[data-x]")
    g.goto(U+"#brief");g.wait_for_timeout(700);print("memo",g.inner_text("#sheet h1"),g.locator("#sheet section").count());g.screenshot(path="/tmp/memo.png",full_page=True);g.pdf(path="/tmp/memo.pdf",format="Letter",prefer_css_page_size=True)
    g.select_option("#bsel","MGMA");g.wait_for_timeout(400);print("mgma",g.inner_text("#sheet h1"));g.pdf(path="/tmp/b.pdf",format="Letter",prefer_css_page_size=True)
    g.goto(U+"#workspace");g.wait_for_timeout(500);g.click("[data-wt='3']");g.wait_for_timeout(500);print("event rows",g.evaluate("getComputedStyle(document.querySelector('.ev .ck')).borderLeftWidth"))
    g.goto(U);g.reload();g.wait_for_timeout(1500);g.screenshot(path="/tmp/home.png")
    print("top five",g.locator("#five strong").all_inner_texts(),g.locator("#chs button").all_inner_texts());print("errors",errs);b.close()
