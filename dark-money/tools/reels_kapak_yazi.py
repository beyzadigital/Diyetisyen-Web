"""Reels kapağı (9:16): üstte karakter, altta güçlü hook: altta kocaman başlık + aralıklı harfli alt başlık + amber alt çizgi.
Stil: Baloo 2, beyaz harf, siyah çerçeve, yumuşak hale (yazi_ekle.py ile aynı). Kullanım: python3 -I post10_kapak_yazi.py <yazisiz.jpg> <cikti.jpg>"""
import sys
sys.path.insert(0,"/home/user/Diyetisyen-Web/dark-money/tools")
from PIL import Image, ImageDraw
import yazi_ekle as Y
AMBER=(255,176,48); WHITE=(255,255,255)
TITLE=["BU KADIN GERÇEK","DEĞİL, AMA","HİKÂYESİ GERÇEK"]; SUB="Yüzünü hiç göstermeden"
import os
if os.environ.get("KAPAK_SATIRLAR"): TITLE=os.environ["KAPAK_SATIRLAR"].split("|")
if os.environ.get("KAPAK_ALT"): SUB=os.environ["KAPAK_ALT"]
def spaced_w(t,s,sp): return sum(Y.width(c,s) for c in t)+sp*(len(t)-1)
def main(src,out):
    im=Image.open(src).convert("RGB"); im=im.crop((4,6,im.size[0]-4,im.size[1]-10)); sc=1920/im.size[1]; im=im.resize((int(round(im.size[0]*sc)),1920),Image.LANCZOS); xo=(im.size[0]-1080)//2; im=im.crop((xo,0,xo+1080,1920))
    _k=int(os.environ.get("KAPAK_KAYDIR","0"))
    if _k:
        from PIL import ImageFilter
        ext=im.crop((0,0,1080,_k+60)).transpose(Image.FLIP_TOP_BOTTOM).filter(ImageFilter.GaussianBlur(22))
        yeni=Image.new("RGB",(1080,1920)); yeni.paste(ext,(0,0))
        govde=im.crop((0,0,1080,1920-_k)); m=Image.linear_gradient("L").resize((1080,60)); mask=Image.new("L",(1080,1920-_k),255); mask.paste(m,(0,0))
        yeni.paste(govde,(0,_k),mask); im=yeni
    W,H=im.size
    ts=200
    while max(Y.width(l,ts) for l in TITLE)>W*0.84: ts-=2
    ss=int(ts*0.36); sp=ss*0.32
    while spaced_w(SUB,ss,sp)>W*0.80: ss-=1; sp=ss*0.32
    tl=int(ts*1.12); gap=int(ts*0.12); ul=max(8,int(ts*0.045))
    ugap=int(ts*0.17); hgt=tl*len(TITLE)+ugap+ul+gap+int(ss*1.3)
    bottom=H-int(H*float(os.environ.get('KAPAK_ALT_BOSLUK','0.15'))); y0=bottom-hgt
    print("başlık punto",ts,"alt başlık",ss,"blok %",round(hgt/H*100,1),"en geniş satır %",round(max(Y.width(l,ts) for l in TITLE)/W*100))
    y=y0
    for l in TITLE:
        im=Y.halo(im,W/2,y+tl*0.5,Y.width(l,ts)+ts*0.9,tl*1.5,0.55,tl*0.8); y+=tl
    uy=y+ugap; sy=uy+ul+gap
    im=Y.halo(im,W/2,sy+ss*0.7,spaced_w(SUB,ss,sp)+ss*1.5,ss*2.2,0.55,ss*1.2)
    d=ImageDraw.Draw(im)
    sw=max(3,int(ts*Y.STROKE)); y=y0
    for l in TITLE:
        x=(W-Y.width(l,ts))/2; base=y+tl*0.86
        for ch in l:
            f=Y.pick(ts,ch); d.text((x,base),ch,font=f,fill=(0,0,0),stroke_width=sw,stroke_fill=(0,0,0),anchor="ls"); x+=d.textlength(ch,font=f)
        x=(W-Y.width(l,ts))/2
        for ch in l:
            f=Y.pick(ts,ch); d.text((x,base),ch,font=f,fill=WHITE,anchor="ls"); x+=d.textlength(ch,font=f)
        y+=tl
    sw2=max(3,int(ss*Y.STROKE)); x0=(W-spaced_w(SUB,ss,sp))/2; base=sy+ss*1.0
    for fill,st in (((0,0,0),sw2),(WHITE,0)):
        x=x0
        for ch in SUB:
            f=Y.pick(ss,ch)
            if st: d.text((x,base),ch,font=f,fill=fill,stroke_width=st,stroke_fill=fill,anchor="ls")
            else: d.text((x,base),ch,font=f,fill=fill,anchor="ls")
            x+=d.textlength(ch,font=f)+sp
    uw=max(Y.width(l,ts) for l in TITLE)*0.80
    d.rounded_rectangle([W/2-uw/2-sw2,uy-sw2,W/2+uw/2+sw2,uy+ul+sw2],radius=ul,fill=(0,0,0))
    d.rounded_rectangle([W/2-uw/2,uy,W/2+uw/2,uy+ul],radius=ul//2,fill=AMBER)
    im.save(out,quality=92)
if __name__=="__main__": main(sys.argv[1],sys.argv[2])
