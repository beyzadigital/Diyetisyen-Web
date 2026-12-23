# @moneyymadam — GÖRSEL ÜRETİM KURALLARI (GÜNCEL VE TEK GEÇERLİ SÜRÜM)

**Güncelleme:** 2026-12-23 (Post 13, 15, 16 sürecinde kullanıcının son kararları).
**Öncelik:** Bu dosya, `Moneyy Madam.md` içindeki ve önceki sohbetlerdeki tüm eski görsel/renk/karakter/panel/yazı notlarının YERİNE GEÇER. Çelişki varsa bu dosya kazanır.
**Kapsam:** Çift panelli slaytlar ve tek panelli (son / kapak) slaytlar. Instagram kaydırmalı gönderi (carousel), 4:5.

---

## 0. HIZLI ÖZET (60 saniyede)

1. **Boyut:** her görsel **4:5, 1792×2240**. Çift panelde çizgi **tam ortada**: üst 1116 px | çizgi 8 px | alt 1116 px.
2. **Karakterler** yalnızca **karakter sayfasından** alınır ve rengi DEĞİŞMEZ: Madam = **siyah** şapka + **siyah** palto; gözlüklü kadın = bordo gömlek, bej pantolon, topuz saç, yuvarlak gözlük, ben.
3. **Renk:** mekân ve ışık = **sıcak, koyu amber-kahve** (referans görselin yalnızca RENK tonu). **Nesneler doğal renginde** kalır. Altın/para derin **amber-bronz**, limon sarısı değil.
4. **Kompozisyon:** önemli şeyler panelin **üst %65'inde**, alt kısım sakin. Görsel **asla** kesilmez/bulanıklaştırılmaz/bantlanmaz (tek istisna: panel çizgisini ortaya alma).
5. **Sahnede yazı, rakam, logo YOK.** Yazı en son, kendi stilimizle (Baloo 2) eklenir.
6. **Üretimden sonra:** indir → bak → çizgiyi ölç ve ortaya al → karakter/renk kontrolü → yazıyı ekle → kullanıcıya gönder.
7. **İstenmeden yeniden üretme yok.** Kredi boşa harcanmaz; onaylı sahneye dokunulmaz.

---

## 1. HESAP VE GENEL ÇERÇEVE

- Hesap: **@moneyymadam** (Instagram, Türkçe). Yüzsüz yapay zekâ karakterlerle finans / içerik üretimi sayfası.
- Üslup: iki karakterli, 2D çizgi film / anime illüstrasyon, kalın kontur, sıcak boyama.
- Referans hesap: **@darkmoneyfilesai**. Onun carousel'lerinden **konu ve düzen** alınır, ama **birebir kopya yapılmaz** (bkz. Bölüm 5.6 özgünleştirme).
- Kullanıcı hızlı ve büyük harfle yazar. Niyeti anla, belirsizse tek cümleyle sor. Cevaplar **Türkçe, kısa, net**.

---

## 2. FORMAT VE TEKNİK

| Konu | Kural |
|---|---|
| Oran / boyut | **4:5, 1792×2240 px.** Çift panel, tek panel ve son slayt aynı boyutta (aynı gönderideki bütün slaytlar aynı boyut). |
| Model | Higgsfield `gpt_image_2_6`, `quality: high`, `resolution: 2k`, `aspect_ratio: 4:5`. |
| Maliyet | Görsel başına ≈ 2 kredi. Toplu üretimden önce maliyeti söyle, bakiyeyi `balance` ile kontrol et. |
| Eşzamanlı iş | En fazla **4** iş aynı anda. |
| Referans yükleme | `media_upload` → `curl -X PUT -H "Content-Type: image/..." -H "If-None-Match: *" --data-binary @dosya '<upload_url>'` → `media_confirm`. Referanslar istemde `medias` içinde `role: image_references` ile verilir. |
| Sonuç indirme | `d8j0ntlcm91z4.cloudfront.net` adresinden (`curl`), her seferinde boyutun **1792×2240** olduğu doğrulanır. |
| Higgsfield medya ID'leri | Süresi dolabilir. Yerel kopyalar depoda durur; gerekirse yeniden yükle. |
| Depo yerleşimi | `dark-money/images/postN/yazisiz/NN.png` (yazısız), `dark-money/images/postN/yazili/NN.jpg` (yazılı). Her üretimden sonra commit + push (PR yalnızca kullanıcı isterse). |
| Teslim | Her görsel **sohbetten gönderilir**; zip yerine, kullanıcı isterse **tek tek sırayla** (1, 2, 3…) yan yana. |

**Profil ızgarası:** Instagram 4:5 görseli ızgarada 3:4 merkez kırpar (yanlardan yaklaşık %3 kesilir). Bu yüzden tek satır yazı **görsel genişliğinin en fazla %88'i** olur (Bölüm 8) ve çizgi hizası önemlidir (Bölüm 6).

---

## 3. KARAKTERLER (KESİN)

**Tek kaynak:** karakter sayfası → depoda `dark-money/karakter/karakter_sayfasi.png` (Higgsfield medya ID `8507c76e-209e-424c-b8f3-1ed233b84875`). Karakterler **bu sayfadaki gibi KALIR**, renkleri ve kıyafetleri değişmez. Kullanıcıdan karakteri her seferinde yeniden isteme; sayfa üretimde **en önde** referans verilir.

### Madam (şapkalı, yüzsüz kadın)
- **SİYAH** geniş kenarlı fötr şapka (siyah bant), gözleri örter, **kırmızı ruj** görünür.
- **SİYAH** uzun yün palto, **siyah** boğazlı kazak, siyah pantolon ve siyah bot.
- Uzun, dalgalı **koyu çikolata-kahve** saç (kızıl/auburn değil).
- Şapka ve palto **kahverengi veya kızıla ÇIKMAZ**; sıcak lambadan yalnızca çok ince kenar parlaması olabilir.
- Duruş/poz sahneye göre değişir; yüz hiçbir zaman görünmez.

### Gözlüklü kadın (ana karakter / "influencer")
- Kıvırcık, topuz yapılmış kahverengi saç, açık sarı röfle.
- Yuvarlak koyu gözlük, yanağında küçük **ben**.
- **Bordo** düğmeli gömlek, **bej** pantolon, beyaz spor ayakkabı. Meslek sahnesinde üstüne önlük/yelek giyebilir (örn. yeşil yelek, krem çiçekçi önlüğü), altındaki bordo gömlek görünür.

### Hangi karakter hangi panelde?
- **Her gönderide kullanıcı belirler; genel kural DEĞİLDİR.** Örnekler: Post 15 = üstte gözlüklü kadın, altta gözlüklü kadın + Madam. Post 16 = iki panelde yalnızca Madam. Kullanıcı söylemeden "şu karakter şu panelde olur" diye bir kural uydurma / kaydetme.
- Her kadının tam **iki eli** olur; anatomi doğru olmalı (fazla/eksik el, kopuk kol, kolun gövdeden geçmesi gibi hatalar kontrol edilir).

---

## 4. RENK (KESİN)

### 4.1 Üç ayrı katman
| Katman | Renk |
|---|---|
| **Mekân / arka plan / ışık** | Sıcak, koyu **amber-kahve**: koyu çikolata-kahve gölgeler, çok yumuşak sıcak lamba/pencere ışığı. Doygun turuncu YOK, mavi/gri/lacivert soğuk ton YOK. |
| **Karakterler** | Karakter sayfasındaki renkler (Madam siyah, gözlüklü kadın bordo+bej). Mekân ışığıyla **boyanmaz**. Ten sıcak ışıkta sıcak görünebilir. |
| **Nesneler** | **Doğal, nötr gerçek renkleri.** Amber/turuncu/sarı ton verilmez. |

### 4.2 Nesne renkleri (örnek tablo; her istemde tek tek yazılır)
zarf ve kâğıt = **saf beyaz**; zincir/kilit/laptop = **çelik-gümüş gri**; araba = **canlı kırmızı**; ev = beyaz duvar + kırmızı çatı + mavi-gri kapı + yeşil çalı; fincan = **beyaz porselen**; fidan = **yeşil**; banknot = **soluk yeşil**; defter = beyaz sayfa + siyah kapak; konfeti = canlı çok renkli.
**İstisna (kullanıcı kararı):** altın külçe, bozuk para, altın şah taşı gibi **altın öğeler derin AMBER-BRONZ** (yanmış bakır-altın, düşük doygunluk) olur. **Parlak limon sarısı olmaz** (sahneyi "çok sarıya" kaçırıyor).

### 4.3 Renk referansı = YALNIZCA RENK
- Renk referansı olarak **en son onaylı sahne** verilir (şu an: Post 16 sahne 1 → depoda `dark-money/images/post16/yazisiz/01.png`, Higgsfield job `22871dd0-45f8-4315-910f-c39cf4cde9e3`; kökeni: Post 13 sahne 1 → `dark-money/images/post13/yazisiz/01_final.png`).
- Referanstan **sadece renk paleti ve ışık havası** alınır. Referanstaki **nesneler, bitkiler/yapraklar, pencere, lamba, kalemlik, ofis, koltuk KOPYALANMAZ**; her mekân sahnenin konusuna göre yeni tasarlanır (restoran, mutfak, market, mağaza, kasa vb.). Mekâna sebepsiz pencere/yaprak/bitki eklenmez.
- **Amber seviyesi** onaylı referanstaki gibidir: ondan daha turuncu/doygun olmasın, "kısılmış" soluk bir versiyon da olmasın (kısma denemesi reddedildi).

### 4.4 Renk için zorunlu istem cümleleri
```
Use the reference image ONLY for its COLOUR PALETTE and lighting mood (warm dark amber-brown
environment, soft warm lamp glow). Do NOT copy its objects, plants, leaves, windows, lamps or layout.
The environment and lighting are warm dark amber-brown, muted, NOT saturated orange, no blue/grey cast.
Characters keep the exact colours of the character sheet: Madam = PURE BLACK wide-brim fedora and
BLACK long wool coat, NOT brown or reddish; dark chocolate-brown hair; red lips.
ALL objects keep their own true neutral colours as if lit by neutral white daylight, with NO amber,
orange, yellow or brown tint (list each object's colour). Gold/coins = deep amber-bronze, not lemon yellow.
```

---

## 5. KOMPOZİSYON VE SAHNE

### 5.1 Çift panel yerleşimi
- İki panel **eşit yükseklikte**, aralarında ince koyu ayırıcı çizgi (Bölüm 6).
- Karakter ve ana nesneler **panelin üst ~%65'inde** toplanır. Panelin alt ~%30'u yazının geleceği yerdir: sahnenin **doğal devamı**, sakin, yoğun detaysız.
- Alt bölgenin illa **düz masa/zemin** olması şart değil; sahne doğal görünür, tek koşul yazıyı okunmaz yapacak **çok karışık nesne/desen** olmamasıdır. (Tipik tuzaklar: alt bantta poşet, kutu, zarf, defter, kupa, halı, konfeti.)
- Birbiriyle ilgili nesneler dağınık değil, **yakın ve toplu bir grup** hâlinde.

### 5.2 Görüntüye müdahale yasağı
- Yazı okunsun diye görsel **kesilmez, kırpılmaz, bulanıklaştırılmaz**, **düz bant/şerit, vinyet, yazı kutusu/şablonu** eklenmez. Çözüm yalnızca **üretim isteminde doğru kompozisyonu kurmaktır**. Sonradan Python ile nesne kaydırma/küçültme/blur kötü sonuç verir; gerekirse sahne yeniden üretilir (kullanıcıya sorarak).
- **İzin verilen tek müdahale:** panel çizgisini ortaya alma (Bölüm 6) ve kullanıcı özellikle isterse ekran/etiket içeriği düzenleme (Bölüm 9).

### 5.3 Sahnede yazı yok
- Sahne görselinde **yazı, harf, rakam, etiket, tabela, logo, para birimi harfi YOK**. (Simge serbest: kalp, takvim, grafik oku, ev/kaplumbağa simgesi gibi; metinsiz.) Boş çek/zarf serbest.
- **Gerçek marka logosu yok** (sahte/genel tasarım). Laptopta elma logosu çıkmaz. Arabada tanınır marka amblemi çıkmaz.

### 5.4 Sahne konsepti (yüzsüz sayfa / içerik üretimi temalı)
- Sayfa kurma sahneleri **laptop / telefon / içerik üretimi** üzerinden anlatılır. **Ressamlık, tablo, manzara fotoğrafı, halı üstü resim sergisi gibi konsept dışı sahneler yapılmaz.**
- Karakter bir çizim yaparken (eskiz) çizim **kendi karakterinin/portresinin** olur; **Madam'ı çizmez** (gözlüklü kadın kendi portresini çizer).
- Kumbara: **domuz YOK**; **kaplumbağa** kumbara/simge kullanılır (kullanıcı tercihi).
- Başparmak yukarı pozu referansta olsa bile **kopyalanmaz** (alkış, elini göğsüne koyma gibi farklı jestler).

### 5.4b Meslek / mekân çeşitliliği
- "9-5 / zor iş" panelinde meslek ve mekân **her gönderide ve her slaytta farklı** olur (çağrı merkezi, otel resepsiyonu, tekstil atölyesi, benzin istasyonu, çiçekçi gibi). Referanstaki işlerle (depo, kafe, bulaşık, market kasası, pastane) aynı olmaz.

### 5.5 Pozlar
- Poz ve mekân her sahnede **farklı**; aynı pozu/mekânı tekrar etme. Yüz/şapka asla kesilmez.

### 5.6 Referanstan özgünleştirme (en sık hata!)
Kullanıcı birçok kez "birebir aynı olmuş, özgün değil" dedi. Referans carousel'den **konu ve akışı** al, ama:
1. Slayt başına **sahneyi, mekânı, mesleği, nesneleri değiştir**; aynı konuyu başka sahneyle anlat.
2. Karakter yalnızca bizim karakterlerimiz (referanstaki adam/şapkalı adam yerine Madam ve gözlüklü kadın).
3. Metni önce **Türkçesiyle birebir çevir**, yanına **bizim biraz değiştirilmiş sürümümüzü** koy; kullanıcı onaylar.
4. Son slayttaki poz/mekân referanstan farklı olur (örn. teras → liman iskelesi → eski taş kasaba sokağı).

---

## 6. PANEL ÇİZGİSİ (BÖLÜCÜ) KURALI (KESİN)

- Çift panelli her 4:5 görselde ayırıcı çizgi **tam ortada**: **üst panel 1116 px | çizgi 8 px (1116–1124) | alt panel 1116 px.** Çizgi merkezi ≈ **1120 (%50,0)**.
- Neden: kullanıcının profil ızgarasında gönderiler yan yana durur; çizgiler hizalı değilse "biri altta biri üstte" görünür.
- **Model paneli tam ortadan bölmeyi GARANTİ ETMEZ** (ölçülen sapma %45,3 – %51,3). Bu yüzden her çift panelli sahne üretildikten sonra çizgi **mutlaka ölçülür ve ortaya alınır**; istemde "equal height panels" yazmak yetmez.
- **Araç:** `python3 -I dark-money/tools/bolucu_duzelt.py <png> [<png> ...]` (yerinde günceller, zaten ortadaysa dokunmaz). Çizgiyi parlaklığa bakarak bulur (satır ortalaması <22, sapma <10, kalınlık 6–16 px). Panelleri **germez**: küçük panel büyütülüp yanlardan kırpılır, büyük panel alttan kırpılır.
- **Mutlaka sıra:** (1) üret → (2) indir → (3) `bolucu_duzelt.py` → (4) görsele bak → (5) yazıyı ekle. Yazı konumu çizgiye göre hesaplandığı için çizgiyi ortaya aldıktan **sonra** yazı betiği yeniden çalıştırılır.
- Tek panelli slaytlarda çizgi yoktur, bu kural uygulanmaz.
- Yayınlanmış gönderide Instagram görseli değiştirmeye izin vermez; eski gönderi düzeltilecekse kullanıcı gönderiyi silip yeniden yükler (beğeni/yorum gider). Bunu kullanıcıya hatırlat, kendiliğinden öneri olarak sun.

---

## 7. TEK PANELLİ SON SLAYT (CTA) KURALLARI

- 4:5, **tek panel**, çizgi yok. Genelde yalnızca **Madam**.
- Sahne alta kadar **doğal devam eder** (düz bant/kesik yok). Madam görselin **üst ~%65'ini** doldurur; alt ~%30–35 yalnızca **paltosu ve zemin**: sakin, parlak nesne/desen/mobilya yok (çok satırlı yazı oraya gelecek).
- Poz: üç çeyrek arkadan, başı omzu üstünden kameraya dönük (şapka gözü örter, ruj görünür); bir elinde kapalı kitap veya şemsiye, diğer eli cebinde. **Başparmak yukarı yok.**
- Mekân (gönderi başına farklı): yağmurlu gece teras / liman iskelesi / eski taş kasaba sokağı. Işık amber-kahve; mavi/gri yok.
- Sahne üstüne yazı kutusu/şablon çizilmez; yazı sonradan eklenir (Bölüm 8.3).

---

## 8. YAZI KURALLARI

### 8.1 Stil (kesin)
- Yazı tipi **Baloo 2 ExtraBold** (`dark-money/tools/fonts/`), **saf beyaz** dolgu, harf çevresinde **siyah çerçeve ≈ punto × %7,5**, yazının çevresinde çok yumuşak **koyu hale** (elips, renk ≈ (8,6,5), yoğunluk %55). **Gradyan şeridi YOK.**
- Vurgu/hesap rengi **altın-amber** (altın (240,196,104); `@moneyymadam` son slaytta amber). Vurgu kelimesi %12 daha büyük olabilir.
- Hazır araç: `dark-money/tools/yazi_ekle.py` (`run` = çift panel, `cta` = uzun çok satırlı). Gönderiye özel betikler: `post16_yazi.py` (çift panel), `post16_sayfa5_yazi.py` (son slayt).

### 8.2 Çift panel
- Her panelde **tek satır**, yatayda ortalı. Taban punto **122**. Alt panelde yazının alt kenarı görsel altından, üst panelde ayırıcı çizgiden **0,06 × yükseklik** yukarıda.
- Satır (çerçeve dahil) **görsel genişliğinin ≤ %88'i**.
- Cümle sığmıyorsa **fontu KÜÇÜLTME**: kullanıcıyı uyar, daha kısa alternatifleri öner.
- **İstisna:** kullanıcı referansın Türkçesinin **aynen** yazılmasını isterse, o slaytta üst ve alt yazı **aynı punto**ya küçültülür, en uzun satır ≤ %88 olacak şekilde. Kullanıcıya hangi puntoya düştüğünü söyle (Post 16: 78–106 punto arası). Çok uzun cümleyi yine de kısaltma öner.
- Metin **sade, konuşma diline yakın** olmalı. Sıkıştırıp "zor alışılır / saçma" hâle getirme; kullanıcıya birkaç seçenek ver, o seçsin.
- Yazı yeri sahneyle çakışıyorsa (nesne/karakter üstüne biniyorsa) bunu **dürüstçe söyle**; yazıyı küçültüp/kaydırıp sahneyi bozma.

### 8.3 Son slayt (CTA)
- Çok satırlı olabilir, aynı stil. Blok alt kenardan yaklaşık **%7** yukarıda, toplam yükseklik görselin ≈ %25–35'i, en geniş satır ≤ %88.
- Satır büyüklükleri: ana cümle büyük, "Daha fazla öğrenmek için" orta, **`@moneyymadam` en büyük** (amber), "’ı takip et" küçük. Hesap adı küçük kalmaz.
- Son satırlar **aynı kelimeyle bitmez** ("öğren / öğren" tekrarı yapma). **Riskli/kazanç vaadi yok** ("yeni bir kazanç yolu yarat" gibi ifadeler reddedildi). Kullanıcının verdiği metin **aynen** yazılır, istemediği cümle eklenmez.

### 8.4 Yazım
- Para: **`100$`** (rakamdan sonra, "dolar" kelimesi yok).
- Soru işaretinden önce **boşluk**: `mı ?`, `ister misin ?`.
- Cümleler tırnak içine alınmaz (yalnızca kullanıcının özellikle istediği başlıklarda “…”).
- Metin kullanıcının onayladığı yazımla **aynen** yazılır (büyük/küçük harf dahil, örn. "4 Dil.", "28 Modül.").
- Hashtag yok (görsel içinde). Caption hashtag'i yalnızca kullanıcı isterse.

### 8.5 Caption (özet)
- Referans captionın **yapısı** korunur (büyük harfli başlık, kısa paragraflar, "bunu gönder" çağrısı), kelimeler/örnekler konuya göre değişir; referans captionın tamamı görünmüyorsa **uydurma**, kullanıcıdan iste.
- Kapanış: `@moneyymadam hesabını takip et` + `Kendi markanın Madam’ı ol 👑`. Rakam varsa "rakamlar örnektir, vaat değildir" uyarısı. Gelir/zenginlik vaadi içeren hashtag yok (örn. #ekgelir, #parakazan değil).

---

## 9. EKRAN / ETİKET İÇERİĞİ (KULLANICI İSTERSE)

- Üretim modeli ekran içeriğini genelde saçma/boş üretir. Ekranda "Instagram sayfası/gönderisi" gerekiyorsa **sahneyi yeniden üretmek yerine** ekranı **düzenleyerek** doldur (perspektif dönüşümüyle): üstte **Instagram logosu**, kullanıcı adı, sayılar (kullanıcının dediği, örn. **100 B takipçi**), profil ızgarası veya gönderi.
- İçerik görselleri karakter sayfasındaki **gözlüklü kadının** farklı pozları/ifadeleri olur. Parmaklar ekranın önünde kalmalı (maske).
- Araçlar: `dark-money/tools/post15_ekran.py` (profil ızgarası), `post15_ekran2.py` (tek gönderi). Ekranın dört köşesi önce **ölçülür**, tahmin edilmez.

---

## 10. İŞ AKIŞI (HER YENİ GÖNDERİDE)

1. **Referans:** kullanıcı @darkmoneyfilesai ekran görüntülerini atar. Kaç slayt, hangileri çift/tek panel, kimin hangi panelde olacağı **sorulur / kullanıcı söyler**.
2. **Metin önce:** referansın metnini **Türkçeye çevir** + yanına **özgünleştirilmiş sürümü** koy; çift panelde tek satıra sığıp sığmadığını **ölç** (punto/genişlik). Kullanıcı onaylayana kadar üretme.
3. **Sahne tarifi:** her slayt için üst/alt panel sahnesini **kısa** yaz (karakter, mekân, nesneler, yazı alanı). Onay iste.
4. **Üretim:** önce **1. sahne** (karakter sayfası + renk referansı ile). Kullanıcı beğenince kalanlar (en fazla 4 eşzamanlı).
5. **Kontrol (her görsel):** indir → boyut 1792×2240 mi → **bak** → Madam siyah mı, gözlüklü kadın doğru mu → mekân amber-kahve mi, nesneler doğal mı → elde 2 el, anatomi → sahne yazısı/logo yok mu → **çizgiyi ölç ve ortaya al** → yazı alanı karışık mı. Gördüğünü **dürüstçe** söyle; doğrulayamadığını doğrulanmış gibi sunma. Küçük önizlemeye bakıp "tam boyutta baktım" deme.
6. **Düzeltme:** kullanıcı bir şeyi değiştirmek isterse **yalnızca o şeyi** değiştir (tek değişiklik yöntemi, Bölüm 11.3); onaylı sahneyi yeniden üretme.
7. **Yazı:** çizgi ortada olduktan sonra yazıları ekle; kullanıcıya gönder.
8. **Teslim/kayıt:** dosyalar depoya (`yazisiz`/`yazili`), commit + push; kullanıcıya tek tek sıralı gönder. Sonra caption.

---

## 11. İSTEM ŞABLONLARI (Higgsfield `gpt_image_2_6`, 4:5, 2k, high)

`medias` (hepsi `image_references`): **[1] karakter sayfası** (`8507c76e-209e-424c-b8f3-1ed233b84875`), **[2] renk referansı** (en son onaylı sahne). Sıra önemli: karakter sayfası ilk.

### 11.1 Çift panel
```
Vertical 4:5 two-panel illustration (top and bottom panel, equal height, thin dark divider line in the
exact vertical middle), sharp 2D cartoon/anime style with thick outlines, same illustration style as
reference image 2.
Reference image 1 is the CHARACTER SHEET: <Madam / glasses woman / both> must look EXACTLY like on the
sheet. Madam: PURE BLACK wide-brim fedora with black band covering her eyes, red lips visible, long wavy
DARK CHOCOLATE-BROWN hair, BLACK long wool coat over a black turtleneck, black trousers and boots; hat and
coat near-black charcoal, NOT brown or reddish. Glasses woman: curly auburn bun with light streaks, round
dark glasses, small mole, maroon shirt, beige trousers.
Reference image 2 is used ONLY for its COLOUR PALETTE and lighting mood: warm dark amber-brown
environment, soft warm lamp glow; do NOT copy its composition, characters, objects, plants or windows.
<who appears in which panel>. Environment gets the warm amber-brown tone (muted, not saturated orange, no
blue/grey). ALL OBJECTS keep their own true natural colours as if lit by neutral white daylight, no amber
tint: <object: colour list>. Gold/coins = deep amber-bronze, not lemon yellow.
TOP PANEL: <scene>. BOTTOM PANEL: <scene>.
Keep all important subjects in the upper 65% of each panel; the lower part of each panel is a calm natural
continuation with no busy objects or patterns (a line of text goes there later). No blur, no vignette, no
flat bands, no text box.
Two hands per person, correct anatomy. No readable text or letters, no numbers, no logos.
```

### 11.2 Tek panel (son slayt)
```
Vertical 4:5 single full illustration, sharp 2D cartoon/anime style with thick outlines, same illustration
style as reference image 2. Reference image 1 is the CHARACTER SHEET: Madam exactly as on the sheet (PURE
BLACK fedora and coat, dark chocolate-brown wavy hair, red lips; NOT brown or reddish). Reference image 2:
COLOUR PALETTE only (warm dark amber-brown, soft warm glow).
SCENE: <location, rainy night, warm lanterns, warm brown-amber night tones, no blue/grey cast>. Madam
stands left-centre in three-quarter view, body turned slightly away, head turned toward the camera (brim
covers her eyes, red lips visible), one hand holding <closed book / closed umbrella>, the other hand in her
coat pocket; NO thumbs-up. Natural composition continuing to the bottom edge, no flat bands, no blur, no
vignette; Madam fills the upper 65% and the lower 30% is just her long coat and calm wet ground (text goes
there later). Two hands correct anatomy. No readable text, no logos.
```

### 11.3 Tek değişiklik yöntemi (onaylı sahnede tek şeyi düzeltmek)
Onaylı sahnenin job ID'sini **tek referans** ver:
```
Recreate the reference image EXACTLY: identical composition, identical two panels, identical characters
(same poses, hand positions, faces), identical objects, colours and lighting.
THE ONLY CHANGE: <tek değişiklik>. Do not change anything else. Two hands per person.
No readable text or letters, no logos.
```
Sonra eski/yeni sürümü **yan yana** koyup bak; küçük sapmalar olabilir, "piksel piksel aynı" deme. Çizgi kayabilir → Bölüm 6'yı yeniden uygula.

---

## 12. KALİTE KONTROL LİSTESİ (göndermeden önce)

- [ ] 1792×2240 (4:5).
- [ ] Çift panelde çizgi 1116–1124 (ölçüldü / `bolucu_duzelt.py` çalıştı).
- [ ] Madam: siyah şapka + siyah palto + koyu çikolata-kahve saç + kırmızı ruj; gözlüklü kadın karakter sayfasına uygun.
- [ ] Mekân/ışık amber-kahve (soluk kahve değil, doygun turuncu da değil; mavi/gri yok).
- [ ] Nesneler doğal renkte; altın amber-bronz.
- [ ] Her kadında 2 el, anatomi doğru; şapka/yüz kesik değil.
- [ ] Sahnede yazı/rakam/logo yok; domuz kumbara yok; konsept (laptop/sayfa kurma) doğru.
- [ ] Önemli şeyler üst %65'te; alt %30 sakin; görüntü kesilmemiş/bulanık değil.
- [ ] Meslek/mekân/poz referanstan ve diğer slaytlardan farklı.
- [ ] Yazılar onaylı metinle **aynen**, tek satır ≤ %88, para `100$`, "mı ?" boşluklu.
- [ ] Yazı sahneyle çakışıyorsa kullanıcıya söylendi.

---

## 13. SIK YAPILAN HATALAR VE ÇÖZÜMLERİ

| Hata | Neden | Çözüm |
|---|---|---|
| Madam'ın şapka/paltosu kahverengi-kızıl çıkıyor | Amber ışık + karakteri yalnızca metinle tarif etmek | Karakter sayfası **ilk referans**, istemde "PURE BLACK … NOT brown or reddish" |
| Nesneler turuncuya boyanıyor (zarf şeftali, zincir kahve) | "Arka plan kahve" demek her şeye yayılıyor | Her nesnenin rengini tek tek yaz + "neutral white daylight, no amber tint on objects" |
| Sahne doygun turuncu | Renk referansı fazla parlak / "amber" kelimesi | "muted, very soft amber glow, NOT saturated orange"; referans = onaylı sahne |
| Altın limon sarısı | Model parlak sarı üretir | "deep amber-bronze gold, not lemon yellow" |
| Panel çizgisi ortada değil | Model çizgiyi tam ortaya koymaz | Her sahnede ölç + `bolucu_duzelt.py` |
| Referansla birebir aynı sahne | Referans görseli/tarifi aynen izlemek | Bölüm 5.6: mekân/meslek/nesne/poz değiştir |
| Alt yazı nesnelerin üstüne biniyor | Nesneler panelin altında | İstemde "lower 30% calm"; sahneyi baştan doğru kur |
| Ekranda saçma/boş içerik | Modelin ekran içeriği | Bölüm 9 (düzenleme), yeniden üretme yok |
| Eskizlerde Madam çizili | Model karakteri karıştırır | "sketch shows the glasses woman's OWN portrait, no Madam, no hat" |
| Çok kredi boşa gitti | Kuralları istemde yazmadan üretmek | Önce şablon + kontrol listesi; önce **tek sahne**, sonra kalanlar |

---

## 14. YAPILMAYACAKLAR / KULLANICI TERCİHLERİ

- **Onaylı sahneyi yeniden üretme** ("yeniden üretme" denmişse, "elleme" denmişse hiç dokunma).
- Kullanıcı "üret" demeden pahalı toplu üretim yapma; önce metin ve sahne onayı.
- Aktif dosyaları silme (ekle/değiştir), PR açma (kullanıcı istemedikçe).
- Hashtag/takvim/büyüme analizi: kullanıcı elle yapıyor (caption hashtag'i yalnızca istenirse).
- Para/kazanç **vaadi** içeren söylem yok; sahnelerde ve metinde riskli ifade yok.
- Gerçek marka logosu yok.
- Eski gönderilerin yeniden üretimi/yeniden boyutu (Post 1–2: 3:4 kalır) yok; kullanıcı açıkça isterse yapılır.

---

## 15. DOSYA / ARAÇ HARİTASI (depoda)

| Ne | Yol |
|---|---|
| Karakter sayfası | `dark-money/karakter/karakter_sayfasi.png` |
| Renk referansı (en son onaylı) | `dark-money/images/post16/yazisiz/01.png`, kökeni `dark-money/images/post13/yazisiz/01_final.png` |
| Çizgi hizalama | `dark-money/tools/bolucu_duzelt.py` |
| Yazı aracı (çift panel / CTA) | `dark-money/tools/yazi_ekle.py` (+ `fonts/`) |
| Post 16 yazı betikleri (örnek) | `dark-money/tools/post16_yazi.py`, `post16_sayfa5_yazi.py` |
| Ekran düzenleme | `dark-money/tools/post15_ekran.py`, `post15_ekran2.py` |
| Gönderi görselleri | `dark-money/images/postN/{yazisiz,yazili}/` |
| Geniş geçmiş notları (eski, kısmen eskimiş) | `Moneyy Madam.md` |

**Sürüm notu:** Onaylı son gönderiler: Post 13 ("Aynı zam, bambaşka hayat"), Post 15 ("9-5 vs yüzsüz sayfa"), Post 16 ("Efsane / Gerçek"). Hepsi 4:5, çizgi ortada, Madam siyah.
