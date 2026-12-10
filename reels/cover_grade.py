"""Kapak alt bolge: calilik/otlari canlandir (zeytin-yesil), yol turuncusunu azalt. Elle cizilmis bolgeler (Hikaye 3 sahnesi a3).
Kullanim: python3 cover_grade.py girdi.png cikti.png [yesil=0.7] [yol_azalt=0.2]"""
import sys, numpy as np
from PIL import Image, ImageDraw, ImageFilter
im = Image.open(sys.argv[1]).convert("RGB"); g = float(sys.argv[3]) if len(sys.argv)>3 else .7; pr = float(sys.argv[4]) if len(sys.argv)>4 else .2
W,H_ = im.size
K = W/1080.0   # koordinatlar 1080 genislige gore yazildi
def poly(pts, r=18):
    m = Image.new("L", im.size, 0); ImageDraw.Draw(m).polygon([(x*K,y*K) for x,y in pts], fill=255); r=r*K
    return np.asarray(m.filter(ImageFilter.GaussianBlur(r))).astype(float)/255
# calilik bolgeleri (karakter, taslar, fener haric)
leaf = np.maximum.reduce([
  poly([(0,1130),(560,1130),(600,1200),(480,1235),(385,1290),(360,1560),(320,1760),(0,1760)],35),      # sol calilik
  poly([(150,1150),(620,1150),(590,1215),(470,1240),(380,1290),(150,1300)],35),                        # sol-ust yaprak bandi
  poly([(890,1280),(1080,1280),(1080,1760),(940,1760),(900,1600)]),                      # sag calilik
])
hsv = np.asarray(im.convert("HSV")).astype(float); Hh,S,V = hsv[...,0]*360/255, hsv[...,1]/255, hsv[...,2]/255
notpath = np.clip((0.80 - V)/0.25, 0, 1)                 # parlak yol/isik hedeflenmez
gm = leaf * notpath * g
H2 = Hh + (80 - Hh) * gm * 0.8
S2 = np.clip(S * (1 + .1*gm), 0, 1)
V2 = np.clip(V * (1 + .3*gm), 0, 1)
gr = np.asarray(Image.fromarray(np.stack([H2*255/360, S2*255, V2*255], -1).astype('uint8'), 'HSV').convert('RGB')).astype(float)
orig = np.asarray(im).astype(float)
w = np.clip(gm / max(g,1e-6), 0, 1)[..., None]
out = orig*(1-w) + gr*w
# yol turuncusunu azalt: sadece parlak turuncu pikseller, karakter/fener kutulari haric
prot = np.maximum.reduce([poly([(300,1230),(800,1230),(800,1920),(300,1920)],30), poly([(640,950),(880,950),(880,1700),(640,1700)],30), poly([(790,1540),(960,1540),(960,1900),(790,1900)],20), poly([(0,0),(1080,0),(1080,700),(0,700)],30)])
yy = np.arange(H_)[:, None]/K
pm = np.clip((V - 0.62)/0.2, 0, 1) * np.clip(S/0.5, 0, 1) * (1-prot) * np.clip((yy-1000)/150, 0, 1) * pr
o = out/255; l = (o @ np.array([.299,.587,.114]))[..., None]
out = (o*(1 - pm[..., None]*0.9) + l*(pm[..., None]*0.9))*(1 - pm[..., None]*0.35)*255   # desatura + hafif kisma
Image.fromarray(np.clip(out,0,255).astype('uint8')).save(sys.argv[2])
