from playwright.sync_api import sync_playwright
import sys
with sync_playwright() as p:
    b=p.chromium.launch(args=['--allow-file-access-from-files']);pg=b.new_page(viewport={'width':1080,'height':1920})
    for n in ('s1','s2'):
        pg.goto(f'file://{sys.argv[1]}/{n}.html');pg.wait_for_timeout(500);pg.screenshot(path=f'{sys.argv[1]}/{n}.png');
    b.close()
