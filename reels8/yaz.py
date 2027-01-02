import sys
from PIL import Image, ImageDraw, ImageFont, ImageFilter
src,out=sys.argv[1],sys.argv[2]
lines=["İŞİNİ SOSYAL","MEDYADA YAPAY","ZEKÂYLA BÜYÜTMEK","İSTER MİSİN?"]
W,H=1080,1920
im=Image.open(src).convert("RGB").resize((W,H),Image.LANCZOS)
f=lambda s:ImageFont.truetype("/home/user/Diyetisyen-Web/reels/fonts/Oswald.ttf",s)
try: 
    fo=f(10); fo.set_variation_by_name("Bold")
except Exception: pass
size=112
def mk(s):
    x=f(s)
    try:x.set_variation_by_name("Bold")
    except Exception:pass
    return x
while True:
    fn=mk(size)
    if max(fn.getlength(l) for l in lines)<=940: break
    size-=2
lh=int(size*1.1)
top=120
tot=lh*len(lines)
print(size,top,top+tot)
# gölge katmanı
sh=Image.new("RGBA",(W,H),(0,0,0,0));sd=ImageDraw.Draw(sh)
txt=Image.new("RGBA",(W,H),(0,0,0,0));td=ImageDraw.Draw(txt)
mask=Image.new("L",(W,H),0);md=ImageDraw.Draw(mask)
y=top
for l in lines:
    x=(W-fn.getlength(l))/2
    sd.text((x,y+6),l,font=fn,fill=(0,0,0,200),stroke_width=8,stroke_fill=(0,0,0,200))
    td.text((x,y),l,font=fn,fill=(0,0,0,255),stroke_width=7,stroke_fill=(0,0,0,255))
    md.text((x,y),l,font=fn,fill=255)
    y+=lh
sh=sh.filter(ImageFilter.GaussianBlur(10))
im=Image.alpha_composite(im.convert("RGBA"),sh)
im=Image.alpha_composite(im,txt)
# sarı degrade (açık krem -> altın)
grad=Image.new("RGB",(W,H));gd=ImageDraw.Draw(grad)
for yy in range(H):
    t=min(max((yy-top)/tot,0),1)
    c=tuple(int(a+(b-a)*t) for a,b in zip((255,246,190),(250,190,40)))
    gd.line([(0,yy),(W,yy)],fill=c)
im=im.convert("RGB");im.paste(grad,(0,0),mask)
im.save(out)
