"""Çift panelli sahnelerde panel ayırıcıyı tam ortaya (üst 1116 | çizgi 8 | alt 1116) hizalar. Germe yok: panel ölçeklenir + kırpılır.
Kullanım: python3 -I bolucu_duzelt.py <png> [<png> ...]  (yerinde günceller; zaten ortadaysa dokunmaz)"""
import sys, numpy as np
from PIL import Image
W,H=1792,2240; T=1116; D=8
def band(im):
    a=np.asarray(im.convert("L"),dtype=float); r=a.mean(axis=1); sd=a.std(axis=1)
    rows=[y for y in range(int(H*.35),int(H*.65)) if r[y]<22 and sd[y]<10]
    cl=[]; s=None; prev=None
    for y in rows:
        if s is None or y!=prev+1:
            if s is not None: cl.append((s,prev+1))
            s=y
        prev=y
    if s is not None: cl.append((s,prev+1))
    cl=[c for c in cl if 6<=c[1]-c[0]<=16]
    assert len(cl)==1,("bölücü tek değil",cl)
    return cl[0]
def fit(panel,T,from_bottom_crop=True):
    w,h=panel.size
    if h<T:                              # büyüt + yanlardan kırp (germe yok)
        k=T/h; nw=int(round(w*k)); p=panel.resize((nw,T),Image.LANCZOS); x=(nw-W)//2; return p.crop((x,0,x+W,T))
    return panel.crop((0,0,W,T)) if from_bottom_crop else panel.crop((0,h-T,W,h))
def duzelt(path):
    im=Image.open(path).convert("RGB"); assert im.size==(W,H),im.size
    s,e=band(im)
    if abs(s-T)<=1 and (e-s)==D: print(path,"zaten ortada",s,e); return
    top=im.crop((0,0,W,s)); bot=im.crop((0,e,W,H))
    out=Image.new("RGB",(W,H),(8,6,5))
    out.paste(fit(top,T),(0,0)); out.paste(fit(bot,T),(0,T+D))
    out.save(path); print(path,"bölücü",s,e,"-> ortaya alındı (üst",s,"alt",H-e,")")
if __name__=="__main__":
    for p in sys.argv[1:]: duzelt(p)
