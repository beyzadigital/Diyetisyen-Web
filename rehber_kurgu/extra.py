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
CTA=box([[("@moneyymadam",GOLD)],[("Profilimdeki linke tıkla",WHITE)]],F58,pad=(50,30),lh=80)
def put(can,c,x,y,alpha=1.0,scale=1.0,rot=0.0):
    if scale<=0.02 or alpha<=0.01: return
    if scale!=1.0: c=c.resize((max(2,int(c.width*scale)),max(2,int(c.height*scale))),Image.LANCZOS)
    if rot: c=c.rotate(rot,expand=True,resample=Image.BICUBIC)
    c=c.copy(); c.putalpha(c.split()[3].point(lambda v:int(v*alpha)))
    sh=Image.new("RGBA",c.size,(0,0,0,0)); sh.putalpha(c.split()[3].point(lambda v:int(v*0.45))); sh=sh.filter(ImageFilter.GaussianBlur(14))
    px=int(x-c.width/2); py=int(y-c.height/2)
    can.alpha_composite(sh,(px,py+12)); can.alpha_composite(c,(px,py))
SW,SH=880,116
LETTERS=[("B",48.36),("İ",48.45),("L",48.53),("G",48.60),("İ",48.67)]
ST0=47.64; PRESS=48.84
def search(t):
    a=t-ST0
    if a<0: return None
    g=spring(a/0.45); al=min(1,a/0.12)
    c=Image.new("RGBA",(SW+40,SH+40),(0,0,0,0)); d=ImageDraw.Draw(c)
    glow=ease((t-PRESS)/0.10)*(1-ease((t-PRESS-0.35)/0.3))
    bc=(255,193,94,255) if glow<0.05 else (255,225,160,255)
    d.rounded_rectangle((20,20,20+SW,20+SH),SH//2,fill=(42,24,14,236),outline=bc,width=4+int(3*glow))
    # harfler
    x=20+48; txt=""
    for ch,tt in LETTERS:
        if t>=tt:
            k=t-tt; sc=1.0+0.25*max(0,1-k/0.10)
            w=d.textlength(ch,font=F58)
            L=Image.new("RGBA",(120,110),(0,0,0,0)); ImageDraw.Draw(L).text((60,55),ch,font=F58,fill=WHITE+(255,),anchor="mm")
            if sc!=1.0: L=L.resize((int(120*sc),int(110*sc)),Image.LANCZOS)
            c.alpha_composite(L,(int(x+w/2-L.width/2),int(20+SH/2-L.height/2+1))); x+=w+3
    # imleç (yanıp söner; yazarken sabit)
    typing=any(t>=tt for _,tt in LETTERS) and t<PRESS
    on=(int(t*2.6)%2==0) or typing
    if on and t<PRESS+0.05: d.rounded_rectangle((x+4,20+SH/2-34,x+9,20+SH/2+34),3,fill=GOLD+(255,))
    # buton
    bx=20+SW-SH//2-2; by=20+SH//2
    k=t-PRESS; bs=1.0
    if k>=0: bs=1-0.22*math.sin(min(1,k/0.16)*math.pi) if k<0.16 else 1.0
    R=int(44*bs)
    d.ellipse((bx-R,by-R,bx+R,by+R),fill=GOLD+(255,))
    aw=int(22*bs)
    d.line((bx-aw,by,bx+aw,by),fill=(42,24,14,255),width=8)
    d.line((bx+aw-14,by-14,bx+aw,by),fill=(42,24,14,255),width=8); d.line((bx+aw-14,by+14,bx+aw,by),fill=(42,24,14,255),width=8)
    if 0<=k<0.5:
        rr=int(46+70*ease(k/0.5)); aa=int(200*(1-ease(k/0.5)))
        d.ellipse((bx-rr,by-rr,bx+rr,by+rr),outline=GOLD+(aa,),width=5)
    c.putalpha(c.split()[3].point(lambda v:v)) 
    return c,g,al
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
    sr=search(t)
    if sr:
        c,g,al=sr; a=t-ST0
        put(can,c,540,1180+(1-min(1,a/0.45))*70,al,max(0.3,g)); any_=True
    return can if any_ else None
if __name__=="__main__":
    a,b=int(sys.argv[1]),int(sys.argv[2]); tot=int(DUR*FPS)
    for n in range(a,min(b,tot)):
        f=frame(n/FPS)
        if f is None: Image.new("RGBA",(W,H),(0,0,0,0)).save(f"fr/{n+1:05d}.png")
        else: f.save(f"fr/{n+1:05d}.png")
