const {chromium}=require('playwright');
const html=`<style>@font-face{font-family:B;src:url(baloo2.ttf);font-weight:800}
*{box-sizing:border-box;margin:0}body{width:1080px;height:1920px;position:relative;overflow:hidden;background:#140803}
.bg{position:absolute;inset:0;background:url(madam.png) center/cover}.sh{position:absolute;inset:0;background:linear-gradient(180deg,rgba(20,8,3,.75),rgba(20,8,3,.1) 35%,rgba(20,8,3,.6) 60%,rgba(20,8,3,.9))}
.t{position:absolute;left:70px;right:40px;font-family:B,sans-serif;font-weight:800;font-size:120px;line-height:1.02;color:#fff;-webkit-text-stroke:10px #000;paint-order:stroke fill;text-shadow:0 6px 18px rgba(0,0,0,.55)}
.t span{display:block}.y{color:#f0c35c}</style>
<div class=bg></div><div class=sh></div>
<div class=t id=t style="top:90px;white-space:nowrap"><span>AKADEMİNİN</span><span>İÇİNDE</span><span>NELER VAR ?</span><span class=y style="margin-top:28px;font-size:104px">Ne öğreniyorsun ?</span></div>`;
(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:1080,height:1920}});
await p.goto('file://'+__dirname+'/kart2.html');await p.evaluate(h=>{document.body.innerHTML=h},html);
await p.waitForTimeout(800);await p.screenshot({path:'hikaye-giris.png'});await b.close()})();
