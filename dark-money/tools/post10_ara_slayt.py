"""Gönderi 10 ara slaytları (tek panel): üstte amber çerçeveli şema kutusu, büyük numaralı başlık + amber alt çizgi,
kısa metin, 'Örnek:' satırı. Stil: Baloo 2, beyaz harf, siyah çerçeve, yumuşak hale.
Kullanım: YAZI_BOSLUK=1.5 python3 -I post10_ara_slayt.py <slayt_no>  (yazisiz/sayfaN.jpg -> yazili/sayfaN.jpg)"""
import sys
sys.path.insert(0,"/home/user/Diyetisyen-Web/dark-money/tools")
from PIL import Image, ImageDraw
import yazi_ekle as Y
ROOT="/home/user/Diyetisyen-Web/dark-money/images/post10/"
AMBER=(255,176,48); WHITE=(255,255,255); CREAM=(246,226,196)
MX=125
def tx(d,x,y,t,s,fill=WHITE,stroke=True,anchor="ls"):
    sw=max(2,int(s*Y.STROKE)) if stroke else 0
    for ch in t:
        f=Y.pick(s,ch)
        if stroke: d.text((x,y),ch,font=f,fill=(0,0,0),stroke_width=sw,stroke_fill=(0,0,0),anchor=anchor)
        x+=d.textlength(ch,font=f)*(Y.SPACE if ch==" " else 1)
def tx2(d,x,y,t,s,fill=WHITE,anchor="ls"):
    for ch in t:
        f=Y.pick(s,ch); d.text((x,y),ch,font=f,fill=fill,anchor=anchor); x+=d.textlength(ch,font=f)*(Y.SPACE if ch==" " else 1)
def put(d,x,y,t,s,fill=WHITE):
    tx(d,x,y,t,s); tx2(d,x,y,t,s,fill)
def arrow(d,p,q,col=AMBER,w=7):
    import math
    d.line([p,q],fill=col,width=w); a=math.atan2(q[1]-p[1],q[0]-p[0]); L=22
    for da in (2.6,-2.6): d.line([q,(q[0]+L*math.cos(a+da),q[1]+L*math.sin(a+da))],fill=col,width=w)
def funnel(d,cx,cy,s):
    d.polygon([(cx-s,cy-s*0.8),(cx+s,cy-s*0.8),(cx+s*0.25,cy+s*0.1),(cx+s*0.25,cy+s*0.95),(cx-s*0.25,cy+s*0.75),(cx-s*0.25,cy+s*0.1)],fill=(236,138,52))
def target(d,cx,cy,r):
    d.ellipse([cx-r,cy-r,cx+r,cy+r],outline=AMBER,width=8); d.ellipse([cx-r*0.3,cy-r*0.3,cx+r*0.3,cy+r*0.3],fill=AMBER)
    arrow(d,(cx-r*1.9,cy),(cx-r*0.35,cy))
def scheme2(im):
    W,H=im.size; d=ImageDraw.Draw(im,"RGBA"); y0,y1=100,430
    d.rounded_rectangle([MX,y0,W-MX,y1],radius=34,fill=(46,24,12,215),outline=AMBER+(210,),width=4)
    bx0,bx1=MX+36,MX+470; by0,by1=y0+36,y1-36
    d.rounded_rectangle([bx0,by0,bx1,by1],radius=26,fill=(84,46,26,255))
    cx=(bx0+bx1)/2; tx(d,cx-Y.width("10 FİKİR",52)/2,by0+68,"10 FİKİR",52); tx2(d,cx-Y.width("10 FİKİR",52)/2,by0+68,"10 FİKİR",52)
    s2=36; w=Y.width("Kafan dağınık",s2); tx2(d,cx-w/2,by0+118,"Kafan dağınık",s2,CREAM)
    for (a,b) in (((cx-80,by1-40),(cx-35,by1-78)),((cx-20,by1-82),(cx+25,by1-45)),((cx+45,by1-45),(cx+95,by1-82)),((cx-70,by1-95),(cx-100,by1-60)),((cx+30,by1-100),(cx+85,by1-60))):
        arrow(d,a,b,AMBER,6)
    rx1,rx0=W-MX-36,W-MX-36-430
    d.rounded_rectangle([rx0,by0,rx1,by1],radius=26,fill=(54,66,40,255))
    cx2=(rx0+rx1)/2; w=Y.width("TEK KONU",52); tx(d,cx2-w/2,by0+68,"TEK KONU",52); tx2(d,cx2-w/2,by0+68,"TEK KONU",52)
    w=Y.width("Odağın net",36); tx2(d,cx2-w/2,by0+118,"Odağın net",36,CREAM)
    target(d,cx2+40,by1-52,38)
    mid=(bx1+rx0)/2
    arrow(d,(bx1+22,(y0+y1)/2),(mid-80,(y0+y1)/2)); funnel(d,mid,(y0+y1)/2,40); arrow(d,(mid+70,(y0+y1)/2),(rx0-22,(y0+y1)/2))
DATA={2:dict(scheme=scheme2,title="1. TEK SORUN SEÇ",text="Kime, nasıl yardım edeceksin?",ex=("Örnek:"," Para biriktirmeye başlamak."))}
def main(n):
    c=DATA[n]; im=Image.open(ROOT+f"yazisiz/sayfa{n}.jpg").convert("RGB"); W,H=im.size
    ts=200
    while Y.width(c["title"],ts)>W-2*MX: ts-=2
    # yazı alanı: şema altı → karakter üstü
    ty=int(H*0.255)+ts; ul=max(8,int(ts*0.045)); ux=MX
    uy=ty+int(ts*0.2)+10
    ms=84; my=uy+ul+int(ms*1.45)
    es=70; ey=my+int(es*1.75)
    print("başlık punto",ts,"| başlık genişliği %",round(Y.width(c['title'],ts)/W*100),"| örnek satırı alt y",ey,"/",H,"(%",round(ey/H*100),")")
    for t,x,y,s in ((c["title"],MX,ty,ts),(c["text"],MX,my,ms),("".join(c["ex"]),MX,ey,es)):
        im=Y.halo(im,x+Y.width(t,s)/2,y-s*0.35,Y.width(t,s)+s*1.0,s*1.6,0.5,s*0.9)
    c["scheme"](im); d=ImageDraw.Draw(im)
    put(d,MX,ty,c["title"],ts)
    tw=Y.width(c["title"],ts); sw=max(3,int(ts*Y.STROKE*0.5))
    d.rounded_rectangle([MX-sw,uy-sw,MX+tw*0.78+sw,uy+ul+sw],radius=ul,fill=(0,0,0)); d.rounded_rectangle([MX,uy,MX+tw*0.78,uy+ul],radius=ul//2,fill=AMBER)
    put(d,MX,my,c["text"],ms)
    lab,rest=c["ex"]; put(d,MX,ey,lab,es,AMBER); put(d,MX+Y.width(lab,es),ey,rest,es)
    im.save(ROOT+f"yazili/sayfa{n}.jpg",quality=92)
if __name__=="__main__": main(int(sys.argv[1]))
