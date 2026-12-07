"""Post 15 sahne 3: laptop ekranına Instagram profil görünümü (karakter sayfasındaki gözlüklü kızın görselleriyle) yerleştirir. Sahneyi yeniden üretmez."""
import sys, numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageFilter
B="/home/user/Diyetisyen-Web/dark-money/"
SRC=B+"images/post15/yazisiz/03.png"; OUT=B+"images/post15/yazisiz/03.png"
SHEET=Image.open(B+"karakter/karakter_sayfasi.png").convert("RGB")
FONT="/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"; FONTB="/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
PASTEL=[(250,226,205),(222,236,214),(214,226,243),(247,214,214),(255,241,196),(232,222,245),(213,238,236),(248,229,214),(236,240,205)]
# karakter sayfasından 9 kare (kutu: x0,y0,x1,y1): büyük portre, 6 ifade, 2 boy
BOX=[(0,5,335,455),(1045,30,1197,212),(1203,30,1362,212),(1365,30,1512,212),(1045,225,1197,412),(1203,225,1362,412),(1365,225,1512,412),(355,12,497,200),(900,12,1025,200)]
def tile(i,size=330):
    c=SHEET.crop(BOX[i]); w,h=c.size; s=max(w,h)
    bgc=PASTEL[i]; sq=Image.new("RGB",(s,s),(255,255,255)); sq.paste(c,((s-w)//2,(s-h)//2))
    ImageDraw.floodfill(sq,(1,1),bgc,thresh=40); ImageDraw.floodfill(sq,(s-2,1),bgc,thresh=40)
    ImageDraw.floodfill(sq,(1,s-2),bgc,thresh=40); ImageDraw.floodfill(sq,(s-2,s-2),bgc,thresh=40)
    return sq.resize((size,size),Image.LANCZOS)
def insta_glyph(size=44):
    S=size*4; m=Image.new("L",(S,S),0); d=ImageDraw.Draw(m); w=int(S*0.085)
    d.rounded_rectangle([w//2,w//2,S-w//2-1,S-w//2-1],radius=int(S*0.28),outline=255,width=w)
    c=S//2; r=int(S*0.215); d.ellipse([c-r,c-r,c+r,c+r],outline=255,width=w)
    rr=int(S*0.055); cx=int(S*0.72); cy=int(S*0.28); d.ellipse([cx-rr,cy-rr,cx+rr,cy+rr],fill=255)
    g=Image.new("RGB",(S,S)); px=g.load()
    stops=[(0.0,(254,218,117)),(0.35,(250,126,30)),(0.6,(214,41,118)),(1.0,(79,91,213))]
    for y in range(S):
        for x in range(S):
            t=min(1,max(0,(x*0.35+(S-y)*0.65)/S)); t=1-t
            for i in range(len(stops)-1):
                if stops[i][0]<=t<=stops[i+1][0]:
                    u=(t-stops[i][0])/(stops[i+1][0]-stops[i][0]); c1,c2=stops[i][1],stops[i+1][1]
                    px[x,y]=tuple(int(c1[k]+(c2[k]-c1[k])*u) for k in range(3)); break
    out=Image.new("RGBA",(S,S),(0,0,0,0)); out.paste(g,(0,0),m)
    return out.resize((size,size),Image.LANCZOS)
def ui(W=1000,H=1040):
    im=Image.new("RGB",(W,H),(255,255,255)); d=ImageDraw.Draw(im)
    f=lambda s,b=False: ImageFont.truetype(FONTB if b else FONT,s)
    # üst çubuk: Instagram logosu + arama
    d.line([(0,66),(W,66)],fill=(219,219,219),width=2)
    gl=insta_glyph(46); im.paste(gl,(34,10),gl)
    d.rounded_rectangle([W-330,14,W-34,54],radius=10,fill=(239,239,239)); d.text((W-306,19),"Ara",font=f(26),fill=(142,142,142))
    cw=768; x0=(W-cw)//2
    # profil resmi
    R=130; ay=88
    ring=Image.new("RGB",(R,R),(225,48,108)); rm=Image.new("L",(R,R),0); ImageDraw.Draw(rm).ellipse([0,0,R-1,R-1],fill=255); im.paste(ring,(x0,ay),rm)
    wm=Image.new("L",(R-8,R-8),0); ImageDraw.Draw(wm).ellipse([0,0,R-9,R-9],fill=255); im.paste(Image.new("RGB",(R-8,R-8),(255,255,255)),(x0+4,ay+4),wm)
    av=tile(0,R-16); m=Image.new("L",(R-16,R-16),0); ImageDraw.Draw(m).ellipse([0,0,R-17,R-17],fill=255); im.paste(av,(x0+8,ay+8),m)
    tx=x0+R+40
    d.text((tx,ay-6),"ilk.sayfam",font=f(30),fill=(25,25,25))
    d.rounded_rectangle([tx+190,ay-8,tx+190+190,ay+32],radius=9,fill=(239,239,239)); t="Profili düzenle"; tw=d.textlength(t,font=f(20,True)); d.text((tx+190+(190-tw)/2,ay+1),t,font=f(20,True),fill=(25,25,25))
    for k,(n,l) in enumerate([("9"," gönderi"),("100 B"," takipçi"),("64"," takip")]):
        x=tx+k*175; d.text((x,ay+44),n,font=f(26,True),fill=(25,25,25)); nw=d.textlength(n,font=f(26,True)); d.text((x+nw,ay+47),l,font=f(21),fill=(25,25,25))
    d.text((tx,ay+88),"Yüzsüz sayfa kuruyorum",font=f(22,True),fill=(25,25,25))
    # sekme
    ty=ay+R+16; d.line([(x0,ty),(x0+cw,ty)],fill=(219,219,219),width=2); d.line([(x0+cw//2-55,ty),(x0+cw//2+55,ty)],fill=(25,25,25),width=3)
    gx=x0+cw//2-12
    for a_ in range(3):
        for b_ in range(3): d.rectangle([gx+a_*9,ty+10+b_*9,gx+a_*9+6,ty+10+b_*9+6],fill=(25,25,25))
    # 3x3 ızgara
    g=6; ts=(cw-2*g)//3; y=ty+30
    for r in range(3):
        for c in range(3):
            im.paste(tile(r*3+c,ts),(x0+c*(ts+g),y+r*(ts+g)))
    return im
def coeffs(dst,srcsz):
    w,h=srcsz; src=[(0,0),(w,0),(w,h),(0,h)]
    A=[];Bv=[]
    for (x,y),(u,v) in zip(dst,src):
        A.append([x,y,1,0,0,0,-u*x,-u*y]); Bv.append(u)
        A.append([0,0,0,x,y,1,-v*x,-v*y]); Bv.append(v)
    return np.linalg.solve(np.array(A,float),np.array(Bv,float))
def main():
    base=Image.open(SRC).convert("RGB"); W,H=base.size
    Q=[(1027.5,1764.0),(1344.6,1752.0),(1264.5,2095.0),(951.6,2067.6)]
    # içe doğru 2 px küçült
    cx=sum(p[0] for p in Q)/4; cy=sum(p[1] for p in Q)/4
    Q=[(cx+(x-cx)*1.004,cy+(y-cy)*1.004) for x,y in Q]
    U=ui(); co=coeffs(Q,U.size)
    warped=U.transform((W,H),Image.PERSPECTIVE,tuple(co),Image.BICUBIC)
    mask=Image.new("L",(W*2,H*2),0); ImageDraw.Draw(mask).polygon([(x*2,y*2) for x,y in Q],fill=255)
    mask=mask.resize((W,H),Image.LANCZOS).filter(ImageFilter.GaussianBlur(0.8))
    out=Image.composite(warped,base,mask)
    # hafif ekran parlaması
    gl=Image.new("L",(W,H),0); ImageDraw.Draw(gl).polygon([(Q[0][0],Q[0][1]),(Q[0][0]+90,Q[0][1]),(Q[3][0]+50,Q[3][1]),(Q[3][0],Q[3][1])],fill=18)
    gl=Image.composite(gl,Image.new("L",(W,H),0),mask).filter(ImageFilter.GaussianBlur(14))
    out=Image.composite(Image.new("RGB",(W,H),(255,255,255)),out,gl)
    out.save(OUT); print("tamam")
if __name__=="__main__": main()
