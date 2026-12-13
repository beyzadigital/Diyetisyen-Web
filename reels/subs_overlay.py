"""SEFFAF altyazi katmani (alfa kanalli). Kendi videona CapCut/InShot'ta ust katman olarak eklenir.
Stil subs.py ile birebir ayni. Kullanim: python3 subs_overlay.py tokens.json sure_sn cikti_prefix
Uretir: cikti_prefix.mov (ProRes 4444 alfa) ve cikti_prefix.webm (VP9 alfa)"""
import json, subprocess, sys, os, tempfile
from PIL import Image, ImageDraw, ImageFont, ImageFilter
TOK, DUR, OUT = sys.argv[1], float(sys.argv[2]), sys.argv[3]
FONT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "fonts/Poppins-SemiBold.ttf")
SIZE = 44; W = 1080; H = 1920; BAND_Y = 1080; BAND_H = 180
font = ImageFont.truetype(FONT, SIZE); toks = json.load(open(TOK)); tmp = tempfile.mkdtemp()
def png(word, path):
    sh = Image.new("RGBA", (W, BAND_H), (0,0,0,0)); tx = Image.new("RGBA", (W, BAND_H), (0,0,0,0))
    d = ImageDraw.Draw(tx); ds = ImageDraw.Draw(sh)
    x = (W - d.textlength(word, font=font)) / 2; y = int(H*0.60 - SIZE*0.7) - BAND_Y
    ds.text((x+2, y+4), word, font=font, fill=(0,0,0,170))
    d.text((x, y), word, font=font, fill=(255,255,255,255), stroke_width=3, stroke_fill=(43,24,12,255))
    Image.alpha_composite(sh.filter(ImageFilter.GaussianBlur(4)), tx).save(path)
ins, flt, prev = [], [], "0:v"
for i, c in enumerate(toks):
    p = f"{tmp}/w{i}.png"; png(c["t"], p); ins += ["-i", p]
    flt.append(f"[{prev}][{i+1}:v]overlay=0:{BAND_Y}:format=auto:enable='between(t,{c['s']},{c['e']})'[o{i}]"); prev = f"o{i}"
fs = f"{tmp}/f.txt"; open(fs, "w").write(";".join(flt) + f";[{prev}]format=yuva444p10le[v]")
base = ["ffmpeg","-v","error","-y","-f","lavfi","-i",f"color=c=black@0.0:s={W}x{H}:r=30:d={DUR},format=rgba"] + ins + ["-filter_complex_script", fs, "-map", "[v]"]
subprocess.run(base + ["-c:v","prores_ks","-profile:v","4444","-pix_fmt","yuva444p10le",OUT+".mov"], check=True)
fs2 = f"{tmp}/f2.txt"; open(fs2,"w").write(open(fs).read().replace("format=yuva444p10le","format=yuva420p"))
subprocess.run(["ffmpeg","-v","error","-y","-f","lavfi","-i",f"color=c=black@0.0:s={W}x{H}:r=30:d={DUR},format=rgba"] + ins + ["-filter_complex_script", fs2, "-map","[v]","-c:v","libvpx-vp9","-pix_fmt","yuva420p","-b:v","0","-crf","30","-auto-alt-ref","0",OUT+".webm"], check=True)
