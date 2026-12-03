const {chromium}=require('/opt/node22/lib/node_modules/playwright');
(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:1080,height:1350},deviceScaleFactor:1});
for(let i=1;i<=5;i++){await p.goto('file://'+process.cwd()+`/slide${i}.html`);await p.screenshot({path:`slide${i}.png`});}
await b.close()})();
