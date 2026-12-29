from playwright.sync_api import sync_playwright
U="http://127.0.0.1:8765/index.html"
with sync_playwright() as p:
    b=p.chromium.launch(executable_path="/usr/bin/google-chrome",args=["--no-sandbox"]);errs=[]
    for w,h in((1465,780),(1920,1080),(1024,768),(390,844)):
        g=b.new_context(viewport={"width":w,"height":h}).new_page();g.on("pageerror",lambda e:errs.append(str(e)));g.goto(U,wait_until="domcontentloaded");g.wait_for_timeout(2300)
        print(w,"overflow",g.evaluate("document.documentElement.scrollWidth"),"h1",g.evaluate("(()=>{const e=document.querySelector('h1'),r=document.createRange();r.selectNodeContents(e);const q=r.getBoundingClientRect();return [Math.round(q.left),Math.round(q.right),Math.round(q.height)]})()"));g.screenshot(path=f"/tmp/l{w}.png")
        if w in(1465,390):
            for i,x in enumerate(["#signals","#map","#prospects","#pipeline","#playbook","#method"]):
                g.evaluate("x=>document.querySelector(x).scrollIntoView({behavior:'instant'})",x);g.wait_for_timeout(1400);g.screenshot(path=f"/tmp/s{w}_{i}.png")
                if w==1465: print(x,"nav light",g.evaluate("document.querySelector('.nav').classList.contains('lt')"),"seen",g.evaluate("x=>document.querySelector(x+' .in').classList.contains('seen')",x))
    g=b.new_context(viewport={"width":1465,"height":780}).new_page();g.on("pageerror",lambda e:errs.append(str(e)));g.goto(U,wait_until="domcontentloaded");g.wait_for_timeout(700);n=[g.inner_text("#spot h3")]
    g.mouse.move(5,5)
    for _ in range(2): g.wait_for_timeout(7000);n.append(g.inner_text("#spot h3"))
    print("rotates",n);g.hover(".stage");g.wait_for_timeout(8000);print("holds on hover",g.inner_text("#spot h3"));g.mouse.move(5,5);g.click("#mo");a=g.inner_text("#spot h3");g.mouse.move(5,5);g.evaluate("document.activeElement.blur()");g.wait_for_timeout(8000);print("paused",a==g.inner_text("#spot h3"),g.inner_text("#mo"),g.evaluate("document.getAnimations().filter(a=>a.playState==='running').length"));g.reload();g.wait_for_timeout(500);print("remembered",g.inner_text("#mo"))
    c=b.new_context(viewport={"width":1465,"height":780},reduced_motion="reduce");g=c.new_page();g.goto(U);g.wait_for_timeout(600);print("reduced",g.evaluate("document.getAnimations().length"),g.is_hidden("#mo"),g.evaluate("getComputedStyle(document.querySelector('.rv')).opacity"))
    print("errors",errs);b.close()
