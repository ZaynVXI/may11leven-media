const { chromium } = require('playwright');
(async()=>{const b=await chromium.launch();const [f,o,s]=process.argv.slice(2);
const p=await b.newPage({viewport:{width:1440,height:900},deviceScaleFactor:+(s||2)});
await p.goto('file://'+require('path').resolve(f));await p.waitForTimeout(800);await p.screenshot({path:o,type:'jpeg',quality:90});await b.close();})();
