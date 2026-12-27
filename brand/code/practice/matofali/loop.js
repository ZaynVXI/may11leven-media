const {chromium}=require('playwright');const fs=require('fs');
(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:1250,height:1000}});
await p.goto(`file://${process.cwd()}/after.html?t=0`);fs.mkdirSync('/tmp/mf',{recursive:true});
for(let i=0;i<192;i++){await p.evaluate(t=>window.render(t),i/24);await p.screenshot({path:`/tmp/mf/f${String(i).padStart(3,'0')}.jpg`,type:'jpeg',quality:88});}
await b.close()})()
