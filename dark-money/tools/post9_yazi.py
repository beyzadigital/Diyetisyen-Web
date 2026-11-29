"""Gönderi 9: sahnelerdeki boş alanlara (fiyat/etiket/ekran) kodla yazı ekler, sonra başlık + üst + alt metni yazar.
Kullanım: YAZI_BOSLUK=1.5 python3 -I post9_yazi.py   (yazisiz -> yazili)"""
import sys, os, subprocess
sys.path.insert(0,"/home/user/Diyetisyen-Web/dark-money/tools")
from PIL import Image, ImageDraw, ImageFont
import yazi_ekle as Y
ROOT="/home/user/Diyetisyen-Web/dark-money/images/post9/"; TMP="/tmp/claude-0/post9_tmp/"; os.makedirs(TMP,exist_ok=True)
INK=(70,35,10)
def stamp(im,text,cx,cy,size,angle=0,color=INK):
    d0=ImageDraw.Draw(Image.new("L",(1,1)))
    chars=[(c,Y.pick(size,c)) for c in text]            # her harf için uygun font (İ, ş, $ ...)
    adv=[d0.textlength(c,font=f) for c,f in chars]; w=int(sum(adv))+12; h=int(size*1.5)
    lay=Image.new("RGBA",(w,h),(0,0,0,0)); dl=ImageDraw.Draw(lay); x=6
    for (c,f),a in zip(chars,adv): dl.text((x,int(size*0.15)),c,font=f,fill=color+(255,)); x+=a
    bb=lay.getbbox(); lay=lay.crop(bb)
    lay=lay.rotate(angle,expand=True,resample=Image.BICUBIC)
    im.paste(lay,(int(cx-lay.size[0]/2),int(cy-lay.size[1]/2)),lay)
def prep(n):
    im=Image.open(ROOT+f"yazisiz/sayfa{n}.jpg").convert("RGB")
    if n==3:
        stamp(im,"$25",1141,452,46,-3)
        stamp(im,"Bilet  $25",836,1639,22,0); stamp(im,"Servis  $9",833,1702,22,0); stamp(im,"İşlem  $5",830,1763,22,0)
        stamp(im,"Toplam",779,1863,20,0,(60,30,5)); stamp(im,"$39",868,1860,44,0,(60,30,5))
    if n==4:
        for t,cx,cy in (("$6",990,652),("$10.50",1380,652),("$6",440,1815),("$10",866,1815),("$10.50",1362,1818)):
            stamp(im,t,cx,cy,40,0)
    if n==5:
        stamp(im,"İKİNCİ",1533,705,34,-11); stamp(im,"EL",1535,760,34,-11)
        stamp(im,"VINTAGE",1577,1762,30,-6)
    if n==6:
        stamp(im,"Reklam",1257,599,40,0,(60,30,5)); stamp(im,"Premium",820,1799,30,0,(60,30,5))
    p=TMP+f"s{n}.jpg"; im.save(p,quality=95); return p
T={1:("“Acısız Ödeme”","Nakit verirken için sızlar.","Kartta fark etmezsin."),
   2:("“Korku Satışı”","Cildin yaşlanıyor mu ?","Çözümü de hazır."),
   3:("“Gizli Ücret”","Gördüğün fiyat bu.","Ödediğin fiyat bu."),
   4:("“Yem Fiyat”","Büyük boy pahalı duruyor.","Şimdi fırsat gibi."),
   5:("“Kelime Oyunu”","İkinci el dediler, kaçtın.","Vintage dediler, bayıldın."),
   6:("“Bedava Tuzağı”","Bedava diye başlarsın.","Reklamsız için ödersin.")}
os.makedirs(ROOT+"yazili",exist_ok=True)
only=[int(a) for a in sys.argv[1:]] or list(T)
for n in only:
    b,u,a=T[n]; Y.run(prep(n),ROOT+f"yazili/sayfa{n}.jpg",u,a,b)
