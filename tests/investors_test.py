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
    g.goto(U+"#brief");g.wait_for_timeout(700);print("memo",g.inner_text("#sheet h1"),g.locator("#sheet section").count());g.screenshot(path="/tmp/memo.png",full_page=True);g.pdf(path="/tmp/memo.pdf",format="Letter",prefer_css_page_size=True)
    g.select_option("#bsel","MGMA");g.wait_for_timeout(400);print("mgma",g.inner_text("#sheet h1"));g.pdf(path="/tmp/b.pdf",format="Letter",prefer_css_page_size=True)
    g.goto(U+"#workspace");g.wait_for_timeout(500);g.click("[data-wt='3']");g.wait_for_timeout(500);print("event rows",g.evaluate("getComputedStyle(document.querySelector('.ev .ck')).borderLeftWidth"))
    g.goto(U);g.reload();g.wait_for_timeout(1500);g.screenshot(path="/tmp/home.png")
    print("top five",g.locator("#five strong").all_inner_texts(),g.locator("#chs button").all_inner_texts());print("errors",errs);b.close()
