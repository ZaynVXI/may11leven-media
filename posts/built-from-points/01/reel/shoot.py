import asyncio,os,sys,json
from playwright.async_api import async_playwright
H=os.path.dirname(os.path.abspath(__file__));FPS=30;DUR=28.0
async def go(only=None):
    async with async_playwright() as p:
        b=await p.chromium.launch();pg=await b.new_page(viewport={'width':1080,'height':1920})
        await pg.goto(f'file://{H}/reel.html');await pg.wait_for_timeout(1200)
        info=await pg.evaluate('({farm:window.farmLen,road:window.ROAD})');json.dump(info,open(f'{H}/timing.json','w'))
        os.makedirs(f'{H}/frames',exist_ok=True)
        ts=only if only else [i/FPS for i in range(int(DUR*FPS))]
        for i,t in enumerate(ts):
            await pg.evaluate(f'render({t})')
            path=f'{H}/frames/{int(round(t*FPS)):04d}.png' if not only else f'{H}/test_{t:.1f}.png'
            await pg.screenshot(path=path)
            assert os.path.exists(path),path
        await b.close()
only=[float(x) for x in sys.argv[1:]] or None
asyncio.run(go(only))
