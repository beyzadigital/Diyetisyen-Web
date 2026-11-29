"""Onaylı yazı stili (2026-11-29): Baloo 2 ExtraBold, saf beyaz, cümle başı büyük (gerisi küçük),
yazının çevresinde çok yumuşak koyu hale + harflerin etrafında ~9 px siyah çerçeve (gradyan şeridi YOK).
Çift panelli 4:5 görsel için.
Kullanım (çift panel): python3 -I yazi_ekle.py <yazisiz.jpg> <cikti.jpg> "Üst metin" "Alt metin" ["Başlık"]  (başlık üst metnin bir tık üstüne, aynı stille)
  Kelime boşluğu çarpanı: ortam değişkeni YAZI_BOSLUK (varsayılan 1.0)
Kullanım (SON CTA slaytı): python3 -I yazi_ekle.py cta <yazisiz.jpg> <cikti.jpg> "Paragraf 1" "Paragraf 2" ...
  Altın vurgu için kelimeyi *yıldız* içine al, örn. "*@moneyymadam*’ı takip et ve yoruma *KARAKTER* yaz."
  CTA metni uzun olabilir: font, metin sığana kadar OTOMATİK KÜÇÜLÜR (yalnızca CTA slaytında geçerli).
"""
import sys, os, numpy as np
SPACE=float(os.environ.get("YAZI_BOSLUK","1.0"))   # kelime boşluğu çarpanı (varsayılan 1.0 = eski davranış)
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
    d=ImageDraw.Draw(Image.new("L",(1,1))); return sum(d.textlength(c,font=pick(s,c))*(SPACE if c==" " else 1) for c in t)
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
    W=im.size[0]; d=ImageDraw.Draw(im); adv=[d.textlength(c,font=pick(size,c))*(SPACE if c==" " else 1) for c in text]; w=sum(adv)
    x0=(W-w)/2; y=bottom-size*1.10; sw=max(3,int(size*STROKE)); x=x0
    for c,a in zip(text,adv): d.text((x,y),c,font=pick(size,c),fill=(0,0,0),stroke_width=sw,stroke_fill=(0,0,0)); x+=a
    x=x0
    for c,a in zip(text,adv): d.text((x,y),c,font=pick(size,c),fill=(255,255,255)); x+=a
    return w/W

GOLD=(240,196,104)
def _tok(par):
    # "*altın* normal" -> kelime listesi; her kelime [(parça, altın_mı), ...]
    words=[]; cur=[]; gold=False; buf=""
    def flush():
        nonlocal buf
        if buf: cur.append((buf,gold)); buf=""
    for ch in par:
        if ch=="*": flush(); gold=not gold
        elif ch==" ":
            flush()
            if cur: words.append(cur); cur=[]
        else: buf+=ch
    flush()
    if cur: words.append(cur)
    return words
def _wlen(word,size,gscale):
    return sum(width(t,int(size*(gscale if g else 1))) for t,g in word)
def cta(src,out,paragraphs,max_block=0.26,gscale=1.12,start=118,stop=44):
    """Son CTA slaytı: aynı stil (Baloo 2, beyaz, siyah çerçeve, hale), altın vurgu, çok satır, otomatik sığdırma."""
    im=Image.open(src).convert("RGB"); W,H=im.size; maxw=W*0.88; gap=0.55
    for size in range(start,stop,-2):
        sp=width(" ",size); pars=[]; ok=True
        for par in paragraphs:
            lines=[]; cur=[]; cw=0
            for w in _tok(par):
                ww=_wlen(w,size,gscale)
                if ww>maxw: ok=False
                add=ww+(sp if cur else 0)
                if cur and cw+add>maxw: lines.append((cur,cw)); cur=[]; cw=0; add=ww
                cur.append(w); cw+=add
            if cur: lines.append((cur,cw))
            pars.append(lines)
        lh=size*1.22; nl=sum(len(l) for l in pars); hgt=nl*lh+(len(pars)-1)*size*gap
        if ok and hgt<=H*max_block: break
    print("CTA punto",size,"/",start,"| satır",nl,"| blok yüksekliği %",round(hgt/H*100,1))
    bottom=H-int(H*BOTTOM_PAD); y=bottom-hgt; sw=max(3,int(size*STROKE)); sp=width(" ",size); items=[]
    for lines in pars:
        for words,cw in lines:
            x=(W-cw)/2
            for wi,w in enumerate(words):
                for t,g in w:
                    sz=int(size*(gscale if g else 1)); tw=width(t,sz)
                    items.append((x,y+(size-sz)*0.0,t,sz,g)); x+=tw
                x+=sp
            tot=cw; im=halo(im,W/2,y+lh*0.5,tot+size*1.1,lh*1.55,0.55,size*0.95); y+=lh
        y+=size*gap
    d=ImageDraw.Draw(im)
    for x,yy,t,sz,g in items:                       # siyah çerçeve
        cx=x
        for c in t:
            f=pick(sz,c); d.text((cx,yy),c,font=f,fill=(0,0,0),stroke_width=sw,stroke_fill=(0,0,0)); cx+=d.textlength(c,font=f)
    for x,yy,t,sz,g in items:                       # beyaz / altın harf
        cx=x
        for c in t:
            f=pick(sz,c); d.text((cx,yy),c,font=f,fill=GOLD if g else (255,255,255)); cx+=d.textlength(c,font=f)
    im.save(out,quality=92)
def run(src,out,t1,t2,title=None):
    im=Image.open(src).convert("RGB"); W,H=im.size
    global SPACE; _sp=SPACE; SPACE=1.0; size=int(100*(REF_W*W)/width("If you want freedom",100)); SPACE=_sp
    dv=divider(im); m=int(H*BOTTOM_PAD)
    lines=[(t1,dv-4-m),(t2,H-m)]
    if title: lines.append((title,dv-4-m-int(size*1.22)))   # Başlık: üst metnin bir tık üstü
    for text,bottom in lines:                      # 1) yazı çevresinde çok yumuşak hale
        tw=width(text,size); im=halo(im,W/2,bottom-size*0.55,tw+size*1.1,size*1.9,0.55,size*0.95)
    w1=put(im,t1,dv-4-m,size); w2=put(im,t2,H-m,size)   # 2) siyah çerçeve + beyaz harf
    if title:
        wt=put(im,title,dv-4-m-int(size*1.22),size)
        if wt>0.88: print(f"UYARI: başlık '{title}' %{round(wt*100)}")
    for w,t in ((w1,t1),(w2,t2)):
        if w>0.88: print(f"UYARI: '{t}' görsel genişliğinin %{round(w*100)}'i; en fazla %88 olmalı. Fontu küçültme, cümleyi kısalt.")
    im.save(out,quality=92); print("punto",size,"genişlik %",round(w1*100),round(w2*100))
if __name__=="__main__":
    if sys.argv[1]=="cta": cta(sys.argv[2],sys.argv[3],sys.argv[4:])
    else: run(*sys.argv[1:6])
