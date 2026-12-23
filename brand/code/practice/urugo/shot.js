const { chromium } = require('playwright');
(async()=>{const b=await chromium.launch();
for (const [f,out,w,h] of process.argv.slice(2).map(s=>s.split(':'))){
 const p=await b.newPage({viewport:{width:+w,height:+h},deviceScaleFactor:1});
 await p.goto('file://'+__dirname+'/'+f);await p.waitForTimeout(500);
 const sw=await p.evaluate(()=>document.documentElement.scrollWidth);console.log(f,w,'scrollWidth',sw);
 await p.screenshot({path:out,fullPage:false});}
await b.close()})();
