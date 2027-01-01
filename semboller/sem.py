import math, sys
from PIL import Image, ImageDraw, ImageFont, ImageFilter
W,H=1080,1920; FPS=24; DUR=15.25
# (başlangıç sn, emoji, x, y)
ITEMS=[(0.40,"🌐",180,1010),(0.92,"📈",900,1010),(1.50,"🙂",200,420),(3.60,"🤖",540,430),
       (6.66,"🧠",900,1010),(8.62,"🎉",200,420),(14.56,"✅",905,545)]
HOLD0=1.15; IN=0.42; OUT=0.25; D=190
font=ImageFont.truetype("/usr/share/fonts/truetype/noto/NotoColorEmoji.ttf",109)
def emo(e):
    im=Image.new("RGBA",(136,128),(0,0,0,0)); ImageDraw.Draw(im).text((0,0),e,font=font,embedded_color=True)
    return im.crop(im.getbbox()).resize((128,128),Image.LANCZOS)
def badge(e):
    c=Image.new("RGBA",(D+16,D+16),(0,0,0,0)); d=ImageDraw.Draw(c)
    d.ellipse((8,8,D+8,D+8),fill=(42,24,14,225),outline=(255,193,94,255),width=5)
    g=emo(e); c.alpha_composite(g,((c.width-g.width)//2,(c.height-g.height)//2)); return c
B={e:badge(e) for _,e,_,_ in ITEMS}
def tickbadge():
    c=Image.new("RGBA",(D+16,D+16),(0,0,0,0)); d=ImageDraw.Draw(c)
    d.ellipse((8,8,D+8,D+8),fill=(38,184,92,255),outline=(255,193,94,255),width=6)
    cx=c.width/2; cy=c.height/2
    d.line([(cx-40,cy+2),(cx-12,cy+32),(cx+42,cy-30)],fill=(255,255,255,255),width=22,joint="curve")
    for p in ((cx-40,cy+2),(cx-12,cy+32),(cx+42,cy-30)): d.ellipse((p[0]-11,p[1]-11,p[0]+11,p[1]+11),fill=(255,255,255,255))
    return c
B["✅"]=tickbadge()
def spring(x):
    if x<=0: return 0.0
    if x>=1: return 1.0
    return 1-math.exp(-6.5*x)*math.cos(11*x)
PW,PH=620,None
def prof():
    im=Image.open("profil.jpg").convert("RGB"); w,h=im.size
    im=im.crop((0,0,w,int(h*0.203)))   # avatar, isim, istatistik, bio
    ch=round(PW*im.height/im.width); im=im.resize((PW,ch),Image.LANCZOS)
    P=8; c=Image.new("RGBA",(PW+2*P,ch+2*P),(0,0,0,0)); d=ImageDraw.Draw(c)
    d.rounded_rectangle((0,0,c.width-1,c.height-1),34+P,fill=(42,24,14,240),outline=(255,193,94,255),width=4)
    m=Image.new("L",(PW,ch),0); ImageDraw.Draw(m).rounded_rectangle((0,0,PW-1,ch-1),34,fill=255); c.paste(im,(P,P),m); return c
FB=ImageFont.truetype("/usr/share/fonts/opentype/inter/Inter-ExtraBold.otf",58)
FW,FH=780,260; FCX,FCY=540,430; FT0=10.32
def ease(x): x=max(0,min(1,x)); return x*x*(3-2*x)
def fark(t):
    a=t-FT0
    if a<0: return None
    g=spring(a/0.5); al=min(1,a/0.12)
    c=Image.new("RGBA",(FW,FH),(0,0,0,0)); d=ImageDraw.Draw(c)
    d.rounded_rectangle((0,0,FW-1,FH-1),38,fill=(42,24,14,238),outline=(255,193,94,255),width=4)
    def txt(x,y,text,fill,al2=1.0,dy=0):
        if al2<=0: return
        L=Image.new("RGBA",(FW,FH),(0,0,0,0)); ImageDraw.Draw(L).text((x,y+dy),text,font=FB,fill=fill+(255,),anchor="lm")
        L.putalpha(L.split()[3].point(lambda v:int(v*al2))); c.alpha_composite(L)
    W1=d.textlength("Güzel kamera",font=FB); W2=d.textlength("Deneyim",font=FB)
    # aşama 1: iki satır, çizgiyle iptal
    out1=ease((t-12.70)/0.30)
    r1=ease((t-10.60)/0.25); r2=ease((t-11.70)/0.25)
    dim1=1-0.45*ease((t-12.20)/0.2)
    if out1<1:
        txt(FW/2-W1/2,90,"Güzel kamera",(255,255,255),r1*dim1*(1-out1),-14*out1)
        txt(FW/2-W2/2,172,"Deneyim",(255,255,255),r2*dim1*(1-out1),-14*out1)
        # çizgiler
        for (yy,ww,t0) in ((90,W1,12.04),(172,W2,12.30)):
            p=ease((t-t0)/0.25)
            if p>0:
                ov=Image.new("RGBA",(FW,FH),(0,0,0,0)); ImageDraw.Draw(ov).line((FW/2-ww/2-10,yy+2,FW/2-ww/2-10+(ww+20)*p,yy+2),fill=(255,107,94,255),width=8)
                ov.putalpha(ov.split()[3].point(lambda v:int(v*(1-out1)))); c.alpha_composite(ov)
    # aşama 2: altın vurgu
    WA=d.textlength("Yapay zekâyı",font=FB); WB=d.textlength("doğru kullanmak",font=FB)
    p1=ease((t-13.02)/0.30); p2=ease((t-14.00)/0.30)
    txt(FW/2-WA/2,90,"Yapay zekâyı",(255,193,94),p1,18*(1-p1))
    txt(FW/2-WB/2,172,"doğru kullanmak",(255,193,94),p2,18*(1-p2))
    if g<1: c=c.resize((max(2,int(FW*g)),max(2,int(FH*g))),Image.LANCZOS)
    c.putalpha(c.split()[3].point(lambda v:int(v*al)))
    return c
PC=prof(); PT0=5.50; PHOLD=1.55; PX,PY=540,430
def frame(t):
    can=Image.new("RGBA",(W,H),(0,0,0,0))
    a=t-PT0
    if 0<=a<=PHOLD+0.3:
        g=spring(a/0.5); al=min(1,a/0.12); off=(1-g)*-160
        if a>PHOLD: q=(a-PHOLD)/0.3; off-=q*120; al*=1-q
        c=PC.copy(); c.putalpha(c.split()[3].point(lambda v:int(v*al)))
        sh=Image.new("RGBA",c.size,(0,0,0,0)); sh.putalpha(c.split()[3].point(lambda v:int(v*0.5))); sh=sh.filter(ImageFilter.GaussianBlur(16))
        px=int(PX-c.width/2); py=int(PY+off-c.height/2)
        can.alpha_composite(sh,(px,py+14)); can.alpha_composite(c,(px,py))
    fc=fark(t)
    if fc is not None:
        sh=Image.new("RGBA",fc.size,(0,0,0,0)); sh.putalpha(fc.split()[3].point(lambda v:int(v*0.5))); sh=sh.filter(ImageFilter.GaussianBlur(16))
        px=int(FCX-fc.width/2); py=int(FCY-fc.height/2)
        can.alpha_composite(sh,(px,py+14)); can.alpha_composite(fc,(px,py))
    for t0,e,x,y in ITEMS:
        a=t-t0; HOLD=1.75 if e=="🤖" else (3.0 if e=="✅" else HOLD0)
        if a<0 or a>HOLD+OUT: continue
        s=spring(a/IN); al=min(1,a/0.10)
        if a>HOLD: q=(a-HOLD)/OUT; s*=1-0.35*q; al*=1-q
        dy=-18*min(1,a/HOLD)+ (6*math.sin(a*7) if a>IN else 0)
        rot=(1 if x<540 else -1)*(-10*(1-min(1,a/IN)))
        c=B[e]; sz=max(2,int(c.width*s*(1.3 if e=="🤖" else 1))); c=c.resize((sz,sz),Image.LANCZOS).rotate(rot,expand=True,resample=Image.BICUBIC)
        c.putalpha(c.split()[3].point(lambda v:int(v*al)))
        sh=Image.new("RGBA",c.size,(0,0,0,0)); sh.putalpha(c.split()[3].point(lambda v:int(v*0.45))); sh=sh.filter(ImageFilter.GaussianBlur(12))
        px=int(x-c.width/2); py=int(y+dy-c.height/2)
        can.alpha_composite(sh,(px,py+10)); can.alpha_composite(c,(px,py))
    return can
if __name__=="__main__":
    a,b=int(sys.argv[1]),int(sys.argv[2])
    for n in range(a,min(b,int(DUR*FPS))): frame(n/FPS).save(f"fr/{n+1:04d}.png")
