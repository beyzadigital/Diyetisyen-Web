import math, sys
from PIL import Image, ImageDraw, ImageFont, ImageFilter
W,H=1080,1920; FPS=24; DUR=15.25
# (başlangıç sn, emoji, x, y)
ITEMS=[(0.40,"🌐",180,1010),(0.92,"📈",900,1010),(1.50,"🙂",200,420),(3.60,"🤖",880,420),
       (5.58,"📄",180,1010),(6.66,"🧠",900,1010),(8.62,"🎉",200,420),(11.10,"🎥",880,420),
       (11.70,"⭐",180,1010),(13.50,"💡",900,1010),(14.56,"✅",200,420)]
HOLD=1.15; IN=0.42; OUT=0.25; D=190
font=ImageFont.truetype("/usr/share/fonts/truetype/noto/NotoColorEmoji.ttf",109)
def emo(e):
    im=Image.new("RGBA",(136,128),(0,0,0,0)); ImageDraw.Draw(im).text((0,0),e,font=font,embedded_color=True)
    return im.crop(im.getbbox()).resize((128,128),Image.LANCZOS)
def badge(e):
    c=Image.new("RGBA",(D+16,D+16),(0,0,0,0)); d=ImageDraw.Draw(c)
    d.ellipse((8,8,D+8,D+8),fill=(42,24,14,225),outline=(255,193,94,255),width=5)
    g=emo(e); c.alpha_composite(g,((c.width-g.width)//2,(c.height-g.height)//2)); return c
B={e:badge(e) for _,e,_,_ in ITEMS}
def spring(x):
    if x<=0: return 0.0
    if x>=1: return 1.0
    return 1-math.exp(-6.5*x)*math.cos(11*x)
def frame(t):
    can=Image.new("RGBA",(W,H),(0,0,0,0))
    for t0,e,x,y in ITEMS:
        a=t-t0
        if a<0 or a>HOLD+OUT: continue
        s=spring(a/IN); al=min(1,a/0.10)
        if a>HOLD: q=(a-HOLD)/OUT; s*=1-0.35*q; al*=1-q
        dy=-18*min(1,a/HOLD)+ (6*math.sin(a*7) if a>IN else 0)
        rot=(1 if x<540 else -1)*(-10*(1-min(1,a/IN)))
        c=B[e]; sz=max(2,int(c.width*s)); c=c.resize((sz,sz),Image.LANCZOS).rotate(rot,expand=True,resample=Image.BICUBIC)
        c.putalpha(c.split()[3].point(lambda v:int(v*al)))
        sh=Image.new("RGBA",c.size,(0,0,0,0)); sh.putalpha(c.split()[3].point(lambda v:int(v*0.45))); sh=sh.filter(ImageFilter.GaussianBlur(12))
        px=int(x-c.width/2); py=int(y+dy-c.height/2)
        can.alpha_composite(sh,(px,py+10)); can.alpha_composite(c,(px,py))
    return can
if __name__=="__main__":
    a,b=int(sys.argv[1]),int(sys.argv[2])
    for n in range(a,min(b,int(DUR*FPS))): frame(n/FPS).save(f"fr/{n+1:04d}.png")
