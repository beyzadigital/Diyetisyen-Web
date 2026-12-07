"""Post 15: onaylı çift panel yazı stili (yazi_ekle.run) + son CTA (post15_sayfa6_yazi)."""
import sys, os, subprocess
sys.path.insert(0,"/home/user/Diyetisyen-Web/dark-money/tools")
import yazi_ekle as Y
B="/home/user/Diyetisyen-Web/dark-money/images/post15/"
os.makedirs(B+"yazili",exist_ok=True)
UST="9-5: Saatte 20$"
S=[("01","Yüzsüz sayfa: Günde 0$"),("02","Yüzsüz sayfa: Günde 40$"),("03","Yüzsüz sayfa: Günde 100$"),
   ("04","Yüzsüz sayfa: Günde 250$"),("05","Yüzsüz sayfa: Günde 850$")]
for n,alt in S:
    print(n); Y.run(B+f"yazisiz/{n}.png",B+f"yazili/{n}.jpg",UST,alt)
subprocess.run(["python3","-I","/home/user/Diyetisyen-Web/dark-money/tools/post15_sayfa6_yazi.py",B+"yazisiz/06.png",B+"yazili/06.jpg"],check=True)
