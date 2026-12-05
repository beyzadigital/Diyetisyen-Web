"""Kapak: python3 cover.py sahne.png cikti.png 'SATIR1' 'SATIR2' [alt|ust]"""
import sys
from PIL import Image, ImageDraw, ImageFont, ImageFilter
SRC, OUT, L1, L2 = sys.argv[1:5]; POS = sys.argv[5] if len(sys.argv) > 5 else "alt"
W, H = 1080, 1920; MAXW = 1000
FONT = "fonts/Baloo2.ttf"
C1 = (255, 138, 31); C2 = (255, 214, 140); STROKE = (0, 0, 0)
im = Image.open(SRC).convert("RGB"); sc = max(W/im.width, H/im.height)
im = im.resize((int(im.width*sc), int(im.height*sc)), Image.LANCZOS)
im = im.crop(((im.width-W)//2, (im.height-H)//2, (im.width-W)//2+W, (im.height-H)//2+H)).convert("RGBA")
def fit(text, maxw):
    s = 200
    while s > 20:
        f = ImageFont.truetype(FONT, s); f.set_variation_by_axes([800])
        if f.getlength(text) <= maxw: return f
        s -= 2
f2 = fit(L2, MAXW); f1 = fit(L1, MAXW)
if f1.size > f2.size*0.62:
    f1 = ImageFont.truetype(FONT, int(f2.size*0.62)); f1.set_variation_by_axes([800])
g1, g2 = int(f1.size*1.05), int(f2.size*1.05); total = g1 + g2
y0 = 1440 if POS == "alt" else 250
if POS == "alt":   # alt kisimda okunurluk icin yumusak koyu gecis
    gr = Image.new("RGBA", (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(gr)
    for y in range(1250, H):
        d.line([(0, y), (W, y)], fill=(8, 4, 2, int(200*min(1, (y-1250)/260))))
    im = Image.alpha_composite(im, gr)
sh = Image.new("RGBA", (W, H), (0, 0, 0, 0)); tx = Image.new("RGBA", (W, H), (0, 0, 0, 0))
ds, dt = ImageDraw.Draw(sh), ImageDraw.Draw(tx)
for text, f, col, y in ((L1, f1, C1, y0), (L2, f2, C2, y0+g1)):
    x = (W - dt.textlength(text, font=f))/2
    ds.text((x+4, y+8), text, font=f, fill=(0, 0, 0, 200), stroke_width=10, stroke_fill=(0, 0, 0, 200))
    dt.text((x, y), text, font=f, fill=col, stroke_width=10, stroke_fill=STROKE)
im = Image.alpha_composite(im, sh.filter(ImageFilter.GaussianBlur(7)))
Image.alpha_composite(im, tx).convert("RGB").save(OUT)
print(f1.size, f2.size)
