const {chromium}=require('playwright');
(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:1080,height:1350},deviceScaleFactor:1});
await p.goto('file:///home/user/Financeiro-1.0/lanila/post.html');await p.screenshot({path:'/home/user/Financeiro-1.0/lanila/post-lanila.png'});await b.close()})();
