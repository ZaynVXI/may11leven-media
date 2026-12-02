# ink masks for the stamp: road (green ink) and station dot (red ink), white on black, 2048 px
import json,asyncio,os
M=json.load(open('mark.json'));sx,sy=M['station']
def svg(road,dot):
    p=f'<path d="{M["d"]}" fill="none" stroke="#fff" stroke-width="{M["SW"]}" stroke-linecap="round" stroke-linejoin="round"/>' if road else ''
    c=f'<circle cx="{sx}" cy="{sy}" r=".86" fill="#fff"/>' if dot else ''
    return f'<svg xmlns="http://www.w3.org/2000/svg" width="2048" height="2048" viewBox="-0.6 -0.6 13.2 13.2"><rect x="-1" y="-1" width="15" height="15" fill="#000"/>{p}{c}</svg>'
from playwright.async_api import async_playwright
async def go():
    async with async_playwright() as pw:
        b=await pw.chromium.launch();pg=await b.new_page(viewport={'width':2048,'height':2048})
        for n,r,d in [('ink_road',1,0),('ink_dot',0,1)]:
            await pg.set_content(f'<html><body style="margin:0;background:#000">{svg(r,d)}</body></html>');await pg.screenshot(path=f'{n}.png')
        await b.close()
asyncio.run(go())
