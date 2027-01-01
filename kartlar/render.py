import math, sys, os
from PIL import Image, ImageDraw, ImageFilter
W,H=1080,1920
FPS=30
T0=15.40          # overlay başlangıcı (sn, ana video zamanı)
T1=38.90
CW,CH=950,434
R=38
CY=890            # kart merkezi: dudakların üstü (güvenli alan 280-1250)
cards=[("master",15.52),("ilk_gorsel",16.72),("ilk_video",17.32),("animasyon",18.38),("ikiz",19.50),
("sosyal",21.54),("meta",22.84),("yazilim",23.86),("youtube",25.06),("musteri",26.18),("dijital",27.34),
("marka",29.48),("film",30.78),("instagram",33.08),("satis",36.46)]
IN=0.50; OUT=0.38; MAXHOLD=3.5
def ease_spring(x):
    if x<=0: return 0.0
    if x>=1: return 1.0
    return 1-math.exp(-7.5*x)*math.cos(11*x)
def ease_in(x): return x*x*x
def build_card(name):
    im=Image.open(f"src/{name}.jpg").convert("RGB")
    w,h=im.size
    im=im.crop((10,6,w-28,h-6)); w,h=im.size
    s=max(CW/w,CH/h); im=im.resize((math.ceil(w*s),math.ceil(h*s)),Image.LANCZOS)
    l=(im.width-CW)//2; t=(im.height-CH)//2; im=im.crop((l,t,l+CW,t+CH))
    pad=10
    card=Image.new("RGBA",(CW+2*pad,CH+2*pad),(0,0,0,0))
    d=ImageDraw.Draw(card)
    d.rounded_rectangle((0,0,CW+2*pad-1,CH+2*pad-1),R+pad,fill=(42,24,14,235),outline=(255,193,94,255),width=4)
    mask=Image.new("L",(CW,CH),0); ImageDraw.Draw(mask).rounded_rectangle((0,0,CW-1,CH-1),R,fill=255)
    card.paste(im,(pad,pad),mask)
    return card
base={n:build_card(n) for n,_ in cards}
# zamanlama
sched=[]
for i,(n,t) in enumerate(cards):
    nxt=cards[i+1][1] if i+1<len(cards) else None
    hold_end=t+MAXHOLD if nxt is None else min(t+MAXHOLD+IN, nxt-0.10)
    if nxt is not None and nxt-t<MAXHOLD+IN: hold_end=nxt-0.08
    out_start=max(t+IN+0.3,hold_end-0.0)
    if nxt is None: out_start=T1+0.5
    sched.append((n,t,out_start))
POP={'satis'}
def dirvec(i):
    k=i%3
    return [(1,0),(-1,0),(0,1)][k]
def shadow_cache():
    pass
def frame(t):
    canvas=Image.new("RGBA",(W,H),(0,0,0,0))
    for i,(n,ts,te) in enumerate(sched):
        if t<ts or t>te+OUT: continue
        card=base[n]
        dx,dy=dirvec(i)
        if n in POP and t<ts+IN:
            p=ease_spring((t-ts)/IN); alpha=min(1,(t-ts)/0.10)
            ox=oy=0; sc=0.45+0.55*p; rot=-8*(1-p)+1.2*p
        elif t<ts+IN:
            p=ease_spring((t-ts)/IN); a=min(1,(t-ts)/0.12)
            off=1-p
            ox=dx*1150*off; oy=dy*900*off
            rot=(dx if dx else 1)*9*off+(-1.2 if i%2 else 1.2)*p
            sc=1.0; alpha=a
        elif t<=te:
            ox=oy=0; rot=(-1.2 if i%2 else 1.2); sc=1.0; alpha=1.0
            # hafif nefes
            sc=1.0+0.012*math.sin((t-ts)*2.2)
        else:
            q=(t-te)/OUT; e=ease_in(min(1,q))
            ox=0; oy=-300*e; rot=(-1.2 if i%2 else 1.2)*(1-e)+(-3 if i%2 else 3)*e; sc=1-0.06*e; alpha=1-min(1,q*1.05)
        c=card
        if sc!=1.0: c=c.resize((int(c.width*sc),int(c.height*sc)),Image.BICUBIC)
        c=c.rotate(rot,resample=Image.BICUBIC,expand=True)
        if alpha<1:
            a_=c.split()[3].point(lambda v:int(v*alpha)); c.putalpha(a_)
        # gölge
        sh=Image.new("RGBA",c.size,(0,0,0,0)); sh.putalpha(c.split()[3].point(lambda v:int(v*0.45)))
        sh=sh.filter(ImageFilter.GaussianBlur(18))
        x=int(W/2-c.width/2+ox); y=int(CY-c.height/2+oy)
        canvas.alpha_composite(sh,(x+0,y+16)) if 0<=x and x+sh.width<=W and y>=0 else canvas.paste(sh,(x,y+16),sh)
        canvas.alpha_composite(c,(x,y)) if 0<=x and x+c.width<=W and y>=0 and y+c.height<=H else canvas.paste(c,(x,y),c)
    return canvas
if __name__=="__main__":
    a,b=int(sys.argv[1]),int(sys.argv[2])
    total=int((T1-T0)*FPS)
    for n in range(a,min(b,total)):
        t=T0+n/FPS
        frame(t).save(f"fr/{n+1:04d}.png")
