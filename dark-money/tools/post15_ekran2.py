"""Post 15 sahne 2: laptop ekranına Instagram'da paylaşılmış gönderi (gözlüklü kızın görseli). Sahneyi yeniden üretmez."""
import numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageFilter
import post15_ekran as E
SRC="/tmp/02_yedek.png"; OUT="/home/user/Diyetisyen-Web/dark-money/images/post15/yazisiz/02.png"
f=lambda s,b=False: ImageFont.truetype(E.FONTB if b else E.FONT,s)
def heart(d,x,y,s,col):
    r=s*0.27; d.ellipse([x,y,x+2*r,y+2*r],fill=col); d.ellipse([x+s*0.46,y,x+s*0.46+2*r,y+2*r],fill=col)
    d.polygon([(x+0.02*s,y+r*1.25),(x+s*0.46+2*r-0.02*s,y+r*1.25),(x+s*0.5,y+s*0.98)],fill=col)
def ui(W=1000,H=1070):
    im=Image.new("RGB",(W,H),(255,255,255)); d=ImageDraw.Draw(im)
    d.line([(0,66),(W,66)],fill=(219,219,219),width=2)
    gl=E.insta_glyph(46); im.paste(gl,(34,10),gl)
    d.rounded_rectangle([W-330,14,W-34,54],radius=10,fill=(239,239,239)); d.text((W-306,19),"Ara",font=f(26),fill=(142,142,142))
    cw=640; x0=(W-cw)//2; y=88
    # gönderi başlığı
    R=70; ring=Image.new("RGB",(R,R),(225,48,108)); rm=Image.new("L",(R,R),0); ImageDraw.Draw(rm).ellipse([0,0,R-1,R-1],fill=255); im.paste(ring,(x0,y),rm)
    wm=Image.new("L",(R-6,R-6),0); ImageDraw.Draw(wm).ellipse([0,0,R-7,R-7],fill=255); im.paste(Image.new("RGB",(R-6,R-6),(255,255,255)),(x0+3,y+3),wm)
    av=E.tile(0,R-12); m=Image.new("L",(R-12,R-12),0); ImageDraw.Draw(m).ellipse([0,0,R-13,R-13],fill=255); im.paste(av,(x0+6,y+6),m)
    d.text((x0+R+18,y+8),"ilk.sayfam",font=f(28,True),fill=(25,25,25)); d.text((x0+R+18,y+40),"Şimdi",font=f(20),fill=(120,120,120))
    for k in range(3): d.ellipse([x0+cw-44+k*14,y+30,x0+cw-38+k*14,y+36],fill=(40,40,40))
    # görsel
    iy=y+R+14; s=cw; img=E.tile(1,s); im.paste(img,(x0,iy))
    # ikonlar
    ky=iy+s+16; heart(d,x0,ky,44,(237,73,86))
    d.ellipse([x0+66,ky,x0+110,ky+42],outline=(25,25,25),width=4); d.polygon([(x0+72,ky+34),(x0+68,ky+50),(x0+86,ky+40)],fill=(25,25,25))
    d.polygon([(x0+134,ky+4),(x0+184,ky+22),(x0+134,ky+40),(x0+146,ky+22)],outline=(25,25,25),fill=None,width=4)
    d.polygon([(x0+cw-34,ky+2),(x0+cw,ky+2),(x0+cw,ky+44),(x0+cw-17,ky+30),(x0+cw-34,ky+44)],outline=(25,25,25),width=4)
    d.text((x0,ky+62),"128 beğenme",font=f(26,True),fill=(25,25,25))
    d.text((x0,ky+98),"ilk.sayfam",font=f(24,True),fill=(25,25,25)); d.rounded_rectangle([x0+130,ky+106,x0+cw-60,ky+118],radius=6,fill=(224,224,224))
    d.rounded_rectangle([x0,ky+132,x0+cw-200,ky+144],radius=6,fill=(224,224,224))
    return im
def main():
    base=Image.open(SRC).convert("RGB"); W,H=base.size
    Q=[(724.0,1549.0),(1045.0,1552.5),(974.0,1905.0),(667.5,1896.0)]
    U=ui(); co=E.coeffs(Q,U.size)
    warped=U.transform((W,H),Image.PERSPECTIVE,tuple(co),Image.BICUBIC)
    mask=Image.new("L",(W*2,H*2),0); ImageDraw.Draw(mask).polygon([(x*2,y*2) for x,y in Q],fill=255)
    mask=mask.resize((W,H),Image.LANCZOS).filter(ImageFilter.GaussianBlur(0.8))
    # elin ekranın önünde kalan kısmını (ten rengi pikseller) koru
    a=np.asarray(base).astype(int); skin=((a[...,0]-a[...,1]>28)&(a[...,0]-a[...,2]>55)&(a[...,0]>150)).astype("uint8")*255
    sk=Image.fromarray(skin).filter(ImageFilter.MaxFilter(3)).filter(ImageFilter.GaussianBlur(1.0))
    mk=np.minimum(np.asarray(mask).astype(float),255-np.asarray(sk).astype(float))
    out=Image.composite(warped,base,Image.fromarray(mk.astype("uint8"))); out.save(OUT); print("tamam")
if __name__=="__main__": main()
