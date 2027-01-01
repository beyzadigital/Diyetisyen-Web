import numpy as np, wave
SR=44100; T0=38.95; dur=6.9
out=np.zeros(int(dur*SR)+SR); rng=np.random.default_rng(11)
def bandnoise(n,f0,f1):
    x=rng.standard_normal(n); y=np.zeros(n); blocks=40; bl=n//blocks
    for b in range(blocks):
        f=f0+(f1-f0)*(b/blocks); w=2*np.pi*f/SR; q=1.4; al=np.sin(w)/(2*q)
        b0=al; b2=-al; a0=1+al; a1=-2*np.cos(w); a2=1-al
        seg=x[b*bl:(b+1)*bl]; ys=np.zeros(len(seg)); x1=x2=y1=y2=0.0
        for i,xn in enumerate(seg):
            yn=(b0*xn+b2*x2-a1*y1-a2*y2)/a0; x2=x1;x1=xn;y2=y1;y1=yn;ys[i]=yn
        y[b*bl:(b+1)*bl]=ys
    return y
def whoosh(length,f0,f1,vol):
    n=int(length*SR); y=bandnoise(n,f0,f1); t=np.linspace(0,1,n)
    y=y*np.sin(np.pi*t**0.8)**2*(1-0.3*t); return y/np.max(np.abs(y))*vol
def tap(vol):
    n=int(0.16*SR); t=np.arange(n)/SR
    y=np.sin(2*np.pi*(190-380*t)*t)*np.exp(-t*30)+0.25*rng.standard_normal(n)*np.exp(-t*90)
    return y/np.max(np.abs(y))*vol
def put(sig,t):
    i=max(0,int((t-T0)*SR)); out[i:i+len(sig)]+=sig[:len(out)-i]
put(whoosh(0.6,400,3500,0.6),38.95)
STEP=(45.55-39.0)/10
for i in range(1,10): put(tap(0.35),39.0+i*STEP-0.05)
put(whoosh(0.4,2600,900,0.3),45.5)
out=out/np.max(np.abs(out))*0.8*0.2
with wave.open("ring_sfx_dusuk.wav","wb") as w:
    w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR); w.writeframes((out*32767).astype(np.int16).tobytes())
print("ok")
