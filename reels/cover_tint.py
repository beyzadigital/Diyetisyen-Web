"""Kapak ust bolgesine (baslik arka plani) dogal, hafif lacivert-kul tonu ekler. Sadece KOYU pikseller etkilenir (yazi/karakter/isik ayni kalir).
Kullanim: python3 cover_tint.py girdi.png cikti.png [guc=1.0] [y_tam=700] [y_bitis=1050]"""
import sys, numpy as np
from PIL import Image
a = np.asarray(Image.open(sys.argv[1]).convert("RGB")).astype(float)
k = float(sys.argv[3]) if len(sys.argv) > 3 else 1.0
y0 = int(sys.argv[4]) if len(sys.argv) > 4 else 700
y1 = int(sys.argv[5]) if len(sys.argv) > 5 else 1050
yu = int(sys.argv[6]) if len(sys.argv) > 6 else 0          # en ustte tonu azalt: 0..yu arasi yukselir (en ust koyu kalir)
H = a.shape[0]; y = np.arange(H)
t = np.clip((y - y0) / (y1 - y0), 0, 1); s = (1 - t * t * (3 - 2 * t))
if yu > 0:
    u = np.clip(y / yu, 0, 1); s = s * (u * u * (3 - 2 * u))
s = s[:, None]      # ustte 1, asagida 0
luma = a @ np.array([0.299, 0.587, 0.114])
d = np.clip(1 - luma / 95.0, 0, 1) ** 1.2                                           # sadece koyu pikseller
m = (s * d)[..., None] * k
navy = np.array([16, 28, 50.0])                                                       # eklenen lacivert-kul
out = np.clip(a + m * navy * 1.0 + m * 8, 0, 255)
Image.fromarray(out.astype("uint8")).save(sys.argv[2])
