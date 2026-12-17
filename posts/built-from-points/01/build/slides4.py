import json,asyncio,os
M=json.load(open('mark.json'));sx,sy=M['station']
L='../../../../brand/fonts/library/';F='../../../../brand/fonts/'
HILL='#13241A';LEAF='#7D857E';UNRIPE='#9AA39B';TURN='#E3E6E1';RIPE='#D7322B';DRIED='#561A22';MIST='#EEF0EC';WASH='#F4E1DB';BLUSH='#EBC6BD';CHERRY='#B8262B'
def mark(size,ink=HILL,st=RIPE):
    return f'<svg width="{size}" height="{size}" viewBox="-0.6 -0.6 13.2 13.2"><path d="{M["d"]}" fill="none" stroke="{ink}" stroke-width="{M["SW"]}" stroke-linecap="round" stroke-linejoin="round"/><circle cx="{sx}" cy="{sy}" r=".86" fill="{st}"/></svg>'
OFF=[(-1.0,-.6),(-.1,-.62),(-.4,1.0),(-.1,-.55),(.55,.12),(-.6,.95)]
def sheet(size,ink,grid_op,road=False,full=False,label=True,hole=None,st=None):
    g=''.join(f'<line x1="{i}" y1="0" x2="{i}" y2="12"/><line x1="0" y1="{i}" x2="12" y2="{i}"/>' for i in range(13))
    o=f'<svg width="{size}" height="{size}" viewBox="-0.8 -0.8 13.6 13.6"><g stroke="{ink}" stroke-opacity="{grid_op}" stroke-width=".02">{g}</g>'
    if full: o+=f'<path d="{M["d"]}" fill="none" stroke="{ink}" stroke-width="{M["SW"]}" stroke-linecap="round"/>'
    elif road: o+=f'<path d="{M["d"]}" fill="none" stroke="{ink}" stroke-width=".07" stroke-linecap="round"/>'
    for (x,y,lab),(dx,dy) in zip(M['farms'],OFF):
        o+=f'<circle cx="{x}" cy="{y}" r="{.22 if full else .26}" fill="{(hole or MIST) if full else ink}"/>'
        if label and not full: o+=f'<text x="{x+dx}" y="{y+dy}" font-family="DM" font-size=".36" fill="{ink}">{lab}</text>'
    o+=f'<circle cx="{sx}" cy="{sy}" r="{.86 if full else .5}" fill="{st or RIPE}"/>'
    if label and not full: o+=f'<text x="{sx-.6}" y="{sy+1.08}" font-family="DM" font-size=".36" fill="{ink}">STATION</text>'
    return o+'</svg>'
css=f'''@font-face{{font-family:BG;src:url("{L}bricolagegrotesque/BricolageGrotesque[opsz,wdth,wght].ttf")}}@font-face{{font-family:DM;src:url({L}dmmono/DMMono-Regular.ttf)}}@font-face{{font-family:DM;font-weight:500;src:url({L}dmmono/DMMono-Medium.ttf)}}
@font-face{{font-family:IT;font-weight:500;src:url({F}InterTight-Medium.ttf)}}@font-face{{font-family:PM;src:url({F}PlexMono.ttf)}}
*{{margin:0;padding:0;box-sizing:border-box}}body{{background:#555;-webkit-font-smoothing:antialiased}}
.s{{width:1080px;height:1350px;position:relative;overflow:hidden;margin-bottom:20px;font-family:BG}}
.lab{{font:400 18px DM;letter-spacing:.04em;text-transform:uppercase}}
.d{{font-family:BG;font-variation-settings:'wdth' 75,'wght' 700,'opsz' 96;line-height:.9;letter-spacing:-.01em}}
.r{{font-variation-settings:'wdth' 100,'wght' 400,'opsz' 24;font-size:30px;line-height:1.36}}
.hdr{{position:absolute;left:64px;right:64px;top:58px;display:flex;justify-content:space-between;align-items:center}}'''
def HDR(c,r,st=RIPE): return f'<div class="hdr"><div style="display:flex;align-items:center;gap:12px">{mark(44,c,st)}<span class="lab" style="color:{c}">Same Day · concept</span></div><span class="lab" style="color:{c}">{r}</span></div>'
S=[]
S.append(f'''<section class="s" id="s2" style="background:{HILL}">
<img src="../img/hill_terraces.jpg" style="position:absolute;left:-420px;top:0;height:1350px" alt="">
<div style="position:absolute;inset:0;background:linear-gradient(180deg,rgba(23,56,38,.55) 0%,rgba(23,56,38,0) 30%,rgba(23,56,38,0) 45%,rgba(23,56,38,.92) 100%)"></div>
{HDR(MIST,'The problem',RIPE)}
<div class="d" style="position:absolute;left:64px;right:64px;bottom:420px;font-size:116px;color:{MIST}">Their cherry can't wait<br>until tomorrow.</div>
<div class="r" style="position:absolute;left:64px;width:820px;bottom:300px;color:{MIST};opacity:.9">Coffee cherry is perishable. Farmers carry it to the washing station the day it's picked.</div>
<div style="position:absolute;left:64px;right:64px;bottom:64px;display:grid;grid-template-columns:1.25fr 1fr;gap:12px">
<div style="background:{MIST};border-radius:20px;padding:22px 24px;color:{HILL}"><div class="lab" style="font-size:14px;color:{LEAF}">Coffee farmers in Rwanda</div><div style="font:500 52px DM;margin-top:6px">355,000+</div><div class="lab" style="font-size:13px;color:{LEAF};margin-top:2px">NAEB Census 2015</div></div>
<div style="background:{HILL};border-radius:20px;padding:22px 24px;color:{MIST}"><div class="lab" style="font-size:14px;opacity:.7">Washing stations</div><div style="font:500 52px DM;margin-top:6px">1 → 245</div><div class="lab" style="font-size:13px;opacity:.85;margin-top:2px">2002 to 2015 · NAEB</div></div></div></section>''')
S.append(f'''<section class="s" id="s3" style="background:{WASH}">{HDR(HILL,'01 · The points')}
<div style="position:absolute;left:90px;top:140px">{sheet(900,HILL,.12)}</div>
<div class="d" style="position:absolute;left:64px;top:1070px;font-size:104px;color:{HILL}">Every point is a farm.</div>
<div class="r" style="position:absolute;left:64px;top:1180px;color:{LEAF}">Each one labelled with the time its cherry left. Times are illustrative.</div></section>''')
S.append(f'''<section class="s" id="s4" style="background:{HILL}">{HDR(MIST,'02 · The road')}
<div style="position:absolute;left:90px;top:140px">{sheet(900,MIST,.12,road=True)}</div>
<div class="d" style="position:absolute;left:64px;top:1070px;font-size:104px;color:{MIST}">One road down the hill.</div>
<div class="r" style="position:absolute;left:64px;top:1180px;color:{UNRIPE}">It switches back through every farm to the station.</div></section>''')
S.append(f'''<section class="s" id="s5" style="background:{CHERRY}">{HDR(MIST,'03 · The mark',HILL)}
<div style="position:absolute;left:90px;top:140px">{sheet(900,MIST,.14,full=True,label=False,hole=CHERRY,st=HILL)}</div>
<div class="d" style="position:absolute;left:64px;top:1070px;font-size:104px;color:{MIST}">The road becomes the S.</div>
<div class="r" style="position:absolute;left:64px;top:1180px;color:{MIST};opacity:.88">The station sits apart, a full stop. Same Day.</div></section>''')
row=lambda k,v:f'<div style="display:flex;justify-content:space-between"><span>{k}</span><span>{v}</span></div>'
receipt=f'''<div style="width:300px;background:#FFFFFF;border-radius:6px;padding:26px 24px 28px;font:400 15px/1.8 DM;color:{HILL}">
<div style="display:flex;align-items:center;gap:10px;margin-bottom:14px">{mark(38)}<span class="d" style="font-size:30px">Same Day</span></div>
<div style="height:2px;background:{HILL};opacity:.12;margin-bottom:10px"></div>{row('FARM 04','RIDGE ROAD')}{row('CHERRY IN','9:30 AM')}{row('WEIGHT','42.5 KG')}{row('RIPE','98.8%')}
<div style="margin-top:12px;background:{HILL};color:{MIST};border-radius:4px;padding:6px 10px;display:flex;justify-content:space-between"><span>STATUS</span><span>SAME DAY <span style="color:{RIPE}">●</span></span></div></div>'''
tag=f'''<div style="width:240px;height:350px;background:{HILL};border-radius:12px;position:relative;color:{MIST};padding:30px 26px">
<div style="position:absolute;left:50%;top:22px;width:22px;height:22px;margin-left:-11px;border-radius:50%;background:{MIST}"></div>
<div style="margin-top:40px">{mark(84,MIST,HILL)}</div><div class="d" style="font-size:44px;margin-top:16px">Same Day</div>
<div style="font:400 14px/1.7 DM;margin-top:10px;opacity:.85">LOT 26-031<br>FULLY WASHED<br>60 KG · GREEN</div></div>'''
cup=f'''<div style="width:230px;height:290px;position:relative"><div style="position:absolute;left:-6px;right:-6px;top:-16px;height:16px;border-radius:6px 6px 2px 2px;background:{MIST}"></div><div style="position:absolute;inset:0;clip-path:polygon(4% 0,96% 0,88% 100%,12% 100%);background:linear-gradient(90deg,#0B160F 0%,{HILL} 40%,#1F3328 55%,#0B160F 100%);display:flex;flex-direction:column;align-items:center;justify-content:center">{mark(96,MIST,RIPE)}<div class="d" style="font-size:32px;color:{MIST};margin-top:10px">Same Day</div></div></div>'''
icon=f'''<div style="width:180px;height:180px;border-radius:42px;background:{HILL};display:flex;align-items:center;justify-content:center">{mark(128,MIST,RIPE)}</div>'''
cell=lambda c,bg,l,lc:f'<div style="position:relative;display:flex;align-items:center;justify-content:center;background:{bg};border-radius:0">{c}<div class="lab" style="position:absolute;left:22px;top:20px;font-size:14px;color:{lc}">{l}</div></div>'
S.append(f'''<section class="s" id="s6" style="background:{MIST}">{HDR(HILL,'04 · The system')}
<div style="position:absolute;left:64px;right:64px;top:140px;height:900px;display:grid;grid-template-columns:1fr 1fr;grid-template-rows:1fr 1fr;gap:0">
{cell(receipt,BLUSH,'Cherry receipt',LEAF)}{cell(tag,WASH,'Sack tag',LEAF)}{cell(cup,WASH,'Cup',LEAF)}{cell(icon,BLUSH,'App icon',LEAF)}</div>
<div class="d" style="position:absolute;left:64px;top:1080px;font-size:104px;color:{HILL}">One mark, every hand-off.</div>
<div class="r" style="position:absolute;left:64px;top:1190px;color:{LEAF}">Concept applications.</div></section>''')
S.append(f'''<section class="s" id="s7" style="background:#141213;color:#ECEAE4;font-family:IT">
<div style="position:absolute;left:72px;right:72px;top:64px;display:flex;justify-content:space-between;font:400 19px PM;letter-spacing:.08em;text-transform:uppercase;color:rgba(236,234,228,.5)"><span>Built from points · 01</span><span>Brand identity</span></div>
<div style="position:absolute;left:72px;right:72px;top:230px;font:500 92px/1.02 IT;letter-spacing:-.035em">What does your logo know about your business?</div>
<div style="position:absolute;left:72px;width:860px;top:600px;font:400 32px/1.42 IT;color:rgba(236,234,228,.75)">Same Day's mark started from a fact: cherry reaches the station the same day. We measure first, then draw.</div>
<div style="position:absolute;left:72px;right:72px;top:880px;padding-top:24px;border-top:1.5px solid rgba(236,234,228,.16);font:400 19px/1.7 PM;letter-spacing:.05em;color:rgba(236,234,228,.6)">BRAND IDENTITY · WEBSITES · APPS · PACKAGING AND 3D<br>AI AUTOMATION · AI AGENTS · SOCIAL AND CONTENT</div>
<div style="position:absolute;left:72px;bottom:150px;font:500 34px IT"><span style="color:#FF4A1C">Comment 11</span> for a free first look at your brand.</div>
<img src="../../../../brand/figma/may11leven-logo-white.svg" style="position:absolute;left:72px;bottom:62px;width:190px" alt=""></section>''')
open('slides4.html','w').write(f'<!doctype html><html lang="en"><head><meta charset="utf-8"><style>{css}</style></head><body>{"".join(S)}</body></html>')
from playwright.async_api import async_playwright
async def go():
    async with async_playwright() as p:
        b=await p.chromium.launch();pg=await b.new_page(viewport={'width':1080,'height':1350},device_scale_factor=2)
        await pg.goto('file://'+os.path.abspath('slides4.html'));await pg.wait_for_timeout(1000)
        for i in range(2,8): await (await pg.query_selector(f'#s{i}')).screenshot(path=f'v4_s{i}.png')
        await b.close()
asyncio.run(go())
from PIL import Image
ims=[Image.open(f'v4_s{i}.png').convert('RGB').resize((432,540)) for i in range(2,8)]
C=Image.new('RGB',(3*442,2*550),'#555')
for i,im in enumerate(ims):C.paste(im,((i%3)*442,(i//3)*550))
C.save('/tmp/v2c.jpg',quality=88)
