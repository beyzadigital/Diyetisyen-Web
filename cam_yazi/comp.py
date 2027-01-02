import sys,math,os,glob
import numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageFilter
IX="/usr/share/fonts/opentype/inter/Inter-ExtraBold.otf"
W,H=1080,1920
lines=["YÜZÜNÜ","GÖSTERMEDEN","İÇERİK ÜRET"]
sizes=[112,98,112]
ys=[306,398,478]
def fit(sz,t):
    f=ImageFont.truetype(IX,sz)
    while ImageDraw.Draw(Image.new("L",(5,5))).textlength(t,font=f)>960: sz-=4; f=ImageFont.truetype(IX,sz)
    return f
fonts=[fit(s,t) for s,t in zip(sizes,lines)]
# harf zamanları
T0=0.10; STEP=0.055
letters=[]; k=0
for li,t in enumerate(lines):
    d=ImageDraw.Draw(Image.new("L",(5,5))); tw=d.textlength(t,font=fonts[li]); x=(W-tw)/2
    for ch in t:
        w=d.textlength(ch,font=fonts[li])
        if ch!=" ": letters.append((ch,li,x,k)); k+=1
        x+=w
    k+=1
def layer(t):
    L=Image.new("RGBA",(W,H),(0,0,0,0)); d=ImageDraw.Draw(L)
    for ch,li,x,i in letters:
        a=t-(T0+i*STEP)
        if a<0: continue
        al=min(1,a/0.18); sc=1.15-0.15*min(1,a/0.2)
        out=0
        if t>3.0: out=min(1,(t-3.0)/0.4)
        al*=1-out
        y=ys[li]+(1-min(1,a/0.2))*20
        gl=Image.new("RGBA",(260,260),(0,0,0,0)); ImageDraw.Draw(gl).text((130,130),ch,font=fonts[li],fill=(255,255,255,int(255*0.93*al)),anchor="mm")
        if sc!=1: gl=gl.resize((int(260*sc),int(260*sc)),Image.LANCZOS)
        L.alpha_composite(gl,(int(x+d.textlength(ch,font=fonts[li])/2-gl.width/2),int(y-gl.height/2)))
    return L
n0,n1=int(sys.argv[1]),int(sys.argv[2])
for n in range(n0,n1):
    t=n/30.0
    base=Image.open(f"base/{n+1:05d}.png").convert("RGB")
    if t>3.5: base.save(f"o/{n+1:04d}.png"); continue
    m=Image.open(f"m/{n+1:04d}.png").convert("L").filter(ImageFilter.GaussianBlur(0.8))
    L=layer(t); a=np.asarray(L.split()[3],float)/255*(1-np.asarray(m,float)/255)
    sh=np.asarray(L.split()[3].filter(ImageFilter.GaussianBlur(10)),float)/255*0.35*(1-np.asarray(m,float)/255)
    b=np.asarray(base,float)*(1-sh[...,None])
    rgb=np.asarray(L.convert("RGB"),float)
    out=b*(1-a[...,None])+rgb*a[...,None]
    Image.fromarray(out.astype(np.uint8)).save(f"o/{n+1:04d}.png")
