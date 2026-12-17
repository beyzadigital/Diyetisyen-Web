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
- Videoda altyazı, yazı, logo yok.

## 2) Dudak senkronu kuralları (onaylı)
- Araç: `sync_so` (Sync Lipsync 3), `sync_mode: cut_off`.
- Ses: **yalnızca kullanıcının orijinal sesi**, hızı değişmez, ses üretme/değiştirme yok.
- Hareket videosunun kendi sesi atılır, yerine orijinal ses konur.
- Sahnede konuşmayan yüz varsa yalnızca konuşan yüz için `active_speaker_detection` kullan.
- Sonucu Whisper ile kontrol et: videonun sesi kullanıcının metniyle aynı mı.
- Kelime kesme/çıkarma gerekirse ses dalgasından temiz kesim noktası bul, cümle dilbilgisi bozulmasın.

## 3) Çalışma kuralları
- Kredi harcamadan önce **model + kredi maliyetini yaz, onay al**; onaylanan bütçeyi aşma. Sonra harcananı bildir.
- Mümkünse ücretsiz ffmpeg düzenlemesi tercih et.
- Kullanıcı onaylamadığı işi yapma (ör. "birleştir" denmeden birleştirme, "yükselt" denmeden yükseltme).
- Onaylı sahnelere dokunma. Dosyaları gönder, commit + push et (dal `claude/wizardly-noether-4xumka`). PR açma.
- Kişisel bilgiyi dış servislere gönderme.

## 4) Proje durumu
- Metin: "Ozan Sihay × AI Power Academy" semineri duyurusu. Ses: `71958a57-seminer_25aralik_final_duzeltilmis.mp3` (25,6 sn).
- **Güncel tam video: `ana_video_final_v4.mp4`** (24,4 sn, 1080x1920). Onaylı.
- Bekleyen (yalnız kullanıcı isterse): son sahneyi Real-ESRGAN ile keskinleştirme (yarım kaldı).
- Higgsfield hesabı: beyzababayigit06 (Plus). Bağlantı oturum başında okunur.
