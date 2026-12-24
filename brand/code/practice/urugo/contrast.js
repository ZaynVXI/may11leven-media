const { chromium } = require('playwright');
(async()=>{const b=await chromium.launch();
for (const [w,h] of [[1600,1000],[390,844]]){
const p=await b.newPage({viewport:{width:w,height:h}});await p.goto('file://'+__dirname+'/after.html');await p.waitForTimeout(400);
// hide text, screenshot, then sample background under each text element
const els=await p.evaluate(()=>{const out=[];for(const el of document.querySelectorAll('body *')){const t=[...el.childNodes].filter(n=>n.nodeType===3).map(n=>n.textContent).join('').trim();if(!t)continue;const r=el.getBoundingClientRect();if(r.width==0||r.bottom<0||r.top>innerHeight)continue;out.push({t:t.slice(0,24),c:getComputedStyle(el).color,x:r.x,y:r.y,w:r.width,h:r.height})}return out});
await p.addStyleTag({content:'*{color:transparent!important}'});
const buf=await p.screenshot();const {PNG}=(()=>{try{return require('pngjs')}catch(e){return {}}})();
require('fs').writeFileSync('/tmp/claude-0/-home-claude-may11leven-media/a27b80d9-0124-58d7-b90d-174f305d35db/scratchpad/bg'+w+'.png',buf);
require('fs').writeFileSync('/tmp/claude-0/-home-claude-may11leven-media/a27b80d9-0124-58d7-b90d-174f305d35db/scratchpad/els'+w+'.json',JSON.stringify(els));}
await b.close()})();
