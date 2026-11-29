"""Onaylı yazı stili (2026-11-29): Baloo 2 ExtraBold, saf beyaz, cümle başı büyük (gerisi küçük),
yazının çevresinde çok yumuşak koyu hale + harflerin etrafında ~9 px siyah çerçeve (gradyan şeridi YOK).
Çift panelli 4:5 görsel için.
Kullanım: python3 -I yazi_ekle.py <yazisiz.jpg> <cikti.jpg> "Üst metin" "Alt metin"
"""
import sys, numpy as np
from PIL import Image, ImageDraw, ImageFont
D="/home/user/Diyetisyen-Web/dark-money/tools/fonts/"
LAT=D+"baloo-2-latin-800-normal.woff"; EXT=D+"baloo-2-latin-ext-800-normal.woff"
REF_W=0.64            # referanstaki "If you want freedom" genişliği / görsel genişliği
BOTTOM_PAD=0.060      # yazının alt kenarı, panel altından (× yükseklik) yukarıda
_c={}
def F(p,s):
    if (p,s) not in _c: _c[(p,s)]=ImageFont.truetype(p,s)
    return _c[(p,s)]
def has(f,c):
    m=f.getmask(c); t=f.getmask("￿"); return not(m.size==t.size and bytes(m)==bytes(t))
def pick(s,c):
    f=F(LAT,s); return f if (c==" " or has(f,c)) else F(EXT,s)
def width(t,s):
    d=ImageDraw.Draw(Image.new("L",(1,1))); return sum(d.textlength(c,font=pick(s,c)) for c in t)
def divider(im):
    a=np.asarray(im.convert("L"),dtype=float); H=a.shape[0]; lo,hi=int(H*.45),int(H*.55); return lo+int(a[lo:hi].std(axis=1).argmin())
def halo(im,cx,cy,w,h,strength=0.55,sigma=1.0):
    from PIL import ImageFilter
    a=np.asarray(im).astype(float); H,W,_=a.shape
    m=Image.new("L",(W,H),0); ImageDraw.Draw(m).ellipse([cx-w/2,cy-h/2,cx+w/2,cy+h/2],fill=255)
    m=np.asarray(m.filter(ImageFilter.GaussianBlur(sigma))).astype(float)/255*strength
    a=a*(1-m[...,None])+np.array([8,6,5],float)*m[...,None]
    return Image.fromarray(a.clip(0,255).astype("uint8"))
STROKE=0.075          # siyah çerçeve kalınlığı / punto
def put(im,text,bottom,size):
    W=im.size[0]; d=ImageDraw.Draw(im); adv=[d.textlength(c,font=pick(size,c)) for c in text]; w=sum(adv)
    x0=(W-w)/2; y=bottom-size*1.10; sw=max(3,int(size*STROKE)); x=x0
    for c,a in zip(text,adv): d.text((x,y),c,font=pick(size,c),fill=(0,0,0),stroke_width=sw,stroke_fill=(0,0,0)); x+=a
    x=x0
    for c,a in zip(text,adv): d.text((x,y),c,font=pick(size,c),fill=(255,255,255)); x+=a
    return w/W
def run(src,out,t1,t2):
    im=Image.open(src).convert("RGB"); W,H=im.size
    size=int(100*(REF_W*W)/width("If you want freedom",100))
    dv=divider(im); m=int(H*BOTTOM_PAD)
    lines=((t1,dv-4-m),(t2,H-m))
    for text,bottom in lines:                      # 1) yazı çevresinde çok yumuşak hale
        tw=width(text,size); im=halo(im,W/2,bottom-size*0.55,tw+size*1.1,size*1.9,0.55,size*0.95)
    w1=put(im,t1,dv-4-m,size); w2=put(im,t2,H-m,size)   # 2) siyah çerçeve + beyaz harf
    for w,t in ((w1,t1),(w2,t2)):
        if w>0.88: print(f"UYARI: '{t}' görsel genişliğinin %{round(w*100)}'i; en fazla %88 olmalı. Fontu küçültme, cümleyi kısalt.")
    im.save(out,quality=92); print("punto",size,"genişlik %",round(w1*100),round(w2*100))
if __name__=="__main__": run(*sys.argv[1:5])
