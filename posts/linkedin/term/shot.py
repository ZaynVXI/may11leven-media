import asyncio,os
from playwright.async_api import async_playwright
H=os.path.dirname(os.path.abspath(__file__))
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(); pg=await b.new_page(viewport={'width':1080,'height':1350},device_scale_factor=1)
        await pg.goto('file://'+H+'/li.html'); await pg.wait_for_timeout(1200)
        for i in range(1,9): await pg.locator(f'#p{i}').screenshot(path=f'{H}/p{i}.png')
        await b.close()
asyncio.run(main())
