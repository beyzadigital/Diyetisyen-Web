import math, sys
from PIL import Image, ImageDraw, ImageFilter
W,H=1080,1920; FPS=30
T0=38.95; T1=45.75
CX,CY=540,770
RX,RY=290,50
BASEW=320; MAXH=300; R=34; PAD=8
ROT_START=39.0; ROT_END=45.55
CROPS={1:(18,20,935,1015),2:(10,0,935,845),3:(16,14,948,815),4:(14,10,821,560),5:(34,38,930,452),6:(24,44,928,1212),7:(14,14,898,848),8:(14,0,915,1230),9:(20,30,870,1430),10:(15,15,880,1100)}
ORDER=[1,8,7,3,9,5,2,10,6,4]
N=len(ORDER)
STEP=(ROT_END-ROT_START)/N
def card(k):
    im=Image.open(f"src/k{k}.jpg").convert("RGB").crop(CROPS[k])
    w,h=im.size; asp=w/h
    mh=390 if asp<0.9 else MAXH
    cw=min(BASEW,round(mh*asp)); ch=round(cw/asp)
    im=im.resize((cw,ch),Image.LANCZOS).filter(ImageFilter.GaussianBlur(1.6 if k==10 else 0.0))
    c=Image.new("RGBA",(cw+2*PAD,ch+2*PAD),(0,0,0,0))
    d=ImageDraw.Draw(c); d.rounded_rectangle((0,0,c.width-1,c.height-1),R+PAD,fill=(42,24,14,240),outline=(255,193,94,255),width=4)
    m=Image.new("L",(cw,ch),0); ImageDraw.Draw(m).rounded_rectangle((0,0,cw-1,ch-1),R,fill=255)
    c.paste(im,(PAD,PAD),m); return c
cards={k:card(k) for k in ORDER}
def spring(x):
    if x<=0: return 0.0
    if x>=1: return 1.0
    return 1-math.exp(-7*x)*math.cos(10*x)
def frame(t):
    can=Image.new("RGBA",(W,H),(0,0,0,0))
    IN=0.55; OUT=0.35
    if t<T0 or t>T1: return can
    u_=max(0.0,(t-ROT_START)/STEP); i_=min(int(u_),N-1); f_=u_-i_
    e_=0.0
    if i_<N-1 and f_>0.55:
        x_=(f_-0.55)/0.45; e_=x_*x_*(3-2*x_)
    ang=(i_+e_)*2*math.pi/N
    if t-T0<IN: g=spring((t-T0)/IN); spin=(1-g)*math.pi*0.9
    else: g=1.0; spin=0
    if t>ROT_END+0.0:
        q=min(1,(t-(T1-OUT))/OUT) if t>T1-OUT else 0
        g=g*(1-q*q*q)
    if g<=0.001: return can
    items=[]
    for idx,k in enumerate(ORDER):
        phi=math.pi/2+ang+spin+idx*2*math.pi/N   # k=1 başta önde
        d=math.sin(phi)                           # 1 = önde
        x=CX+RX*math.cos(phi)*g; y=CY+RY*d*g+ (1-g)*0
        u=(d+1)/2
        s=(0.42+0.58*u**1.6)*max(g,0.05)
        items.append((d,k,x,y,s,u))
    items.sort()
    for d,k,x,y,s,u in items:
        c=cards[k]
        c=c.resize((max(2,int(c.width*s)),max(2,int(c.height*s))),Image.LANCZOS)
        alpha=(0.5+0.5*u)*min(1,g*1.4)
        if u<0.85: c=c.filter(ImageFilter.GaussianBlur(1.6*(1-u)))
        a=c.split()[3].point(lambda v:int(v*alpha)); c.putalpha(a)
        sh=Image.new("RGBA",c.size,(0,0,0,0)); sh.putalpha(c.split()[3].point(lambda v:int(v*0.5))); sh=sh.filter(ImageFilter.GaussianBlur(16))
        px=int(x-c.width/2); py=int(y-c.height/2)
        can.alpha_composite(sh,(max(0,px),max(0,py+14))) if 0<=px and px+sh.width<=W else can.paste(sh,(px,py+14),sh)
        can.alpha_composite(c,(px,py)) if 0<=px and px+c.width<=W and py>=0 and py+c.height<=H else can.paste(c,(px,py),c)
    return can
if __name__=="__main__":
    a,b=int(sys.argv[1]),int(sys.argv[2]); total=int((T1-T0)*FPS)+1
    for n in range(a,min(b,total)):
        frame(T0+n/FPS).save(f"fr/{n+1:04d}.png")
