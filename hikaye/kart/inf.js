const {chromium}=require('playwright');
(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:1080,height:1920}});
await p.goto('file://'+__dirname+'/inf.html');await p.waitForTimeout(400);
const r=await p.evaluate(()=>{const i=document.querySelector('img').getBoundingClientRect();return [i.top,i.height]});
// emoji in white gap between title and progress bar: ~ (700-840)/2000 of image
await p.evaluate(([t,h])=>{document.getElementById('e').style.top=(t+h*0.345)+'px'},r);
await p.screenshot({path:'hikaye-influencer.png'});await b.close();console.log(r)})();
