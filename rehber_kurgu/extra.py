import math, sys, os
from PIL import Image, ImageDraw, ImageFont, ImageFilter
W,H=1080,1920; FPS=30; DUR=49.14
IX="/usr/share/fonts/opentype/inter/Inter-ExtraBold.otf"
F58=ImageFont.truetype(IX,58); F84=ImageFont.truetype(IX,86)
EM=ImageFont.truetype("/usr/share/fonts/truetype/noto/NotoColorEmoji.ttf",109)
GOLD=(255,193,94); WHITE=(255,255,255)
def emoji(e,px):
    im=Image.new("RGBA",(136,128),(0,0,0,0)); ImageDraw.Draw(im).text((0,0),e,font=EM,embedded_color=True)
    im=im.crop(im.getbbox()); return im.resize((px,px),Image.LANCZOS)
def spring(x):
    if x<=0: return 0.0
    if x>=1: return 1.0
    return 1-math.exp(-7*x)*math.cos(10*x)
def ease(x): x=max(0,min(1,x)); return x*x*(3-2*x)
def box(lines,font,pad=(44,30),lh=None,radius=40):
    """lines: list of list of (text,color) veya ('EMOJI',e)"""
    d=ImageDraw.Draw(Image.new("RGBA",(10,10)))
    lh=lh or int(font.size*1.32)
    rows=[]; maxw=0
    for ln in lines:
        w=0; parts=[]
        for t,c in ln:
            if t=="EMOJI": pw=int(font.size*0.92); parts.append((t,c,pw)); w+=pw+14
            else: pw=d.textlength(t,font=font); parts.append((t,c,pw)); w+=pw
        rows.append((parts,w)); maxw=max(maxw,w)
    cw=int(maxw+2*pad[0]); ch=int(lh*len(lines)+2*pad[1]-(lh-font.size)*0.55)
    c=Image.new("RGBA",(cw,ch),(0,0,0,0)); dd=ImageDraw.Draw(c)
    dd.rounded_rectangle((0,0,cw-1,ch-1),radius,fill=(42,24,14,232),outline=(255,193,94,255),width=4)
    y=pad[1]
    for parts,w in rows:
        x=(cw-w)/2
        for t,col,pw in parts:
            if t=="EMOJI":
                g=emoji(col,int(pw)); c.alpha_composite(g,(int(x),int(y+font.size*0.05))); x+=pw+14
            else:
                dd.text((x,y+font.size*0.02),t,font=font,fill=col+(255,)); x+=pw
        y+=lh
    return c
# (başla, bitiş, satırlar, y merkezi, font, giriş yönü)
HOOK=box([[("Yüzünü göstermeden",WHITE)],[("içerik üret",GOLD)]],F84,pad=(52,34),lh=112,radius=46)
CAPS=[(8.36,9.10,[[("ilk ",WHITE),("gelirimi",GOLD)]]),
      (9.04,10.30,[[("bu yolla elde ettim",WHITE)]]),
      (42.84,44.10,[[("markalarla ",GOLD),("çalışmaya",WHITE)]]),
      (44.16,44.66,[[("ek ",WHITE),("gelir",GOLD)]]),
      (44.60,45.74,[[("elde etmeye başladı",WHITE)]])]
CAPB=[(a,b,box(l,F58)) for a,b,l in CAPS]
CTA=box([[("@moneyymadam",WHITE)],[("Profilimdeki linke tıkla",WHITE)],[("BİLGİ yaz ",GOLD),("EMOJI","💬")]],F58,pad=(50,30),lh=80)
def put(can,c,x,y,alpha=1.0,scale=1.0,rot=0.0):
    if scale<=0.02 or alpha<=0.01: return
    if scale!=1.0: c=c.resize((max(2,int(c.width*scale)),max(2,int(c.height*scale))),Image.LANCZOS)
    if rot: c=c.rotate(rot,expand=True,resample=Image.BICUBIC)
    c=c.copy(); c.putalpha(c.split()[3].point(lambda v:int(v*alpha)))
    sh=Image.new("RGBA",c.size,(0,0,0,0)); sh.putalpha(c.split()[3].point(lambda v:int(v*0.45))); sh=sh.filter(ImageFilter.GaussianBlur(14))
    px=int(x-c.width/2); py=int(y-c.height/2)
    can.alpha_composite(sh,(px,py+12)); can.alpha_composite(c,(px,py))
def frame(t):
    can=Image.new("RGBA",(W,H),(0,0,0,0)); any_=False
    # 1) HOOK 0–2.95 (üstte, büyük)
    if 0<=t<=3.25:
        a=t; s=spring(a/0.45); al=min(1,a/0.12); off=0
        if a>2.9: q=(a-2.9)/0.35; al*=1-q; off=-70*q
        put(can,HOOK,540,395+off+(1-min(1,a/0.45))*-80,al,max(0.3,s)); any_=True
    # 2) ALTYAZI parçaları (göğüs hizası)
    for a0,b0,c in CAPB:
        a=t-a0
        if a<0 or t>b0+0.3: continue
        s=spring(a/0.30); al=min(1,a/0.10); oy=(1-min(1,a/0.30))*60
        if t>b0: q=(t-b0)/0.3; al*=1-q; oy=-50*q
        put(can,c,540,1180+oy,al,max(0.4,s)); any_=True
    # 3) CTA (son sahne, üstte)
    if t>=47.02:
        a=t-47.02; s=spring(a/0.45); al=min(1,a/0.12)
        put(can,CTA,540,440+(1-min(1,a/0.45))*-80,al,max(0.3,s),rot=0); any_=True
    return can if any_ else None
if __name__=="__main__":
    a,b=int(sys.argv[1]),int(sys.argv[2]); tot=int(DUR*FPS)
    for n in range(a,min(b,tot)):
        f=frame(n/FPS)
        if f is None: Image.new("RGBA",(W,H),(0,0,0,0)).save(f"fr/{n+1:05d}.png")
        else: f.save(f"fr/{n+1:05d}.png")
