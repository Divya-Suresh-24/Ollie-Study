import asyncio, re, sys
from playwright.async_api import async_playwright
BASE = "http://localhost:8765/"
async def go():
    async with async_playwright() as p:
        b = await p.chromium.launch(); pg = await b.new_page(viewport={"width": 1280, "height": 800})
        await pg.route(re.compile(r"script\.google(usercontent)?\.com|fonts\.(googleapis|gstatic)\.com"), lambda r: r.abort())
        await pg.goto(BASE + "?debug=1&group=4&reset=1"); await pg.wait_for_timeout(300)
        for q in ["age18", "enrolled"]: await pg.check(f"input[name={q}][value=yes]", force=True)
        await pg.check("input[name=repeat][value=no]", force=True)
        await pg.click("#go"); await pg.click("#agree")
        await pg.check("input[name=in1][value='6']", force=True); await pg.check("input[name=in2][value='5']", force=True); await pg.click("#go")
        await pg.fill("#nick", "Tester"); await pg.click("#start"); await pg.wait_for_timeout(200)
        # Connor's situation: all 10 lessons done, 36 wall-clock minutes since Lesson 1, time-up reached, then page reloaded
        await pg.evaluate("""(()=>{const s=window.__pelan.state(); for(const n in s.lessons){s.lessons[n].done=true;} s.tourDone=true; s.clockStart=Date.now()-36*60000; s.timeUp=true; s.warned=true;})()""")
        await pg.goto(BASE + "?debug=1&group=4"); await pg.wait_for_timeout(2500)
        txt = await pg.inner_text("#app")
        print("ON TIME-UP SCREEN" if "That's time" in txt else "STUCK ON: " + txt[:200].replace("\n"," | "))
        await pg.screenshot(path="tests/timeup_resume.png")
        if "That's time" in txt:
            await pg.click("#go"); await pg.wait_for_timeout(500)
            print("after Continue:", (await pg.inner_text("#app"))[:120].replace("\n"," | "))
        await b.close()
asyncio.run(go())
