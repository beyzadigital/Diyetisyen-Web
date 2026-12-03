"""Post 14 (seminer carousel): yalnızca BÜYÜK BAŞLIKLAR eski yazı tipinden kendi stilimize (Baloo 2, beyaz/altın, siyah çerçeve, hale) çevrilir.
Yer ve boyut korunur; başlık dışındaki her şeye dokunulmaz. Eski başlık pikselleri sütun-sütun arka plan geçişiyle silinir."""
import sys, numpy as np
sys.path.insert(0,"/home/user/Diyetisyen-Web/dark-money/tools")
import yazi_ekle as Y
from PIL import Image, ImageDraw, ImageFilter
B="/home/user/Diyetisyen-Web/dark-money/images/post14/"
GOLD=(240,196,104); WHITE=(255,255,255)
# slayt: (y0,y1,x0,x1, [(metin, altın_mı), ...])
S={1:(740,1140,60,1040,[("Yüzünü",0),("göstermeden",0),("AI ile iş kurmak",0),("ister misin?",1)]),
2:(380,840,60,705,[("Bu seminere",0),("katılmadan",0),("karar",1),("verme.",1)]),
3:(230,545,60,1040,[("Bu kadar eğitim var.",0),("Hangisi gerçekten",1),("işe yarıyor?",1)]),
4:(165,360,60,700,[("Tek panel.",0),("6 güç.",1)]),
5:(135,345,60,700,[("4 Dil.",0),("28 Modül.",1)]),
7:(215,350,60,700,[("Not al.",1)]),
8:(235,505,60,570,[("Yerini",0),("ayır.",1)])}
def mask_of(a):
    r,g,b=a[...,0],a[...,1],a[...,2]
    cream=(r>225)&(g>205)&(b>185)&(b<250)&(r-b>5)
    gold=(r>240)&(g>165)&(g<225)&(b>60)&(b<150)
    return cream|gold
def lines_of(m,y0):
    rows=m.sum(axis=1)>2; grp=[]; s=None
    for y,v in enumerate(rows):
        if v and s is None: s=y
        if not v and s is not None:
            if y-s>8: grp.append((s,y))
            s=None
    if s is not None: grp.append((s,len(rows)))
    return grp
def erase(im,y0,y1,x0,x1):
    a=np.asarray(im).astype(float); reg=a[y0:y1,x0:x1].copy()
    m=mask_of(reg.astype(int))
    mi=Image.fromarray((m*255).astype("uint8")).filter(ImageFilter.MaxFilter(11))   # ~5 px genişlet
    m=np.asarray(mi)>0
    H,W=m.shape
    for x in range(W):
        col=m[:,x]; y=0
        while y<H:
            if col[y]:
                s=y
                while y<H and col[y]: y+=1
                e=y                                   # [s,e) maskeli
                top=reg[s-1,x] if s>0 else None; bot=reg[e,x] if e<H else None
                if top is None and bot is None: continue
                if top is None: top=bot
                if bot is None: bot=top
                t=(np.arange(s,e)-s+1)/(e-s+1)
                reg[s:e,x]=top[None,:]*(1-t[:,None])+bot[None,:]*t[:,None]
            else: y+=1
    # fill'i hafif yatay yumuşat (şerit izi kalmasın)
    ri=Image.fromarray(reg.clip(0,255).astype("uint8")).filter(ImageFilter.GaussianBlur(1.6))
    ra=np.asarray(ri).astype(float)
    mm=np.asarray(Image.fromarray((m*255).astype("uint8")).filter(ImageFilter.GaussianBlur(2)))[...,None]/255.0
    reg=np.asarray(Image.fromarray(reg.clip(0,255).astype("uint8"))).astype(float)*(1-mm)+ra*mm
    a[y0:y1,x0:x1]=np.where(m[...,None]|(mm>0.02),reg,a[y0:y1,x0:x1])
    return Image.fromarray(a.clip(0,255).astype("uint8"))
def run(n):
    y0,y1,x0,x1,txt=S[n]
    im=Image.open(B+f"orijinal/{n:02d}.png").convert("RGB")
    a=np.asarray(im).astype(int)[y0:y1,x0:x1]; m=mask_of(a); L=lines_of(m,y0)
    assert len(L)==len(txt),(n,len(L),len(txt),L)
    meas=[]
    for (s,e),(t,g) in zip(L,txt):
        cols=np.where(m[s:e].sum(axis=0)>0)[0]; meas.append((y0+s,y0+e,x0+cols.min(),x0+cols.max()))
    # boyut: en geniş orijinal satırın genişliğine uyacak şekilde, satır aralığını da aşmadan
    ow=[xm-xn for _,_,xn,xm in meas]
    sizes=[]
    for (t,g),w in zip(txt,ow):
        sz=100
        wd=Y.width(t,sz); sizes.append(sz*w/wd)
    size=int(min(sizes)*1.0)
    if len(meas)>1:
        pitch=np.median([meas[i+1][0]-meas[i][0] for i in range(len(meas)-1)]); size=min(size,int(pitch*1.02))
    out=erase(im,y0,y1,x0,x1); d=ImageDraw.Draw(out); sw=max(3,int(size*Y.STROKE))
    # halo
    for (t,g),(ys,ye,xn,xm) in zip(txt,meas):
        w=Y.width(t,size); out=Y.halo(out,xn+w/2,(ys+ye)/2,w+size*1.0,size*1.7,0.50,size*0.9)
    d=ImageDraw.Draw(out)
    for (t,g),(ys,ye,xn,xm) in zip(txt,meas):
        # dikey: yazının görünür kutusunu orijinal satır kutusunun ortasına oturt
        adv=[d.textlength(c,font=Y.pick(size,c)) for c in t]
        bb=[d.textbbox((0,0),c,font=Y.pick(size,c),anchor="ls") for c in t]
        top=min(b[1] for b in bb); bot=max(b[3] for b in bb)
        cy=(ys+ye)/2; base=cy-(top+bot)/2
        x=xn; col=GOLD if g else WHITE
        for c,aw in zip(t,adv):
            d.text((x,base),c,font=Y.pick(size,c),fill=(0,0,0),stroke_width=sw,stroke_fill=(0,0,0),anchor="ls"); x+=aw
        x=xn
        for c,aw in zip(t,adv):
            d.text((x,base),c,font=Y.pick(size,c),fill=col,anchor="ls"); x+=aw
    out.save(B+f"yazili/{n:02d}.png")
    print(n,"punto",size,"satır",[(t,round(Y.width(t,size))) for t,g in txt],"orijinal genişlik",ow)
if __name__=="__main__":
    for n in (sorted(S) if len(sys.argv)<2 else [int(v) for v in sys.argv[1:]]): run(n)
