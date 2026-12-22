const {chromium}=require('playwright');
(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:1600,height:1000}});
await p.goto('file://'+process.cwd()+'/after.html');
const small=await p.$$eval('a,button',els=>els.filter(e=>{const r=e.getBoundingClientRect();return r.width&&r.height<44}).map(e=>e.textContent.trim()+':'+Math.round(e.getBoundingClientRect().height)));
console.log('targets under 44px:',small);
const order=[];for(let i=0;i<8;i++){await p.keyboard.press('Tab');order.push(await p.evaluate(()=>document.activeElement.textContent.trim()||document.activeElement.getAttribute('aria-label')))}
console.log('tab order:',order.join(' | '));
const errs=[];p.on('pageerror',e=>errs.push(e));await p.reload();console.log('errors',errs.length);
await b.close();})();
