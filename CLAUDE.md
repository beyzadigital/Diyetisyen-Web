# Reels video kuralları (Beyza)

Kullanıcı Türkçe konuşur: **her zaman Türkçe yanıtla**, kısa ve net yaz.

## 1) Sahne üretimi kuralları (onaylı)
- Görsel kullanıcının kendi görseli. Format 9:16.
- **Önce hareket (Wan 2.7), sonra dudak senkronu.** Sırayı değiştirme.
- Wan 2.7: 720p, `start_image` + kullanıcının o sahnedeki **ses parçası** (`audio_references`). Ses verilmezse yabancı/uydurma konuşma çıkar.
- Kamera: yumuşak, sabit, yavaş. Yavaş yaklaşma veya soldan sağa kayan dönüş. Ani sallantı, duman, yazı yok.
- Saç ve kıyafet hareketi **çok az, doğal**.
- Boyun, yaka, vücut şekli bozulmamalı (siyah balıkçı yaka kapalı kalır). Her üretimde kareleri kontrol et.
- Karakter: şapka gözleri kapatır, **dudaklar açık**. Aynı kıyafet, aynı çizim stili.
- Dudaksız sahne (hediye kutusu): Wan 2.7 ile başlangıç + bitiş görseli, kamera kutunun içine dalar.
- Videoda klasik altyazı/logo yok. **İstisna (kullanıcı istedi):** konuşulan kelimelerle senkron, uçarak gelen efektli yazı kutuları (aşağıda).

## 2) Dudak senkronu kuralları (onaylı)
- Araç: `sync_so` (Sync Lipsync 3), `sync_mode: cut_off`.
- Ses: **yalnızca kullanıcının orijinal sesi**, hızı değişmez, ses üretme/değiştirme yok.
- Hareket videosunun kendi sesi atılır, yerine orijinal ses konur.
- Sahnede konuşmayan yüz varsa yalnızca konuşan yüz için `active_speaker_detection` kullan.
- Sonucu Whisper ile kontrol et: videonun sesi kullanıcının metniyle aynı mı.
- Kelime kesme/çıkarma gerekirse ses dalgasından temiz kesim noktası bul, cümle dilbilgisi bozulmasın.

## 2b) Uçan yazı şablonu (onaylı, ücretsiz)
- HTML/CSS + Playwright ile şeffaf PNG kareleri, ffmpeg ile bindirme. Kredi harcamaz.
- Kutu: koyu kahve yarı saydam, altın ince kenar, yuvarlak. Yazı beyaz Inter 800; vurgulu kelime aynı font, altın (#FFC15E). **İtalik/serif yok**, hiçbir sahnede. Mor kullanma.
- 2-4 kelimelik parçalar söylendiği anda yandan/aşağıdan uçarak gelir, yay efekti, sonra yukarı kaybolur. Zamanlama Whisper kelime zamanlarından.
- **Yazı boyutu: tüm sahnelerde aynı, 58 px** ("25 Aralık" dahil hiçbir yazı büyük/küçük olmasın). Emoji 0,92em.
- Konum: sahne 1'de alt (y≈1590), diğerlerinde alt-orta (y≈1225-1290). Dudak ve şapkaya değmesin, poster yazısını kapatmasın, ekrandan taşmasın.
- Yazı sesleri sahneye göre farklı (düşük seviye, orijinal ses aynen kalır): açılış sahnesi **sessiz**, hediye sahnesi yalnızca önemli cümlelerde ("Hepsi bu kadar değil", "sürprizimiz de var") **parıltılı çan**, son sahne **vuş-pop**. "Ozan Sihay" kutusu beyaz (vurgusuz).
- Orbit (masa) sahnesi (3,9-8,7 sn), onaylı: 4 kısa yazı **alt alta** uçarak yerleşir, başlarında emoji (Noto Color Emoji ile render): "Yapay zekâ ile" başında **✨**, diğer üçünün başında **🧡** (yeşil ✅ ve 🔥 beğenilmedi, kullanma), her biri **tık sesi**: "Yapay zekâ ile" (4,2) → "yeni fırsatlar" (5,2) → "görsel ve video üretimi" (6,2) → "dijital iş modelleri" (7,2); 8,35 sn'de kaybolur. Sesler: "Yapay zekâ ile" yazısı **parıltılı çan** ("Hepsi bu kadar değil" ile aynı), diğer 3 madde **tık**.
- Hediye sahnesi (8,9-15 sn), onaylı: tek tek, sırayla "Hepsi bu kadar değil." (8,88, çan) → "Mevcut" (10,08) → "yeni öğrenciler" (11,84) → "🎁 bir sürprizimiz de var." (14,02, çan). Arada yalnızca bu iki anahtar kelime, sessiz uçar.
- Son sahne (15-24,4 sn), onaylı: yazılar **alt alta değil, tek tek** (öncekini kaybet, yenisi aynı yere gelir), her biri vuş-pop, **yalnızca son yazı ("profilimdeki…") hediye sahnesindeki parıltılı çan sesiyle**: "25 Aralık" → "akşam saat 9'da" → "herkese açık" → "tamamen ücretsiz" → "Profilimdeki ücretsiz seminere katıl ↓". Uzun cümle/paragraf yazma.

## 2c) Reklam sürümü kuralı (Meta Reels/Hikâye reklamı)
- Reklam için ayrı dosya: `ana_video_final_v21_reklam.mp4`. Normal paylaşım sürümü `ana_video_final_v21.mp4` kalır.
- Meta güvenli alan: **üstte ~270 px (%14), altta ~670 px (%35, y>1250), yanlarda ~65 px boş**. Yazılar yalnızca y≈280-1250 arasında olmalı (alt kısım reklam başlığı/buton altında kalır).
- Reklam sürümü konumları: açılış sahnesi üstte (y≈280), masa listesi şapka üstünde (y≈290-815), hediye sahnesi üstte (y≈300), son sahne çenenin altında (y≈1030, son yazı 985). Yüzü/dudağı kapatma.
- Ses efektleri kendi ürettiğim (telifsiz); müzik/telifli ses ekleme.

## 3) Çalışma kuralları
- Kredi harcamadan önce **model + kredi maliyetini yaz, onay al**; onaylanan bütçeyi aşma. Sonra harcananı bildir.
- Mümkünse ücretsiz ffmpeg düzenlemesi tercih et.
- Kullanıcı onaylamadığı işi yapma (ör. "birleştir" denmeden birleştirme, "yükselt" denmeden yükseltme).
- Onaylı sahnelere dokunma. Dosyaları gönder, commit + push et (dal `claude/wizardly-noether-4xumka`). PR açma.
- Kişisel bilgiyi dış servislere gönderme.

## 4) Proje durumu
- Metin: "Ozan Sihay × AI Power Academy" semineri duyurusu. Ses: `71958a57-seminer_25aralik_final_duzeltilmis.mp3` (25,6 sn).
- **Güncel tam video: `ana_video_final_v21.mp4`** (24,4 sn, 1080x1920): v4 + uçan yazılar (açılış, masa anahtar kelimeleri, hediye, son sahne) + Real-ESRGAN ile keskinleştirilmiş son sahne. `ana_video_final_v4.mp4` yazısız sürüm. Reklam sürümü: `ana_video_final_v21_reklam.mp4` (yazılar güvenli alanda).
- Higgsfield hesabı: beyzababayigit06 (Plus). Bağlantı oturum başında okunur.
