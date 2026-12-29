from playwright.sync_api import sync_playwright
U="http://127.0.0.1:8765/index.html"
with sync_playwright() as p:
    b=p.chromium.launch(executable_path="/usr/bin/google-chrome",args=["--no-sandbox"]);errs=[]
    for w,h in((1465,780),(1920,1080),(1024,768),(390,844)):
        g=b.new_context(viewport={"width":w,"height":h}).new_page();g.on("pageerror",lambda e:errs.append(str(e)));g.goto(U,wait_until="domcontentloaded");g.wait_for_timeout(2300)
        print(w,"overflow",g.evaluate("document.documentElement.scrollWidth"),"h1",g.evaluate("(()=>{const e=document.querySelector('h1'),r=document.createRange();r.selectNodeContents(e);const q=r.getBoundingClientRect();return [Math.round(q.left),Math.round(q.right),Math.round(q.height)]})()"));g.screenshot(path=f"/tmp/l{w}.png")
        if w in(1465,390):
            for i,x in enumerate(["#signals","#map","#prospects","#playbook","#method"]):
                g.evaluate("x=>{location.hash=x}",x);g.wait_for_timeout(1400);g.screenshot(path=f"/tmp/s{w}_{i}.png")
                if w==1465: print(x,"nav light",g.evaluate("document.querySelector('.nav').classList.contains('lt')"),"seen",g.evaluate("x=>document.querySelector(x+' .in').classList.contains('seen')",x))
    g=b.new_context(viewport={"width":1465,"height":780}).new_page();g.on("pageerror",lambda e:errs.append(str(e)));g.goto(U,wait_until="domcontentloaded");g.wait_for_timeout(700);n=[g.inner_text("#spot h3")]
    g.mouse.move(5,5)
    for _ in range(5): g.wait_for_timeout(7000);n.append(g.inner_text("#spot h3"))
    print("rotates",n);g.hover("#spot");g.wait_for_timeout(8000);print("holds on hover",g.inner_text("#spot h3"));print("no pause button",g.locator("#mo").count()==0)
    for i,k in enumerate(["ehr","rcm","pe","adv"]):
        g.click(f'#chs [data-ch="{k}"]');g.mouse.move(5,5);print(k,g.inner_text("#spot h3"),"| path",g.evaluate("[...document.querySelectorAll('#nl path')].map(x=>x.getAttribute('class'))").index("on")==i,"| chip",g.inner_text("#chs .on").replace("\n"," "));g.wait_for_timeout(900);g.screenshot(path=f"/tmp/c_{k}.png")
    x=g.inner_text("#spot h3");g.wait_for_timeout(7000);print("stays put",x==g.inner_text("#spot h3"));g.wait_for_timeout(5500);print("resumes with focus still on the button",x,"->",g.inner_text("#spot h3"))
    g.evaluate("location.hash='#p-tebra'");g.wait_for_timeout(600);g.click("#dm summary");g.wait_for_timeout(300);print(g.inner_text("#dc .crm small"))
    for i in range(3): g.check(f"#dc [data-ck='{i}']")
    print(g.inner_text("#dc .crm small"));g.screenshot(path="/tmp/ck.png");g.reload();g.wait_for_timeout(700);g.click("#dm summary");print("saved",g.inner_text("#dc .crm small"));g.goto(U);g.wait_for_timeout(500)
    H=open("index.html").read().replace("\nlet cur=\"\";","\nwindow.T={M:()=>P.filter(p=>!p.g&&!p.z).map(p=>[p.n,msgs(p)]),E:()=>P.filter(p=>p.c==='ehr').sort(by).map(p=>[p.n,ver(p),score(p),risk(p),tm(p,today())])};\nlet cur=\"\";")
    g.route("**/index.html",lambda r:r.fulfill(body=H,content_type="text/html"));g.goto(U);g.wait_for_timeout(900);print(g.evaluate("T.E()"))
    M=g.evaluate("T.M()") #p=>!p.g&&!p.z).map(p=>[p.n,msgs(p)])")
    print("msgs",len(M),"bad",[m[0] for m in M if any(("\u2014" in t or ";" in t or "undefined" in t) for t in m[1])])
    print("\n=====\n".join(m[0]+"\n"+m[1][0] for m in M))
    c=b.new_context(viewport={"width":1465,"height":780},reduced_motion="reduce");g=c.new_page();g.goto(U);g.wait_for_timeout(600);print("reduced",g.evaluate("document.getAnimations().length"),g.evaluate("getComputedStyle(document.querySelector('.rv')).opacity"))
    print("errors",errs);b.close()
