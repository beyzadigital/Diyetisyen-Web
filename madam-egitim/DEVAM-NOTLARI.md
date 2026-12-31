# Money Madam: devam notları (yeni sohbete aktarım)

Kullanıcı: yüzsüz çizgi film karakteri "Şapkalı Madam" ile Instagram sayfası yönetiyor. Türkçe konuşur, dili "çok güçlü değil" diye cümle kurmada yardım ister. Kendi yazdığı metni **olduğu gibi** kullan.

## Ne yapıyoruz
Kendi Türkçe eğitimi (ücretli ürün, **2.500 TL**). Hedef kitle: yüzünü göstermeden Instagram'dan gelir elde etmek isteyen kadınlar. Öğrenci kendi dijital ürününü (PDF rehber) karuselle satar. Orin'in (@buildwithorin) kursundan yalnızca arayüz fikri, modül sırası ve ders yapısı alındı. Renkler (amber/koyu kahve), karakter, cümleler ve içerik **bizim**. Orin'in dosyalarını kopyalama/çevirme.

## İki artifact (ikisi de PUBLIC)
Her yayında/düzenlemede `shared_live: "public"` ve tam başlığı ver.

1. **Money Madam eğitim iskeleti** (ücretli ürün)
   - slug `258e1cde-ff74-4be8-995b-e2ea588f0162`, link https://claude.ai/artifact/5dySXLNkz2pgwzmboZqsey
   - Kaynak: bu repoda `madam-egitim/index.html` (branch `claude/sweet-pascal-g2i9nj`). `publish_files` ile yayınla (index.html + yeni dosyalar), sonra commit + push.
   - Giriş kodu `MADAM2026`. localStorage anahtarı `madam-egitim-v1`.
2. **Madam: 3 adım ve karakter kartın** (ücretsiz ürün / tanıtım)
   - slug `a875f49c-f0de-4fca-90ca-26e30c230364`, link https://claude.ai/artifact/MoXnFCVxBfSCqd4Rsxxjb1
   - Repoda kopyası YOK. `edit_version` ile düzenlenir (old_text birebir ve tek olmalı).
   - 3 sayfa (hash yönlendirme): 1) tanıtım (kapak, Fırsat, 8 hata, **Tam eğitim 20 bölüm 5 aşama**, **İçeride ne var** makine şeması, "Hazırsan başla"), 2) ücretsiz karakter sayfası (3 adım video + 5 karakter adımı + kart), 3) ücretli eğitim tanıtımı (**henüz boş yer tutucu**).

## Kesin kurallar
- **Ödeme aracı (Shopier vb.) kurs bitene kadar belirsiz.** Tekrar sorma. Ödeme düğmesi "Yakında". Tüm bekleyenler `BELIRLENECEKLER.md` içinde.
- Gelir rakamı/garanti yok. Kullanıcının kişisel gerçeklerini uydurma; örnekler "örnek/uydurma" diye işaretli olsun. Sahte indirimli fiyat yok.
- **Sesli anlatım en sonda** (ElevenLabs, Merve sesi `SLgcOw7c8SBx0YnJcQmy`, hiç onaylanmadı). Videolar şimdilik sessiz.
- Higgsfield kredisi yalnızca kullanıcı önceden söylerse. Önce ücretsiz yerel çözüm.
- Kullanıcı e-postası/kişisel bilgi dış isteklerde yok.
- Git: branch `claude/sweet-pascal-g2i9nj`. Commit mesajı sonuna `Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>` ve `Claude-Session: https://claude.ai/code/session_01DJnELUY1RjxdQLRVyZVyTE`. İstenmedikçe PR yok.
- Telefonda 390 px genişlikte kontrol et (kullanıcı iPhone'dan bakıyor, ekran görüntüsü atıyor). Playwright ile ekran görüntüsü al, yayınlamadan önce bak.

## Yazım ve tasarım tercihleri (kullanıcı dedi)
- **Kısa, tek fikirli, sade cümleler.** Başlıklar ve cümleler "sen" diliyle, çeviri gibi değil. Soyut kelime yok: "konumlandırma", "vaat" kaldırıldı → "Sayfanı tek cümleyle anlat".
- Uzun metinleri **kullanıcıyla birlikte** kısalt: önce öneri göster, onay al, sonra uygula. Kendi kafana göre fikir eksiltme.
- Tablolar yerine **3 boyutlu kartlar** (kalın kenarlık, gölge, koyu yazı krem zeminde). Yatay kaydıran tablo istemiyor.
- "Temel kural / ipucu" yerine **Madam diyor ki** kutusu (avatarlı). "Sıra sende" = 3 boyutlu amber buton kutusu.
- Köşeli parantezli her kopyalanabilir prompt: önce ünlemli **"Önce doldur"** uyarısı, sonra **Kopyala** düğmeli kutu.
- Uzun metin = kapalı açılır kutular (h3).
- "Bu bölümde neler öğreneceksin" ve giriş cümleleri gereksizse kaldır.

## Teknik özet (madam-egitim/index.html)
- `MODS` listesi: ilk modül **m6 "Temel: Niş seçimi"** (ders id `0-1` … `0-5`), ardından eski modüller (id `1-x`…`6-x`, ekranda Modül 2–7). Ders numarası `dno()` ile **pozisyondan** hesaplanır; ders id'leri kaydı (Kalsın/Değişsin, tamamlandı) bozmasın diye sabit.
- Ders içeriği `ICERIK["id"]` içinde. Yeni "metin" alanı blok listesi: `h2`, `h3` (açılır kutu; bir sonraki h3/h2 ya da `["bitir"]`'e kadar), `p`, `ul`, `ol`, `tablo` (+ `"dar"`), `k3` (numaralı 3B kartlar; 3. öğe `"kirmizi"`), `niskart`, `madam` (başlık, madde listesi, isteğe bağlı etiket), `sira`, `uyari`, `kopya`.
- Eski alanlar: `kazanim`, `giris`, `hikaye`, `ipucu`, `komut` (+`komutH`, `komutAcik`, `komutBaslik`, `komutUyari`), `gorev`, `bitti`.
- JS kontrolü: `node -e "new Function(<script içeriği>)"`. Ekran görüntüsü betikleri scratchpad'de (shot10.js gibi), yeniden yaz.

## Durum
Yeni **Modül 1: Temel · Niş seçimi** (Aşama 1):
- 1.1 *Karlı Bir Yüzsüz Niş Seçimi*: yazıldı, 5 niş kapalı kutu, kartlar 3B. (Onay bekliyor)
- 1.2 *Niş Keşfetme Çerçevesi*: yazıldı, 8 adım kartı, Madam kutusu, Sıra sende, **Niş Keşif ve Değerlendirme Promptu** (aynen kalacak). (Onay bekliyor)
- 1.3 *Kitleni Tanı ve Sayfanı Tek Cümleyle Anlat*: yazıldı (4 bölüm). (Onay bekliyor)
- 1.4 *Ziyaretçiyi Müşteriye Çeviren Profil Kurmak*: **boş, kullanıcı metin gönderecek**.
- 1.5 *30 Nişlik Fikir Kasası*: **boş**.
- Başlıklar çeviri gibi; "Nişini Seç…", "Profilini Kur…" gibi sen diliyle yeniden yazma önerildi, onay bekliyor.
- Eski modüller (şimdi Modül 2–7, içerikleri dolu) **dokunulmadı**. Metinlerde "Modül N / 1-x dersi" göndermeleri bir ileri kaydırıldı.

Ücretsiz tanıtım sayfasındaki "Tam eğitim" 20 bölüm / 5 aşama (görseldeki Owlnomics şemasının Türkçe başlıkları) ve "İçeride ne var" şeması **yer tutucu**; kullanıcı eğitimin gerçek bölümlerini kendi dolduracak, sonra bu iki bölümü senkronla.

## Sırada
1. 1.4 ve 1.5 metinleri (kullanıcı gönderir, birlikte kısalt).
2. Aşama 2–5 (bölüm 6–20) derslerini Modül 1 ile ilişkilendir (şimdilik yalnızca başlık listesi).
3. Ücretsiz sayfa 3. sayfa: ücretli eğitim satış sayfası (kapak, hakkında, ne öğreneceksin, ne alacaksın, dürüstlük notu, 2.500 TL, düğme "Yakında").
4. 3.1 (eski numara) ders metin alanları, 1.10 indirme düğmeleri "Yakında", 1-2'deki "Şapkalı Madam'ı yarattım" kartını kaldır.
5. Ders içi videolardaki sesli anlatım en sonda.
