import json,asyncio,os
M=json.load(open('mark.json'))
PAR='#EFE8DA'; SOIL='#2B211B'; CH='#B3262E'; MUT='#8A7D6E'
F='../../../../brand/fonts/'
def mark_svg(size,ink=SOIL,station=CH,bg=None,pad=0):
    s=size/12
    bgr=f'<rect width="{size}" height="{size}" fill="{bg}"/>' if bg else ''
    sx,sy=M['station']
    return f'''<svg width="{size}" height="{size}" viewBox="-0.6 -0.6 13.2 13.2">{bgr}<path d="{M['d']}" fill="none" stroke="{ink}" stroke-width="{M['SW']}" stroke-linecap="round" stroke-linejoin="round"/><circle cx="{sx}" cy="{sy}" r=".86" fill="{station}"/></svg>'''
def construction(size=900):
    s=size/12
    grid=''.join(f'<line x1="{i}" y1="0" x2="{i}" y2="12" />' for i in range(13))+''.join(f'<line x1="0" y1="{i}" x2="12" y2="{i}" />' for i in range(13))
    farms=''
    off=[(-1.0,-.6),(-.1,-.62),(-.4,1.0),(-.1,-.55),(.55,.12),(-.6,.95)]
    for (x,y,lab),(dx,dy) in zip(M['farms'],off):
        farms+=f'<circle cx="{x}" cy="{y}" r=".32" fill="{PAR}" stroke="{SOIL}" stroke-width=".09"/>'
        farms+=f'<text x="{x+dx}" y="{y+dy}" font-family="PM" font-size=".36" fill="{SOIL}">{lab}</text>'
    sx,sy=M['station']
    return f'''<svg width="{size}" height="{size}" viewBox="-0.5 -0.5 13 13">
<g stroke="{SOIL}" stroke-opacity=".14" stroke-width=".02">{grid}</g>
<path d="{M['d']}" fill="none" stroke="{SOIL}" stroke-opacity=".9" stroke-width=".06" stroke-dasharray=".18 .14"/>
{farms}
<circle cx="{sx}" cy="{sy}" r=".5" fill="{CH}"/>
<text x="{sx-0.6}" y="{sy+1.05}" font-family="PM" font-size=".36" fill="{CH}">STATION</text></svg>'''
html=f'''<!doctype html><html><head><meta charset="utf-8"><style>
@font-face{{font-family:PM;src:url({F}PlexMono.ttf)}}@font-face{{font-family:IT;font-weight:500;src:url({F}InterTight-Medium.ttf)}}
body{{margin:0;background:{PAR}}} .row{{display:flex;gap:60px;align-items:flex-end;padding:60px}}
.cap{{font:400 14px PM;letter-spacing:.08em;color:{MUT};margin-top:12px;text-transform:uppercase}}
.wm{{font:500 120px/1 IT;letter-spacing:-.03em;color:{SOIL}}}
</style></head><body>
<div class="row"><div>{construction(900)}<div class="cap">Construction · 12 × 12 grid</div></div>
<div>{mark_svg(420)}<div class="cap">Mark</div></div></div>
<div class="row" style="padding-top:0">
<div>{mark_svg(128)}<div class="cap">128 px</div></div><div>{mark_svg(48)}<div class="cap">48</div></div><div>{mark_svg(16)}<div class="cap">16</div></div>
<div>{mark_svg(128,ink=PAR,bg=SOIL)}<div class="cap">Reversed</div></div>
<div style="display:flex;align-items:center;gap:28px">{mark_svg(120)}<span class="wm">Same Day</span></div></div>
</body></html>'''
open('draft.html','w').write(html)
from playwright.async_api import async_playwright
async def go():
    async with async_playwright() as p:
        b=await p.chromium.launch();pg=await b.new_page(viewport={'width':1500,'height':1300},device_scale_factor=1)
        await pg.goto('file://'+os.path.abspath('draft.html'));await pg.wait_for_timeout(500)
        await pg.screenshot(path='draft.png',full_page=True);await b.close()
asyncio.run(go())
