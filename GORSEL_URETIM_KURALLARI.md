# @moneyymadam — GÖRSEL ÜRETİM KURALLARI (KISA, GÜNCEL)

Kaynak: son gönderimiz "9-5 / Yüzsüz sayfa" (Post 15) ve onaylı tek panelli Madam görseli. Eski tüm notların yerine geçer.

## 1. Boyut ve panel

- Her görsel **4:5, 1792×2240**. Çift panel ve son (tek panel) slayt aynı boyutta.
- Çift panelde çizgi **tam ortada**: üst panel **1116 px | çizgi 8 px | alt panel 1116 px** (çizgi merkezi ≈ 1120).
- Model çizgiyi ortaya koymaz. Üretimden sonra her sahnede ölç ve ortaya al: `python3 -I dark-money/tools/bolucu_duzelt.py <png>`. Yazı **çizgi ortaya alındıktan sonra** eklenir.
- Önemli şeyler (karakter, nesneler) her panelin **üst %65'inde**; alt %30 sakin. Görsel kesilmez, bulanıklaştırılmaz, bant/kutu eklenmez.

## 2. Higgsfield ayarları ve referanslar

- Model `gpt_image_2_6`, `aspect_ratio 4:5`, `resolution 2k`, `quality high`, görsel başı ≈ 2 kredi.
- Referanslar (`medias`, `role: image_references`), **bu sırayla**:
  1. **Karakter sayfası** `dark-money/karakter/karakter_sayfasi.png` (Higgsfield `8507c76e-209e-424c-b8f3-1ed233b84875`)
  2. **Renk referansı** = onaylı bir önceki sahne (renk ve ışık için; Post 13 sahne 1 `post13/yazisiz/01_final.png`, Post 16 sahne 1 `post16/yazisiz/01.png`)
- Aynı gönderinin sonraki sahnelerinde renk referansı olarak o gönderinin 1. sahnesinin job ID'si kullanıldı (Post 15: `6f4fb073-f58b-4815-b0c8-d2afff6c72a6`).

## 3. Renk ve stil (9-5 gönderisi nasıl üretildi)

- Stil: 2D çizgi film/anime, kalın kontur, keskin.
- **Mekân ve ışık:** sıcak, koyu amber-kahve, yumuşak lamba ışığı. Doygun turuncu yok, mavi/gri yok.
- **Karakterler:** karakter sayfasındaki renkler, ışıkla boyanmaz.
  - **Madam:** SİYAH fötr şapka, SİYAH palto, siyah boğazlı kazak, koyu çikolata-kahve dalgalı saç, kırmızı ruj. Kahverengi/kızıl çıkmaz.
  - **Gözlüklü kadın:** kıvırcık topuz, açık röfle, yuvarlak gözlük, ben, bordo gömlek, bej pantolon.
- **Nesneler:** doğal, nötr renkte (beyaz kâğıt/kupa, gri monitör, siyah kulaklık). Amber/turuncu ton verilmez. Altın/para derin amber-bronz (limon sarısı değil).
- Renk referansından **yalnızca renk alınır**; nesne, bitki, pencere, lamba kopyalanmaz.
- Sahnede yazı, rakam, logo yok. Her kadında 2 el.

## 4. Çift panel istemi (Post 15 sahne 1, "9-5 / Yüzsüz sayfa")

Yazdığım istem. Not: ilk yazışımda Madam'ı "warm dark brown fedora/coat" diye tarif etmiştim, kahverengi çıktı. Aşağıdaki hali **düzeltilmiş** (siyah) halidir.

```
Vertical 4:5 two-panel illustration (top and bottom panel, equal height, thin dark divider line), 2D
cartoon/anime style with thick outlines, same illustration style as reference image 1. Use reference
image 1 ONLY for its COLOUR PALETTE and lighting mood: warm dark amber-brown environment, soft warm lamp
glow, characters lit warmly; do NOT copy its objects, plants, leaves, windows, lamp or office. Use
reference image 2 (character sheet) for the two characters. CHARACTERS: (a) the glasses woman: curly
auburn hair with light streaks in a loose bun, round dark glasses, warm skin, casual maroon shirt;
(b) Madam, the faceless hat woman exactly as on the character sheet: PURE BLACK wide-brim fedora with a
black band covering her eyes, red lips, long wavy DARK CHOCOLATE-BROWN hair, BLACK long wool coat over a
black turtleneck; near-black charcoal, NOT brown or reddish (only a very thin warm rim highlight allowed).
Characters and environment get the warm amber-brown tone; ALL OBJECTS AND PROPS keep their own true natural
colours as if lit by neutral white daylight with NO amber or orange tint (headset black, laptop silver-grey,
papers pure white, tablet black with a white stylus, mug white).
TOP PANEL: the glasses woman alone, at night inside a call centre cubicle, tired expression, wearing a black
headset with microphone, sitting at a desk with a computer monitor and a phone, a rolling office chair, a
few papers; other empty cubicles softly blurred behind; a window with a night city view; the desk in front
of her has little detail in the lower part of the panel.
BOTTOM PANEL: a cosy home creative studio: the glasses woman sits at a desk drawing with a black stylus on a
graphics tablet a pencil portrait of herself; Madam stands behind her leaning slightly forward, looking over
her shoulder and adjusting one of the sketch papers on the desk; a few pencil sketches of the glasses woman
on the desk; calm uncluttered lower part of the panel.
Keep all important subjects in the upper 65% of each panel; the lower part of each panel is a calm natural
continuation of the scene without busy details. Two hands per person, correct anatomy. No readable text or
letters, no logos.
```

Sonraki sahnelerde (2–5) aynı iskelet kullanıldı; yalnızca TOP/BOTTOM PANEL cümleleri değişti. Referanslar: karakter sayfası + gönderinin 1. sahnesi.

## 5. Tek panel Madam istemi (onaylı son slayt, Post 16 sahne 5)

```
Vertical 4:5 single full illustration, sharp 2D cartoon/anime style with thick outlines, same illustration
style as reference image 2. Reference image 1 is the CHARACTER SHEET: Madam must look EXACTLY like Madam on
that sheet: PURE BLACK wide-brim fedora with black band covering her eyes, red lips visible, long wavy DARK
CHOCOLATE-BROWN hair, BLACK long wool coat over a black top, black trousers and black boots; hat and coat
near-black charcoal, NOT brown or reddish (only a very thin soft warm rim highlight from lanterns allowed).
Reference image 2 is used ONLY for its COLOUR MOOD (warm dark amber-brown environment, soft warm glow); do NOT
copy its composition or objects. SCENE: a rainy night in an old stone hillside town: a narrow cobblestone
street with wet stone steps, warm glowing street lanterns on iron brackets, flower pots, a small stone
fountain, softly lit windows, distant rooftops and a dim moon behind clouds, light rain, warm dark
brown-amber night tones, no blue or grey cast. Madam stands left-centre in three-quarter view, her body
turned slightly away, head turned toward the camera (brim covers her eyes, red lips visible), one hand
holding a closed black umbrella like a cane, the other hand in her coat pocket, calm confident pose; NO
thumbs-up. Natural full composition continuing to the bottom edge, no flat bands, no blur, no vignette;
Madam fills the upper 65% of the frame and the lower 30% is just her long coat and wet cobblestones with
soft reflections, calm and low-detail with no bright objects or patterns, because several lines of text
will be placed there later. Do NOT draw any text box or banner. Two hands correct anatomy. No readable
text or letters, no logos.
```

Kurallar: yalnızca Madam; poz üç çeyrek, kameraya bakar, başparmak yok; mekân her gönderide farklı (teras, liman iskelesi, eski sokak); alt %30 sakin.

## 6. Panellerin altındaki yazı (stil, punto, boyut)

- **Font:** Baloo 2 ExtraBold. **Dolgu:** saf beyaz. **Çerçeve:** siyah, punto × %7,5 (122 punto için ≈ 9 px). **Hale:** yazının çevresinde çok yumuşak koyu elips, renk (8, 6, 5), yoğunluk %55. Gradyan şeridi yok.
- **Punto:** **122** (4:5, 1792 px genişlikte). Cümle başı büyük harf.
- **Satır:** her panelde **tek satır**, yatayda ortalı, genişlik **≤ görsel genişliğinin %88'i**.
- **Konum:** alt panelde yazının alt kenarı görselin altından, üst panelde **ayırıcı çizgiden** **0,06 × yükseklik** (≈ 134 px) yukarıda.
- Sığmıyorsa puntoyu küçültme, cümleyi kısalt (kullanıcıyı uyar). Kullanıcı uzun cümleyi aynen isterse o slaytta üst ve alt yazı aynı puntoya küçültülür ve punto kullanıcıya söylenir.
- **Yazım:** para `100$`, soru işaretinden önce boşluk (`mı ?`), kullanıcının onayladığı metin aynen.
- **Araç:** `dark-money/tools/yazi_ekle.py` (çift panel: `run`), örnek betik `post15_yazi.py`.
- **Son slayt (tek panel):** aynı stil, çok satırlı olabilir; hesap adı `@moneyymadam` en büyük satır, altın-amber. Örnek betik `post15_sayfa6_yazi.py`.
- **9-5 gönderisinin yazıları:** üst "9-5: Saatte 20$", alt "Yüzsüz sayfa: Günde 0$ / 40$ / 100$ / 250$ / 850$".

## 7. Üretimden sonra sıra

1. İndir, boyutu doğrula (1792×2240), **görsele bak** (Madam siyah mı, mekân amber-kahve mi, nesneler doğal mı, 2 el, sahnede yazı yok).
2. Çift panelde çizgiyi ölç ve ortaya al (`bolucu_duzelt.py`).
3. Yazıyı ekle, yazılı hali gönder.
4. Onaylı sahneyi kullanıcı istemeden yeniden üretme.
