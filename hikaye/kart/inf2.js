const {chromium}=require('playwright');
const html=`<style>*{box-sizing:border-box;margin:0}body{width:1080px;height:1920px;background:#140803;font-family:Inter,'Noto Color Emoji',sans-serif;color:#fbeedd;display:flex;flex-direction:column;align-items:center;justify-content:center;gap:28px}
img{width:auto;height:960px;border-radius:24px;border:3px solid #7a3d14}
.box{width:940px;border-radius:40px;background:linear-gradient(180deg,#201007,#140803);border:3px solid #ff9a2e;padding:30px 40px;font-size:35px;line-height:1.38;text-align:center}.box.big{font-size:48px;line-height:1.3;color:#fbeedd}.box b{color:#ffc56b}</style>
<img src=influencer2.jpg><div class=box>Bu eğitimde çok daha fazlası var! <b>Yüzünüzü göstermeden kendi avatarınızı oluşturmayı, çoklu avatar oluşturmayı, avatara kıyafet giydirmeyi ve hareketlendirmeyi</b> çok detaylı öğretiyorlar. Ben animasyon sayfası açacağım için sadece bir kısmını izledim.</div><div class="box big">Nasıl bir sayfa kuracağınıza göre değişir, ama <b>izlemeyenler çok şey kaçıracak, orası kesin</b> 🫣</div>`;
(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:1080,height:1920}});
await p.goto('file://'+__dirname+'/kart2.html');await p.evaluate(h=>{document.body.removeAttribute('style');document.body.innerHTML=h},html);
await p.waitForTimeout(600);await p.screenshot({path:'hikaye-influencer2.png'});await b.close()})();
