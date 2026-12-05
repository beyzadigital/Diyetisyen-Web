"""Tek kelimelik altyazi ekler. Kullanim: python3 subs.py girdi.mp4 tokens.json cikti.mp4
tokens.json: [{"t": kelime, "s": baslangic, "e": bitis}, ...] (kucuk harf, noktasiz, '?' ayri)"""
import json, subprocess, sys, os, tempfile
from PIL import Image, ImageDraw, ImageFont, ImageFilter
SRC, TOK, OUT = sys.argv[1:4]
FONT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "fonts/Poppins-SemiBold.ttf")
SIZE = 44; W = 1080; H = 1920; BAND_Y = 1080; BAND_H = 180
font = ImageFont.truetype(FONT, SIZE)
toks = json.load(open(TOK))
tmp = tempfile.mkdtemp()
def png(word, path):
    sh = Image.new("RGBA", (W, BAND_H), (0, 0, 0, 0)); tx = Image.new("RGBA", (W, BAND_H), (0, 0, 0, 0))
    d = ImageDraw.Draw(tx); ds = ImageDraw.Draw(sh)
    x = (W - d.textlength(word, font=font)) / 2; y = int(H * 0.60 - SIZE * 0.7) - BAND_Y
    ds.text((x + 2, y + 4), word, font=font, fill=(0, 0, 0, 170))
    d.text((x, y), word, font=font, fill=(255, 255, 255, 255), stroke_width=3, stroke_fill=(43, 24, 12, 255))
    Image.alpha_composite(sh.filter(ImageFilter.GaussianBlur(4)), tx).save(path)
ins, flt, prev = [], [], "0:v"
for i, c in enumerate(toks):
    p = f"{tmp}/w{i}.png"; png(c["t"], p); ins += ["-i", p]
    flt.append(f"[{prev}][{i+1}:v]overlay=0:{BAND_Y}:enable='between(t,{c['s']},{c['e']})'[o{i}]"); prev = f"o{i}"
fs = f"{tmp}/f.txt"; open(fs, "w").write(";".join(flt))
subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", SRC] + ins + ["-filter_complex_script", fs, "-map", f"[{prev}]", "-map", "0:a",
    "-c:v", "libx264", "-crf", "18", "-preset", "medium", "-pix_fmt", "yuv420p", "-c:a", "copy", OUT], check=True)
