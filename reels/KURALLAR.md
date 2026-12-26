# Reels Üretim Kuralları

Bu kurallar tüm hikâye reels videoları için geçerlidir. Onaylanmış, bozulmayacak.

## Format
- 9:16, 1080x1920, 30 fps. Her sahne görseli yaklaşık 3 sn.
- Görseller önce üretilir, sonra FFmpeg ile hareketlendirilir. Video üretim kredisi harcanmaz.
- Sesle görseller uyumlu olmalı: sahne sayısı ≈ ses süresi / 3. Son sahne, ses bitene kadar uzatılır.
- Altyazı: aşağıdaki "Altyazı" kuralına göre eklenir.

## Kamera hareketi (ONAYLANDI, değiştirme)
Sahneler sırayla bu 5 hareketi döngüyle uygular (sahne n için `(n-1) % 5`):
1. Yavaş zoom-in, merkez (1.0 → 1.18)
2. Soldan sağa pan (zoom 1.18 sabit)
3. Zoom-out (1.18 → 1.0)
4. Zoom-in, üst kısma doğru (yüz/karakter odağı)
5. Sağdan sola pan (zoom 1.18 sabit)

ISTISNA: SON SAHNE her zaman karaktere belirgin yaklaşır (zoom-in, merkez, 1.0 → 1.30). Döngüdeki hareket son sahneye uygulanmaz.

Uygulama: `reels/build.sh` (önce 1620x2880'e ölçekle, `zoompan` ile 1080x1920 çıkar, birleştir, sesi ekle).

KAMERA (TİTREMESİZ, ÇÖZÜLDÜ — Hikâye 2'den itibaren BU YÖNTEM KULLANILIR): `reels2/build_cam.py` kullan, `reels/build.sh` (zoompan) KULLANMA.
- Aynı 5'li hareket döngüsü, aynı süreler; kareler OpenCV `warpAffine` ile piksel altı (float) hassasiyette üretilir (INTER_CUBIC, BORDER_REPLICATE), ham bgr24 olarak FFmpeg libx264 crf18'e pipe edilir. Son sahne: ortalı zoom-in 1.0→1.30.
- Ölçülen titreme: zoompan 0.416 px → OpenCV 0.005 px (yani yok).
- Gereken: `pip install opencv-python-headless`.
- Kullanım: `python3 reels2/build_cam.py ses.wav cikti.mp4` (sahneler `reels2/scenes/sNN.png`; yeni hikâyede klasörü kopyalayıp yolu uyarla).

## Görsel stil
- Kalın koyu kontur, gouache benzeri dijital çizim. Referans: sahne 1.
- Renk: sıcak amber/turuncu/altın tonlar. Sahneye mavi alacakaranlık tonu EKLEME.
- Görsellerde okunabilir yazı olmasın (modeller yazıyı bozuyor).
- Karakter referans sayfası her üretimde birinci referans olarak verilir.

## Karakterler
- Gözlüklü kız (fakir karakter): kıvırcık kumral topuz, sarı röfle, yuvarlak siyah gözlük, bordo gömlek, bej pantolon, beyaz spor ayakkabı, yanağında ben.
- Şapkalı kadın (zengin karakter): siyah geniş kenarlı şapka, uzun dalgalı koyu kahve saç, kırmızı ruj, uzun siyah palto.
  - Yüzü GÖRÜNMEZ: şapka gölgesi gözleri ve burnu kapatır, sadece kırmızı dudak görünür.
  - Fakirleşince kıyafetin rengi değişmez: aynı siyah palto ve şapka, sadece yırtık, delikli, püsküllü hâli.
- Mekan görseli üretirken sahne stilini ve rengi onaylı bir önceki sahnelerden referans ver.

## Üretim
- Model: Higgsfield `nano_banana_2`, 9:16, 1k, karakter referans sayfası + stil/mekan referansı.
- Maliyet: görsel başına yaklaşık 1,5 kredi.

## Altyazı (ONAYLANDI)
- Her kelime TEK TEK ekrana gelir, grup/cümle olarak değil. Kelime seste başladığı an girer (+0,06 sn), sonraki kelimeyle değişir.
- Font: Poppins SemiBold (`reels/fonts/Poppins-SemiBold.ttf`), 44 px (1080x1920), beyaz, 3 px koyu kahve kontur (#2B180C), yumuşak gölge.
- Konum: yatayda ortalı, dikeyde ekran yüksekliğinin %60'ı (ortanın biraz altı).
- Yazım: hepsi küçük harf (Türkçe: I→ı, İ→i), nokta ve virgül yok, soru işareti kelimeden ayrı ("çekiyorum ?").
- Kelime zamanları: faster-whisper (small) word_timestamps. Transkript kontrol edilmeden videoya yazılmaz.
- Uygulama: `python3 reels/subs.py girdi.mp4 tokens.json cikti.mp4` (token dosyası örneği: `reels/subtitle_tokens.json`).

## Kapak (referans stil: üst-orta, bölünmüş hook)
- Kapak görseli videonun ilk sahnesidir. Görsel aşağı kaydırılır, üstte yazı için yer açılır. Yazı ÜST-ORTADA durur (y ≈ 280–640), alta yazı konmaz.
- Hook kısa ve satırlara BÖLÜNÜR (düz metin gibi tek satır değil): büyük / küçük / büyük satır düzeni. TÜM HARFLER BÜYÜK.
- Renk düzeni: 1. satır ve 3. satır BÜYÜK ve parlak turuncu-amber degrade (#FFA726 → #F57008, sarı OLMAMALI). 2. satır küçük ve düz açık amber (#FFD68C). Satır aralığı geniş (font boyutu x 1.26). Kalın siyah kontur + gölge.
- Font: Oswald Bold (`reels/fonts/Oswald.ttf`, ağırlık 700), dar ve yüksek.
- Önemli metin 3:4 profil kırpmasının (y 240–1680) içinde kalır.
- Uygulama: `python3 reels/cover.py sahne.png cikti.png "BÜYÜK 1" "KÜÇÜK 2" "BÜYÜK 3"`
- Bu hikâyenin kapağı: "İKİSİ DE AYNI / İŞE BAŞLADI / BİRİ ZENGİN OLDU" → `reels/cover_final.png`
- Hikâye 2 kapağı (s09, MAVİ GECE tonunda yeniden üretildi, kapak mekânı koyu lacivert olmalı ki turuncu yazı okunsun): "İNDİRİM SANDIN / AMA FİYAT HİÇ / DÜŞMEDİ" → `reels2/cover_final.png`
- KURAL (kapak, GÜNCEL): referans = hikâye 1 kapağının renk tonu: ARKA PLAN koyu siyaha yakın lacivert-kömür (aşırı mavi DEĞİL, sarı/altın yıkama YOK), sadece küçük sıcak lamba/fener ışıkları; karakterler doğal sıcak renkte. Üst %38 boş koyu alan başlık içindir; başlık karakterin şapkasına/başına OTURMAZ. Üretim: referans kapağın başlıksız alt kısmı ton referansı olarak verilir, mekân kopyalanmaz. Mavi→turuncu harman (cover_blend.py) artık kullanılmaz.
- Kapakta: oturan karakterin yanında gaz lambası (fener) olur; merdiven/yol/zemin amber-turuncu parlar (sayfa rengi), sadece başlığın olduğu üst %38 koyu siyaha yakın kalır; geri kalan görsel tam siyah olmaz.
- Başlık arka planı (GÜNCEL): yazının DİREKT arkası siyah blok olmaz; en üst kenar koyu, yazı bölgesi doğal "hava kararmışlığı" lacivert-kül, kontur ince. Komut: `COVER_GRAD=70 COVER_GRAD_LEN=380 COVER_STROKE=6 python3 reels/cover.py ham.png x.png A B C 0` sonra `python3 reels/cover_tint.py x.png son.png 0.9 700 1100 350`. Hikâye 3: `reels3/cover_final.png` (daha mavi: `cover_daha_mavi.png`).
- Uygulama: `python3 reels/cover_blend.py mavi.png turuncu.png cikti.png` (iki kapak: lacivert gece sahnesi + orijinal sıcak sahne, ikisi de cover.py ile). Hikâye 2 örneği: `reels2/cover_final.png`. BU PALET ARTIK STANDART.
- cover.py 6. argüman = görsel kaydırma (varsayılan 300; sahnenin üstü boş gökyüzüyse 0 ver, karakterler kesilmez). Küçük satır büyük satırdan hep küçük olmalı; uzun başlığı 3 satıra böl (büyük/küçük/büyük).
- Hikâye 3 kapağı: "HAZIR OLMAYI / BEKLERSEN SONSUZA KADAR / BAŞLAYAMAZSIN" (cover.py ... 0) → `reels3/cover_final.png`, alternatif `reels3/cover_alt.png`.

## Kapak: üst siyah → akşam aydınlığı (Hikaye 3 onaylı yöntem)
Başlık arka planı: en üst (başlık başlamadan önce) SİYAH; 2. ve 3. satırın arkasında siyahtan doğal akşam aydınlığına açılır. Düz mavi/lacivert üst YOK.
`python3 cover_dusk.py sahne.png d.png 230 720 0.97 1.6` sonra `COVER_GRAD=0 COVER_STROKE=6 python3 cover.py d.png kapak.png "B1" "K2" "B3" 0`

## ★ KAPAK ALTIN REFERANSI (kullanıcının "istediğim kapak buydu" dediği — tüm yeni kapaklar buna göre)
Dosya: `reels/kapak_referans_onayli.png` (Hikaye 3 için kullanıcının verdiği hedef kapak). Yeni kapak üretirken önce bunu referans al.
- **Metin arka planı:** en üst DÜZ siyah değil; çok koyu gece, ağaç/yapı siluetleri belli belirsiz görünür (siyaha yakın, hafif doku var). Başlığın 2.–3. satırında bu karanlık, sahnenin doğal sıcak akşam aydınlığına YUMUŞAK ve kademesiz geçer. Sert bant, düz mavi/lacivert blok, ağır siyah halo YOK.
- **Renk (bkz. ★★ güncel referans aşağıda):** ön plan amber-turuncu; çimen/çalılık turuncu-kahve (yeşile boyama YOK, denendi, beğenilmedi).
- **Kompozisyon:** oturan gözlüklü kız altta ortada, yanında gaz lambası (kızın solunda), şapkalı kadın arkada sağda ayakta, ortada merdivenler.
- **Başlık:** Oswald Bold; 1. ve 3. satır büyük turuncu gradyan, 2. satır küçük açık amber; ince kontur + yumuşak gölge; başlık karakterlerin üstüne binmez (üst %20–35).
- Üretimde sahneyi bu doğallıkta iste (karanlık üst + doğal geçiş); post-process ile yapay siyah/mavi bant ekleme — ihtiyaç olursa yalnızca çok yumuşak geçiş (`cover_dusk.py`) kullan.

## ★★ KAPAK GÜNCEL ALTIN REFERANS (kullanıcı: "Böyle üreteceksin") — önceki referansın yerine bu esas
Dosya: `reels/kapak_referans_onayli_2.png`. Kapakları bu kurala göre ÜRET (sahneyi bu görünümde iste, sonradan yapay bant/tint ekleme).
- **Gökyüzü/üst:** koyu gece, siyaha yakın; ağaç ve yapı siluetleri seçilir.
- **Arka plan (kayalar, ağaçlar, merdiven çevresi):** doğal koyu LACİVERT-mavi gece tonu. Başlığın 2.–3. satırı bu doğal mavi-gece zemin üzerinde durur; siyahtan maviye/akşama kademesiz geçiş.
- **Turuncu yalnız ışıklı yerlerde:** parlak turuncu yol, merdiven basamakları, gaz lambası, ön plandaki çalılık/taşlar. Böylece mavi arka plan ile turuncu ışık kontrast verir.
- Karakterler orijinal renklerinde (kız bordo gömlek/bej pantolon; şapkalı kadın siyah palto), gaz lambası kızın solunda, şapkalı kadın arkada sağda, ortada merdiven.
- Başlık: Oswald Bold, 1.+3. satır büyük turuncu gradyan, 2. satır küçük açık amber, ince kontur + yumuşak gölge, karakterlere binmez.

## ★ Karakter kontrolü (kapak dahil HER görsel)
Gözlüklü kızın YÜZÜNDE (yanağında) BEN (ben/mole) olmalı — karakter referansında var. Referans kapakta (`kapak_referans_onayli_2.png`) ben eksik; yeni kapakta mutlaka ekle. Her görselde üretimden sonra kontrol et: ben, yuvarlak siyah gözlük, kıvırcık kızıl topuz (sarı röfleli), bordo gömlek. Ben eksikse "Edit the first reference image keeping everything identical, add a small dark mole on the glasses girl's cheek" ile düzelt. Şapkalı kadın: gözler şapka gölgesinde, gözlük/eldiven yok.

## Sadece altyazı katmanı (kullanıcının kendi videosu için)
Video büyükse sadece mp3 iste. `python3 reels/subs_overlay.py tokens.json SURE_SN cikti` → `cikti.mov` (ProRes 4444 alfa, ~65 MB, CapCut/InShot'ta üst katman) + `cikti.webm` (VP9 alfa, küçük). Stil subs.py ile birebir aynı. Transkript: `reels4/transcribe.py ses.mp3` (Whisper small, tr) → words.json → tokens.json (küçük harf, noktasız, '?' ayrı, +0.06 sn gecikme). Metni kullanıcıya doğrulat.

## ★ ÇİFT PANEL YASAK (kullanıcı, 14 Aralık)
Her sahne TEK PANEL tam kadraj. Üstlü-altlı / bölünmüş (çift panel) görsel ASLA üretilmez (Hikâye 1 ve 3'te kaçmıştı; "iki durum karşılaştırması" gerekirse tek sahnede kurgula: yol ayrımı, iki ayrı sahne vb.). Prompt'a her zaman ekle: "single full-frame illustration, one panel only, no split screen, no panels, no borders".
## ★ ÇİZİM STİLİ SABİT (kullanıcı vurguladı)
Tüm hikâyelerde stil = Hikâye 1 sahne 1 (`reels/scenes/s01.png`): kalın koyu konturlu, guaj/gouache, sıcak amber. Üretimde s01 her zaman stil referansı olarak verilir; stil kaymasını her partide kontrol et (s01 yan yana).

## ★ KAPAK ÜRETİM YÖNTEMİ (Hikâye 4'te doğrulandı — kullanıcı: kapağı altın referans görünümüyle yap)
Kapak sahnesini post-process (cover_dusk/tint) ile DEĞİL, Higgsfield'da YENİDEN ÇİZEREK üret: referans sırası = (1) onaylı sahne görseli, (2) altın referans kapağın başlıksız alt kısmı (`kapak_referans_onayli_2.png` üst %34 kırpılmış), (3) karakter sayfası. Prompt: aynı kompozisyon/karakter/stil; üst %35 siyaha yakın boş; zemin doğal koyu lacivert gece; turuncu SADECE ışıklı yerlerde (pencere, lamba, fincan, masada gaz lambası kızın yanında). Sonra `COVER_GRAD=0 COVER_STROKE=6 python3 reels/cover.py ham.png kapak.png "B1" "K2" "B3" 300`. Hikâye 4: `reels5/cover_final.png` ("KİMSEDE PARA YOKSA / NEDEN MEKANLAR / DOLU").

## ★ KARAKTER GÖRÜNÜMÜ SABİT (Hikâye 5, kullanıcı: "karakterlerimin görünümünü koru")
Her prompta açıkça yaz: gözlüklü kız = BEJ pantolon + AÇIK KREM spor ayakkabı, Hikâye 5 sahne 4 referans (ne kahverengi ne saf parlak beyaz; siyah pantolon da OLMAZ) + bordo gömlek + ben. Madam = SİYAH şapka/palto/bot. Kız ve madam aynı karede AYNI ÖLÇEKTE ve aynı mesafede çizilir (biri dev, biri küçük olmaz). Her partide pantolon/ayakkabı rengini kontrol et. Madamın kendi karakteri (laptop/defter çizimleri) = şapkalı madam, gözlüklü kız değil.
