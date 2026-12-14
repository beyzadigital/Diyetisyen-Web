"""Gönderi 10, sayfa 8 (son CTA) — kullanıcı brief'ine göre: orta boy beyaz cümle, büyük kalın beyaz BÜYÜK HARF başlık + altın taç,
orta boy beyaz CTA ve büyük amber @moneyymadam. Stil: Baloo 2, siyah çerçeve, yumuşak hale (yazi_ekle.py ile aynı).
Kullanım: python3 -I post7_sayfa6_yazi.py <yazisiz.jpg> <cikti.jpg>"""
import sys
sys.path.insert(0,"/home/user/Diyetisyen-Web/dark-money/tools")
from PIL import Image, ImageDraw
import yazi_ekle as Y
WHITE=(255,255,255); AMBER=(255,176,48); GOLD=(240,196,104)
# satır = [(metin, renk, boyut_çarpanı)] ; "TAÇ" özel öğe
LINES=[
 ("big",[("Para efsaneleri pahalıya patlar.",WHITE,1)]),
 ("big",[("Doğru kararlar burada başlar.",WHITE,1)]),
 ("gap",None),
 ("mid",[("Paraya dair inandıkların,",WHITE,1)]),
 ("mid",[("onunla ne yaptığını belirler.",WHITE,1)]),
 ("gap",None),
 ("mid",[("Daha fazla öğrenmek için",WHITE,1)]),
 ("mid2",[("@moneyymadam",AMBER,1.0),("’ı takip et",WHITE,0.6)]),
 ("mid",[("Kimsenin anlatmadığı para gerçeklerini keşfet.",WHITE,1)]),
]
BASE={"mid":84,"mid2":120,"big":108}
def crown(d,x,y,h,sw):
    w=h*1.15; pts=[(x,y+h),(x,y+h*0.30),(x+w*0.25,y+h*0.60),(x+w*0.5,y),(x+w*0.75,y+h*0.60),(x+w,y+h*0.30),(x+w,y+h)]
    for fill,s in (((0,0,0),sw),(GOLD,0)):
        d.polygon(pts,fill=fill)
        if s: d.line(pts+[pts[0]],fill=(0,0,0),width=s*2,joint="curve")
    d.polygon(pts,fill=GOLD)
    d.rectangle([x,y+h*0.80,x+w,y+h],fill=(200,150,60))
    for px,py in ((x,y+h*0.30),(x+w*0.5,y),(x+w,y+h*0.30)):
        r=h*0.12; d.ellipse([px-r,py-r,px+r,py+r],fill=GOLD,outline=(0,0,0),width=max(2,sw//2))
def build(src,out,k):
    im=Image.open(src).convert("RGB"); W,H=im.size; d0=ImageDraw.Draw(im)
    rows=[]; hgt=0; maxrow=0
    for kind,segs in LINES:
        if kind=="gap": rows.append(("gap",None,0,0)); hgt+=int(58*k*0.5); continue
        sz=int(BASE[kind]*k); items=[]; wtot=0
        for t,c,m in segs:
            if t=="TAÇ": cw=int(sz*0.62*1.15*1.0); items.append((t,c,sz,cw)); wtot+=cw; continue
            s=int(sz*m); w=Y.width(t,s); items.append((t,c,s,w)); wtot+=w
        lh=int(max(it[2] for it in items)*1.2); rows.append((kind,items,wtot,lh)); hgt+=lh; maxrow=max(maxrow,wtot)
    return im,rows,hgt,maxrow
def main(src,out):
    k=1.0
    while True:
        im,rows,hgt,maxrow=build(src,out,k); W,H=im.size
        if maxrow<=W*0.88 and hgt<=H*0.44: break
        k-=0.02
    print("ölçek",round(k,2),"| blok %",round(hgt/H*100,1),"| en geniş satır %",round(maxrow/W*100,1))
    bottom=H-int(H*0.07); y=bottom-hgt
    # hale
    yy=y
    for kind,items,w,lh in rows:
        if kind=="gap": yy+=int(58*k*0.5); continue
        im=Y.halo(im,W/2,yy+lh*0.5,w+60,lh*1.5,0.55,lh*0.8); yy+=lh
    d=ImageDraw.Draw(im); yy=y
    for kind,items,w,lh in rows:
        if kind=="gap": yy+=int(58*k*0.5); continue
        sz=int(BASE[kind]*k); sw=max(3,int(sz*Y.STROKE)); x=(W-w)/2
        for t,c,s,tw in items:
            if t=="TAÇ":
                ch=sz*0.78; crown(d,x,yy+lh*0.5-ch*0.5,ch,sw); x+=tw; continue
            # çerçeve
            cx=x
            for ch in t:
                f=Y.pick(s,ch); d.text((cx,yy+lh*0.80),ch,font=f,fill=(0,0,0),stroke_width=sw,stroke_fill=(0,0,0),anchor='ls'); cx+=d.textlength(ch,font=f)
            cx=x
            for ch in t:
                f=Y.pick(s,ch); d.text((cx,yy+lh*0.80),ch,font=f,fill=c,anchor='ls'); cx+=d.textlength(ch,font=f)
            x+=tw
        yy+=lh
    im.save(out,quality=92)
if __name__=="__main__": main(sys.argv[1],sys.argv[2])
