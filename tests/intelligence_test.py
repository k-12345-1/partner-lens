from playwright.sync_api import sync_playwright
import csv, io, os
U="http://127.0.0.1:8765/index.html"
with sync_playwright() as p:
    b=p.chromium.launch(executable_path=os.getenv("CHROME_BIN","/usr/bin/chromium"),args=["--no-sandbox"])
    c=b.new_context(viewport={"width":1280,"height":900},permissions=["clipboard-read","clipboard-write"],accept_downloads=True)
    g=c.new_page(); errs=[]; g.on("pageerror",lambda e:errs.append(str(e)))
    g.goto(U);g.locator("#scan").get_by_text("Last scan",exact=False).wait_for()
    assert g.locator("#intel-brief article").count()==3
    assert g.locator("#intel-targets div").count()==4
    g.locator("#copy-strategy").click();assert "DECISION NEEDED" in g.evaluate("navigator.clipboard.readText()")
    g.locator('#intel-brief [data-o="Revelstoke Capital Partners"]').click()
    assert g.locator("#dc").get_by_text("Andrew Thoma",exact=False).count()
    assert g.locator('[data-intel="packet"]').is_disabled()
    g.locator("#crm-disposition").select_option("new")
    for k in ["duplicate","owner","risk"]:g.locator('[data-hf="'+k+'"]').check()
    assert g.locator('[data-intel="packet"]').is_enabled()
    with g.expect_download() as d:g.locator('[data-intel="packet"]').click()
    rows=list(csv.DictReader(io.StringIO(open(d.value.path(),encoding="utf-8").read())))
    assert rows[0]["Public contact"]=="Andrew Thoma" and rows[0]["CRM disposition"].startswith("New account")
    g.keyboard.press("Escape");g.reload();g.locator('#intel-brief [data-o="Revelstoke Capital Partners"]').click()
    assert g.locator('[data-intel="packet"]').is_enabled()
    g.locator("#crm-disposition").select_option("hold");assert g.locator('[data-intel="packet"]').is_disabled()
    g.keyboard.press("Escape");g.locator('#grid [data-o="ECLAT Health and Advantum Health"]').click()
    assert g.locator("#dc .dh .v").inner_text()=="Caution"
    assert g.locator("#dc").get_by_text("Hold standard outreach",exact=False).count()
    g.keyboard.press("Escape")
    with g.expect_download() as d:g.locator("#csv").click()
    assert "Unreviewed research" in open(d.value.path()).read()
    g.goto(U+"#brief");assert g.locator("#sheet h1").inner_text().startswith("Candid Health × MGMA")
    m=b.new_page(viewport={"width":390,"height":844});m.on("pageerror",lambda e:errs.append(str(e)));m.goto(U);m.locator("#intel-brief article").first.wait_for()
    assert m.evaluate("document.documentElement.scrollWidth<=innerWidth")
    assert not errs,errs
    g.close();b.close();print("Intelligence workflow: all assertions passed")
