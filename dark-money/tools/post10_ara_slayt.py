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
def box(d,x0,y0,x1,y1,fill): d.rounded_rectangle([x0,y0,x1,y1],radius=26,fill=fill)
def ctext(d,cx,y,t,s,fill=WHITE,stroke=True):
    x=cx-Y.width(t,s)/2
    if stroke: tx(d,x,y,t,s)
    tx2(d,x,y,t,s,fill)
BR=(84,46,26,255); GR=(54,66,40,255)
def frame(im):
    W,H=im.size; d=ImageDraw.Draw(im,"RGBA"); y0,y1=100,430
    d.rounded_rectangle([MX,y0,W-MX,y1],radius=34,fill=(46,24,12,215),outline=AMBER+(210,),width=4)
    return d,W,y0,y1
def check(d,cx,cy,r,col=(255,255,255),bg=AMBER):
    d.ellipse([cx-r,cy-r,cx+r,cy+r],fill=bg); w=max(6,int(r*0.22))
    d.line([(cx-r*0.45,cy+r*0.02),(cx-r*0.1,cy+r*0.38),(cx+r*0.5,cy-r*0.35)],fill=col,width=w,joint="curve")
def two_boxes(d,W,y0,y1,l,r,mid):
    by0,by1=y0+36,y1-36; bw=470
    bx0=MX+36; rx1=W-MX-36; rx0=rx1-bw
    box(d,bx0,by0,bx0+bw,by1,BR); box(d,rx0,by0,rx1,by1,GR)
    for (x0,(t,sub,icon),f) in ((bx0,l,BR),(rx0,r,GR)):
        cx=x0+bw/2; ctext(d,cx,by0+68,t,48); ctext(d,cx,by0+116,sub,32,CREAM,False)
        icon(d,cx,by1-52)
    my=(y0+y1)/2; mid_x=(bx0+bw+rx0)/2
    arrow(d,(bx0+bw+22,my),(rx0-22,my))
def ic_camera(d,cx,cy):
    d.rounded_rectangle([cx-48,cy-30,cx+48,cy+30],radius=10,outline=AMBER,width=7); d.ellipse([cx-18,cy-18,cx+18,cy+18],outline=AMBER,width=7)
    d.line([(cx-62,cy+40),(cx+62,cy-40)],fill=(214,64,48),width=8)
def ic_char(d,cx,cy):
    d.ellipse([cx-24,cy-40,cx+24,cy+8],fill=(236,138,52)); d.polygon([(cx-50,cy+44),(cx-28,cy+6),(cx+28,cy+6),(cx+50,cy+44)],fill=(96,140,70))
def scheme3(im):
    d,W,y0,y1=frame(im); two_boxes(d,W,y0,y1,("YÜZÜN","Paylaşmaya çekiniyorsun",ic_camera),("KARAKTERİN","Her gönderide aynı",ic_char),"arrow")
def scheme4(im):
    d,W,y0,y1=frame(im); by0,by1=y0+36,y1-36; x=MX+36; bw=236; gap=18
    def i_face(cx,cy): d.ellipse([cx-34,cy-34,cx+34,cy+34],outline=AMBER,width=7); d.ellipse([cx-14,cy-12,cx-6,cy-4],fill=AMBER); d.ellipse([cx+6,cy-12,cx+14,cy-4],fill=AMBER); d.arc([cx-18,cy-4,cx+18,cy+20],20,160,fill=AMBER,width=6)
    def i_col(cx,cy):
        for k,c in enumerate(((236,138,52),(214,64,48),(96,140,70))): d.ellipse([cx-60+k*42,cy-22,cx-60+k*42+44,cy+22],fill=c)
    def i_place(cx,cy): d.rectangle([cx-40,cy-8,cx+40,cy+34],outline=AMBER,width=7); d.polygon([(cx-52,cy-8),(cx,cy-46),(cx+52,cy-8)],outline=AMBER,fill=None); d.line([(cx-52,cy-8),(cx,cy-46),(cx+52,cy-8)],fill=AMBER,width=7)
    for t,ic in (("YÜZ",i_face),("RENK",i_col),("MEKÂN",i_place)):
        box(d,x,by0,x+bw,by1,BR); cx=x+bw/2; ctext(d,cx,by0+86,t,50); ic(cx,by1-62); x+=bw+gap
    my=(y0+y1)/2; rx1=W-MX-36; rx0=rx1-330
    arrow(d,(x+4,my),(rx0-24,my)); box(d,rx0,by0,rx1,by1,GR); cx=(rx0+rx1)/2; ctext(d,cx,by0+86,"HEP AYNI",50); check(d,cx,by1-62,34)
def scheme5(im):
    d,W,y0,y1=frame(im); my=y0+120; ph=100; labels=("YORUM","SORU","YENİ KONU"); pw=(380,340,480); gap=(W-2*MX-72-sum(pw))/2
    x=MX+36; xs=[]
    for t,w,f in zip(labels,pw,(BR,BR,GR)):
        box(d,x,my-ph/2,x+w,my+ph/2,f); ctext(d,x+w/2,my+19,t,50); xs.append((x,x+w)); x+=w+gap
    for i in range(2): arrow(d,(xs[i][1]+10,my),(xs[i+1][0]-10,my))
    by=y1-62; ax=(xs[2][0]+xs[2][1])/2; bx=(xs[0][0]+xs[0][1])/2
    d.line([(ax,my+ph/2+8),(ax,by),(bx,by)],fill=AMBER,width=7,joint="curve"); arrow(d,(bx,by),(bx,my+ph/2+12))
def scheme6(im):
    d,W,y0,y1=frame(im); cx=W/2; cy=y1-62; R=190; th=58
    box_=[cx-R,cy-R,cx+R,cy+R]
    d.arc(box_,180,243,fill=(236,138,52),width=th); d.arc(box_,243,297,fill=(96,170,80),width=th); d.arc(box_,297,360,fill=(214,84,48),width=th)
    import math; a=math.radians(272); d.line([(cx,cy),(cx+R*0.78*math.cos(a),cy+R*0.78*math.sin(a))],fill=CREAM,width=9); d.ellipse([cx-18,cy-18,cx+18,cy+18],fill=AMBER)
    tw=Y.width("SÜRDÜREBİLDİĞİN",40)+80; d.rounded_rectangle([cx-tw/2,y0+22,cx+tw/2,y0+88],radius=14,fill=(96,170,80)); 
    ctext(d,cx-24,y0+67,"SÜRDÜREBİLDİĞİN",40,WHITE,False); check(d,cx+tw/2-40,y0+55,20,(96,170,80),WHITE)
    for (t,sub,x) in (("ARADA SIRADA","unutulursun",MX+220),("AŞIRI","yorulursun",W-MX-190)):
        w=Y.width(t,40)+44; d.rounded_rectangle([x-w/2,y1-150,x+w/2,y1-86],radius=14,fill=(250,244,232)); ctext(d,x,y1-104,t,40,(50,28,14),False); ctext(d,x,y1-46,sub,34,CREAM,False)
def wrap(t,s,maxw):
    words=t.split(" "); lines=[]; cur=""
    for w in words:
        c=(cur+" "+w).strip()
        if Y.width(c,s)<=maxw or not cur: cur=c
        else: lines.append(cur); cur=w
    lines.append(cur); return lines
DATA={2:dict(scheme=scheme2,title="1. TEK SORUN SEÇ",text="Kime, nasıl yardım edeceksin?",ex=("Örnek:"," Para biriktirmeye başlamak.")),
 3:dict(scheme=scheme3,title="2. KARAKTERİN YÜZÜN OLSUN",text="Tek detay, imza kıyafet seç.",ex=("Örnek:"," Beyaz tutam, yeşil pelerin.")),
 4:dict(scheme=scheme4,title="3. DÜNYASINI SABİTLE",text="Aynı referans görseli kullan.",ex=("Örnek:"," Amber ışıklı bir kütüphane.")),
 5:dict(scheme=scheme5,title="4. İNSANLARI DİNLE",text="Sorulan sorular yeni konundur.",ex=("Örnek:"," “Nereden başlamalıyım?”")),
 6:dict(scheme=scheme6,title="5. DÜZENLİ PAYLAŞ",text="Sürdürebileceğin sıklığı seç.",ex=("Örnek:"," Haftanın belirlediğin günleri."))}
TS=150
def main(n):
    c=DATA[n]; im=Image.open(ROOT+f"yazisiz/sayfa{n}.jpg").convert("RGB"); W,H=im.size
    ts=TS; lines=wrap(c["title"],ts,W-2*MX); ul=max(8,int(ts*0.045))
    y=470; bases=[]
    for i,l in enumerate(lines): y+= ts if i==0 else int(ts*1.1); bases.append(y)
    uy=bases[-1]+int(ts*0.2)+10; ms=84; my=uy+ul+int(ms*1.3); es=70; ey=my+int(es*1.6)
    print(n,"başlık satır",len(lines),"| en geniş %",round(max(Y.width(l,ts) for l in lines)/W*100),"| örnek satırı alt y",ey,"(%",round(ey/H*100),")")
    items=[(l,MX,b,ts) for l,b in zip(lines,bases)]+[(c["text"],MX,my,ms),("".join(c["ex"]),MX,ey,es)]
    for t,x,yy,s in items: im=Y.halo(im,x+Y.width(t,s)/2,yy-s*0.35,Y.width(t,s)+s*1.0,s*1.6,0.5,s*0.9)
    c["scheme"](im); d=ImageDraw.Draw(im)
    for t,x,yy,s in items[:len(lines)]: put(d,x,yy,t,s)
    tw=max(Y.width(l,ts) for l in lines); sw=max(3,int(ts*Y.STROKE*0.5)); uw=tw*0.78
    d.rounded_rectangle([MX-sw,uy-sw,MX+uw+sw,uy+ul+sw],radius=ul,fill=(0,0,0)); d.rounded_rectangle([MX,uy,MX+uw,uy+ul],radius=ul//2,fill=AMBER)
    put(d,MX,my,c["text"],ms)
    lab,rest=c["ex"]; put(d,MX,ey,lab,es,AMBER); put(d,MX+Y.width(lab,es),ey,rest,es)
    im.save(ROOT+f"yazili/sayfa{n}.jpg",quality=92)

def icons(d,W,fy):
    """Alt sağda: beğen (kalp), yorum, paylaş (kâğıt uçak), kaydet (işaret, dolu amber)."""
    import math
    cy=fy-24; S=34; xs=[W-MX-3*170-S, W-MX-2*170-S, W-MX-170-S, W-MX-S]
    def outline_poly(pts,fill,ol=(0,0,0),w=7):
        d.polygon(pts,fill=fill,outline=ol,width=w) if fill else d.line(pts+[pts[0]],fill=ol,width=w)
    # kalp
    cx=xs[0]; r=S*0.55
    for col,k in (((0,0,0),1.28),(AMBER,1.0)):
        rr=r*k
        d.ellipse([cx-S*k*0.98,cy-S*k*0.88,cx-S*k*0.98+2*rr*1.0,cy-S*k*0.88+2*rr],fill=col)
        d.ellipse([cx+S*k*0.98-2*rr,cy-S*k*0.88,cx+S*k*0.98,cy-S*k*0.88+2*rr],fill=col)
        d.polygon([(cx-S*k*1.0,cy-S*k*0.12),(cx+S*k*1.0,cy-S*k*0.12),(cx,cy+S*k*1.0)],fill=col)
    # yorum balonu
    cx=xs[1]
    for col,k in (((0,0,0),1.22),(AMBER,1.0)):
        d.rounded_rectangle([cx-S*k*1.1,cy-S*k*0.9,cx+S*k*1.1,cy+S*k*0.65],radius=int(S*0.5*k),fill=col)
        d.polygon([(cx-S*k*0.5,cy+S*k*0.5),(cx-S*k*0.9,cy+S*k*1.15),(cx+S*k*0.05,cy+S*k*0.55)],fill=col)
    # paylaş (kağıt uçak)
    cx=xs[2]
    for col,k in (((0,0,0),1.25),(AMBER,1.0)):
        d.polygon([(cx-S*k*1.15,cy-S*k*0.2),(cx+S*k*1.15,cy-S*k*0.95),(cx+S*k*0.25,cy+S*k*1.0),(cx-S*k*0.1,cy+S*k*0.2)],fill=col)
    d.line([(cx-S*0.1,cy+S*0.2),(cx+S*1.15,cy-S*0.95)],fill=(60,30,10),width=5)
    # kaydet (işaret) — vurgulu
    cx=xs[3]
    for col,k in (((0,0,0),1.25),(AMBER,1.0)):
        d.polygon([(cx-S*k*0.8,cy-S*k*1.05),(cx+S*k*0.8,cy-S*k*1.05),(cx+S*k*0.8,cy+S*k*1.1),(cx,cy+S*k*0.45),(cx-S*k*0.8,cy+S*k*1.1)],fill=col)

def slide7():
    n=7; im=Image.open(ROOT+"yazisiz/sayfa7.jpg").convert("RGB"); W,H=im.size
    colw=930; ts=200
    while Y.width("YOL HARİTAN",ts)>1130: ts-=2
    d0=0; tb=300; ul=max(8,int(ts*0.045)); uy=tb+int(ts*0.2)+10
    items=["Tek sorun seç","Karakterin yüzün olsun","Dünyasını sabitle","İnsanları dinle","Düzenli paylaş"]
    ry=uy+ul+70; step=190; ph=146; rs=66
    by0=ry+4*step+ph+80; bh=350; fy=H-int(H*0.06)
    print("başlık punto",ts,"| satırlar bitiş y",ry+4*step+ph,"| kutu",by0,by0+bh,"| alt yazı y",fy,"/",H)
    for t,yy,s_ in (("YOL HARİTAN",tb,ts),):
        im=Y.halo(im,MX+Y.width(t,s_)/2,yy-s_*0.35,Y.width(t,s_)+s_*0.9,s_*1.5,0.5,s_*0.9)
    d=ImageDraw.Draw(im,"RGBA")
    put(d,MX,tb,"YOL HARİTAN",ts)
    sw=max(3,int(ts*Y.STROKE*0.5)); uw=Y.width("YOL HARİTAN",ts)*0.78
    d.rounded_rectangle([MX-sw,uy-sw,MX+uw+sw,uy+ul+sw],radius=ul,fill=(0,0,0)); d.rounded_rectangle([MX,uy,MX+uw,uy+ul],radius=ul//2,fill=AMBER)
    for i,t in enumerate(items):
        y=ry+i*step; d.rounded_rectangle([MX,y,MX+colw,y+ph],radius=70,fill=(58,32,18,235))
        check(d,MX+72,y+ph/2,44,(60,30,10),AMBER); put(d,MX+150,y+ph/2+rs*0.34,t,rs)
    d.rounded_rectangle([MX,by0,W-MX,by0+bh],radius=34,fill=(58,32,18,235),outline=AMBER+(255,),width=6)
    put(d,MX+50,by0+125,"Bugün bunu yap:",76); put(d,MX+50,by0+250,"Yardım edebileceğin bir sorunu yaz.",58)
    im=Y.halo(im,W/2,fy-30,Y.width("İlk yüzsüz sayfan için kaydet.",64)+120,130,0.5,60); d=ImageDraw.Draw(im)
    put(d,MX,fy,"İlk yüzsüz sayfan için kaydet.",64)
    icons(d,W,fy)
    # kutu ile alt satır arasına aşağı ok (amber, koyu kenarlıklı)
    ax=W/2; top=by0+bh+55; bot=fy-ts*0+(-100); 
    top=by0+bh+60; bot=fy-110; hw=70; lw=22
    for col,k in (((0,0,0),12),(AMBER,0)):
        d.line([(ax,top),(ax,bot-10)],fill=col,width=lw+k)
        d.polygon([(ax-hw-k,bot-hw*0.9-k*0.4),(ax+hw+k,bot-hw*0.9-k*0.4),(ax,bot+k)],fill=col)
    im.save(ROOT+"yazili/sayfa7.jpg",quality=92)

if __name__=="__main__":
    (slide7() if sys.argv[1]=='7' else main(int(sys.argv[1])))
