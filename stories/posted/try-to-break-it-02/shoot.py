from playwright.sync_api import sync_playwright
from PIL import Image
import pathlib
D=pathlib.Path(__file__).resolve().parent
with sync_playwright() as p:
    g=p.chromium.launch().new_page(viewport={'width':1080,'height':1920})
    for f in ('f1','f2'):
        g.goto((D/f'{f}.html').as_uri()); g.evaluate('document.fonts.ready'); g.wait_for_timeout(500)
        g.screenshot(path=str(D/f'{f}.png'))
        Image.open(D/f'{f}.png').convert('RGB').save(D/f'{f}.jpg',quality=94,subsampling=0); (D/f'{f}.png').unlink()
