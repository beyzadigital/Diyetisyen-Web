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
def ui(W=1000,H=1060):
    im=Image.new("RGB",(W,H),(255,255,255)); d=ImageDraw.Draw(im)
    f=lambda s,b=False: ImageFont.truetype(FONTB if b else FONT,s)
    cw=720; x0=(W-cw)//2
    d.text((x0,22),"ilk.sayfam",font=f(34,True),fill=(25,25,25))
    for k in range(3): d.rectangle([x0+cw-46,28+k*11,x0+cw,31+k*11],fill=(40,40,40))
    # profil resmi (halka)
    R=150
    ring=Image.new("RGB",(R,R),(225,48,108)); rm=Image.new("L",(R,R),0); ImageDraw.Draw(rm).ellipse([0,0,R-1,R-1],fill=255)
    im.paste(ring,(x0,80),rm)
    wm=Image.new("L",(R-8,R-8),0); ImageDraw.Draw(wm).ellipse([0,0,R-9,R-9],fill=255); im.paste(Image.new("RGB",(R-8,R-8),(255,255,255)),(x0+4,84),wm)
    av=tile(0,R-16); m=Image.new("L",(R-16,R-16),0); ImageDraw.Draw(m).ellipse([0,0,R-17,R-17],fill=255); im.paste(av,(x0+8,88),m)
    for k,(n,l) in enumerate([("9","gönderi"),("128","takipçi"),("64","takip")]):
        x=x0+195+k*170; d.text((x,92),n,font=f(34,True),fill=(25,25,25)); d.text((x,134),l,font=f(22),fill=(25,25,25))
    d.text((x0+195,176),"Yüzsüz sayfa kuruyorum",font=f(24,True),fill=(25,25,25))
    d.rounded_rectangle([x0,248,x0+cw,296],radius=10,fill=(239,239,239))
    t="Profili düzenle"; tw=d.textlength(t,font=f(26,True)); d.text((x0+(cw-tw)/2,257),t,font=f(26,True),fill=(25,25,25))
    d.line([(x0,316),(x0+cw,316)],fill=(219,219,219),width=2); d.line([(x0,316),(x0+cw//2,316)],fill=(25,25,25),width=3)
    gx=x0+cw//4-12
    for a_ in range(3):
        for b_ in range(3): d.rectangle([gx+a_*10,292+b_*10-6+4,gx+a_*10+7,292+b_*10+1+4],fill=(25,25,25)) if False else None
    g=6; ts=(cw-2*g)//3; y=332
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
    Q=[(1042.5,1756.5),(1346.0,1751.5),(1266.5,2094.0),(945.0,2066.0)]
    # içe doğru 2 px küçült
    cx=sum(p[0] for p in Q)/4; cy=sum(p[1] for p in Q)/4
    Q=[(cx+(x-cx)*0.992,cy+(y-cy)*0.992) for x,y in Q]
    U=ui(); co=coeffs(Q,U.size)
    warped=U.transform((W,H),Image.PERSPECTIVE,tuple(co),Image.BICUBIC)
    mask=Image.new("L",(W*2,H*2),0); ImageDraw.Draw(mask).polygon([(x*2,y*2) for x,y in Q],fill=255)
    mask=mask.resize((W,H),Image.LANCZOS).filter(ImageFilter.GaussianBlur(0.8))
    out=Image.composite(warped,base,mask)
    # hafif ekran parlaması
    gl=Image.new("L",(W,H),0); ImageDraw.Draw(gl).polygon([(Q[0][0],Q[0][1]),(Q[0][0]+110,Q[0][1]),(Q[3][0]+60,Q[3][1]),(Q[3][0],Q[3][1])],fill=26)
    gl=Image.composite(gl,Image.new("L",(W,H),0),mask).filter(ImageFilter.GaussianBlur(14))
    out=Image.composite(Image.new("RGB",(W,H),(255,255,255)),out,gl)
    out.save(OUT); print("tamam")
if __name__=="__main__": main()
