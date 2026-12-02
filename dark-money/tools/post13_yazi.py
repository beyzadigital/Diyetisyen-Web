"""Post 13 (Aynı zam / Bambaşka hayat): onaylı çift panel yazı stili (yazi_ekle.run) + son CTA."""
import sys
sys.path.insert(0,"/home/user/Diyetisyen-Web/dark-money/tools")
import yazi_ekle as Y
B="/home/user/Diyetisyen-Web/dark-money/images/post13/"
import os; os.makedirs(B+"yazili",exist_ok=True)
S=[("01","Aynı zam","Bambaşka hayat"),
("02","Yeni bir ev aldı","Kredi borcunu kapattı"),
("03","Yeni model araba aldı","Aynı arabayla biriktirdi"),
("04","Lüks yemek alışkanlık oldu","Artanı yatırıma ayırdı"),
("05","Zam, yeni eşyalara dönüştü","Zam, yatırıma dönüştü"),
("06","Maaş gelir, hemen biter","Maaştan fazlası var")]
for n,t1,t2 in S:
    print(n); Y.run(B+f"yazisiz/{n}.png",B+f"yazili/{n}.jpg",t1,t2)
Y.cta(B+"yazisiz/07.png",B+"yazili/07.jpg",
 ["Zam geldikçe fatura büyümesin",
  "İşte buna yaşam tarzı enflasyonu denir. Çok kazanırsın ama harcamaların farkı yutar.",
  "*@moneyymadam* hesabını takip et",
  "Parayı elinde tutmayı ve kendi işini kurmayı öğren"])
