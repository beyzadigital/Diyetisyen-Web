"""Sahnenin ustunu SIYAHTAN dogal aksam aydinligina acar (baslik yazilmadan ONCE uygulanir).
Kullanim: python3 cover_dusk.py sahne.png cikti.png [y_siyah=300] [y_bitis=900] [maks=0.96] [mavi=0.5]
Sonra: COVER_GRAD=0 python3 cover.py cikti.png kapak.png "B1" "K2" "B3" 0"""
import sys, numpy as np
from PIL import Image
a = np.asarray(Image.open(sys.argv[1]).convert("RGB")).astype(float)
y0 = int(sys.argv[3]) if len(sys.argv) > 3 else 300
y1 = int(sys.argv[4]) if len(sys.argv) > 4 else 900
mx = float(sys.argv[5]) if len(sys.argv) > 5 else 0.96
bl = float(sys.argv[6]) if len(sys.argv) > 6 else 0.5
H = a.shape[0]; y = np.arange(H)
t = np.clip((y - y0) / (y1 - y0), 0, 1); s = (1 - t * t * (3 - 2 * t))[:, None, None]
black = np.array([4, 5, 9.0])
# dogal aksam mavisi: sadece koyu pikseller, hafif
luma = (a @ np.array([0.299, 0.587, 0.114]))[..., None]
d = np.clip(1 - luma / 110.0, 0, 1) ** 1.2
mid = np.clip(1 - np.abs(t - 0.55) / 0.55, 0, 1)[:, None, None]   # siyahla acik arasinda en belirgin
a2 = a + d * mid * bl * np.array([8, 16, 34.0])
out = a2 * (1 - s * mx) + black * (s * mx)
Image.fromarray(np.clip(out, 0, 255).astype("uint8")).save(sys.argv[2])
