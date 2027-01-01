import numpy as np, wave, importlib.util, os
os.chdir('/tmp/claude-0/s/136534210384/scratchpad/kart')
spec=importlib.util.spec_from_file_location('r','render.py'); r=importlib.util.module_from_spec(spec); spec.loader.exec_module(r)
SR=44100; T0=r.T0; dur=r.T1-r.T0
out=np.zeros(int(dur*SR)+SR)
rng=np.random.default_rng(7)
def bandnoise(n,f0,f1):
    x=rng.standard_normal(n)
    # değişen merkez frekanslı süpürme: basit biquad bandpass blokları
    y=np.zeros(n); 
    blocks=40; bl=n//blocks
    prev=np.zeros(2)
    for b in range(blocks):
        f=f0+(f1-f0)*(b/blocks)
        w=2*np.pi*f/SR; q=1.4; al=np.sin(w)/(2*q)
        b0=al; b1=0; b2=-al; a0=1+al; a1=-2*np.cos(w); a2=1-al
        seg=x[b*bl:(b+1)*bl]
        ys=np.zeros(len(seg)); x1=x2=y1=y2=0.0
        for i,xn in enumerate(seg):
            yn=(b0*xn+b2*x2-a1*y1-a2*y2)/a0
            x2=x1;x1=xn;y2=y1;y1=yn;ys[i]=yn
        y[b*bl:(b+1)*bl]=ys
    return y
def whoosh(length,f0,f1,peak=0.5,vol=1.0):
    n=int(length*SR); y=bandnoise(n,f0,f1)
    t=np.linspace(0,1,n); env=np.sin(np.pi*t**0.8)**2*(1-0.3*t)
    y=y*env; y/=np.max(np.abs(y))+1e-9
    return y*vol
def tap(vol=0.5):
    n=int(0.16*SR); t=np.arange(n)/SR
    y=np.sin(2*np.pi*(190-380*t)*t)*np.exp(-t*30)+0.25*rng.standard_normal(n)*np.exp(-t*90)
    return y/np.max(np.abs(y))*vol
def put(sig,t):
    i=int((t-T0)*SR)
    if i<0: i=0
    out[i:i+len(sig)]+=sig[:len(out)-i]
def pop(vol=0.6):
    n=int(0.16*SR); t=np.arange(n)/SR
    ph=2*np.pi*(260*t+ (1100-260)/(2*0.16)*t**2)
    y=np.sin(ph)*np.exp(-t*22)
    return y/np.max(np.abs(y))*vol
for k,(n,ts,te) in enumerate(r.sched):
    if n in r.POP:
        put(pop(0.7),ts); put(whoosh(0.3,1500,4500,vol=0.3),ts-0.03); put(tap(0.3),ts+0.16)
    else:
        put(whoosh(0.5,500,3800,vol=0.55),ts-0.02)          # uçarak geliş
        put(tap(0.35),ts+0.26)                                # yerine oturma
    put(whoosh(0.4,2600,900,vol=0.22),te)                 # hafif çıkış
out=out/np.max(np.abs(out))*0.8
pcm=(out*32767).astype(np.int16)
with wave.open("kart_sfx.wav","wb") as w:
    w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR); w.writeframes(pcm.tobytes())
print("ok",len(out)/SR)
