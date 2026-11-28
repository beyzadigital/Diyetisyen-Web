"""Onaylı yazı stili (2026-11-28): Baloo 2 ExtraBold, saf beyaz, cümle başı büyük (gerisi küçük),
yalnızca yazının olduğu panel altında yumuşak koyu gradyan. Çift panelli 4:5 görsel için.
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
def gradient(im,y0,y1,top_frac=0.68,amax=0.93,p=1.25):
    a=np.asarray(im).astype(float); h=y1-y0; st=int(y0+h*top_frac); col=np.array([8,6,5],float)
    for y in range(st,y1):
        t=(y-st)/max(1,(y1-st)); al=amax*(t**p); a[y]=a[y]*(1-al)+col*al
    return Image.fromarray(a.clip(0,255).astype("uint8"))
def put(im,text,bottom,size):
    W=im.size[0]; d=ImageDraw.Draw(im); adv=[d.textlength(c,font=pick(size,c)) for c in text]; w=sum(adv)
    x=(W-w)/2; y=bottom-size*1.10
    for c,a in zip(text,adv): d.text((x,y),c,font=pick(size,c),fill=(255,255,255)); x+=a
    return w/W
def run(src,out,t1,t2):
    im=Image.open(src).convert("RGB"); W,H=im.size
    size=int(100*(REF_W*W)/width("If you want freedom",100))
    dv=divider(im); m=int(H*BOTTOM_PAD)
    im=gradient(im,0,dv-3); im=gradient(im,dv+3,H)
    w1=put(im,t1,dv-4-m,size); w2=put(im,t2,H-m,size)
    for w,t in ((w1,t1),(w2,t2)):
        if w>0.88: print(f"UYARI: '{t}' görsel genişliğinin %{round(w*100)}'i; en fazla %88 olmalı. Fontu küçültme, cümleyi kısalt.")
    im.save(out,quality=92); print("punto",size,"genişlik %",round(w1*100),round(w2*100))
if __name__=="__main__": run(*sys.argv[1:5])
