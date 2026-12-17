# Reels video kuralları (Beyza)

Kullanıcı Türkçe konuşur: **her zaman Türkçe yanıtla**. Kısa ve net yaz.

## Onaylı video kuralları
- Format 9:16, **1080x1920**. Instagram reklamı için kullanılacak.
- Yalnızca kullanıcının **orijinal sesi**. Ses hızı değişmez, ses üretme/değiştirme yok.
- Videoda **altyazı, yazı, logo yok**.
- Karakter: şapka kenarı **gözleri kapatır, dudaklar açık**. Aynı kıyafet, aynı çizim stili.
- Kamera: yumuşak, sabit, ani sallantı yok. Saç/kıyafet hareketi **az ve doğal**.
- Boyun/yaka/vücut şekli bozulmamalı (siyah balıkçı yaka kapalı kalır). Duman yok.
- Kullanıcının onayladığı sahnelere **dokunma**.
- Dudaklar sesi gerçekten okumalı (yabancı/uydurma konuşma olmasın).

## Çalışma kuralları
- Kredi harcayan üretimden önce **model + kredi maliyetini yaz, onay al** (onaylanan bütçeyi aşma). Üretimden sonra harcananı bildir.
- Mümkünse ücretsiz ffmpeg düzenlemesi tercih et.
- Üretilen dosyayı gönder, commit + push et (dal: `claude/wizardly-noether-4xumka`). PR açma (istenmedikçe).
- Kişisel bilgiyi dış servislere gönderme.

## Üretim yöntemi (işe yarayan)
1. **Hareket:** Higgsfield `wan2_7`, 720p, başlangıç görseli (`start_image`) + kullanıcının ses parçası (`audio_references`). 1,5 kredi/sn. Prompt'ta: yavaş yaklaşma, saç az, yaka/boyun sabit, duman/yazı yok.
2. **Dudak senkronu:** `sync_so` (Sync Lipsync 3), `sync_mode: cut_off`, kullanıcının orijinal sesi. ~3,8 kredi/sn. **Sıra: önce hareket, sonra dudak.**
3. Hediye kutusu gibi dudaksız sahnede dudak senkronu yok; Wan start+end görseliyle üretildi.
4. Birleştirme/kesme: ffmpeg (concat + aresample 44,1 kHz mono). Kelime zamanları için faster-whisper.
5. Net görüntü için Real-ESRGAN (`realesr-animevideov3`) ile büyütme.

## Proje durumu
- Metin: "Ozan Sihay × AI Power Academy" semineri duyurusu. Ses: `71958a57-seminer_25aralik_final_duzeltilmis.mp3` (25,6 sn). Kullanıcı "özel" kelimesini 2 yerde kesti ("Özel konuğumuzla", "çok özel bir sürprizimiz"); "çok özel bir söyleşi" kalır.
- **Güncel tam video: `ana_video_final_v4.mp4`** (24,4 sn): açılış (laptop) + masa/orbit sahnesi (dudak senkronlu) + hediye kutusuna dalış + son sahne (şapkalı kadın, yavaş yaklaşma, dudak senkronlu). Kullanıcı onayladı.
- Eski video: `seminer_reels.mp4` (eski metin, onaylı).
- Higgsfield bağlantısı: hesap beyzababayigit06 (Plus, ~1000 kredi). Bağlantı oturum başında okunur; hesap değişirse yeni sohbet gerekir.
