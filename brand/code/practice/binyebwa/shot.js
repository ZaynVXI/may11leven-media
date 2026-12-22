const {chromium}=require('playwright');
(async()=>{const b=await chromium.launch();
for (const [f,out] of [[process.argv[2],process.argv[3]]]){
 for (const [w,h,s] of [[1600,1000,''],[390,844,'-390']]){
  const p=await b.newPage({viewport:{width:w,height:h},deviceScaleFactor:1});
  await p.goto('file://'+process.cwd()+'/'+f); await p.waitForTimeout(400);
  const sw=await p.evaluate(()=>document.documentElement.scrollWidth);
  console.log(w,'scrollWidth',sw);
  await p.screenshot({path:out+s+'.jpg',fullPage:w<500,quality:85,type:'jpeg'}); await p.close();}}
await b.close();})();
