"""Post 11 (9:16 hikâye slaytları): kendi yazı stilimiz, metin boş alana, uzun metin otomatik küçülür."""
import sys, shutil
sys.path.insert(0,"/home/user/Diyetisyen-Web/dark-money/tools")
import yazi_ekle as Y
from PIL import Image, ImageDraw
U="/root/.claude/uploads/3c1e21f7-ba33-5359-a324-d28e1d3dbe10/"
OUT="/home/user/Diyetisyen-Web/dark-money/images/post11/"
W,H=1080,1920
# (dosya, ad, metin, bölge 'top'/'bottom', kenar boşluğu y, max blok yüksekliği, başlangıç punto)
S=[("2d49e096-image.jpg","01_kapak","Yüzünü göstermeden de kendi hikâyeni anlatabilirsin.","bottom",150,0.22,104),
("67f11f00-image.png","02_bilgisayar","Büyük hevesle başladığım mesleğimde yaşadığım iş stresi, mobbing ve karşılığını bulmayan emeklerim beni zamanla oradan uzaklaştırdı.","top",70,0.22,80),
("c9a10739-image.png","03_pencere","İki yılın sonunda kendimi ait hissetmediğim yerden ayrıldım.","bottom",120,0.20,92),
("81b5aab5-image.png","04_kahve","Daha özgür bir hayatım vardı artık ama kendi kazancımı oluşturma isteğim hiç kaybolmadı.","top",70,0.20,84),
("afdef674-image.png","05_telefon","Sonra yüzünü göstermeden kendi hikâyesini anlatan ve milyonlara ulaşan bir sayfayla karşılaştım.","bottom",110,0.20,84),
("666f5702-image.png","06_defter","Ben de kendi karakterimi tasarladım, ona bir görünüm kazandırdım","bottom",90,0.18,88),
("a8acd2bb-image.png","07_tepeden","ve kendi hikâyemi anlatacağım bu sayfayı açtım.","bottom",110,0.16,92),
("fadf0999-image.png","08_sokak","Kendi dünyanı kurmak için yüzünü göstermek, özel hayatını gözler önüne sermek zorunda değilsin.","top",70,0.22,82),
("9583c5d7-image.png","09_balkon","Sen de kendi karakterini oluşturup hikâyeni anlatmayı öğrenmek istiyorsan takipte kal!","bottom",100,0.20,90)]
def wrap(t,size,maxw):
    ws=t.split(); sp=Y.width(" ",size); L=[]; cur=[]; cw=0
    for w in ws:
        ww=Y.width(w,size)
        if cur and cw+sp+ww>maxw: L.append(cur); cur=[w]; cw=ww
        else: cw=cw+(sp if cur else 0)+ww; cur.append(w)
    L.append(cur); return [" ".join(l) for l in L]
def balanced(t,size,maxw):
    n=len(wrap(t,size,maxw)); lo,hi=0,maxw
    for _ in range(20):
        mid=(lo+hi)/2
        if len(wrap(t,size,mid))<=n and max(Y.width(w,size) for w in t.split())<=mid: hi=mid
        else: lo=mid
    return wrap(t,size,hi+1)
for f,name,t,pos,edge,maxh,start in S:
    src=Image.open(U+f).convert("RGB").resize((W,H),Image.LANCZOS)
    src.save(OUT+"yazisiz/"+name+".png")
    maxw=W*0.86
    for size in range(start,40,-2):
        lines=balanced(t,size,maxw); lh=size*1.2
        if len(lines)*lh<=H*maxh and max(Y.width(l,size) for l in lines)<=maxw: break
    hg=len(lines)*lh
    y0=edge if pos=="top" else H-edge-hg
    im=src
    for i,l in enumerate(lines):
        im=Y.halo(im,W/2,y0+i*lh+lh*0.5,Y.width(l,size)+size*1.1,lh*1.55,0.55,size*0.95)
    for i,l in enumerate(lines):
        Y.put(im,l,y0+i*lh+size*1.1*0.0+size*1.10-0,size)
    im.save(OUT+"yazili/"+name+".jpg",quality=95)
    print(name,"punto",size,"satır",len(lines),[round(Y.width(l,size)/W*100) for l in lines])
