from playwright.sync_api import sync_playwright
from PIL import Image
import pathlib
R=pathlib.Path(__file__).resolve().parents[3]; D=pathlib.Path(__file__).resolve().parent
with sync_playwright() as p:
    b=p.chromium.launch(); g=b.new_page(viewport={'width':1440,'height':1100},device_scale_factor=3)
    g.goto((R/'brand/code/practice/zamu/page.html').as_uri()); g.evaluate('document.fonts.ready'); g.wait_for_timeout(500)
    g.add_style_tag(content='.aura{height:430px!important}.sheet{background:#FBF9F4!important;backdrop-filter:none!important}')
    ph=g.locator('.phone')
    for n in range(3):
        if n: g.click('#go'); g.mouse.move(0,0); g.evaluate('document.activeElement.blur()'); g.wait_for_timeout(1200)
        ph.screenshot(path=str(D/f'_s{n}.png'))
def crop(n,box,name):
    Image.open(D/f'_s{n}.png').crop(tuple(v*3 for v in box)).save(D/name)
crop(0,(0,112,390,532),'hero.png')
crop(1,(10,720,380,834),'press.png')
crop(2,(0,112,390,374),'ready.png')
g=None
with sync_playwright() as p:
    b=p.chromium.launch(); g=b.new_page(viewport={'width':1080,'height':1920})
    for f in ('f1','f2'):
        g.goto((D/f'{f}.html').as_uri()); g.evaluate('document.fonts.ready'); g.wait_for_timeout(500)
        g.screenshot(path=str(D/f'{f}.png'))
        Image.open(D/f'{f}.png').convert('RGB').save(D/f'{f}.jpg',quality=94,subsampling=0); (D/f'{f}.png').unlink()
for n in range(3): (D/f'_s{n}.png').unlink()
