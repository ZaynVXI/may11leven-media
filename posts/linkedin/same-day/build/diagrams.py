"""Render the three v3 construction diagrams as square print files for the Blender sheets."""
import os, asyncio
SRC = '../../../built-from-points/01/build/'
code = open(SRC + 'slides3.py').read().split('S=[]')[0].replace("open('mark.json')", "open('" + SRC + "mark.json')")
exec(code)
D = {
 'd3': (MIST, sheet(1500, HILL, .14)),
 'd4': (HILL, sheet(1500, MIST, .14, road=True)),
 'd5': (MIST, sheet(1500, HILL, .12, full=True, label=False)),
}
body = ''.join(f'<section id="{k}" style="width:1700px;height:1700px;background:{bg};display:flex;align-items:center;justify-content:center">{svg}</section>' for k, (bg, svg) in D.items())
open('diagrams.html', 'w').write(f'<!doctype html><html><head><meta charset="utf-8"><style>{css}</style></head><body style="margin:0">{body}</body></html>')
from playwright.async_api import async_playwright
async def go():
    async with async_playwright() as p:
        b = await p.chromium.launch(); pg = await b.new_page(viewport={'width': 1700, 'height': 1700})
        await pg.goto('file://' + os.path.abspath('diagrams.html')); await pg.wait_for_timeout(800)
        for k in D: await (await pg.query_selector('#' + k)).screenshot(path=f'{k}.png')
        await b.close()
asyncio.run(go()); print('ok')
