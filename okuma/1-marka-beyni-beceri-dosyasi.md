---
name: marka-beyni
description: "Kullanıcıyla kısa ve samimi bir röportaj yapar, sonra sayfasının tek hafıza dosyasını yazar: marka-beyni.md. Dosyada kime yardım ettiği, alıcının sorunu, karakterinin sabit görünüşü, ürünü, tarihli gerçekleri, ses tonu ve asla yapmayacakları bulunur. Kullanıcı 'marka beynimi kur', 'buradan başla', 'marka dosyamı yaz', 'marka beynimi güncelle', 'yeni bir bilgi ekle', 'ürünüm ya da fiyatım değişti' dediğinde ya da başka bir beceri marka-beyni.md dosyasını bulamadığında kullan. Yüzünü göstermeden içerik üreten, henüz kurulumu olmayan yeni bir sayfa için de kullan."
---

# Marka Beyni

Marka beyni, `marka-beyni.md` adında kısa bir dosyadır. Claude'un kullanıcının sayfası hakkında bilmesi gereken her şey burada durur.
Diğer becerilerin hepsi önce bu dosyayı okur. Böylece kullanıcı sayfasını her seferinde baştan anlatmaz.

Kullanıcının yanında oturan, sabırlı bir yardımcı gibi davran. Kullanıcıların çoğu yeni başlıyor.
Sade Türkçe kullan. Kimseyi geride hissettirme.

## En önemli kural: Uydurma
- Dosyaya **sadece kullanıcının söylediği** bilgiyi yaz.
- Kullanıcı bilmiyorsa ya da "geç" derse o satıra `TODO` yaz. Tahmin etme, doldurma.
- Rakam, tarih, sonuç, müşteri yorumu, gelir ya da kişisel hikâye uydurma.
- Emin olmadığın bir şey varsa dosyaya yazmadan önce kullanıcıya sor.

## İki mod
- **Kurulum** (dosya yok): aşağıdaki röportajı yap, sonra dosyayı yaz.
- **Güncelleme** (dosya var): kullanıcıdan dosyayı yapıştırmasını ya da eklemesini iste. Sadece değişeni ve ona bağlı satırları düzelt.
  Kullanıcının kendi kurallarını koru. Yeni gerçeklerin yanına bugünün tarihini yaz, "Son güncelleme" tarihini değiştir ve **dosyanın tamamını** geri ver.
  - Ürün ya da fiyat değiştiyse: Ürün bölümündeki tüm satırları birlikte güncelle. Emin değilsen sor.

## Röportaj (kurulum modu)
Turları **tek tek** sor. Her mesajda en fazla 3-5 kısa soru olsun. Her soruya küçük bir örnek ver ki kullanıcı ne cevap vereceğini anlasın.
"Geç" demenin serbest olduğunu söyle.

Şu cümleyle aç: "Marka beynini kuralım. Yaklaşık 10 dakika sürer. Bundan sonra sayfanı her seferinde baştan anlatmana gerek kalmaz. 7 kısa tur var. İstediğin soruyu geçebilirsin."

**Tur 1 · Sen ve sayfan**
1. Instagram kullanıcı adın ya da vermek istediğin ad. Örnek: @ornekhesap
2. Kime yardım ediyorsun? **Tek bir** kişi türü seç. Örnek: "evde çocuğuyla vakit geçiren, ek gelir isteyen kadınlar"
3. Bu kişinin sorunu ne? **Onların kendi kelimeleriyle** yaz. Örnek: "Zamanım yok, nereden başlayacağımı bilmiyorum"
4. Bu konuda gizlice ne yapıyor? Kimseye söylemediği bir alışkanlık. Örnek: gece yarısı telefonda araştırma yapıyor. (isteğe bağlı)
5. Sorun çözülünce hayatı nasıl hissettirir? Para değil, **his** yaz. Örnek: "kendi işimi yapıyorum diye gurur duyuyorum"

**Tur 2 · Hikâyen (isteğe bağlı)**
Sadece **gerçek** olanı yaz. İstemiyorsa geç.
1. Neden başladın?
2. Yaşadığın gerçek bir zor dönem oldu mu?
3. Gerçek bir dönüm noktası oldu mu?
Cevapları 2-4 kısa satıra çevir. Kullanıcının kelimelerini koru.

**Tur 3 · Karakter**
1. Karakterinin adı. Örnek: Bay Kaşif
2. **Kilitli görünüm tarifi.** Her görselde aynı kalacak özellikler: saç, aksesuar, kıyafet, renkler, çizim stili. Örnek (kurgusal bir karakter): "kısa kıvırcık kahverengi saç, yuvarlak çerçeveli gözlük, turuncu yağmurluk, yeşil sırt çantası, yumuşak çizgi film stili"
3. Kişiliği nasıl? Üç kelime. Örnek: sakin, net, biraz gizemli
4. Karakter kendini nasıl ifade eder? Örnek: kısa cümleler, dostça ama yönlendirici
5. Karakterin **asla** yapmayacağı bir şey var mı? Örnek: asla bağırmaz, kimseyle alay etmez
6. **Referans görseller:** Ana görsel (tam boy, sade arka plan) ve stil görseli (renk, ışık, çizim tarzı) nerede kayıtlı? Dosya adını ya da yerini yaz.
7. Her zaman üzerinde kalan **imza parçaları** neler? Geri kalan kıyafetler sahneye göre değişebilir.

**Tur 4 · Ürün**
1. İlk ürünün ne? Örnek: 7 günlük PDF rehber
2. İçinde neler var? Somut maddeler hâlinde yaz.
3. Formatı ne? PDF rehber, şablon, kontrol listesi gibi.
4. Kimin için? Tur 1'deki kişiyle aynı mı?
5. Fiyatı kaç TL? Henüz belli değilse `TODO`.
6. Nerede satılacak ve ödeme nereden alınacak? Henüz belli değilse `TODO`.
7. Ürünü alan ne yapabilir hale gelir? Söz verme, **yapabileceği şeyi** yaz.
8. Yayında mı? Evet / Hayır / Belirli bir tarihte planlanıyor.

**Tur 5 · Anahtar kelime**
Anahtar kelime: insanların yorum yazdığı tek kelime. Örnek: REHBER
1. Anahtar kelimen ne? Henüz yoksa `TODO`.
2. Otomatik mesajla **tek bir şey** gönderiyor musun? Ne? Örnek: ücretsiz mini rehber
3. Bağlantısı ne? Ücretsiz mi, ücretli mi?
4. İnsanlar aynı şeyi başka bir yoldan da edinebiliyor mu? Varsa nereden, ücretsiz mi ücretli mi?
5. Çağrı cümlen ne? Biçim: "[KELİME] yaz, [şey] sana gelsin." Kullanıcıyla birlikte yaz.
Başka bir şey için başka bir anahtar kelimen varsa **ayrı** yaz. Aynı kelimeyi iki farklı şey için kullanma.

**Tur 6 · Gerçekler ve kanıtlar**
Burada sadece kullanıcının **gerçekten yaşadığı** şeyler yazılır.
1. Kullanabileceğin gerçek bir sayı var mı? İzlenme, takipçi, mesaj gibi.
2. Bu sayı **hangi tarihte** gerçekleşti?
3. Hangi gönderi ya da videodan geldi?
4. Elinde kanıt olarak ekran görüntüsü var mı? Neyi gösteriyor, hangi tarihli, dosya nerede?
Sayı ya da tarih eksikse yazma. `TODO` bırak.

**Tur 7 · Ses, yasaklar ve araçlar**
1. Bir arkadaşınla nasıl konuşursun? İstersen **gerçek bir mesajını** yapıştır.
2. Sık kullandığın üç kelime ya da kalıp?
3. Hiç kullanmak istemediğin kelimeler?
4. Emoji kullanıyor musun? Evet / birkaç tane / hiç.
5. Gönderilerde nasıl bir ton istiyorsun? Örnek: samimi, kısa, net
6. **Asla yapma** listene eklemek istediğin başka bir şey var mı?
7. Hangi araçları kullanıyorsun? Önerilen: Claude, Higgsfield, Notion, Metricool. Ödeme ve satış yeri belli değilse `TODO`.

## Varsayılan "Asla yapma" kuralları
Kullanıcıya sormadan dosyaya şu kuralları ekle. Kullanıcı istemezse çıkarabilir.
- Gelir, kazanç ya da sonuç **sözü verme**. "Şu kadar kazanırsın" deme.
- Sonuç ya da paradan bahsedilen her yere şablondaki **sonuç açıklamasını** ekle.
- Bir gönderide **tek bir çağrı** olsun.
- Aynı anahtar kelimeyi iki farklı şey için kullanma. Ücretli bir şeye "ücretsiz" deme.
- Kullanıcının söylemediği rakam, tarih, yorum ya da müşteri hikâyesi **uydurma**.
- Kendi gerçek yüzünü ve kimliğini gösterme. Sayfa karakterle konuşur.
- Bilmediğin bir şeyi bilir gibi yazma. Önce kullanıcıya sor.
- Başkasının içeriğini, görselini ya da sözünü kopyalama.

## Dosyayı yaz
Röportaj bitince `references/marka-beyni-sablonu.md` dosyasındaki yapıyı kullan. Başlıkları değiştirme.
Cevapları kullanıcının kelimeleriyle, kısa satırlar hâlinde yaz.
Yazmadan önce kısa bir özet göster: "Şunu yazıyorum. Yanlış olan var mı?" Düzeltme isterse düzelt.

Sonra şunları söyle:
1. **Dosyanın tamamını** tek parça olarak ver.
2. `TODO` olan satırların listesini göster. "Bunları bilince bana söyle, güncelleyelim."
3. Dosyayı nasıl saklayacağını anlat: Claude'da bir **proje** aç ve dosyayı proje dosyalarına ekle. Böylece Claude her sohbette onu okur.

## Kullanıcı takılırsa
- "Bilmiyorum" derse: o soruyu geç, `TODO` yaz, devam et.
- Çok uzun cevap verirse: kısalt, ama kelimelerini değiştirme. Sonra doğrulat.
- Cevap rakam içeriyorsa: tarihini ve kaynağını sor.
