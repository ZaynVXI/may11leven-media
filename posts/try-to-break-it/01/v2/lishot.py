import asyncio,os
from playwright.async_api import async_playwright
H=os.path.dirname(os.path.abspath(__file__))
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(); pg=await b.new_page(viewport={'width':1080,'height':1350},device_scale_factor=2)
        await pg.goto(f'file://{H}/li.html'); await pg.wait_for_timeout(900)
        for i in ['l2','l7','l8']:
            await (await pg.query_selector(f'#{i}')).screenshot(path=f'{H}/{i}.png')
        await b.close()
asyncio.run(main())
