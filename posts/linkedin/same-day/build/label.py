"""Print file for page 3: the roaster label as a printed sheet (square, same size as d3 to d5)."""
import os, asyncio
SRC = '../../../built-from-points/01/build/'
code = open(SRC + 'slides3.py').read().split('S=[]')[0].replace("open('mark.json')", "open('" + SRC + "mark.json')")
exec(code)
DOT = f'<span style="width:34px;height:34px;border-radius:50%;background:{RIPE};display:inline-block"></span>'
row = lambda k, v, hi=False: f'<div style="display:flex;justify-content:space-between;align-items:center;padding:40px 0;border-top:3px solid rgba(19,36,26,.28)"><span>{k}</span><span style="display:flex;align-items:center;gap:28px">{DOT if hi else ""}{v}</span></div>'
rows = row('Origin', 'Rwanda') + row('Region', 'Western Province') + row('Washing station', 'Ridge Road', True) + row('Process', 'Fully washed') + row('Variety', 'Red Bourbon') + row('Notes', 'Plum · Black tea')
body = f'''<section id="label" style="width:1700px;height:1700px;background:{MIST};position:relative">
<div style="position:absolute;left:210px;right:210px;top:250px;font:400 50px DM;color:{HILL};text-transform:uppercase;letter-spacing:.04em">
<div class="d" style="font-size:150px;text-transform:none;letter-spacing:0;margin-bottom:60px">Single origin</div>{rows}</div>
<div style="position:absolute;left:210px;bottom:170px;font:400 34px DM;color:{HILL};opacity:.62;text-transform:uppercase;letter-spacing:.05em">made up for this concept</div></section>'''
open('label.html', 'w').write(f'<!doctype html><html><head><meta charset="utf-8"><style>{css}</style></head><body style="margin:0">{body}</body></html>')
from playwright.async_api import async_playwright
async def go():
    async with async_playwright() as p:
        b = await p.chromium.launch(); pg = await b.new_page(viewport={'width': 1700, 'height': 1700})
        await pg.goto('file://' + os.path.abspath('label.html')); await pg.wait_for_timeout(800)
        await (await pg.query_selector('#label')).screenshot(path='d_label.png'); await b.close()
asyncio.run(go()); print('ok')
