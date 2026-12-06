"""Kapak paleti: ust lacivert, alt turuncu, yumusak gecis.
Kullanim: python3 cover_blend.py mavi_kapak.png turuncu_kapak.png cikti.png [y0=1000] [y1=1550]
mavi_kapak: sahnenin lacivert gece versiyonundan cover.py ile uretilmis kapak
turuncu_kapak: orijinal sicak sahneden cover.py ile uretilmis kapak"""
import sys, numpy as np
from PIL import Image
B, O, OUT = sys.argv[1:4]
y0 = int(sys.argv[4]) if len(sys.argv) > 4 else 1000
y1 = int(sys.argv[5]) if len(sys.argv) > 5 else 1550
b = np.asarray(Image.open(B).convert("RGB")).astype(float)
o = np.asarray(Image.open(O).convert("RGB")).astype(float)
t = np.clip((np.arange(b.shape[0]) - y0) / (y1 - y0), 0, 1)
w = (t * t * (3 - 2 * t))[:, None, None]
Image.fromarray((b * (1 - w) + o * w).astype("uint8")).save(OUT)
