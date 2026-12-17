const {chromium}=require('playwright');
(async()=>{const b=await chromium.launch();
for (const [w,h,name] of [[1600,1000,process.argv[2]],[390,844,process.argv[2]+'-390']]){
 const p=await b.newPage({viewport:{width:w,height:h},deviceScaleFactor:1});
 await p.goto('file://'+process.cwd()+'/index.html'); await p.waitForTimeout(400);
 console.log(name, await p.evaluate(()=>[document.documentElement.scrollWidth,document.documentElement.scrollHeight]));
 await p.screenshot({path:`/home/claude/may11leven-media/brand/practice/${name}.jpg`,fullPage:true,quality:85,type:'jpeg'});
}
await b.close();})();
