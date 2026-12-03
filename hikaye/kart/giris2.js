const {chromium}=require('playwright');
const html=`<style>@font-face{font-family:B;src:url(baloo2.ttf);font-weight:800}
*{box-sizing:border-box;margin:0}body{width:1080px;height:1920px;position:relative;overflow:hidden;background:#140803}
.bg{position:absolute;inset:0;background:url(madam.png) center/cover}.sh{position:absolute;inset:0;background:linear-gradient(180deg,rgba(20,8,3,.75),rgba(20,8,3,.1) 35%,rgba(20,8,3,.6) 60%,rgba(20,8,3,.9))}
.t{position:absolute;left:0;right:0;text-align:center;font-family:B,sans-serif;font-weight:800;font-size:120px;line-height:1.02;color:#fff;-webkit-text-stroke:10px #000;paint-order:stroke fill;text-shadow:0 6px 18px rgba(0,0,0,.55)}
.t span{display:block}.y{color:#f0c35c}.box b{color:#ffc56b;font-weight:700}.box div{white-space:nowrap}</style>
<div class=bg></div><div class=sh></div>
<div class=box style="top:900px;left:70px;width:940px;padding:36px 48px;font-family:Inter,'Noto Color Emoji';font-size:42px;line-height:1.5;color:#fbeedd;border-radius:40px;background:rgba(32,16,7,.92);border:3px solid #ff9a2e;position:absolute;text-align:left"><div>🤖 <b>Yapay zeka:</b> AI Influencer, Çoklu Avatar</div><div>🧠 <b>Claude Code:</b> işini sisteme dökmek</div><div>📣 <b>Pazarlama</b> ve <b>Yüzsüz Pazarlama</b></div><div>🎯 <b>Meta Reklamları</b></div><div>🔎 <b>Potansiyel müşteri bulma</b></div><div>🤝 <b>Markaya giden yol</b></div><div>🎬 <b>CapCut ve Canva</b> ile tasarım, edit</div><div>🌍 <b>4 dil desteği</b> · 28 modül</div></div>
<div class=t id=t style="top:100px;white-space:nowrap"><span>AKADEMİNİN</span><span>İÇİNDE</span><span>NELER VAR ?</span><span class=y style="margin-top:18px;font-size:104px">Ne öğreniyorsun ?</span></div>`;
(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:1080,height:1920}});
await p.goto('file://'+__dirname+'/kart2.html');await p.evaluate(h=>{document.body.innerHTML=h},html);
await p.waitForTimeout(800);await p.screenshot({path:'hikaye-giris-liste.png'});await p.evaluate(()=>{document.querySelector('.box').remove();const t=document.getElementById('t');t.style.top=((1920-t.getBoundingClientRect().height)/2)+'px'});await p.screenshot({path:'hikaye-giris.png'});await b.close()})();
