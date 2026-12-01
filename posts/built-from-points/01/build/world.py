import json,asyncio,os
M=json.load(open('mark.json'));sx,sy=M['station']
L='../../../../brand/fonts/library/'
C=dict(HILL='#173826',LEAF='#4E7A3A',UNRIPE='#A9C257',TURNING='#F0B93A',RIPE='#D7322B',DRIED='#561A22',MIST='#EEF1EA')
def mark(size,ink,st):
    return f'<svg width="{size}" height="{size}" viewBox="-0.6 -0.6 13.2 13.2"><path d="{M["d"]}" fill="none" stroke="{ink}" stroke-width="{M["SW"]}" stroke-linecap="round" stroke-linejoin="round"/><circle cx="{sx}" cy="{sy}" r=".86" fill="{st}"/></svg>'
css=f'''@font-face{{font-family:BG;src:url("{L}bricolagegrotesque/BricolageGrotesque[opsz,wdth,wght].ttf")}}@font-face{{font-family:DM;src:url({L}dmmono/DMMono-Regular.ttf)}}@font-face{{font-family:DM;font-weight:500;src:url({L}dmmono/DMMono-Medium.ttf)}}
*{{margin:0;padding:0;box-sizing:border-box}}body{{background:#555;-webkit-font-smoothing:antialiased}}
.s{{width:1080px;height:1350px;position:relative;overflow:hidden;margin-bottom:20px;font-family:BG}}
.lab{{font:400 18px DM;letter-spacing:.04em;text-transform:uppercase}}'''
sw=''.join(f'<div style="flex:1;background:{v};box-shadow:inset 0 0 0 1.5px rgba(23,56,38,.12);color:{"#fff" if k in ("HILL","LEAF","RIPE","DRIED") else C["HILL"]};padding:16px 14px;display:flex;flex-direction:column;justify-content:flex-end"><span class="lab" style="font-size:14px">{n}</span><span class="lab" style="font-size:13px;opacity:.7;margin-top:4px">{v}</span></div>' for (k,v),n in zip(C.items(),['Hill','Leaf','Unripe','Turning','Ripe','Dried','Mist']))
world=f'''<section class="s" id="w" style="background:{C['MIST']};color:{C['HILL']}">
<div class="lab" style="position:absolute;left:64px;top:60px;color:{C['LEAF']}">Same Day · brand world v2</div>
<div style="position:absolute;left:64px;top:120px;display:flex;align-items:center;gap:34px">{mark(220,C['HILL'],C['RIPE'])}
<div style="font-variation-settings:'wdth' 75,'wght' 700,'opsz' 96;font-size:150px;line-height:.86;letter-spacing:-.02em">Same<br>Day</div></div>
<div class="lab" style="position:absolute;left:64px;top:440px;color:{C['LEAF']}">Colour is the ripeness chart. Only red goes in.</div>
<div style="position:absolute;left:64px;right:64px;top:480px;height:240px;display:flex">{sw}</div>
<div class="lab" style="position:absolute;left:64px;top:770px;color:{C['LEAF']}">Type</div>
<div style="position:absolute;left:64px;top:810px;font-variation-settings:'wdth' 75,'wght' 700,'opsz' 96;font-size:96px;line-height:.9">Picked at dawn.</div>
<div style="position:absolute;left:64px;top:910px;font-variation-settings:'wdth' 100,'wght' 400,'opsz' 24;font-size:30px;line-height:1.35;max-width:820px">Bricolage Grotesque, condensed and heavy for the voice; set wide and light for reading.</div>
<div style="position:absolute;left:64px;top:1010px;font:400 26px DM;color:{C['LEAF']}">DM Mono · 6:40 AM · 42.5 KG · LOT 26-031</div>
<div style="position:absolute;left:64px;right:64px;bottom:64px;display:flex;gap:24px;align-items:center">
<div style="width:150px;height:150px;border-radius:34px;background:{C['HILL']};display:flex;align-items:center;justify-content:center">{mark(110,C['MIST'],C['RIPE'])}</div>
<div style="width:150px;height:150px;border-radius:34px;background:{C['RIPE']};display:flex;align-items:center;justify-content:center">{mark(110,C['MIST'],C['HILL'])}</div>
<div style="width:150px;height:150px;border-radius:34px;background:{C['TURNING']};display:flex;align-items:center;justify-content:center">{mark(110,C['HILL'],C['RIPE'])}</div>
<div class="lab" style="color:{C['LEAF']};margin-left:20px;line-height:1.6">No paper texture.<br>No dashed rules.<br>Real hills, real colour.</div></div></section>'''
sample=f'''<section class="s" id="x" style="background:{C['HILL']}">
<img src="../img/hill_road.jpg" style="position:absolute;left:-560px;top:0;height:1350px">
<div style="position:absolute;inset:0;background:linear-gradient(180deg,rgba(23,56,38,0) 45%,rgba(23,56,38,.85) 100%)"></div>
<div style="position:absolute;left:64px;top:60px;display:flex;align-items:center;gap:14px">{mark(56,C['HILL'],C['RIPE'])}<span class="lab" style="color:{C['HILL']}">Same Day</span></div>
<div style="position:absolute;left:64px;right:64px;bottom:250px;font-size:104px;color:{C['MIST']};font-variation-settings:'wdth' 75,'wght' 700,'opsz' 96;line-height:.88">Picked at dawn.<br>Washed the same day.</div>
<div style="position:absolute;left:64px;right:64px;bottom:64px;display:grid;grid-template-columns:repeat(3,1fr);gap:12px">
<div style="background:{C['MIST']};border-radius:18px;padding:20px 22px;color:{C['HILL']}"><div class="lab" style="font-size:14px;color:{C['LEAF']}">Picked</div><div style="font:500 40px DM;margin-top:8px">6:40 AM</div><div class="lab" style="font-size:13px;color:{C['LEAF']};margin-top:4px">Farm 01</div></div>
<div style="background:{C['MIST']};border-radius:18px;padding:20px 22px;color:{C['HILL']}"><div class="lab" style="font-size:14px;color:{C['LEAF']}">At station</div><div style="font:500 40px DM;margin-top:8px">9:30 AM</div><div class="lab" style="font-size:13px;color:{C['LEAF']};margin-top:4px">Planned same day</div></div>
<div style="background:{C['RIPE']};border-radius:18px;padding:20px 22px;color:{C['MIST']}"><div class="lab" style="font-size:14px;opacity:.8">Ripe</div><div style="font:500 40px DM;margin-top:8px">98.8%</div><div class="lab" style="font-size:13px;opacity:.8;margin-top:4px">Floaters 1.2%</div></div></div></section>'''
open('world.html','w').write(f'<!doctype html><html><head><meta charset="utf-8"><style>{css}</style></head><body>{world}{sample}</body></html>')
from playwright.async_api import async_playwright
async def go():
    async with async_playwright() as p:
        b=await p.chromium.launch();pg=await b.new_page(viewport={'width':1080,'height':1350},device_scale_factor=1)
        await pg.goto('file://'+os.path.abspath('world.html'));await pg.wait_for_timeout(900)
        for i in ['w','x']: await (await pg.query_selector('#'+i)).screenshot(path=f'world_{i}.png')
        await b.close()
asyncio.run(go())
from PIL import Image
a=Image.open('world_w.png').convert('RGB');b=Image.open('world_x.png').convert('RGB')
S=Image.new('RGB',(2180,1350),'#555');S.paste(a,(0,0));S.paste(b,(1100,0));S.resize((1308,810)).save('/tmp/world.jpg',quality=88)
