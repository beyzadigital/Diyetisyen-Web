# Moneyy Madam — Proje Devam Notu

Bu dosya, yeni bir Claude Code sohbetinde kaldığımız yerden devam etmek için yazıldı.
Son güncelleme: 2026-11-29 (yeni sohbete devam notu eklendi; EN ÜSTTEKİ "YENİ SOHBET İÇİN DEVAM NOTU" ve onu izleyen güncel kurallar eski bölümlerle çelişirse GEÇERLİDİR). Güvenilir olmayan ya da teyit edilmemiş bilgiler **[BELİRSİZ]** ile işaretlidir.

---

> **GÜNCEL GÖRSEL KURALLARI İÇİN `GORSEL_URETIM_KURALLARI.md` DOSYASINA BAK (2026-12-23).** O dosya, bu dosyadaki eski renk/karakter/panel/yazı notlarının yerine geçer; çelişkide o kazanır. Aşağısı geçmiş kayıt olarak durur.

## >>> YENİ SOHBET İÇİN DEVAM NOTU (2026-11-29) — ÖNCE BUNU OKU <<<

**Çalışma dalı:** `ccr-b9ba2115-35vh38` (depo `beyzadigital/Diyetisyen-Web`). PR açma, kullanıcı istemedikçe. Commit mesajlarının sonuna oturumun attribution satırları eklenir. Her üretimden sonra dosya depoya kaydedilip push edilir; kullanıcıya görseller sohbetten de gönderilir.

**Geçerli kurallar (hepsi dosyanın başındaki notlarda ayrıntılı; özet):**
1. **Boyut:** Her yeni görsel **4:5, 1792×2240** ("48 yaşında yoksulluk" gönderisi gibi). Çift panel ve son CTA slaytı da 4:5.
2. **Renk:** **Karartmalı amber.** Mekân, arka plan, diğer insanlar koyu amber-kahve gölgede; ana karakterler (gözlüklü kadın, şapkalı kadın, varsa patron) parlak amber ışıkta. Higgsfield'da stil referansı: `3c98e87f-f19d-4d21-ab5d-e8d48b029403` (karartmalı 48 yaş görseli). Soğuk lacivert/gri yok.
3. **Karakterler:** Karakter haritası `4fdbe9fa-14f0-48cb-88d3-0ca1dd0117f0` her üretimde referans. Gözlüklü kıvırcık saçlı kadın üst panel (influencer / ana karakter), şapkalı paltolu yüzü görünmeyen kadın alt panel (sayfa sahibi / "Madam").
4. **Önce sahne, yazı en son.** Sahnede yazı, balon, karartma şeridi, alt boşluk YOK; görsel kenardan kenara dolu.
5. **Yazı stili:** Baloo 2, beyaz harf + ~9 px siyah çerçeve + yazı çevresinde çok yumuşak hale, gradyan şeridi YOK, cümle başı büyük (gerisi küçük), 122 punto, alt/üst pay %6, **çift panelde her cümle tek satır** (≈ en fazla 26–27 karakter; sığmazsa FONTU KÜÇÜLTME, kullanıcıyı uyar ve kısa alternatif öner). Yalnızca son CTA slaytı uzun/çok satırlı olabilir (hesap adı ve vurgu kelime altın renkte, CTA blok alt kenara yapıştırılmaz). **Yazıyı ekleyen hazır araç:** `python3 -I dark-money/tools/yazi_ekle.py <yazisiz.jpg> <cikti.jpg> "Üst metin" "Alt metin"` (fontlar `dark-money/tools/fonts/`). CTA slaytı için `yazi_ekle.py cta ...` komutu kullanılır (uzun metni otomatik sığdırır).
6. **Hesap:** @moneyymadam. Referans hesap: @darkmoneyfilesai. Hashtag, paylaşım takvimi, büyüme analizi yapılmaz (kullanıcı elle yapıyor). Para yazımı `100$`.
7. **Üretim:** Higgsfield `gpt_image_2_6`, `quality: high`, `resolution: 2k`, `aspect_ratio: 4:5`, görsel başı 2 kredi (bakiye son bilinen ≈ 330; `balance` ile kontrol et). Aynı anda en fazla 4 iş. Referans yükleme: `media_upload` → `curl -X PUT -H "Content-Type: image/jpeg" -H "If-None-Match: *" --data-binary @dosya '<upload_url>'` (412 dönerse dosya zaten yüklenmiş demektir) → `media_confirm`. Sonuç indirme hostu: `d8j0ntlcm91z4.cloudfront.net` (bu ortamda erişilebilir). `d2ol7oe51mr4n9.cloudfront.net` (yüklenen medya URL'leri) ortamda ENGELLİ olabilir; karakter haritası gibi dosyaları kullanıcıdan yeniden istemek gerekirse iste. Higgsfield medya ID'leri süre sonunda silinebilir.
8. **Kullanıcıyla çalışma:** Türkçe, kısa ve net cevap. Üretilen her görseli indirip BAKARAK kontrol et, gördüğünü dürüstçe söyle; ölçülebilen şeyi (boyut, parlaklık, genişlik) tahmin etme, ölç. Büyük toplu üretimden önce maliyeti söyle. İstenmeyen yeniden üretim yapma ("yeniden üretme" denmişse yapma).

**Depodaki durum (hepsi push edildi):**
- `post1`–`post4`: eski gönderiler (post1–2: 3:4, post3–4: 4:5), dokunulmaz.
- `post5` (7 sayfa, "emek / para nereye gidiyor" serisi): yazısız + yazılı, 4:5, eski stil yazılarıyla.
- `post6` (influencer / yüzsüz sayfa serisi, 5 sayfa: dosya adları 1, 2, 3, 5, 6; sayfa 4 iptal edildi): yazısız + yazılı. **post6 yazılıları ESKİ stille (Inter ExtraBold, altın etiket, gradyan)** yazıldı; yeni stile geçirilmedi. Sayfa 1 ve 3'te laptop ekranı yapay olarak çizilmiş (betikler: `post6_laptop_instagram_ekrani.py`, `post6_sayfa3_laptop.py`).
- `dark-money/tools/`: `yazi_ekle.py` (GÜNCEL yazı aracı), `post1..post6_*.py` (eski yazı betikleri).

**Bekleyen / yarım işler (kullanıcıya sor):**
- **Gönderi 4 kapağı (patron/lider, sayfa 4)** karartmalı amber + yeni yazı stiliyle ("Bugün bitir bunu" / "Takılırsan bana sor") `post4/yazisiz/sayfa4.jpg` ve `post4/yazili/sayfa4.jpg` olarak KAYDEDİLDİ (eski aydınlık sürüm git geçmişinde). Gönderi 4'ün diğer sayfaları eski aydınlık/eski yazı stilinde.
- **Amber (aydınlık) 48 yaş denemesi** de depoda yok; kullanıcı sonradan karartmalı amber istedi (kural 2).
- post6 sayfa 1: gözlüklü kadının pozu (yanağı elinde) için kullanıcı karar vermedi; post6 sayfa 3'te göz altı moru sağ gözde net, sol gözde az belli. Mahremiyet slaytında (post6 sayfa 5) yazı çantayı kısmen örtüyor.
- İstenirse eski gönderilerin yeni boyut/renk/yazı stiliyle yeniden üretimi (kullanıcı açıkça istemedikçe yapma).

---

> **GÜNCEL BOYUT KURALI (2026-11-28, kullanıcı kararı; bundan önceki tüm boyut notlarının yerine geçer):** Bundan sonraki yeni gönderilerin hepsi **"48 yaşında yoksulluk" gönderisi (Gönderi 3) boyutunda, 4:5 (1792×2240 px)** üretilir (Higgsfield `aspect_ratio: "4:5"`, `resolution: "2k"`). Çift panelli sayfalar da, aynı gönderinin son CTA slaytı da bu boyutta olur (aynı kaydırmalı gönderideki bütün slaytlar aynı boyutta kalmalı). Mevcut gönderiler (1–6) yeniden üretilmez, olduğu gibi kalır. Tek satırlık yazılar profil ızgarasında yanlardan kesilmesin diye görsel genişliğinin en fazla ~%88'i kadar olmalı.

> **METİN KURALI (2026-11-28, kullanıcı kararı):** Çift panelli kaydırmalı sayfalarda her panelin metni **tek satır** olmalı (altın etiket ayrı satır olarak kalabilir; cümle tek satır). Metin tek satıra **normal punto ile sığmıyorsa fontu KÜÇÜLTME**, kullanıcıyı uyar ve cümleyi kısaltmak için öneri sun ("çok uzun, sığdırmak için küçültmem gerekir"). **Yalnızca son CTA slaytının metni uzun olabilir** (çok satırlı). Sebep: üstte ve altta çok satırlı yazılar gönderileri boğucu gösteriyor. Mevcut gönderiler yeniden üretilmeyecek; kural bir sonraki ve sonraki gönderiler için geçerli.

> **YAZI STİLİ KURALI (2026-11-29, kullanıcı ONAYLADI; önceki tüm yazı stili/gradyan notlarının YERİNE GEÇER; yeni gönderilere uygulanır):** **Yazı tipi:** Baloo 2 ExtraBold (Türkçe ş/ğ/İ destekli; dosyalar `dark-money/tools/fonts/`), **saf beyaz harf + harflerin etrafında siyah çerçeve (kontur ≈ puntonun %7,5'i, 4:5'te ≈ 9 px)** + **yazının hemen çevresinde çok yumuşak koyu hale** (elips, renk ≈ (8,6,5), yoğunluk %55, geniş yumuşatma; kenarı belli olmaz). **Gradyan şeridi KULLANILMAZ** (görseli kesik gösteriyor). Ölçüm: hale çerçeve dışındaki zemini üstte %26, altta %24 koyulaştırır, hale+çerçeve tek başına çerçeveden daha belirgin okunur. **Yazım:** cümle başı büyük harf, geri kalan küçük harf (her kelimenin baş harfi büyük olmak zorunda değil). **Boyut:** cümlenin görsel genişliğine oranı referanstaki "If you want freedom" ile aynı (%64) olacak şekilde ölçeklenir; 4:5 / 1792×2240 görselde ≈ **122 punto**. **Konum:** yazının alt kenarı alttaki panelde görselin altından, üstteki panelde ayırıcı çizgiden **`0.060 × yükseklik`** yukarıda, yatayda ortalı, tek satır. **Tek satır sınırı:** cümle (çerçeve dahil) görsel genişliğinin en fazla ~%88'i olabilir (≈ 26–27 karakter); fazlası için fontu KÜÇÜLTME, kullanıcıyı uyar ve kısaltma öner. **SON CTA slaytı (kullanıcı kararı 2026-11-29):** CTA çağrısı da AYNI stille (Baloo 2, beyaz harf, siyah çerçeve, yumuşak hale, gradyan yok) yazılır; yalnızca CTA slaytında metin uzun/çok satırlı olabilir ve **yalnızca CTA'da font metne göre küçültülür** (çift panel sayfalarda küçültme yasak kalır). Altın vurgu (hesap adı, çağrı kelimesi) altın rengi (240,196,104) ve %12 daha büyük; blok alt kenardan %6 yukarıda, en fazla görsel yüksekliğinin %26'sı. Araç: `python3 -I dark-money/tools/yazi_ekle.py cta <yazisiz.jpg> <cikti.jpg> "Paragraf 1" "Paragraf 2 *@moneyymadam*’ı ... *KARAKTER* yaz."` (yıldız içi altın; punto otomatik seçilir, 4:5'te örnek metinde 86 punto). **Hazır betik:** `dark-money/tools/yazi_ekle.py <yazisiz.jpg> <cikti.jpg> "Üst" "Alt"` (onaylı Gönderi 4 kapağı denemesiyle birebir aynı sonucu verir). Mevcut gönderiler yeniden üretilmez.

## >>> ARADA SIRADA "DEĞER KATAN İÇERİK" GÖNDERİSİ (2026-11-29, kullanıcı notu; genel kural DEĞİL) <<<

Satış tuzağı / karşılaştırma gönderilerinin arasına, ara sıra **tek panelli, öğretici** bir gönderi konur (örnek referans: richcardboard "Don't Get A 2nd Job Yet", 8 slayt). Kurallar yalnızca bu tür gönderi içindir:
- **Her slayt TEK panel**, 4:5, karartmalı amber. Slayt 1 ve son slaytta SADECE Madam; ara slaytlarda SADECE gözlüklü kadın.
- Kapak: altta kocaman başlık + altında aralıklı harfli alt başlık ve amber alt çizgi; Madam ortada kollarını kavuşturmuş, arkasında amber hale. Betik: `dark-money/tools/post10_kapak_yazi.py`.
- Ara slayt düzeni: üstte ince amber çerçeveli küçük şema kutusu, ortada büyük numaralı başlık + amber alt çizgi, altında kısa metin ve "Örnek:" satırı, en altta işi yaparken gözlüklü kadın. Yazılar karakterin üstüne binmesin; gerekirse karakter küçültülür.
- Yazı stili aynı (Baloo 2, beyaz, siyah çerçeve, hale); kullanıcının verdiği metinler aynen, istenmeyen yazı eklenmez. Gönderi görselleri `dark-money/images/post10/`.

---

## 0. Hızlı Özet

- Proje: Instagram için **kaydırmalı (carousel) gönderiler**. Para/işletme/kariyer konularında "gizli düzenleri" anlatan, çizgi film (2D illüstrasyon) tarzında görsel serisi.
- Hesap adı: **@moneyymadam** (sayfa adı "Moneyy Madam"). Karar verildi, görsellere eklendi.
- Referans (esinlendiğimiz) hesap: **@darkmoneyfilesai**. Aynı format, **kadın karakterlerle**, **Türkçe** metinle, **kendi amber renk paletimizle**.
- Şimdiye kadar **4 gönderi** üretildi (toplam 24 görsel). Hepsi yazılı ve yazısız hâlleriyle depoda duruyor. **Oran kuralı: yeni gönderilerde 4:5 (1792×2240, Gönderi 3 boyutu; güncel kural, yukarıdaki not); eski gönderiler olduğu gibi kalır.**
- Görsel üretim aracı: **Higgsfield** (model `gpt_image_2_6`). Yazılar yapay zekâyla değil, **Python/Pillow ile koda** eklenir (Türkçe harfler hatasız olsun diye).
- Her görselin sırası: **önce sahne (yazısız, boş balonlu/boş alt kısımlı) üretilir → onaylanır → yazı en son eklenir.**

> Not: Kullanıcı "animasyon" diyor, ama şu ana kadar üretilen şey **hareketsiz görsellerden oluşan kaydırmalı gönderilerdir**. Video/animasyon üretildiğine dair bir karar yok. **[BELİRSİZ: ileride video/animasyon isteniyor mu]**

---

## 1. Projenin Amacı ve Konsepti

- Referans hesabın kaydırmalı gönderilerini inceleyip aynı formatta **özgün, Türkçe** içerik üretmek. Birebir kopya değil: karakterler, diyalog ve konular değiştirilir.
- Format: her gönderi 5–7 sayfa. Her sayfada tek sahne ya da iki panel (üst/alt). Karakterler: **ön planda duran endişeli/merak eden ana kadın** + **arkada yüzü görünmeyen şapkalı kadın** (bilge yönlendirici/kılavuz figür).
- Dil: **Türkçe**. İngilizce metinler çevrilip biraz değiştirilerek kullanılır.
- Para birimi: **dolar simgesi rakamdan SONRA**: `100$`, `60$`, `2$`, `+2$`. "dolar" kelimesi yazılmaz, `$` simgesi kullanılır.
- Hesap adı gerektiren çağrı cümlelerinde **@moneyymadam** altın/gold renkle vurgulanır.

---

## 2. Hikâye ve Senaryo (Gönderi Gönderi)

### Gönderi 1 — Tüketici psikolojisi / şirketler seni nasıl daha çok harcatır (7 sayfa)
Konu: İndirim, kıtlık, ücretsiz kargo, paket fiyat, "üst satış", sosyal kanıt, sonunda harcama farkındalığı + takip çağrısı.
1. Mağazada elbise: 100$ üstü çizili, 60$.
2. Evde laptop başında: "son 2 ürün" (kıtlık), laptop ekranında çanta 139.99$ ve kırmızı "Sepete Ekle" butonu.
3. Masada laptop: ücretsiz kargo için 15$ daha ekle (kargo 5$).
4. Market rafı: 3 tanesi 24$ / 1 tanesi 10$ (mor lavanta ürünler).
5. Kafe: büyük boy +2$ (tabela).
6. Kafede laptop: "çok satan" (laptop ekranında mor "En Çok Satanlar" butonu, alt orta).
7. Yağmurlu sokak: elinde poşet ve fiş, takip çağrısı.

### Gönderi 2 — "Para nasıl kazanılır?" (şirketler gelirini nereden elde eder) (5 sayfa)
1. Sinema (patlamış mısır pahalı) 2. Ağda bantları (set ucuz, yedek bant pahalı — referansta jilet vardı, bizde ağda rolonu ve bantlar) 3. Ücretsiz oyun (kıyafet/oyun parası satışı, laptopta kadın avatarlı moda oyunu) 4. Telefon ve reklam (sponsorlu pembe topuklu reklamı) 5. Son sahne / takip çağrısı (yağmurlu sokak, kitaplı şapkalı kadın).

### Gönderi 3 — "X yaşında …, Y yaşında başlar" zaman çizgisi (referansta 7 sayfa; bizde 6 sayfa üretildi)
Her sayfa iki panel: üst panel = geleceğin sonucu, alt panel = başlangıç. Sayfa 1 yoksulluk, 2 pişmanlık, 3 liderlik, 4 servet, 5 obezite, 7 "takip ettiğin içerikler hayatına dönüşür". **6. sayfa kullanıcı tarafından bilerek atlandı, üretilmeyecek.**

### Gönderi 4 — Kötü patron / lider karşılaştırması (6 sayfa)
Her sayfa iki panel: üst = patron (sert patron kadın), alt = lider (şapkalı kadın). Konular (cümlelerden çıkarılan, kullanıcı açıkça belirtmedi): hasta/izin, zam, hafta sonu iş, iş yığını, işten ayrılma **[BELİRSİZ: kullanıcının koyduğu resmî konu başlıkları]**. Son sayfa tek görsel + takip çağrısı.

---

## 3. Karakter Tasarımları (SON ONAYLANAN)

**Karakter sayfası görseli (güncel):** Higgsfield medya ID `4fdbe9fa-14f0-48cb-88d3-0ca1dd0117f0` (kullanıcının 2. gönderide verdiği güncellenmiş karakter görseli). **[BELİRSİZ: Higgsfield bu medyayı ne kadar saklar; süresi dolarsa kullanıcıdan yeniden istenmeli]**

### Ana kadın (ön plandaki, kırmızılı)
- Kahverengi dağınık/kıvırcık topuz, **sarı (blond) röfleli** saç.
- **Yuvarlak siyah gözlük**, yanağında **ben (beauty mark)**.
- **Bordo (burgundy) düğmeli gömlek**, **krem pantolon**.
- Gönderi 2'den itibaren bu hâli kullanılır.
- Kıyafet değişiklikleri (yalnızca belirtilen yerlerde):
  - Gönderi 3, sayfa 3 ve 4 üst panel: **beyaz gömlek + lacivert kadın blazer ceketi**. Alt paneller bordo gömlek.
  - Gönderi 3, sayfa 5 üst panel: aynı yüzle **obez** (kıyafet aynı bordo gömlek/krem pantolon). Alt panel: **yeşil eşofman takımı** (koyu yeşil, beyaz yan şeritli), beyaz çorap.
  - Gönderi 3, sayfa 2 üst panel: siyah garson önlüğü.
  - Gönderi 1 (eski): bordo gömlek, krem pantolon (aşağıdaki not).

### Şapkalı kadın (arkadaki, yüzü görünmeyen)
- **Siyah geniş kenarlı şapka gözlerini örter**, **kırmızı dudaklar** görünür.
- Uzun dalgalı koyu kahverengi saç.
- Uzun siyah palto, altında siyah balıkçı/boğazlı üst.
- Referanstaki paltolu adamın pozlarını yapar (başparmak yukarı, kitap tutma, kollar kavuşturulmuş vb.). Kapalı **deri kitap** (küre amblemli) taşıyabilir.

### Patron kadın (yalnızca Gönderi 4)
- **Mor/erik rengi blazer ve pantolon**, beyaz fiyonklu bluz, altın küpe, topuz saç, kırmızı dudak, sert/kibirli bakış.

### ESKİ karakter versiyonu (artık kullanılmıyor)
- İlk karakter sayfası (medya ID `b881ec80-e00e-44ee-95a5-c0f7b1b8a840`): çillerli, **gözlüksüz**, benli olmayan ana kadın.
- **Gönderi 1'in 1–7. sayfaları bu eski karakterle üretildi.** Kullanıcı kararı: **Gönderi 1 yeni karakterle YENİDEN ÜRETİLMEYECEK.** Aktif karakter, gözlüklü ve benli olan güncel karakter sayfasıdır (yukarıdaki ID). Bundan sonraki her üretimde bu karakter kullanılır.

---

## 4. Onaylanan Görsel Stil ve Standartlar

- **Stil:** 2D çizgi film/anime illüstrasyon (kalın kontur, sıcak boyama). Referans hesaptakiyle aynı mantık.
- **GÖRSEL RENK KURALI (2026-11-29, kullanıcı kararı; bir önceki "karartılmaz" notunun YERİNE GEÇER):** Bütün gönderiler **4:5 (1792×2240)** ve renk olarak **karartmalı amber** üretilir: referans "48 yaşında yoksulluk" görseli (Higgsfield medya `3c98e87f-f19d-4d21-ab5d-e8d48b029403`). **Mekân, arka plan ve diğer insanlar koyu amber-kahverengi gölgeye alınır; ana karakterler (gözlüklü kadın, şapkalı kadın, varsa patron) parlak, sıcak amber ışıkta kalır** ve koyu zeminden öne çıkar. Koyu lacivert/gri soğuk tonlar kullanılmaz. Higgsfield isteminde bu referans stil için verilir ve "environment/background/other people darkened into deep warm amber-brown shadow, main characters bright and glowing in amber orange" yazılır.
- **Boyut KURALI (kullanıcı kararı): her gönderi, Dark Money referans sayfasının gönderi oranında yapılır.** Referans ekran görüntüleri yaklaşık 1290×1600 px, yani **4:5**. Yeni her görsel **4:5 (1792×2240 px)** üretilir.
  - Gönderi 3 ve 4: 4:5 (doğru).
  - **Gönderi 1 ve 2: 3:4 (1744×2336 px) üretildi** (başta referans oranını kontrol etmeden seçildi). **Kullanıcı kararı (son): bu iki gönderinin boyutu DÜZELTİLMEYECEK, olduğu gibi kalacak.** Kural yalnızca bundan sonraki yeni üretimler için geçerli: referans sayfanın post boyutu (4:5).
- **Her görselde:** Her kadının tam **iki eli** olacak (fazla el/yanlış anatomi sorun çıkardı, düzeltildi).
- **Görselin içinde yazılar:** Referanstaki İngilizce yazılar silinir. Gerekli sahne yazıları (etiket, ekran düğmesi, tabela) Türkçe ve kısa tutulur; sorun çıkarsa boş bırakılıp koda eklenir.
- **Yazı kuralı:** Güncel ve tek geçerli yazı stili dosyanın en üstündeki **"YAZI STİLİ KURALI"** notudur (Baloo 2 ExtraBold, saf beyaz, cümle başı büyük harf, yalnızca yazının altında gradyan; hazır betik `dark-money/tools/yazi_ekle.py`). Eski yazı tipi/biçimleri (Inter ExtraBold, büyük harfli krem yazı, balon içi yazı vb.) artık kullanılmaz. Hesap adı rengi altın (240,196,104).

---

## 5. Sahne Sahne Üretim Planı ve Son Metinler

### Gönderi 1 (3:4 kalacak; balonlu) — eski karakterle
| Sayfa | Sol balon | Sağ balon |
|---|---|---|
| 1 | 1 hafta önce 100$'dı, şimdi sadece 60$! | Önce yüksek fiyatı gösterirler. Böylece 60$ sana daha uygun gelir. |
| 2 | Son 2 ürün kalmış! Hemen almalıyım. | Bu mesaj kaçırma korkusu yaratır. Başka fiyatlara bakamadan aceleyle almana neden olur. |
| 3 | Ücretsiz kargo için 15$ daha eklemem lazım. | 5$ kargo ödememek için 15$'lık fazladan ürün alıyorsun. Tasarruf ettiğini sanırken daha çok harcıyorsun. |
| 4 | 3 tanesi 24$. Bu çok iyi bir fırsat! | Tanesi ucuz ama daha çok alıyorsun. Tek ürün yeterliyken 14$ fazladan ödüyorsun. |
| 5 | Büyük boy sadece 2$ fazla. | Buna “üst satış” denir. Biraz daha fazla öde, daha büyüğünü al der. Sen de alırsın. (Tabela: BÜYÜK BOY AL, SADECE +2$ FARKLA) |
| 6 | Herkes bunu alıyor, iyidir herhalde. | Mağazalar, seni ikna etmek için yorumları ve satış sayılarını gösterir. Başkalarının aldığını görmek, senin de almanı kolaylaştırır. |
| 7 | Ben tasarruf ettiğimi sanmıştım. | Ne kadar harcadığına da bak. **@moneyymadam** hesabını takip et, şirketlerin seni nasıl daha çok almaya ittiğini öğren. |

Sahne içi yazılar (görselde, yapay zekâdan gelen): fiyat etiketleri `100$ → 60$`, laptop `139.99$`, "Sepete Ekle" (2. sayfa), 3. sayfa ekranı "Ücretsiz kargo için 15$ ekle" / kargo 5$, 4. sayfa tabelalar "3 ADET 24$" / "1 ADET 10$", 6. sayfa mor düğme "En Çok Satanlar". Bunlar görselde rakamdan sonra `$` olacak şekilde düzeltildi.

### Gönderi 2 (3:4 kalacak; balonlu) — yeni karakterle, referans 2. gönderi görselleri
| Sayfa | Sol balon | Sağ balon |
|---|---|---|
| 1 (sinema) | Patlamış mısır neden bu kadar pahalı? | Film stüdyoları bilet gelirinden pay alır. Sinema, patlamış mısır gibi ürünlerin satışından daha fazla kazanır. |
| 2 (ağda) | Ağda rolonu ucuzdu. Neden sürekli yeni bant alıyorum? | Rolonu bir kez alırsın. Yeni bant aldıkça onlar para kazanmaya devam eder. |
| 3 (oyun) | Ücretsiz bir oyun nasıl para kazanır? | Oyuncular kıyafet, oyun parası ve başka ekstralar satın alabilir. |
| 4 (telefon/reklam) | Bu uygulamayı kullanmak için para ödemiyorum. | Şirketler sana reklam göstermek için ödeme yapar. Satın aldıkları şey senin dikkatin. |
| 5 (son) | Demek ürün, hikâyenin sadece bir parçası. | **@moneyymadam** (altın) / hesabını takip et. İşletmelerin parayı nasıl kazandığını anlatıyoruz. |

Sahne notları: 2. sayfada **jilet yok**, yerine ağda kutusu, rolon ve pembe bantlar. 3. sayfada **oyun kumandası ve fazla el kaldırıldı**, laptopta kadın avatarlı mor kıyafet oyunu ekranı. 4. sayfada pembe topuklu ayakkabı reklamı, telefon yandan görünür, ekranda **"Sponsorlu"** yazısı büyük (ekranda küçük bir saat "19:24" çıkmış, kaldırılmadı).

### Gönderi 3 (4:5, iki panel, alt yazılı; eski sürüm koyu, istenirse amber yeniden üretilir) — sayfalar 1,2,3,4,5,7 (6. sayfa bilerek yok)
| Sayfa | Üst yazı | Alt yazı | Sahne notu |
|---|---|---|---|
| 1 | 48 YAŞINDA YOKSULLUK, | 23 YAŞINDA BAŞLAR. | Yağmurlu sokak, mor omuz çantası (sırt çantası değil). Alt: barda gülen kadın |
| 2 | 44 YAŞINDA PİŞMANLIK, | 20 YAŞINDA BAŞLAR. | Üst: garson önlüklü kadın, akşam yemeği salonu. Alt: koltukta TV'ye kapılmış, elinde **kumanda**, dağınık cips/çikolata masası, kahve |
| 3 | 45 YAŞINDA LİDERLİK, | 22 YAŞINDA BAŞLAR. | Üst: beyaz gömlek + lacivert blazer, toplantı masası. Alt: bordo gömlek, flipchart sunumu |
| 4 | 40 YAŞINDA SERVET, | 19 YAŞINDA BAŞLAR. | Üst: beyaz gömlek + lacivert blazer, ofis, laptop. Alt: bordo gömlek, dağınık odada laptop |
| 5 | 52 YAŞINDA OBEZİTE, | 21 YAŞINDA BAŞLAR. | Üst: obez kadın muayene yatağında, doktor akciğer filmi. Alt: yeşil eşofmanla kanepede hamburger |
| 6 | — **bilerek atlandı** | — | Üretilmeyecek |
| 7 | 25 YAŞINDA TAKİP ETTİĞİN İÇERİKLER... | 45 YAŞINDA HAYATINA DÖNÜŞÜR. / TAKİP ETTİKLERİNLE BAŞLA. / OKULDA SANA ÖĞRETİLMEYEN PARA DERSLERİ İÇİN / **@moneyymadam** / HESABINI TAKİP ET. | Balkon + oturma odası, telefon |

Üst yazıların sonunda virgül, alt yazıların sonunda nokta var (referanstaki cümle iki panel boyunca devam eder). Kullanıcı nokta yazmıştı; ben virgül/nokta düzeni koydum. İtiraz gelmedi.

### Gönderi 4 (4:5, iki panel, diyalog alt yazılı) — 6 sayfa
| Sayfa | Üst panel (Patron) | Alt panel (Lider) |
|---|---|---|
| 1 | “Raporunu getir, sonra konuşalım.” | “Sen sağlığına bak, biz hallederiz.” |
| 2 | “Şu an zam konuşmanın sırası değil.” | “Emeğinin karşılığını birlikte değerlendirelim.” |
| 3 | “Beş dakikalık iş, hemen halledersin.” | “İyi hafta sonları, pazartesi görüşürüz.” |
| 4 | “Bunların hepsini bugün tamamlamanı istiyorum.” | “İlk günün, acele etme. Takıldığın yerde bana sor.” |
| 5 | “Senin yerini doldurmak zor olmayacaktır.” | “Yolun açık olsun. Seninle çalışmak güzeldi.” |

Sahneler: 1) hasta kadın yatakta telefonda, düşünce balonunda patron / diğerinde şapkalı kadın. 2) asansör önü (patron saatine bakıyor) / kafede şapkalı kadın finans raporu gösteriyor. 3) kanepede sandviç, patron "el sallama" düşüncesi / ofis önünde el sallayan iki kadın. 4) evrak yığını / ofiste kadın ve şapkalı kadın. 5) patronun odasında zarf bırakma / sarılma.
**Sayfa 6 (son, tek görsel):** Referanstaki adamın yerine **şapkalı kadın**, yağmurlu deniz kenarı terası, amber palet, alt beşte bir boş. Metin: “Kötü patronun önüne geçemezsin sanma; **KENDİ YOLUNU ÇİZEREK HAYATININ PATRONU OLABİLİRSİN.** Nasıl yapacağını öğrenmek için **@moneyymadam** hesabını takip et.” (Büyük/küçük harf ve altın renk referans son slayttaki gibi.)

---

## 6. Dosya Konumları

Depo: `beyzadigital/Diyetisyen-Web` (yerel: `/home/user/Diyetisyen-Web`). Çalışma dalı: **`claude/dark-money-dosya-dnd1vv`** (GitHub'a push edildi, **PR açılmadı**; kullanıcı istemedikçe açılmaz). `main` dalına dokunulmadı.

```
Diyetisyen-Web/
├── index.html, style.css, script.js, images/diyetisyen.jpg   ← ESKİ diyetisyen sitesi, DOKUNULMADI, Moneyy Madam ile ilgisi yok
├── Moneyy Madam.md                                           ← bu dosya
└── dark-money/
    ├── index.html, style.css, script.js, images/             ← ilk açılan BOŞ web sitesi iskeleti (koyu tema). Şu an kullanılmıyor [BELİRSİZ: web sitesi yapılacak mı]
    ├── tools/                                                ← yazı ekleme betikleri (aşağıya bak)
    └── images/
        ├── post1/yazili/ sayfa1..7.jpg   (3:4, düzeltilmeyecek)   |  post1/yazisiz/ sayfa1..7.jpg
        ├── post2/yazili/ sayfa1..5.jpg   (3:4, düzeltilmeyecek)   |  post2/yazisiz/ sayfa1..5.jpg
        ├── post3/yazili/ sayfa1,2,3,4,5,7.jpg (4:5) | post3/yazisiz/ sayfa1,2,3,4,5,7.jpg
        └── post4/yazili/ sayfa1..6.jpg   (4:5)   |  post4/yazisiz/ sayfa1..6.jpg
```
GitHub: `https://github.com/beyzadigital/Diyetisyen-Web/tree/claude/dark-money-dosya-dnd1vv/dark-money/images/`

### Yazı ekleme betikleri (`dark-money/tools/`)
Hepsi Python 3 + Pillow, `python3 -I betik.py` ile çalışır. Yazısız görsellerden yazılıyı üretir.
- `post1_yazi_ekle.py` — kullanım: `python3 -I post1_yazi_ekle.py <kaynak.png> <çıktı.png> <sayfa_no>`. Balon koordinatları ve metinler içinde. (Ekran görüntüsü ölçeği için koordinatlar 1493×2000 ekranına göredir, çarpan 1.17.)
- `post1_sayfa7_yazi.py` — 1. gönderi 7. sayfa CTA balonu (hesap adı altın).
- `post2_yazi.py` — 2. gönderi 5 sayfa.
- `post3_yazi.py` — 3. gönderi (alt yazılar, 7. sayfa CTA).
- `post4_yazi.py` — 4. gönderi diyalogları + son sayfa.
**Dikkat:** Betiklerin içindeki kaynak/çıktı yolları `/home/user/Diyetisyen-Web/dark-money/images/...` biçimindedir (`post1_yazi_ekle.py` hariç, o yolları argüman olarak alır). Yeni sohbette yol değişirse düzeltilmeli. Betikler yazısız `sayfaN.jpg` dosyasını okuyup yazılıyı üretir. 1. gönderinin 7. sayfası için, hesap adı içeren sürüm `post1_sayfa7_yazi.py` ile üretilir; `post1_yazi_ekle.py` 7. sayfayı hesap adı olmadan yazar, bu yüzden 7. sayfa için **`post1_sayfa7_yazi.py` sonradan çalıştırılmalıdır.**

---

## 7. Teknik Bilgiler (Higgsfield ve Ortam)

- **Araç:** Higgsfield MCP (`mcp__Higgsfield__generate_image`, `generate_image_batch`, `jobs_wait`, `show_generation_by_ids`, `media_upload`, `media_confirm`). Model: `gpt_image_2_6`, kalite `high`, çözünürlük `2k`, oran yeni üretimlerde **`4:5`** (post 1–2 eski üretimler `3:4`, değiştirilmeyecek).
- **Maliyet:** Görsel başı yaklaşık 2 kredi. Başlangıçta bakiye 438.9 kredi idi; **güncel bakiye bilinmiyor** **[BELİRSİZ]**. Üretimden önce maliyet söylemeyi bazı sahnelerde atladım; kullanıcıya hatırlatmak iyi olur.
- **Aynı anda en fazla 4 iş** gönderilebiliyor (limit aşılırsa `submission_failed`).
- **Referans yükleme akışı:** `media_upload` → URL'ye `curl -X PUT -H "Content-Type: image/jpeg" -H "If-None-Match: *" --data-binary @dosya` → `media_confirm`. Referans görselleri üretim isteminde `image_references` ile verilir; önceki üretimin job ID'si de referans olabilir (stil/renk tutarlılığı için).
- **Ağ izni (bulut ortam):** Ortam `diyetisyen-web` (`env_011qfLxEN5QmV57tLGmDRV3j`) izinli hostlar: `upload.higgsfield.ai` (yükleme), `d8j0ntlcm91z4.cloudfront.net` (üretilen görselleri indirme). Yeni sohbet farklı ortamda açılırsa bu iki host yeniden eklenmeli.
- **GitHub:** Claude'un depoya yazması için GitHub bağlantısı kullanıcı tarafından yetkilendirildi. Push: `git push -u origin claude/dark-money-dosya-dnd1vv`. Commit mesajlarına şu satırlar eklenir: `Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>` ve `Claude-Session: https://claude.ai/code/session_01DJnELRHxzPfAmkumJCzBBp`.
- **Üretilen görselleri inceleme:** Görsel indirilip `Read` ile bakılır; küçük harfli sahne yazılarını (örn. "Sepete Ekle") yapay zekâ bazen hatalı yazar, bu yüzden kritik yazılar koda bırakılır.
- **Faydalı Higgsfield medya ID'leri (süreleri dolmuş olabilir) [BELİRSİZ]:** güncel karakter sayfası `4fdbe9fa-14f0-48cb-88d3-0ca1dd0117f0`; amber stil referansı olarak kullanılan üretimler `354e5a6a-293a-44d1-9050-72fcf81f279f` (G3 s3), `657a6d1f-c188-41f9-897a-85538997c2a9` (G2 s4).

---

## 8. Üretim İş Akışı (her yeni sayfa için)

1. Kullanıcı referans sayfa görselini gönderir. Ekran görüntüsüyse sahne kısmı kırpılır (arayüz, "1/7" etiketi, yazılar ve ikonlar çıkarılır).
2. Referans + güncel karakter sayfası + bir önceki amber üretim Higgsfield'a yüklenir.
3. İstem: referanstaki kompozisyonu kadın karakterlerle yeniden kur; amber palet; **yazı/rakam/etiket yok**; balonlar boş; her kadın için iki el; uygun oran.
4. Üretilen görsel indirilir, **kontrol edilir**, kullanıcıya gönderilir, depoya (`postN/yazisiz/sayfaM.jpg`) kaydedilir, commit + push yapılır.
5. Kullanıcı sahneleri onaylayınca Türkçe metin birlikte netleştirilir, sonra betikle yazılar eklenir (`postN/yazili/`), kullanıcıya gönderilir, push edilir.

---

## 9. Tamamlanan İşler

- Hesap adı kararı: @moneyymadam ve tüm CTA yerlerine eklendi.
- Gönderi 1: 7 sahne + Türkçe balon metinleri + görsel içi fiyatların `$` düzeltmesi. (Eski karakterle.)
- Gönderi 2: 5 sahne (yeni karakter) + Türkçe metinler + hesap adı.
- Gönderi 3: 6 sahne (1,2,3,4,5,7) + alt yazılar + hesap adı.
- Gönderi 4: 6 sahne + diyalog metinleri + son sayfa metni.
- Tüm yazılı ve yazısız görseller depoya push edildi.

## 10. Tamamlanmamış İşler / Mevcut Durum

- **Gönderi 3, 6. sayfa:** Kullanıcı **bilerek atladı**. Üretilmeyecek, eksik sayılmaz.
- **Gönderi 1 eski karakterle kalacak:** Kullanıcı kararı, yeniden üretilmeyecek.
- **Gönderi 1 ve 2 boyutu (3:4):** Kullanıcı kararı, **düzeltilmeyecek.** Bekleyen iş değil.
- Ufak bilinen kusurlar, kullanıcı şikâyet etmediği için **düzeltilmedi**: G2 s3 laptop ekranında "3,250" (virgül, referansta nokta); G2 s4 telefon ekranında küçük "19:24" saat; yeşil eşofman koyu yeşil çıktı (G3 s5); G3 s7 alt panelde yazılar vücut/paltonun üstüne biniyor (karartma ile okunur).
- İlk kurulan `dark-money/` web sitesi iskeleti boş, kullanılmıyor. Web sitesi yapılıp yapılmayacağı **belirsiz**.
- **Hashtag, paylaşım takvimi ve referans hesabın büyüme analizi (kaç günde bir paylaşım, hangi ayda açıldı, 11 bin takipçiye nasıl ulaştı):** Kullanıcı bunları **Claude Code'dan değil, elle kendisi yapıyor** (sohbet dolduğu için). Claude Code'da bu işler **yapılmayacak ve beklenmiyor**. Kullanıcı açıkça isterse tekrar konuşulur.
- Gönderi açıklaması (caption) konusu kullanıcıyla netleştirilmedi **[BELİRSİZ: caption'ı kim yazıyor]**.

## 11. Son Yapılan Revizeler (kronolojik, en yenisi sonda)

- Dolar simgesi **rakamdan sonra** (`100$`). Önceki `$100` yazımı **kaldırıldı**.
- 1. gönderi 7. sayfa CTA: hesap adı için boşluk, hesap adı bulununca @moneyymadam eklendi.
- 2. gönderi: karakter güncellendi (gözlük, röfle, ben). "Jilet" yerine ağda ürünleri. Kumanda ve fazla el silindi. Telefon ekranı yandan, "Sponsorlu", pembe topuklu.
- 3. gönderi: önce amber ton + mor omuz çantası (sırt çantası değil); sonra kullanıcı çevrenin karartılmasını istedi (referanstaki gibi). Sayfa 3–4 üst panel beyaz gömlek + lacivert blazer. Sayfa 5 üst obez, alt yeşil eşofman.
- 4. gönderi: karartma **yok**; boş yazı kutuları **silindi**; son sayfada adam yerine şapkalı kadın.
- Son: hesap adı tüm CTA'lara eklendi.

## 12. Geçersiz Kılınan / Artık Yapılmayacak Kararlar

- Eski karakter (çilli, gözlüksüz) → artık yeni karakter kullanılıyor. Gönderi 1 eski karakterle **kalır** (yeniden üretilmeyecek).
- 3:4 oran → yeni üretimlerde **4:5** (Dark Money referans oranı). Gönderi 1–2 eski oranda **kalacak**, düzeltilmeyecek.
- "Gönderi 3'ün 6. sayfası eksik" düşüncesi → bilerek atlandı, eksik değil.
- "Referans hesap analizi / hashtag / takvim bu projede yapılacak" → kullanıcı elle yapıyor, Claude Code'da yapılmayacak.
- Metinde "dolar" kelimesi ve `$100` biçimi → artık `100$`.
- Hesap adı yer tutucuları ("[HESAP ADI]", boş balon) → artık **@moneyymadam**.
- Sepete Ekle düğmesi 6. sayfada → mor **"En Çok Satanlar"** düğmesi, alt ortada.
- Oyun konsolu/oyun kolu: G2 s3'te elinden silindi. G3 s2 alt panelde istenen şey TV **kumandası** (oyun konsolu değil).

## 13. Bundan Sonraki Yapılacak İşler

1. **Yeni gönderi referansları** geldikçe (kullanıcı gönderecek) Bölüm 8 iş akışını uygula. **Her zaman 4:5 (1792×2240) üret (güncel kural).**
2. Gönderi 1 ve 2'nin boyutuna dokunma (3:4 kalacak).
3. Kullanıcı isterse: PR açma (**açıkça istemedikçe açma**), caption yazımı.
4. Yapılmayacaklar: Gönderi 3'ün 6. sayfası, Gönderi 1'in yeni karakterle yeniden üretimi, Gönderi 1–2 boyut düzeltmesi, hashtag/takvim/büyüme analizi (kullanıcı elle yapıyor).

## 14. Çalışma Kuralları (kullanıcı tercihleri)

- **Önce sahne, yazı en son.** Yazıyı kullanıcıyla birlikte çevirip değiştirdikten sonra ekle.
- **Oranı varsayma:** Yeni görseller 4:5 (1792×2240, Gönderi 3 boyutu) üretilir (kullanıcı kararı, 2026-11-28).
- Üretim öncesi gerekli belirsizlik varsa kısa sor; kullanıcı "üret/başla" demeden pahalı toplu üretim yapma.
- Her görseli üretince **indirip kontrol et** ve ne gördüğünü dürüstçe söyle; doğrulayamadığını doğrulanmış gibi sunma.
- Kullanıcıya her görseli **buradan (sohbetten)** gönder; ayrıca depoya kaydet ve push et.
- Cevapları kısa, Türkçe ve net tut. Kullanıcı büyük harfle ve hızlı yazıyor; niyeti anla, gerekirse "şunu mu kastettin" diye işaretle.
- Aktif proje dosyalarını silme; yalnızca ekle/değiştir.

## 15. YAZI STİLİ, RENK, KARAKTER, SES — ÖZET (2026-12-01, yeni sohbete devir)

**Hesap:** @moneyymadam (Instagram, Türkçe, yüzsüz AI karakter, finans/içerik üretici sayfası). Gönderiler 4:5 (1792×2240); Reels/hikâye slaytları 9:16 (1080×1920).

**Renk / görsel dil:** "karartmalı amber" — koyu kahve/amber gökyüzü, turuncu ışıklı şehir, sıcak lamba ışığı. Reels/hikâye sahnelerinde karartma yok, amber arka plan korunur.

**Karakterler:**
- *Madam:* yüzsüz, geniş kenarlı koyu kahve fötr şapka gözleri örter, sadece kırmızı ruj + çene görünür, uzun dalgalı kestane saç, koyu kahve uzun palto + siyah boğazlı kazak. Şapka her karede kesilmeden görünmeli.
- *Gözlüklü influencer kadın:* çift panelli gönderilerde yalnızca üst panelde.
- Alt panel: Madam (veya ikisi). Tek panelli gönderi/sahnelerde yalnızca Madam.
- Gerçek marka logosu YOK (sahte logolar). Laptopta elma logosu çıkarsa kullanıcı karar verir, kendiliğinden yeniden üretme.

**Yazı stili (kod: `dark-money/tools/yazi_ekle.py`, font: `dark-money/tools/fonts/` Baloo 2 ExtraBold):**
- Beyaz dolgu, ≈%7,5 punto kalınlığında siyah çerçeve, yazı arkasında yumuşak koyu hale (elips), vurgu rengi altın (240,196,104).
- Çift panel/gönderi: tek satır metin, alta hizalı, genişlik ≤ %88; fontu küçültme, cümleyi kısalt.
- Hikâye/kapak slaytları (post 11): metin boş alana (üst veya alt), uzun metin otomatik küçülür (`dark-money/tools/post11_yazi.py`), yüz/şapka açıkta.
- Yazım: soru işaretinden önce boşluk ("mı ?"), cümlelerde tırnak yok (yalnızca post 9 başlıkları “…”), para biçimi `100$`, hashtag/takvim yok.
- Önce sahneler, yazı en son. Her görseli üretince/yazınca bakarak kontrol et. İstenmeden yeniden üretme.

**Madam'ın sesi (Reels):** kullanıcının kendi ElevenLabs sesi, dosya `dark-money/ses/madam_ses_v3.mov` (+ `madam_ses_v3.wav`). Modelin ürettiği ses kullanılmaz; dudak senkronu Higgsfield `sync_so` ile (≈3,6 kredi/sn), Seedance/Kling sesleri Türkçe değil. Gemini Omni Flash yerel Türkçe konuşur ama kullanıcının sesi tercih edildi. Reels sahneleri: 01, 08, 10 dudak senkronlu; kalan sahneler ffmpeg ile birleşti, altyazısız. Birleştirme betiği: `dark-money/reels1/uretim/build_nosub.py`. Reels kapağı: `dark-money/images/reels1/reels_kapak_final.jpg` (başlık "BU KADIN GERÇEK DEĞİL AMA HİKAYESİ GERÇEK").

**Otomasyon:** ChatPlace "KARAKTER" yorumu → takip kontrolü → 5 ücretsiz adım DM'i; Reels'e bağlı, aktif (ID 01a2309d-4528-722b-a532-dd4b2b5f95d2).

**Gönderi 11 (hikâye carousel, 9 slayt):** `dark-money/images/post11/{yazisiz,yazili}`. Metinler: 1 kapak "Yüzünü göstermeden de kendi hikâyeni anlatabilirsin."; 2 "…mesleğimde yaşadığım iş stresi, mobbing ve karşılığını bulmayan emeklerim beni zamanla oradan uzaklaştırdı."; 3–9 kullanıcı metinleri (betikte). Kapak görseli düşük çözünürlüklü (941×1672); upscale (2 kredi) kullanıcı isterse.

## 16. RENK KURALI — ARKA PLAN (2026-12-02, kullanıcı kararı; "karartmalı amber"in uygulanış biçimini DÜZELTİR)

- Koyu kahve-amber tonu (referans: kullanıcının "Bugün bitir bunu / Takılırsan bana sor" gönderisi, Higgsfield medya `7db4ef78-ae57-425c-bf5f-6683e71105db`) **yalnızca ARKA PLANA/MEKÂNA** uygulanır: duvar, pencere, raf, uzak mobilya koyu, soluk kahve-amber gölgede kalır.
- **Karakterler (Madam, gözlüklü kadın) ve ön plandaki NESNELER normal/doğal renklerinde** kalır: kırmızı araba, kırmızı çatılı krem ev, çelik gri zincir ve kilit, altın anahtar, beyaz zarf/defter, karakter sayfasındaki şapka/palto/saç renkleri. Üzerlerine turuncu/amber tonu ve ağır turuncu parıltı verilmez.
- Aşırı turuncu, doygun gökyüzü/ışık kullanılmaz; ton referanstaki gibi koyu ve sakin.
- Üretim istemine yazılacak cümle: "apply the dark brown-amber tone ONLY to the background/environment; main objects and character keep natural colours, not tinted amber/orange."
- Sahnelerde ilgili nesneler (araba, ev, zarf, anahtar vb.) birbirinden uzak dağılmaz, **yakın ve toplu** (bir grup halinde) gösterilir.
- **Madam renkleri (karakter sayfasına sadık, 2026-12-02):** şapka SİYAH, uzun palto SİYAH, siyah boğazlı kazak, saç koyu çikolata kahvesi dalgalı, ruj kırmızı. Üretimde "kahverengi palto/şapka" çıkarsa yanlıştır; istemde "black, not brown" yazılır. Arka plan tonu "koyu, soluk, düşük doygunluk; yalnızca çok yumuşak amber ışıltı" diye açıkça belirtilir (aksi halde doygun turuncu çıkıyor).
- **Yazı alanı kuralı (2026-12-02):** Çift panelli sahnelerde her panelin ALT %30'u yazı için sakin kalır: tüm önemli nesneler ve karakter panelin ÜST %65'inde olur; alt kısım sahnenin doğal devamı olan düz masa/zemin yüzeyidir (nesne, konfeti, zarf, fincan yok). Görüntü KESİLMEZ, bulanıklaştırılmaz, vinyet/düz bant yapılmaz; sahne alta kadar normal görünür. İstemde bu açıkça yazılır ("lower 30% plain wooden desk surface, no objects, natural continuation, no blur/vignette"). Sonradan Python ile nesne kaydırmak/küçültmek kötü sonuç verir; gerekirse sahne yeniden üretilir.

## 17. KESİN GÖRSEL KURALLAR — POST 13 İLE ONAYLANDI (2026-12-02, bundan sonraki TÜM üretimler; eski "karartmalı amber / doygun turuncu" notlarının YERİNE GEÇER)

1. **Arka plan rengi:** Post 13'te onaylanan koyu, soluk, düşük doygunluklu **koyu kahve** ton (referans örnek: `dark-money/images/post13/yazisiz/01.png`, 02, 04, 07). Eski doygun/parlak turuncu amber YOK. Mavi/gri soğuk ton YOK.
2. **Bu ton yalnızca arka plana/mekâna uygulanır.** Karakterlere (Madam: siyah şapka, siyah palto) ve nesnelere (araba, ev, zarf, kumbara, laptop vb.) uygulanmaz; onlar doğal renklerinde kalır.
3. **Yazı arkası:** Yazının geleceği alt bölgede çok karışık nesne/desen olmaz (yazı okunsun). Alt bölgenin illa sade zemin/masa yüzeyi olması ŞART DEĞİL; sahne doğal görünür, yalnızca yazıyı bozacak yoğun/karışık detay konmaz. Karakter ve ana nesneler mümkünse panelin üst ~%65'inde toplanır.
4. **Görsel ASLA kesilmez, kırpılmaz, bulanıklaştırılmaz; düz bant/şerit, vinyet, yazı kutusu/şablonu eklenmez.** Yazı görünsün diye görsele müdahale yok; çözüm yalnızca üretim isteminde kompozisyonu doğru kurmaktır. Sonradan Python ile kaydırma/küçültme/blur yapılmaz; gerekirse sahne yeniden üretilir.
5. Boyut her zaman 4:5 (1792×2240), çift panel; son slayt tek panel, sahne alta kadar doğal devam eder.
6. Üretimde karakter sayfası (`4fdbe9fa-…`; yüklenen kopya `8507c76e-209e-424c-b8f3-1ed233b84875`) ve renk referansı (`7db4ef78-ae57-425c-bf5f-6683e71105db`) image_references olarak verilir; istemde "background only dark muted brown, objects/character natural colours, black hat and coat" yazılır.

- **Post 13 sahne 2–6 olduğu gibi KALIR (kullanıcı kararı 2026-12-02), yeniden üretilmeyecek; kurallar bir sonraki gönderiler için.**

- **DÜZELTME — Madam renkleri (2026-12-02, kullanıcı):** Madam SİYAH DEĞİL; referans = kullanıcının "Bugün bitir bunu / Takılırsan bana sor" gönderisindeki şapkalı kadın (Higgsfield medya `7db4ef78-ae57-425c-bf5f-6683e71105db`): **sıcak koyu kahve fötr şapka (koyu bantlı), koyu çikolata-kahve uzun palto, altında siyah üst, kestane-kızıl dalgalı saç, kırmızı ruj**. Önceki "siyah şapka/palto" notu YANLIŞTI. Arka plan tonu referansı: Post 13 sahne 6 (`7db4…` değil, yüklenen `c6d65a0e-241f-4ee3-91e5-bb9747e163e6`): koyu, soluk çikolata-kahve, çok yumuşak amber ışıltı. Post 13 sahne 2–6'da Madam siyah çıkmıştı, olduğu gibi kaldı; sahne 1'in doğru renkli sürümü `post13/yazisiz/01_kahve_madam.png`.
- **Nesne rengi üretim tekniği (2026-12-02):** Model "arka plan kahve" deyince nesneleri de turuncuya boyuyor. Çözüm: istemde her nesnenin gerçek rengini tek tek yaz ("pure white envelopes, steel-grey chain and padlock, vivid red car, white walls + red roof house, bright gold key, multicolour confetti") ve "lit by neutral white daylight, no amber/orange/yellow/brown tint on objects; only the background is brown" ekle. Post 13 sahne 1 (`01_kahve_madam.png`) bu yöntemle üretildi.
- **KESİN RENK TARİFİ (2026-12-02, kullanıcı onayına sunuldu):** Madam ve MEKÂN kullanıcının kendi gönderisindeki gibi (Higgsfield medya `7db4ef78-…`, tek stil referansı): sıcak amber lamba ışığı, parlayan amber pencereler, altın-kahve yapraklar, kızıl-kestane saç, kahve şapka/palto üzerinde amber ışık yansıması. NESNELER (zarf, araba, ev, zincir, anahtar vb.) doğal nötr renklerinde kalır. Düz/soluk kahve arka plan YANLIŞTI; Post 13 sahne 1 son sürüm: `post13/yazisiz/01_kahve_madam_v2.png`.

## 18. NİHAİ RENK KURALI (2026-12-02, kullanıcı ONAYLADI — bundan sonraki TÜM üretimlerde geçerli; önceki tüm renk notlarının (Bölüm 16, 17'deki renk maddeleri, "siyah Madam", "soluk kahve arka plan") YERİNE GEÇER)

- **Karakter (Madam) rengi + ARKA PLAN/MEKÂN rengi = kullanıcının verdiği referansın YALNIZCA RENK TONU/IŞIĞI** (Higgsfield medya `7db4ef78-ae57-425c-bf5f-6683e71105db`; kullanıcının "Bugün bitir bunu / Takılırsan bana sor" gönderisi): sıcak koyu amber-kahve renk paleti ve yumuşak sıcak ışık. **Referanstaki ÖĞELER (yaprak, bitki, pencere, lamba, ofis vb.) kopyalanmaz; her mekâna cam/pencere/yaprak/bitki EKLENMEZ.** Mekân, sahnenin konusuna uygun kurulur (restoran, mutfak, mağaza, market…) ve yalnızca renk tonu referanstan alınır. Madam: kahve şapka (koyu bant), koyu çikolata-kahve palto, siyah üst, kızıl-kestane dalgalı saç, kırmızı ruj, sıcak ışıklı ten.
- **NESNELERE DOKUNULMAZ:** zarf, araba, ev, zincir, kilit, anahtar, laptop, kitap, fincan vb. kendi gerçek/doğal renklerinde kalır (amber/turuncu ton verilmez). İstemde her nesnenin gerçek rengi tek tek yazılır; "lit by neutral white daylight, no amber/orange tint on objects; only environment and character get the warm amber".
- Üretimde tek stil referansı olarak `7db4ef78-…` verilir (karakter sayfası gerekirse yalnızca şekil için).
- Diğer kurallar aynen sürer: 4:5, görsel kesilmez/bulanıklaşmaz/bant yok, yazı arkası çok karışık olmaz.
- Onaylı örnek: `dark-money/images/post13/yazisiz/01_kahve_madam_v2.png`.
- **Not (2026-12-02):** Renk referansı = yalnızca renk. Üretim isteminde "copy only the COLOUR PALETTE and lighting mood of the reference; do NOT copy its objects, plants, leaves or windows; do NOT add windows, plants or leaves unless the scene needs them" yazılır. Onaylı örnek `01_kahve_madam_v2.png`'deki pencere/yaprak/lamba ayrıntıları kural DEĞİL, o sahneye özgüdür.

## 19. RENK REFERANSI — KESİNLEŞTİ (2026-12-02, kullanıcı; Bölüm 16–18'deki renk maddelerinin YERİNE GEÇER)

- **Baz görsel (renk referansı): `dark-money/images/post13/yazisiz/01_final.png`** (= `01_kahve_madam_v2.png`; Higgsfield job `e76bb7c4-af31-42ad-bce7-a0bd0320d700`). Sonraki tüm üretimlerde RENK bundan alınır.
- **Nesneler:** doğal/normal renklerinde (zarf beyaz, araba kırmızı, ev beyaz+kırmızı çatı, zincir çelik gri, anahtar altın vb.).
- **Mekân (arka plan) ve karakter (Madam):** bu görseldeki amber-kahve renk/ışık havası. Madam: kahve şapka, koyu çikolata-kahve palto, siyah üst, kızıl-kestane saç, kırmızı ruj, sıcak ışıklı ten.
- **YALNIZCA RENK alınır.** Bu görseldeki öğeler (yaprak, bitki, pencere, lamba, kalemlik, ofis, koltuk) tüm görsellere eklenmez. Her sahnenin mekânı konuya göre YENİ tasarlanır (restoran, mutfak, market, mağaza…), yalnızca bu amber-kahve renk tonunda.
- Amber kısma denemesi (v3) kullanıcı tarafından reddedildi; amber v2 seviyesinde kalır.
- Bir sonraki gönderi: kullanıcı söyleyene kadar ÜRETME.

## 20. KARAKTERLER — KESİN (2026-12-07, kullanıcı; Bölüm 16–19'daki "kahve Madam" notlarının YERİNE GEÇER)

- **Karakter görünümü ve rengi YALNIZCA karakter sayfasından alınır: `dark-money/karakter/karakter_sayfasi.png`** (Higgsfield medya `8507c76e-209e-424c-b8f3-1ed233b84875`). Karakterler bu sayfadaki gibi KALIR, renkleri değişmez:
  - **Madam:** SİYAH geniş kenarlı fötr şapka (siyah bant), SİYAH uzun palto, siyah boğazlı kazak, siyah pantolon/bot, uzun dalgalı KOYU ÇİKOLATA-KAHVE saç, kırmızı ruj. Şapka ve palto kahverengi/kızıl çıkmaz; sıcak ışıktan yalnızca çok ince kenar parlaması olabilir.
  - **Gözlüklü kadın:** kıvırcık topuz saç (açık röfleli), yuvarlak koyu gözlük, yüzünde ben, bordo gömlek, bej pantolon, beyaz spor ayakkabı.
- **Sahne/arka plan rengi ayrı:** amber-kahve mekân tonu (Bölüm 19), nesneler doğal renkte. Karakter rengi mekân ışığına göre değişmez.
- İstemde karakter sayfası EN ÖNDE referans verilir, istemde "pure black hat and coat, NOT brown or reddish" yazılır. Kullanıcıdan her seferinde karakteri yeniden istemeyiz.
- **Post 15 (referans: @darkmoneyfilesai "Beyond the Clock — Faceless Pages", 6 slayt):** üst panel gözlüklü kadın farklı mesleklerde (çağrı merkezi, otel resepsiyon, tekstil atölyesi, benzin istasyonu, çiçekçi), alt panel Madam + gözlüklü kadın "yüzsüz sayfa kurma" faaliyetinde (karakter eskizi, laptopta sayfa açma, laptopta gönderi ızgarası, takipçi grafiği, kutlama); 6. slayt tek panel liman iskelesinde Madam. Konsept: referansla birebir aynı olmaz, özgünleştirilir. Alt paneller resim/ressamlık gibi değil, laptop/sayfa kurma temalı.

## 21. PANEL ÇİZGİSİ (BÖLÜCÜ) KURALI — KESİN (2026-12-14, kullanıcı; TÜM çift panelli üretimlerde)

- Çift panelli her 4:5 (1792×2240) görselde panel ayırıcı çizgi **tam ortada** olur: **üst panel 1116 px | çizgi 8 px (1116–1124) | alt panel 1116 px.** Çizgi merkezi ≈ 1120 (%50,0). Kullanıcının profil ızgarasında gönderiler yan yana durduğu için çizgiler hizalı olmak zorunda.
- Görsel üretim modeli paneli tam ortadan bölmeyi GARANTİ ETMEZ (ölçülen sapmalar: %45,3 – %51,3). Bu yüzden **her çift panelli sahne üretildikten sonra çizgi MUTLAKA ölçülür ve ortaya alınır**, sonra yazı eklenir. İstemde "equal height panels" yazmak yetmez.
- Araç: `dark-money/tools/bolucu_duzelt.py <png...>` (yerinde günceller; zaten ortadaysa dokunmaz). Panelleri GERMEZ: küçük panel büyütülüp yanlardan kırpılır, büyük panel alttan kırpılır. Sonra yazı betikleri yeniden çalıştırılır (`post15_yazi.py`, `post16_yazi.py` gibi) çünkü yazı konumu çizgiye göre hesaplanır.
- Sıra: (1) üret → (2) indir → (3) `bolucu_duzelt.py` → (4) kontrol et (görsele bak) → (5) yazıyı ekle. Yeni gönderilerde bu adımlar kullanıcı istemeden otomatik uygulanır.
- Tek panelli slaytlarda (son CTA) çizgi yoktur, bu kural uygulanmaz.
- Yayınlanmış gönderide Instagram görsel değiştirmeye izin vermez; eski gönderiler düzeltilecekse kullanıcı silip yeniden yükler.
- Ölçüm durumu (2026-12-14): Post 3, 4, 7, 8, 9: %49,8–50,1 (sorun yok). Post 13, 15, 16: %50,0'a alındı. Post 13'ün yayınlı kapağı (kullanıcının verdiği görsel) %48,7'de kaldı; Post 15'in yayınlı kapağı %45,3'teydi, düzeltilmiş hali kullanıcıda.
