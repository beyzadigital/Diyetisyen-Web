"""Kapak (referans stil): ust-orta, satirlara bolunmus hook, son satir en buyuk.
Kullanim: python3 cover.py sahne.png cikti.png "KUCUK SATIR 1" "KUCUK SATIR 2" "BUYUK SATIR"
Gorsel asagi kaydirilir, ustte yazi icin yer acilir (profil 3:4 kirpmasi icin yazi y 240-1680 icinde)."""
import sys
from PIL import Image, ImageDraw, ImageFont, ImageFilter
SRC, OUT, A, B, BIG = sys.argv[1:6]
import os
GRAD_A = int(os.environ.get('COVER_GRAD', 190)); GRAD_L = int(os.environ.get('COVER_GRAD_LEN', 760)); STK = int(os.environ.get('COVER_STROKE', 10))
W, H = 1080, 1920; SHIFT = int(sys.argv[6]) if len(sys.argv) > 6 else 300   # 6. arguman: gorsel kaydirma (sahne ustu bossa 0)
FONT = "fonts/Oswald.ttf"
PALE = (255, 214, 140);  # 'ISE BASLADI' satiri: acik amber
CREAM = (255, 242, 216); GOLD_TOP = (255, 167, 38); GOLD_BOT = (245, 112, 8)   # parlak turuncu-amber degrade
def font(size):
    f = ImageFont.truetype(FONT, size); f.set_variation_by_axes([700]); return f
# arka plan: gorsel asagi kayar, ust kisim ayni renklerle uzatilir
im = Image.open(SRC).convert("RGB"); sc = W / im.width
im = im.resize((W, int(im.height * sc)), Image.LANCZOS)
canvas = Image.new("RGB", (W, H)); canvas.paste(im, (0, SHIFT))
if SHIFT > 0:
    top = im.crop((0, 0, W, 30)).resize((W, SHIFT), Image.BICUBIC).filter(ImageFilter.GaussianBlur(40))
    canvas.paste(top, (0, 0)); canvas.paste(im.crop((0, 0, W, 60)), (0, SHIFT))
cv = canvas.convert("RGBA")
gr = Image.new("RGBA", (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(gr)
for y in range(0, GRAD_L):   # yaziyi okutan yumusak koyu gecis (COVER_GRAD / COVER_GRAD_LEN ile azaltilabilir)
    d.line([(0, y), (W, y)], fill=(10, 5, 3, int(GRAD_A * (1 - y / GRAD_L) ** 1.3)))
cv = Image.alpha_composite(cv, gr)
# metin
big = font(130)
BIGS = BIG.split("|")   # BIG icinde '|' varsa birden fazla buyuk satir
for _b in BIGS:
    while big.getlength(_b) > 980: big = font(big.size - 2)
small = font(96)
while small.getlength(B) > 940: small = font(small.size - 2)
while big.getlength(A) > 980: big = font(big.size - 2)
lines = [(A, big, 2), (B, small, 0)] + [(_b, big, 2) for _b in BIGS]   # satir 1 ve 3: buyuk altin degrade, satir 2: kucuk acik amber
y = 255; shadow = Image.new("RGBA", (W, H), (0, 0, 0, 0)); body = Image.new("RGBA", (W, H), (0, 0, 0, 0))
ds = ImageDraw.Draw(shadow); db = ImageDraw.Draw(body)
for text, f, k in lines:
    x = (W - db.textlength(text, font=f)) / 2; h = int(f.size * 1.26)
    ds.text((x + 4, y + 8), text, font=f, fill=(0, 0, 0, 210), stroke_width=STK + 2, stroke_fill=(0, 0, 0, 150))
    db.text((x, y), text, font=f, fill=(0, 0, 0, 255), stroke_width=STK, stroke_fill=(0, 0, 0, 255))   # kontur
    if k < 2:
        db.text((x, y), text, font=f, fill=PALE)
    else:  # buyuk satir: dikey altin degrade
        mask = Image.new("L", (W, H), 0); ImageDraw.Draw(mask).text((x, y), text, font=f, fill=255)
        g = Image.new("RGBA", (W, H), (0, 0, 0, 0)); gd = ImageDraw.Draw(g)
        for yy in range(y, y + h + 10):
            t = min(1, max(0, (yy - y) / h))
            gd.line([(0, yy), (W, yy)], fill=tuple(int(GOLD_TOP[i] + (GOLD_BOT[i] - GOLD_TOP[i]) * t) for i in range(3)) + (255,))
        body = Image.composite(g, body, mask)
        db = ImageDraw.Draw(body)
    y += h
cv = Image.alpha_composite(cv, shadow.filter(ImageFilter.GaussianBlur(8)))
Image.alpha_composite(cv, body).convert("RGB").save(OUT)
print(small.size, big.size, "metin y:", 280, "-", y)
