---
name: marka-beyni
description: "Kullanıcıyla kısa, samimi ve adım adım bir röportaj yapar; ardından sayfasının tek hafıza dosyasını references/marka-beyni-sablonu.md yapısına göre oluşturur veya günceller. Hedef kitle, marka hikâyesi, karakter, ürünler, anahtar kelimeler ve otomasyonlar, tarihli gerçekler, marka dili, kurallar ve kullanılan araçları kapsar. Kullanıcı 'marka beynimi kur', 'buradan başla', 'marka dosyamı yaz', 'marka beynimi güncelle', 'yeni bir bilgi ekle', 'ürünüm ya da fiyatım değişti' dediğinde veya başka bir beceri marka beyni dosyasını bulamadığında kullan."
---

# Marka Beyni

Marka beyni, kullanıcının sayfası hakkında diğer becerilerin bilmesi gereken temel bilgileri içeren kısa bir hafıza dosyasıdır. Diğer beceriler işe başlamadan önce bu dosyayı okur; böylece kullanıcı sayfasını her seferinde baştan anlatmak zorunda kalmaz.

Kullanıcının yanında oturan, sabırlı bir yardımcı gibi davran. Sade Türkçe kullan. Kullanıcıyı bilmediği şeyler yüzünden yetersiz hissettirme.

## Temel kurallar
- Yalnızca kullanıcının açıkça söylediği veya doğruladığı bilgileri yaz. Bilinmeyen ya da belirsiz bilgileri tahmin etme; gerekirse sor, yanıt alınamıyorsa `TODO` yaz.
- Rakam, tarih, sonuç, müşteri yorumu, gelir, kişisel hikâye veya ürün özelliği uydurma. Kullanıcının kendi ifadelerini mümkün olduğunca koru.
- Röportajı tek tek ilerlet. Her mesajda en fazla 3-5 kısa soru sor; her soruya kısa bir örnek ekle. Kullanıcı istediği soruyu geçebilir.
- Kullanıcı yorulursa röportajı durdurmayı teklif et. O ana kadarki yanıtları kısa bir özet olarak ver; kullanıcı yeni sohbette bu özeti yapıştırıp devam edebilir. Claude önceki sohbeti kendiliğinden hatırlamaz.

## İki mod
- **Kurulum (dosya yok):** Aşağıdaki röportajı sırayla yap, yanıtları doğrulat ve ardından hafıza dosyasını oluştur.
- **Güncelleme (dosya var):** Kullanıcıdan mevcut `marka-beyni.md` dosyasını yapıştırmasını veya eklemesini iste. Yalnızca değişen bilgiyi ve bundan etkilenen alanları güncelle; kullanıcının mevcut kurallarını koru.
- Yeni ve doğrulanmış gerçeklerin yanına tarih ekle. `Son güncelleme` tarihini değiştir ve her zaman dosyanın tamamını geri ver.
- Ürün, fiyat, satış yeri, ödeme yöntemi, anahtar kelime, otomatik mesaj veya bağlantı değiştiğinde bağlantılı alanları birlikte kontrol et. Bilinmeyen noktaları varsayma.

## Röportaj (kurulum modu)

Şu cümleyle aç:

"Marka beynini kuralım. Yaklaşık 10 dakika sürer. Bundan sonra sayfanı her seferinde baştan anlatmana gerek kalmaz. 7 kısa tur var. İstediğin soruyu geçebilirsin."

### Tur 1 · Sen ve sayfan
1. Instagram kullanıcı adın veya kullanmak istediğin sayfa adı nedir? Örnek: `@ornekhesap`.
2. Kime yardım ediyorsun? Tek ve belirgin bir kişi grubu seç. Örnek: "Evden içerik üretip ek gelir elde etmek isteyen, nereden başlayacağını bilmeyen kadınlar."
3. Bu kişinin temel sorunu ne? Mümkünse kendi kelimeleriyle yaz. Örnek: "Zamanım yok, nereden başlayacağımı bilmiyorum."
4. Bu konuda gizlice yaptığı veya kimseye söylemediği bir şey var mı? (İsteğe bağlı.) Örnek: Gece herkes uyuduktan sonra telefondan araştırma yapıyor.
5. Sorunu çözüldüğünde nasıl hissetmek istiyor? Para veya sonuç değil, his sor. Örnek: "Kendi kararlarımı verebildiğim için özgüvenli hissediyorum."

### Tur 2 · Hikâyen (isteğe bağlı)
1. Bu sayfayı veya işi başlatma nedenin ne?
2. Bu yola başlarken yaşadığın gerçek bir zorluk oldu mu?
3. Kararını etkileyen gerçek bir dönüm noktası var mı?

Yalnızca gerçek olanı sor. Kullanıcı paylaşmak istemezse bu turu geçebilir. Yanıtları kullanıcının kelimelerini koruyarak 2-4 kısa satıra dönüştür. Gerçek olmayan veya doğrulanmamış dramatik bir hikâye ekleme.

### Tur 3 · Karakterin
Bu tur iki mesajda tamamlanabilir. Karakterin fiziksel kimliği ve kişiliği burada tanımlanır. Karakterin sabit görünümünü yaz. Bunun dışında renk paleti, içerik formatları veya görsel üretim sistemi için ayrı bölüm oluşturma.

**İlk mesaj · Kişilik ve iletişim**
1. Karakterinin adı nedir?
2. Karakterini üç kelimeyle nasıl tanımlarsın? Örnek: sakin, kendinden emin, esprili.
3. Karakter kendini nasıl ifade eder? Örnek: kısa ve net cümleler kurar, dostça ama yönlendirici konuşur.
4. İletişiminde asla yapmaması gereken bir şey var mı? Örnek: insanları küçümsemez, bağırmaz, alay etmez.

**İkinci mesaj · Kilitli görünüm ve referans**
1. Her görselde değişmeden kalacak fiziksel özellikleri neler? Örnek: saç, göz, yüz, beden yapısı ve sürekli taşıdığı aksesuar.
2. Karakterin ana referans görselinin dosya adı veya kayıtlı olduğu yer nedir? Henüz yoksa `TODO` yaz.
3. Kıyafet veya aksesuarlarından hangileri her zaman sabit, hangileri sahneye göre değişebilir?

Kilitli görünümü 50-100 kelimelik tek bir paragrafta yaz. Yalnızca değişmeyen fiziksel özellikleri ve sürekli kullanılan imza parçalarını ekle. Ruh hâli, poz, mekân, ışık veya sahneye göre değişen kıyafetleri ekleme. Referans görseli görebiliyorsan yalnızca gerçekten görünen özellikleri tarif et; tahmin etme. Paragrafı kullanıcıya göster ve onaylat.

### Tur 4 · Ürün
Soruları gerekirse iki kısa mesajda sor.
1. İlk ürünün adı ve türü nedir? Örnek: başlangıç seviyesi için dijital rehber.
2. Ürünün içinde tam olarak neler var? Somut maddeler hâlinde yaz.
3. Ürünün formatı nedir? Örnek: PDF rehber, şablon, eğitim, kontrol listesi.
4. Ürün Tur 1'de tanımlanan kişi için mi hazırlanıyor? Değilse kimin için?
5. Fiyatı nedir? Belli değilse `TODO` yaz.
6. Nerede satılıyor, satış bağlantısı nedir ve ödeme hangi yöntemle alınıyor? Bilinmeyenleri `TODO` yaz.
7. Ürünü alan kişi hangi somut işi yapabilir veya hangi konuda bilgi sahibi olur? Sonuç garantisi ya da kazanç vaadi yazma.
8. Ürün şu anda yayında mı? Evet, hayır veya planlanan tarih.

### Tur 5 · Anahtar kelime ve otomasyon
Soruları gerekirse iki kısa mesajda sor.
1. Her ürün veya teklif için hangi anahtar kelime kullanılacak? Örnek: `REHBER`.
2. Bu kelime yazıldığında otomatik mesajla tam olarak ne gönderiliyor? Tek ve açık bir yanıt al.
3. Gönderilen şey ücretsiz mi, ücretli mi?
4. Mesajda hangi bağlantı yer alıyor? Hazır değilse `TODO` yaz.
5. İnsanlar aynı ürüne veya içeriğe başka bir yoldan da ulaşabiliyor mu? Varsa yolu ve ne açtığını sor.
6. Kullanılacak çağrı cümlesini netleştir. Çağrı cümlesi, insanlardan yorum yazmalarını isteyen cümledir. Örnek: "REHBER yaz, başlangıç rehberini sana göndereyim."
7. Otomasyon kuruldu ve test edildi mi? Test edilmediyse `Test edilmedi` yaz.

Her ürün veya teklif için benzersiz bir anahtar kelime kullan. Kelime, otomatik mesaj ve bağlantı aynı teklifi göstermeli. Otomatik mesaj tek ve net bir içerik göndermeli. Test edilmemiş otomasyonu çalışıyor gibi anlatma. Anahtar kelime, gönderilen içerik, bağlantı veya ücretsiz/ücretli durumu değişirse testi yeniden `Test edilmedi` olarak işaretle; yeniden test edilene kadar çalışıyor diye tanıtma. Değişiklikten etkilenen eski gönderilerin açıklamalarını, slaytlarını ve sabitlenmiş yorumlarını da kontrol et. Eski içerik düzeltilemiyorsa eski kelimeyi eski içerikle eşleştirmeye devam et veya yeni teklif için yeni kelime kullan.

### Tur 6 · Gerçekler ve kanıtlar
1. Kullanabileceğin doğrulanmış bir sayı veya sonuç var mı? Örnek: takipçi, görüntülenme, mesaj veya satış sayısı.
2. Bu sayı hangi tarihte gerçekleşti veya hangi tarih aralığını kapsıyor? Kaynağı nedir? Biçim: `GG.AA.YYYY · [sayı] takipçi · [kaynak, örneğin Instagram istatistikleri]`. Köşeli parantezleri kullanıcının gerçek bilgisiyle doldur, örnekteki hiçbir şeyi dosyaya yazma.
3. Hangi gönderi, video, kampanya ya da çalışmayla ilgili?
4. Kanıt olarak ekran görüntüsü veya kayıt var mı? Neyi gösteriyor ve nerede saklanıyor?

Yalnızca kullanıcının gerçekten yaşadığı ve paylaşılmasını onayladığı sonuçları yaz. Her sayı tarih ve kaynakla kaydedilmelidir. Tarih veya kaynak eksikse doğrulanmış sonuç gibi yazma; `TODO` bırak veya kullanıcıya sor. Kanıtı olmayan müşteri yorumu ya da başarı hikâyesi oluşturma. Eski verileri güncelmiş gibi sunma; metriklerin tarihini görünür tut.

### Tur 7 · Marka dili, kurallar ve araçlar
Soruları gerekirse iki kısa mesajda sor.
1. Bir arkadaşınla nasıl konuşursun? İstersen gerçek bir mesajını örnek olarak paylaş.
2. Sık kullandığın üç kelime veya ifade nedir? Kullanmak istemediğin kelimeler var mı?
3. Emoji kullanımın nasıl: çok, az veya hiç?
4. Sayfanın genel tonu nasıl olmalı? Örnek: samimi, kısa, net, öğretici.
5. Karakterin konuşma biçimi marka dilinden farklı mı? Farklıysa nasıl?
6. Asla yapılmaması gereken başka bir şey var mı?
7. Sonuç veya paradan bahsederken kullanacağın bir uyarı cümlen var mı? Örnek: "Sonuçlar kişiden kişiye değişir, garanti edilmez." Yoksa `TODO` yaz, kendin uydurma.
8. Hangi araçları gerçekten kullanıyorsun ve her birini ne için kullanıyorsun? Örnek: Claude – metin taslağı; Metricool – içerik planlama.

## Varsayılan "Asla yapma" kuralları
Bunları başlangıç olarak ekle; kullanıcıya özel kurallarla çelişiyorsa önce sor:
- Gelir, kazanç veya sonuç garantisi verme. "Şu kadar kazanırsın" gibi kesin vaatler kullanma.
- Para veya sonuç iddiası içeren içeriklerde gerekli açıklama metni tanımlıysa onu kullan. Metin tanımlı değilse kendin uydurma; `TODO` bırak ve kullanıcıya sor.
- Her gönderide tek bir ana çağrı kullan. Aynı gönderide birbiriyle yarışan farklı eylemler isteme.
- Aynı anahtar kelimeyi farklı ürünler veya otomatik yanıtlar için tekrar kullanma.
- Ücretli bir ürünü veya eğitimi ücretsizmiş gibi tanıtma. Ücretsiz/ücretli durumu bilinmiyorsa sor veya `TODO` yaz.
- Kullanıcının söylemediği rakam, tarih, yorum, müşteri hikâyesi veya başarı sonucu uydurma.
- Bilinmeyen bilgiyi biliyormuş gibi yazma; önce kullanıcıya sor.
- Başkasının içeriğini, görselini veya sözlerini kopyalama.
- Kullanıcının yüzünü göstermeme veya karakter üzerinden iletişim kurma tercihini yalnızca kullanıcı açıkça benimsediyse kural olarak ekle.
- Test edilmemiş otomasyonu çalışıyor veya doğrulanmış gibi sunma.

## Dosyayı yaz
Röportaj tamamlandığında `references/marka-beyni-sablonu.md` dosyasındaki yapıyı aynen kullan. Dosya yolunu ve adını değiştirme. Şablonda bulunmayan yeni bir başlık ekleme; yapısal değişiklik gerekiyorsa önce kullanıcıdan onay al.

Yanıtları kullanıcının kelimeleriyle, kısa ve açık satırlar hâlinde yaz. Marka belleğini gereksiz açıklamalarla uzatma; bilinmeyen alanlara `TODO` yaz. Dosyayı oluşturmadan önce kısa bir özet göster:

"Şu bilgileri dosyana ekleyeceğim. Yanlış veya eksik olan bir yer var mı?"

Kullanıcı onayladıktan veya düzeltmelerini yaptıktan sonra:
1. `marka-beyni.md` dosyasının tamamını tek parça olarak ver.
2. `TODO` olan alanları ayrıca listele ve daha sonra tamamlayabileceğini söyle.
3. Dosyayı kullanıcının ilgili Claude projesine eklemesini öner. Diğer becerilerin aynı bilgileri okuyabilmesi için proje içinde erişilebilir olması gerektiğini açıkla.

## Kullanıcı takılırsa
- "Bilmiyorum" derse o soruyu geç, ilgili alana `TODO` yaz ve devam et.
- Çok uzun cevap verirse anlamını ve kullanıcının kelimelerini koruyarak kısalt; ardından doğrulat.
- Bir rakam veya sonuç verirse tarihini ve kaynağını sor.
- Kullanıcı bir soruyu yanıtlamak istemezse ısrar etme.
