import json,asyncio,os
M=json.load(open('mark.json'))
PAR='#EFE8DA';PAR2='#E6DDCB';SOIL='#2B211B';CH='#B3262E';MUT='#86796A'
F='../../../../brand/fonts/'
sx,sy=M['station']
def mark(size,ink=SOIL,st=CH):
    return f'<svg width="{size}" height="{size}" viewBox="-0.6 -0.6 13.2 13.2"><path d="{M["d"]}" fill="none" stroke="{ink}" stroke-width="{M["SW"]}" stroke-linecap="round" stroke-linejoin="round"/><circle cx="{sx}" cy="{sy}" r=".86" fill="{st}"/></svg>'
OFF=[(-1.0,-.6),(-.1,-.62),(-.4,1.0),(-.1,-.55),(.55,.12),(-.6,.95)]
def sheet(size,road='none',show_mark=False):
    g=''.join(f'<line x1="{i}" y1="0" x2="{i}" y2="12"/><line x1="0" y1="{i}" x2="12" y2="{i}"/>' for i in range(13))
    out=f'<svg width="{size}" height="{size}" viewBox="-0.8 -0.8 13.6 13.6"><g stroke="{SOIL}" stroke-opacity=".13" stroke-width=".018">{g}</g>'
    if show_mark: out+=f'<path d="{M["d"]}" fill="none" stroke="{SOIL}" stroke-width="{M["SW"]}" stroke-linecap="round" stroke-opacity=".92"/>'
    if road=='dash': out+=f'<path d="{M["d"]}" fill="none" stroke="{SOIL}" stroke-width=".055" stroke-dasharray=".16 .13"/>'
    for (x,y,lab),(dx,dy) in zip(M['farms'],OFF):
        fill=PAR if not show_mark else PAR
        out+=f'<circle cx="{x}" cy="{y}" r=".3" fill="{fill}" stroke="{SOIL}" stroke-width=".085"/>'
        if not show_mark: out+=f'<text x="{x+dx}" y="{y+dy}" font-family="PM" font-size=".34" fill="{SOIL}">{lab}</text>'
    out+=f'<circle cx="{sx}" cy="{sy}" r="{.86 if show_mark else .48}" fill="{CH}"/>'
    if not show_mark: out+=f'<text x="{sx-.6}" y="{sy+1.05}" font-family="PM" font-size=".34" fill="{CH}">STATION</text>'
    return out+'</svg>'
css=f'''@font-face{{font-family:IT;font-weight:400;src:url({F}InterTight-Regular.ttf)}}@font-face{{font-family:IT;font-weight:500;src:url({F}InterTight-Medium.ttf)}}@font-face{{font-family:IT;font-weight:300;src:url({F}InterTight-Light.ttf)}}@font-face{{font-family:PM;src:url({F}PlexMono.ttf)}}
*{{margin:0;padding:0;box-sizing:border-box}}body{{background:#777;-webkit-font-smoothing:antialiased}}
.s{{width:1080px;height:1350px;position:relative;overflow:hidden;background:{PAR};color:{SOIL};font-family:IT;margin-bottom:20px}}
.top{{position:absolute;left:72px;right:72px;top:64px;display:flex;justify-content:space-between;font:400 19px PM;letter-spacing:.08em;text-transform:uppercase;color:{MUT}}}
.h{{position:absolute;left:72px;right:72px;font:500 72px/1.02 IT;letter-spacing:-.035em}}
.p{{position:absolute;left:72px;font:400 29px/1.42 IT;color:#4E4338;max-width:820px}}
.src{{position:absolute;left:72px;right:72px;bottom:56px;padding-top:18px;border-top:1.5px solid rgba(43,33,27,.16);display:flex;justify-content:space-between;font:400 16px PM;letter-spacing:.06em;color:{MUT};text-transform:uppercase}}
.grain::after{{content:"";position:absolute;inset:0;pointer-events:none;opacity:.07;background-image:url("data:image/svg+xml;utf8,<svg xmlns='http://www.w3.org/2000/svg' width='180' height='180'><filter id='n'><feTurbulence type='fractalNoise' baseFrequency='.9' numOctaves='2' stitchTiles='stitch'/></filter><rect width='100%' height='100%' filter='url(%23n)' opacity='.55'/></svg>")}}
'''
TOP=lambda r:f'<div class="top"><span>Same Day · concept</span><span>{r}</span></div>'
SRC=lambda l,r='Built from points · 01':f'<div class="src"><span>{l}</span><span>{r}</span></div>'
s=[]
# 2 problem: proof card
s.append(f'''<section class="s grain" id="s2">{TOP('The problem')}
<div style="position:absolute;left:72px;top:190px;font:400 19px PM;letter-spacing:.08em;color:{MUT}">↳ COFFEE FARMERS IN RWANDA</div>
<div style="position:absolute;left:62px;top:220px;font:300 300px/1 IT;letter-spacing:-.06em">355,000</div>
<div style="position:absolute;left:72px;top:540px;font:400 19px PM;letter-spacing:.08em;color:{MUT}">MOSTLY SMALLHOLDERS · NAEB CENSUS 2015</div>
<div class="h" style="top:720px">Their cherry can't wait<br>until tomorrow.</div>
<div class="p" style="top:910px">Coffee cherry is perishable. Farmers carry it to the washing station the day it's picked.</div>
{SRC('Sources: NAEB Census 2015 · MSU Food Security Policy')}</section>''')
# 3 points
s.append(f'''<section class="s grain" id="s3">{TOP('01 · The points')}
<div style="position:absolute;left:90px;top:150px">{sheet(900)}</div>
<div class="h" style="top:1080px">Every point is a farm.</div>
<div class="p" style="top:1166px">Labelled with the time its cherry left.</div>
{SRC('Times are illustrative · concept')}</section>''')
# 4 routes
s.append(f'''<section class="s grain" id="s4">{TOP('02 · The road')}
<div style="position:absolute;left:90px;top:150px">{sheet(900,road='dash')}</div>
<div class="h" style="top:1080px">One road down the hill.</div>
<div class="p" style="top:1166px">It switches back through every farm to the station.</div>
{SRC('Grid · 12 × 12')}</section>''')
# 5 mark page
s.append(f'''<section class="s grain" id="s5">{TOP('03 · The mark')}
<div style="position:absolute;left:90px;top:150px">{sheet(900,show_mark=True)}</div>
<div class="h" style="top:1080px">The road becomes the S.</div>
<div class="p" style="top:1166px">The station sits apart, a full stop: Same Day.</div>
{SRC('Stroke 1.38 units · corner radius 1.6')}</section>''')
# 6 system 2x2 flat
receipt=f'''<div style="width:300px;background:#FBF8F1;padding:30px 28px 34px;box-shadow:0 1px 0 rgba(43,33,27,.08);font:400 15px/1.75 PM;letter-spacing:.04em;color:{SOIL}">
<div style="display:flex;align-items:center;gap:12px;margin-bottom:18px">{mark(40)}<span style="font:500 22px IT;letter-spacing:-.02em">Same Day</span></div>
<div style="border-top:1.5px dashed rgba(43,33,27,.25);padding-top:12px"><div style="display:flex;justify-content:space-between"><span>FARM 04</span><span>RIDGE ROAD</span></div><div style="display:flex;justify-content:space-between"><span>CHERRY IN</span><span>9:30 AM</span></div><div style="display:flex;justify-content:space-between"><span>WEIGHT</span><span>42.5 KG</span></div><div style="display:flex;justify-content:space-between"><span>FLOATERS</span><span>1.2%</span></div></div><div style="border-top:1.5px dashed rgba(43,33,27,.25);margin-top:12px;padding-top:12px;display:flex;justify-content:space-between"><span>STATUS</span><span style="color:{CH}">SAME DAY ●</span></div></div>'''
tag=f'''<div style="width:250px;height:360px;background:{SOIL};border-radius:10px;position:relative;color:{PAR};padding:34px 28px">
<div style="position:absolute;left:50%;top:26px;width:22px;height:22px;margin-left:-11px;border-radius:50%;background:{PAR2}"></div>
<div style="margin-top:44px">{mark(88,ink=PAR)}</div><div style="font:500 30px/1 IT;letter-spacing:-.03em;margin-top:22px">Same Day</div>
<div style="font:400 14px/1.7 PM;letter-spacing:.06em;margin-top:14px;opacity:.7">LOT 26-031<br>FULLY WASHED<br>60 KG · GREEN</div></div>'''
sleeve=f'''<div style="width:240px;height:300px;position:relative"><div style="position:absolute;left:-6px;right:-6px;top:-16px;height:16px;border-radius:6px 6px 2px 2px;background:{SOIL}"></div><div style="position:absolute;inset:0;clip-path:polygon(4% 0,96% 0,88% 100%,12% 100%);background:linear-gradient(90deg,#B9A585 0%,#CDBC9F 38%,#D3C3A7 55%,#B7A281 100%);display:flex;flex-direction:column;align-items:center;justify-content:center;color:{SOIL}">{mark(96)}<div style="font:400 13px PM;letter-spacing:.1em;margin-top:18px">SAME DAY</div></div></div>'''
icon=f'''<div style="display:flex;flex-direction:column;align-items:center;gap:18px"><div style="width:180px;height:180px;border-radius:42px;background:{PAR2};display:flex;align-items:center;justify-content:center;box-shadow:inset 0 0 0 1.5px rgba(43,33,27,.08)">{mark(128)}</div><div style="font:400 15px PM;letter-spacing:.06em;color:{MUT}">APP ICON</div></div>'''
cell=lambda c,l:f'<div style="position:relative;display:flex;align-items:center;justify-content:center;border:1.5px solid rgba(43,33,27,.12)">{c}<div style="position:absolute;left:20px;top:18px;font:400 14px PM;letter-spacing:.08em;color:{MUT}">{l}</div></div>'
s.append(f'''<section class="s grain" id="s6">{TOP('04 · The system')}
<div style="position:absolute;left:72px;right:72px;top:140px;height:900px;display:grid;grid-template-columns:1fr 1fr;grid-template-rows:1fr 1fr;gap:0">
{cell(receipt,'CHERRY RECEIPT')}{cell(tag,'SACK TAG')}{cell(sleeve,'CUP SLEEVE')}{cell(icon,'')}</div>
<div class="h" style="top:1090px">One mark, every hand-off.</div>
{SRC('Concept applications')}</section>''')
# 7 close
s.append(f'''<section class="s grain" id="s7" style="background:{SOIL};color:{PAR}">
<div class="top" style="color:rgba(239,232,218,.5)"><span>Built from points · 01</span><span>Brand identity</span></div>
<div class="h" style="top:230px;font-size:96px;color:{PAR}">What does your logo know about your business?</div>
<div class="p" style="top:620px;color:rgba(239,232,218,.75)">Ours started from a fact: cherry reaches the station the same day. We measure first, then draw.</div>
<div style="position:absolute;left:72px;right:72px;top:880px;padding-top:24px;border-top:1.5px dashed rgba(239,232,218,.2);font:400 19px/1.7 PM;letter-spacing:.05em;color:rgba(239,232,218,.6)">BRAND IDENTITY · WEBSITES · APPS · PACKAGING AND 3D<br>AI AUTOMATION · AI AGENTS · SOCIAL AND CONTENT</div>
<div style="position:absolute;left:72px;bottom:150px;font:500 34px IT;color:{PAR}"><span style="color:#E2584F">Comment 11</span> for a free first look at your brand.</div>
<img src="../../../../brand/figma/may11leven-logo-white.svg" style="position:absolute;left:72px;bottom:62px;width:190px" alt="">
</section>''')
open('slides.html','w').write(f'<!doctype html><html lang="en"><head><meta charset="utf-8"><style>{css}</style></head><body>{"".join(s)}</body></html>')
from playwright.async_api import async_playwright
async def go():
    async with async_playwright() as p:
        b=await p.chromium.launch();pg=await b.new_page(viewport={'width':1080,'height':1350},device_scale_factor=2)
        await pg.goto('file://'+os.path.abspath('slides.html'));await pg.wait_for_timeout(800)
        for i in range(2,8):
            await (await pg.query_selector(f'#s{i}')).screenshot(path=f's{i}.png')
        await b.close()
asyncio.run(go())
from PIL import Image
ims=[Image.open(f's{i}.png').convert('RGB').resize((432,540)) for i in range(2,8)]
S=Image.new('RGB',(3*442,2*550),'#777')
for i,im in enumerate(ims):S.paste(im,((i%3)*442,(i//3)*550))
S.save('/tmp/sd_contact.jpg',quality=88)
