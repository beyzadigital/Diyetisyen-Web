"""Post 12: büyük harf başlık, 9:16, üstten biraz aşağıda. Kullanım: python3 -I post12_baslik.py [top_y]"""
import sys
sys.path.insert(0,"/home/user/Diyetisyen-Web/dark-money/tools")
import yazi_ekle as Y
from PIL import Image
SRC="/root/.claude/uploads/3c1e21f7-ba33-5359-a324-d28e1d3dbe10/a89fd342-image.png"
OUT="/home/user/Diyetisyen-Web/dark-money/images/post12/"
W,H=1080,1920
T="KAZANIYORSUN AMA NEDEN HALA YETMİYOR ?"
top=int(sys.argv[1]) if len(sys.argv)>1 else 330
def wrap(t,size,maxw):
    sp=Y.width(" ",size); L=[]; cur=[]; cw=0
    for w in t.split():
        ww=Y.width(w,size)
        if cur and cw+sp+ww>maxw: L.append(cur); cur=[w]; cw=ww
        else: cw+=(sp if cur else 0)+ww; cur.append(w)
    L.append(cur); return [" ".join(l) for l in L]
from PIL import ImageFilter
base=Image.open(SRC).convert("RGB").resize((W,H),Image.LANCZOS)
D=int(sys.argv[2]) if len(sys.argv)>2 else 400      # görseli aşağı kaydır, üstü aynalı+bulanık dolgu
canvas=Image.new("RGB",(W,H)); canvas.paste(base.crop((0,0,W,H-D)),(0,D))
K=170   # yalnızca saçsız üst şerit (0..170) aynalanarak tekrarlanır
strip=base.crop((0,0,W,K)); fill=Image.new("RGB",(W,D+K)); y=D+K; flip=False
while y>0:
    st=strip.transpose(Image.FLIP_TOP_BOTTOM) if flip else strip
    y-=K; fill.paste(st,(0,y)); flip=not flip
fill=fill.filter(ImageFilter.GaussianBlur(16)).crop((0,0,W,D))
import numpy as np
m=np.zeros((D,1,1)); m[D-70:]=np.linspace(0,1,70)[:,None,None]   # alt kenarda yumuşak geçiş
canvas.paste(fill,(0,0))
a_=np.asarray(canvas).astype(float); f_=np.asarray(fill).astype(float)
seg=a_[D-70:D]; a_[D-70:D]=f_[D-70:D]*(1-m[D-70:]) + seg*m[D-70:]
canvas=Image.fromarray(a_.clip(0,255).astype("uint8"))
src=canvas; src.save(OUT+"yazisiz.png")
maxw=W*0.86
size=112
lines=wrap(T,size,maxw)
while len(lines)>3 or max(Y.width(l,size) for l in lines)>maxw: size-=2; lines=wrap(T,size,maxw)
lh=size*1.2; im=src
for i,l in enumerate(lines): im=Y.halo(im,W/2,top+i*lh+lh*0.5,Y.width(l,size)+size*1.1,lh*1.55,0.55,size*0.95)
for i,l in enumerate(lines): Y.put(im,l,top+i*lh+size*1.10,size)
im.save(OUT+"yazili.jpg",quality=95); print(size,lines)
