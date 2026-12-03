const {chromium}=require('playwright');
const tag='';
const D={
 claude:'<div class=box>“Ben kod yazamam” demeyi bıraktım ❌ Artık <b>Claude Code</b> ile kendi fikirlerimi hayata geçirmeyi öğreniyorum 💻</div><img src=claude.png><div class=box>Çalışmalarımı <b>Claude’da sistemimi kurup</b> yapmayı öğrendim 🔥 Artık bu işleri ona veriyorum. Eğitimde <b>işini sisteme dökmeyi</b> de öğretiyorlar, merak etme 🚀</div>'+tag,
 canva:'<div class=box>“Edit yapamam, Reels hazırlamayı bilmiyorum” demeyi bıraktım ❌</div><img src=canva.png><div class=box>Sıfır bilgiyle başladım. <b>CapCut</b> ve <b>Canva</b>’yı adım adım öğreniyorum 💪 Evden, telefonla çalışabilecek bir iş için gereken beceriler tek yerde 🚀</div>'+tag,
 korkma:'<div class="box big">GÖZÜN KORKMASIN ✨</div><div class=box>“Ben hiçbir şey bilmiyorum” diye başlamaktan vazgeçme ❌</div><div style="height:330px"></div><div class=box style="font-size:42px">Burada alınan başarıları ve sonuçları <b>başka akademilerde pek göremezsiniz</b><br>Eğitim şu an <s style="opacity:.7">20.000 TL</s>’den <b>15.000 TL</b>’ye düştü, kampanya süresince geçerli. <b>Taksit imkânları da mevcut</b> 💳<br><b>DM’den dönüş yapıyorum</b> 💌</div><div class=box>Yüzümü göstermeden, adım adım 👑<br><b>İnanmayan, merak eden profilimdeki “Başarılar” öne çıkanına baksın 🔎</b></div>'+tag};
(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:1080,height:1920}});
for(const k in D){await p.goto('file://'+__dirname+'/kart2.html');
await p.evaluate(h=>{document.getElementById('w').innerHTML=h;if(h.includes('big'))document.getElementById('w').style.justifyContent='flex-start',document.getElementById('w').style.paddingTop='110px'},D[k]);await p.waitForTimeout(500);
await p.screenshot({path:'hikaye-'+k+'.png'});}
await b.close();})();
