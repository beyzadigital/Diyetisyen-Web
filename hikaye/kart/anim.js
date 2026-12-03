const {chromium}=require('playwright');
const html=`<style>*{box-sizing:border-box;margin:0}body{width:1080px;height:1920px;background:#140803;font-family:Inter,'Noto Color Emoji',sans-serif;color:#fbeedd;display:flex;flex-direction:column;align-items:center;justify-content:center;gap:28px}
img{width:940px;height:auto;border-radius:24px;border:3px solid #7a3d14}
.box{width:940px;border-radius:40px;background:linear-gradient(180deg,#201007,#140803);border:3px solid #ff9a2e;padding:30px 40px;font-size:40px;line-height:1.38;text-align:center}.box.big{color:#fbeedd;letter-spacing:0;font-size:48px;line-height:1.3;font-weight:600}.box b{color:#ffc56b}</style>
<img src=animasyon.png><div class=box><b>BEN ANİMASYONU SEÇTİM 🎬</b><br>Ama diğer eğitimleri de izleyin: her eğitim modülünde ihtiyacınız olan farklı bilgiler anlatılıyor.</div><div class="box big">Topluluktaki öğrencilerin paylaştığı başarıları da Story’mdeki <b>“Başarılar”</b> kısmına ekleyeceğim, onlara mutlaka bakın 👀</div>`;
(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:1080,height:1920}});
await p.goto('file://'+__dirname+'/kart2.html');await p.evaluate(h=>{document.body.removeAttribute('style');document.body.innerHTML=h},html);
await p.waitForTimeout(600);await p.screenshot({path:'hikaye-animasyon.png'});await b.close()})();
