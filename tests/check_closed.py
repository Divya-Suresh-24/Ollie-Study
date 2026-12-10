import asyncio
from playwright.async_api import async_playwright
async def go():
    async with async_playwright() as p:
        b = await p.chromium.launch(); pg = await b.new_page(viewport={"width": 1280, "height": 800})
        sent = []
        pg.on("request", lambda r: sent.append(r.url) if "script.google" in r.url else None)
        errs = []; pg.on("pageerror", lambda e: errs.append(str(e)))
        # returning participant with an old saved session still gets the closed screen
        await pg.goto("http://localhost:8765/"); await pg.wait_for_timeout(300)
        await pg.evaluate("localStorage.setItem('pelan_state_pelan-v5-pilot', JSON.stringify({v:5,sid:'x',studyId:'pelan-v5-pilot',group:4}))")
        await pg.reload(); await pg.wait_for_timeout(500)
        await pg.screenshot(path="tests/closed.png")
        print("closed screen:", "time's up" in (await pg.inner_text("#app")))
        await pg.click("#look"); await pg.wait_for_timeout(800)
        print("hub:", "Study versions" in (await pg.inner_text("#app")))
        await pg.click('.pv-card[data-g="4"]'); await pg.wait_for_timeout(500)
        print("v4 opened:", await pg.evaluate("location.hash"))
        await pg.reload(); await pg.wait_for_timeout(300)
        await pg.goto("http://localhost:8765/"); await pg.wait_for_timeout(500)
        print("back to plain link -> closed:", "time's up" in (await pg.inner_text("#app")))
        print("requests to Google:", sent, "errors:", errs)
        await b.close()
asyncio.run(go())
