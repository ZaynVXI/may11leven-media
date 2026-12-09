"""Same Day LinkedIn document: 9 pages, 1080x1350 @2x."""
import os, asyncio, json
SRC = '../../../built-from-points/01/build/'
exec(open(SRC + 'slides3.py').read().split('S=[]')[0].replace('RIDGE ROAD', 'STATION 14').replace('Coffee farmers in Rwanda', 'Coffee farmers').replace("open('mark.json')", "open('" + SRC + "mark.json')"))
SW = M['SW']
LAB = '#59615A'
S = []
# 1 cover: approved render
S.append('<section class="s" id="p1"><img src="../../../built-from-points/01/s1.jpg" style="width:1080px;height:1350px;display:block" alt=""></section>')
# 2 the clock
card = lambda bg, fg, k, v, n: f'<div style="background:{bg};border-radius:20px;padding:22px 24px;color:{fg}"><div class="lab" style="font-size:14px;opacity:.75">{k}</div><div style="font:500 52px DM;margin-top:6px">{v}</div><div class="lab" style="font-size:13px;opacity:.85;margin-top:2px">{n}</div></div>'
S.append(f'''<section class="s" id="p2" style="background:{HILL}">
<img src="../img/hands_cherry.jpg" style="position:absolute;left:-470px;top:0;height:1350px" alt="">
<div style="position:absolute;inset:0;background:linear-gradient(180deg,rgba(14,26,19,.55) 0%,rgba(14,26,19,0) 22%,rgba(14,26,19,0) 38%,rgba(14,26,19,.94) 74%)"></div>
{HDR(MIST, 'The clock')}
<div class="d" style="position:absolute;left:64px;right:64px;bottom:430px;font-size:112px;color:{MIST}">Cherry starts to turn<br>once it's picked.</div>
<div class="r" style="position:absolute;left:64px;width:950px;bottom:316px;color:{MIST};opacity:.9">In washing-station trials, faster cherry scored higher in the cup.</div>
<div style="position:absolute;left:64px;right:64px;bottom:96px;display:grid;grid-template-columns:1fr 1fr;gap:12px">
{card(MIST, HILL, 'Picked to processed', '3 to 4 hrs', 'Scored higher')}{card('rgba(238,240,236,.14)', MIST, 'Picked to processed', '7 hrs', 'Scored lower')}</div>
<div class="lab" style="position:absolute;left:64px;bottom:52px;font-size:13px;color:{MIST};opacity:.7">Washing-station trials · published research</div></section>''')
# 3 the gap: macro of a kraft tag on the hessian, one tiny printed line
S.append(f'''<section class="s" id="p3" style="background:#2A1D12">
<img src="r_tag.png" style="position:absolute;inset:0;width:1080px;height:1350px" alt="">

<div class="lab" style="position:absolute;left:64px;top:58px;color:{MIST};opacity:.8">The gap</div>
<div class="d" style="position:absolute;left:64px;bottom:150px;font-size:104px;color:{MIST}">Most stations are a line<br>of small print.</div>
<div class="r" style="position:absolute;left:64px;bottom:72px;color:{MIST};opacity:.85">The station shapes the cup. On the bag, it gets one line.</div></section>''')
# 4-6 three different shots: flat lay on stone, grazing along the road, mark printed on the sack
S.append(f'''<section class="s" id="p4" style="background:#8A7E68">
<img src="r4.png" style="position:absolute;inset:0;width:1080px;height:1350px" alt="">
<div class="lab" style="position:absolute;left:64px;top:58px;color:{HILL};opacity:1">01 · The points</div>
<div class="d" style="position:absolute;left:64px;top:118px;font-size:104px;color:{HILL}">Every point<br>is a farm.</div>
<div class="r" style="position:absolute;left:64px;top:340px;width:520px;color:#0B1510;opacity:1">Each one labelled with the time its cherry left. Times are illustrative.</div></section>''')
S.append(f'''<section class="s" id="p5" style="background:#1A120B">
<img src="r5.png" style="position:absolute;inset:0;width:1080px;height:1350px" alt="">
<div class="lab" style="position:absolute;left:64px;top:58px;color:{MIST};opacity:.75">02 · The road</div>
<div class="d" style="position:absolute;left:64px;top:118px;font-size:104px;color:{MIST}">One road<br>down the hill.</div>
<div class="r" style="position:absolute;left:64px;top:340px;width:600px;color:{MIST};opacity:.85">It switches back through every farm to the station.</div></section>''')
S.append(f'''<section class="s" id="p6" style="background:#B07A33">
<img src="r6.png" style="position:absolute;inset:0;width:1080px;height:1350px" alt="">
<div class="lab" style="position:absolute;left:64px;bottom:158px;color:#0B1510;opacity:1">03 · The mark</div>
<div class="d" style="position:absolute;left:64px;bottom:76px;font-size:72px;color:{HILL}">The road becomes the S.</div>
<div class="r" style="position:absolute;left:64px;bottom:34px;font-size:28px;color:#0B1510;opacity:1">The station sits apart, a full stop. Same Day.</div></section>''')
# 7 construction: real measurements of the approved mark
g = ''.join(f'<line x1="{i}" y1="0" x2="{i}" y2="12"/><line x1="0" y1="{i}" x2="12" y2="{i}"/>' for i in range(13))
bends = [((4.317, 2.396), (2.8, 2.55), (2.8, 4.075)), ((2.8, 4.075), (2.8, 5.6), (4.313, 5.789)),
         ((7.687, 6.211), (9.2, 6.4), (9.2, 7.925)), ((9.2, 7.925), (9.2, 9.45), (7.683, 9.607))]
ann = ''
for n, (a, c, b) in enumerate(bends):
    cx, cy = a[0] + b[0] - c[0], a[1] + b[1] - c[1]
    mx, my = .25 * a[0] + .5 * c[0] + .25 * b[0], .25 * a[1] + .5 * c[1] + .25 * b[1]
    ann += f'<line x1="{cx}" y1="{cy}" x2="{mx}" y2="{my}" stroke="{LEAF}" stroke-width=".035" stroke-dasharray=".12 .08"/><circle cx="{cx}" cy="{cy}" r=".07" fill="{LEAF}"/>'
x0 = 10.2
ann += f'<line x1="{x0 + .95}" y1="{1.8 - SW / 2}" x2="{x0 + .95}" y2="{1.8 + SW / 2}" stroke="{HILL}" stroke-width=".03"/><text x="{x0 + 1.08}" y="1.9" font-family="DM" font-size=".3" fill="{HILL}">{SW:.2f}</text>'
ann += f'<line x1="{sx - .86}" y1="{sy + 1.15}" x2="{sx + .86}" y2="{sy + 1.15}" stroke="{HILL}" stroke-width=".03"/><text x="{sx - .5}" y="{sy + 1.55}" font-family="DM" font-size=".3" fill="{HILL}">1.72</text>'
big = f'''<svg width="860" height="860" viewBox="-.8 -.8 13.6 13.6"><g stroke="{HILL}" stroke-opacity=".1" stroke-width=".02">{g}</g>
<path d="{M["d"]}" fill="none" stroke="{HILL}" stroke-opacity=".9" stroke-width="{SW}" stroke-linecap="round"/>
<path d="{M["d"]}" fill="none" stroke="{MIST}" stroke-width=".03"/>
<circle cx="{sx}" cy="{sy}" r=".86" fill="{RIPE}"/>{ann}</svg>'''
sizes = ''.join(f'<div style="display:flex;flex-direction:column;align-items:center;gap:10px">{mark(px)}<span class="lab" style="font-size:13px;color:{LAB}">{px} px</span></div>' for px in (64, 32, 24, 16))
S.append(f'''<section class="s" id="p7" style="background:{MIST}">{HDR(HILL, '04 · Construction')}
<div style="position:absolute;left:24px;top:110px">{big}</div>
<div class="lab" style="position:absolute;right:64px;top:150px;font-size:14px;color:{LAB};text-align:right;line-height:1.7">Grid 12 × 12 units<br>Stroke 1.38<br>Bends R 1.52 × 4<br>Station 1.72</div>
<div style="position:absolute;right:64px;top:925px;display:flex;align-items:flex-end;gap:34px">{sizes}</div>
<div class="d" style="position:absolute;left:64px;top:1040px;font-size:104px;color:{HILL}">Measured, not guessed.</div>
<div class="r" style="position:absolute;left:64px;top:1150px;width:900px;color:{LEAF}">One bend radius, used four times. It still reads as an S at 16 px.</div></section>''')
# 8 system: approved v3 page
S.append('<section class="s" id="p8"><img src="../../../built-from-points/01/build/v3_s6.png" style="width:1080px;height:1350px;display:block" alt=""></section>')
# 9 close, LinkedIn version
S.append(f'''<section class="s" id="p9" style="background:#141213;color:#ECEAE4;font-family:IT">
<div style="position:absolute;left:72px;right:72px;top:64px;display:flex;justify-content:space-between;font:400 19px PM;letter-spacing:.08em;text-transform:uppercase;color:rgba(236,234,228,.5)"><span>Built from points · 01</span><span>Brand identity</span></div>
<div style="position:absolute;left:72px;right:72px;top:230px;font:500 92px/1.02 IT;letter-spacing:-.035em">What does your logo know about your business?</div>
<div style="position:absolute;left:72px;width:860px;top:600px;font:400 32px/1.42 IT;color:rgba(236,234,228,.75)">Same Day's mark started from one fact: cherry reaches the station the same day. We measure first, then draw.</div>
<div style="position:absolute;left:72px;right:72px;top:880px;padding-top:24px;border-top:1.5px solid rgba(236,234,228,.16);font:400 19px/1.7 PM;letter-spacing:.05em;color:rgba(236,234,228,.6)">BRAND IDENTITY · WEBSITES · APPS · PACKAGING AND 3D<br>AI AUTOMATION · AI AGENTS · SOCIAL AND CONTENT</div>
<div style="position:absolute;left:72px;bottom:190px;font:500 34px IT"><span style="color:#FF4A1C">Message us here</span> for a first look at your brand.</div>
<div style="position:absolute;left:72px;bottom:146px;font:400 24px PM;color:rgba(236,234,228,.7)">hello@may11levenlabs.com</div>
<img src="../../../../brand/figma/may11leven-logo-white.svg" style="position:absolute;left:72px;bottom:62px;width:190px" alt=""></section>''')
open('li.html', 'w').write(f'<!doctype html><html lang="en"><head><meta charset="utf-8"><style>{css}</style></head><body>{"".join(S)}</body></html>')
from playwright.async_api import async_playwright
async def go():
    async with async_playwright() as p:
        b = await p.chromium.launch(); pg = await b.new_page(viewport={'width': 1080, 'height': 1350}, device_scale_factor=2)
        await pg.goto('file://' + os.path.abspath('li.html')); await pg.wait_for_timeout(1200)
        for i in range(1, 10): await (await pg.query_selector(f'#p{i}')).screenshot(path=f'p{i}.png')
        await b.close()
asyncio.run(go())
from PIL import Image
ims = [Image.open(f'p{i}.png').convert('RGB').resize((360, 450)) for i in range(1, 10)]
C = Image.new('RGB', (3 * 370, 3 * 460), '#555')
for i, im in enumerate(ims): C.paste(im, ((i % 3) * 370 + 5, (i // 3) * 460 + 5))
C.save('../sheet.jpg', quality=88); print('ok')
