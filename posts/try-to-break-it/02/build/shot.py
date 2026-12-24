import asyncio, os
from playwright.async_api import async_playwright
H=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(); pg=await b.new_page(viewport={'width':1080,'height':1350},device_scale_factor=1)
        await pg.goto(f'file://{H}/slides.html'); await pg.wait_for_timeout(1200)
        for i in range(1,9):
            await (await pg.query_selector(f'#s{i}')).screenshot(path=f'{H}/s{i}.jpg',type='jpeg',quality=93)
        bad=await pg.evaluate('''()=>{const o=[];document.querySelectorAll('section').forEach(s=>{const r=s.getBoundingClientRect();s.querySelectorAll('.slip h2,.slip p,.bub,.chip').forEach(e=>{const q=e.getBoundingClientRect();if(q.right>r.right-30||q.left<r.left+30||q.bottom>r.bottom-20)o.push(s.id+' '+(e.textContent||'').slice(0,30))})});return o}''')
        print('overflow:',bad); await b.close()
asyncio.run(main())
