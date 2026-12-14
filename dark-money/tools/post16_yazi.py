"""Post 16 (Efsane/Gerçek): çift panel yazılar (referansın Türkçesi, aynı slaytta üst/alt aynı boyut, tek satır ≤%88'e küçülür) + son CTA."""
import sys, os, subprocess
sys.path.insert(0,"/home/user/Diyetisyen-Web/dark-money/tools")
import yazi_ekle as Y
from PIL import Image
B="/home/user/Diyetisyen-Web/dark-money/images/post16/"
os.makedirs(B+"yazili",exist_ok=True)
S=[("01","Efsane: Büyük paraya ihtiyacın var","Gerçek: Küçük başlayabilirsin"),
   ("02","Efsane: Biriktirmek seni zengin eder","Gerçek: Zengin olmak için yatırım yap"),
   ("03","Efsane: Zenginler asla başarısız olmaz","Gerçek: Zenginler hatalarından öğrenir"),
   ("04","Efsane: Yüksek maaş zengin olmak demektir","Gerçek: Harcamak da önemlidir")]
MAXW=0.88; TAM=122
for n,t1,t2 in S:
    im=Image.open(B+f"yazisiz/{n}.png").convert("RGB"); W,H=im.size
    size=TAM
    while max(Y.width(t1,size),Y.width(t2,size))>MAXW*W: size-=2
    dv=Y.divider(im); m=int(H*Y.BOTTOM_PAD)
    for t,bt in ((t1,dv-4-m),(t2,H-m)):
        im=Y.halo(im,W/2,bt-size*0.55,Y.width(t,size)+size*1.1,size*1.9,0.55,size*0.95)
    w1=Y.put(im,t1,dv-4-m,size); w2=Y.put(im,t2,H-m,size)
    im.save(B+f"yazili/{n}.jpg",quality=92); print(n,"punto",size,"genişlik %",round(w1*100),round(w2*100))
subprocess.run(["python3","-I","/home/user/Diyetisyen-Web/dark-money/tools/post16_sayfa5_yazi.py",B+"yazisiz/05.png",B+"yazili/05.jpg"],check=True)
