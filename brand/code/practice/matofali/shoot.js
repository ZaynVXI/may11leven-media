const {chromium}=require('playwright');
(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:1250,height:1000},deviceScaleFactor:1});
for(const v of ['before','after']){await p.goto(`file://${process.cwd()}/${v}.html?t=6.6`);await p.waitForTimeout(500);await p.screenshot({path:`../../../practice/sun-matofali-${v}.jpg`,type:'jpeg',quality:92});}
await b.close()})()
