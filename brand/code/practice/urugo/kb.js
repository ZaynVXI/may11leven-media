const { chromium } = require('playwright');
(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:1600,height:1000}});
await p.goto('file://'+__dirname+'/after.html');const seq=[];
for(let i=0;i<9;i++){await p.keyboard.press('Tab');seq.push(await p.evaluate(()=>{const e=document.activeElement;return e.tagName+':'+(e.textContent.trim()||e.id).slice(0,20)}))}
console.log(seq.join(' | '));
await p.focus('#y');await p.keyboard.press('ArrowRight');await p.keyboard.press('ArrowRight');
console.log(await p.evaluate(()=>[document.getElementById('reading').textContent,document.getElementById('y').getAttribute('aria-valuetext'),document.querySelector('.giant').textContent]));
const small=await p.evaluate(()=>[...document.querySelectorAll('a,input')].filter(e=>e.offsetParent).map(e=>{const r=e.getBoundingClientRect();return [e.textContent.trim()||e.id,Math.round(r.height)]}).filter(x=>x[1]<44));console.log('under44',JSON.stringify(small));
await b.close()})();
