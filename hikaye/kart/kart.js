const {chromium}=require('playwright');
const D={
 pazarlama:{img:'pazarlama.png',t1:'Yapay zeka eğitimlerinden sonra <b>Pazarlama</b> ve sosyal medya eğitimlerine geçtik 🙌 Dijitalde iş kuracaksak bu eğitimler çok önemli.',t2:'Çok kapsamlı bir pazarlama eğitimi alıyoruz: pazarlama nedir, satış ve pazarlama farkı, insan neden satın alır, müşteri yolculuğu, hedef kitle, içerik ve story pazarlama… Devasa bir eğitim, adım adım öğreniyorum 🙏'},
 meta:{img:'meta.png',t1:'Meta Reklamları başlı başına bir <b>uzmanlık alanı</b> 💪 Dopdolu bir içerik, her modülde yeni bir şey öğreniyorum.',t2:'Kendi reklamımı yönetmeyi öğrenmekle kalmıyorum, profesyonel reklam stratejisi de çalışıyorum. Eğitim artık <b>4 dil desteğiyle güncellendi</b> ve şu an <b>indirimde</b> 🔥 Benzer eğitimleri bir araştırın derim 🙏'},
 yuzsuz:{img:'yuzsuz.png',t1:'Yüzümü göstermek istemiyorum, o yüzden <b>Yüzsüz Pazarlama</b> eğitimi benim için çok özel 🎭',t2:'Yüzünü göstermeden güven nasıl oluşturulur, adım adım öğreniyorum 💛'}};
(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:1080,height:1920}});
for(const k in D){await p.goto('file://'+__dirname+'/kart.html');
await p.evaluate(([d])=>{document.getElementById('t1').innerHTML=d.t1;document.getElementById('t2').innerHTML=d.t2;document.getElementById('im').src=d.img;},[D[k]]);
await p.waitForTimeout(400);await p.screenshot({path:'hikaye-'+k+'.png'});}
await b.close();})();
