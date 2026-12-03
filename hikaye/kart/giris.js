const {chromium}=require('playwright');
const html=`<style>*{box-sizing:border-box;margin:0}body{width:1080px;height:1920px;position:relative;overflow:hidden;font-family:Inter,'Noto Color Emoji',sans-serif;color:#fbeedd;background:#140803}
.bg{position:absolute;inset:0;background:url(madam.png) center/cover}.sh{position:absolute;inset:0;background:linear-gradient(180deg,rgba(20,8,3,.7),rgba(20,8,3,.1) 32%,rgba(20,8,3,.55) 52%,rgba(20,8,3,.9))}
.box{position:absolute;left:70px;width:940px;border-radius:40px;background:rgba(32,16,7,.92);border:3px solid #ff9a2e;text-align:center}
.t{top:100px;padding:34px 40px;font-size:58px;font-weight:800;color:#ffc56b;line-height:1.25}
.ti{position:absolute;left:70px;top:90px;font-size:104px;font-weight:800;line-height:1.05;color:#fbeedd;letter-spacing:-2px;text-shadow:0 4px 24px rgba(0,0,0,.7)}.ti i{font-family:'DejaVu Serif',serif;font-weight:700;color:#ffc56b;letter-spacing:0;font-size:92px}.l{top:900px;padding:36px 48px;font-size:42px;line-height:1.5;text-align:left}
.l div{white-space:nowrap}.l b{color:#ffc56b}
.tag{position:absolute;top:1760px;width:100%;text-align:center;font-size:26px;color:#c9a47f;text-shadow:0 2px 6px #000}</style>
<div class=bg></div><div class=sh></div>
<div class=ti>Akademide<br>neler var?<br><i>ne öğreniyorum?</i></div>
<div class="box l">
<div>🤖 <b>Yapay zeka:</b> AI Influencer, Çoklu Avatar</div>
<div>🧠 <b>Claude Code:</b> işini sisteme dökmek</div>
<div>📣 <b>Pazarlama</b> ve <b>Yüzsüz Pazarlama</b></div>
<div>🎯 <b>Meta Reklamları</b></div>
<div>🔎 <b>Potansiyel müşteri bulma</b></div>
<div>🤝 <b>Markaya giden yol</b></div>
<div>🎬 <b>CapCut ve Canva</b> ile tasarım, edit</div>
<div>🌍 <b>4 dil desteği</b> · 28 modül</div>
</div>
<div class=tag>Money Madam · AI Power Academy öğrencisi · #işbirliği</div>`;
(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:1080,height:1920}});
await p.goto('file://'+__dirname+'/kart2.html');await p.evaluate(h=>{document.body.innerHTML=h},html);
await p.waitForTimeout(500);await p.screenshot({path:'hikaye-giris.png'});await b.close()})();
