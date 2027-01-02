import numpy as np, wave
SR=44100; rng=np.random.default_rng(21)
out=np.zeros(int(49.2*SR))
def bandnoise(n,f0,f1):
    x=rng.standard_normal(n); y=np.zeros(n); blocks=30; bl=n//blocks
    for b in range(blocks):
        f=f0+(f1-f0)*(b/blocks); w=2*np.pi*f/SR; q=1.3; al=np.sin(w)/(2*q)
        b0=al; b2=-al; a0=1+al; a1=-2*np.cos(w); a2=1-al
        seg=x[b*bl:(b+1)*bl]; ys=np.zeros(len(seg)); x1=x2=y1=y2=0.0
        for i,xn in enumerate(seg):
            yn=(b0*xn+b2*x2-a1*y1-a2*y2)/a0; x2=x1;x1=xn;y2=y1;y1=yn;ys[i]=yn
        y[b*bl:(b+1)*bl]=ys
    return y
def whoosh(t0,length=0.4,vol=0.8):
    n=int(length*SR); y=bandnoise(n,500,3800); t=np.linspace(0,1,n)
    y=y*np.sin(np.pi*t**0.9)**2; y=y/np.max(np.abs(y))*vol
    i=int(t0*SR); out[i:i+n]+=y
def hit(t0,vol=1.0):
    n=int(0.45*SR); t=np.arange(n)/SR
    y=np.sin(2*np.pi*(90*np.exp(-t*6)+45)*t)*np.exp(-t*8)+0.3*rng.standard_normal(n)*np.exp(-t*60)
    y=y/np.max(np.abs(y))*vol; i=int(t0*SR); out[i:i+n]+=y
def tick(t0,vol=0.6):
    n=int(0.05*SR); t=np.arange(n)/SR
    y=np.sin(2*np.pi*1800*t)*np.exp(-t*110)+0.25*rng.standard_normal(n)*np.exp(-t*150)
    y=y/np.max(np.abs(y))*vol; i=int(t0*SR); out[i:i+n]+=y
def bell(t0,freqs,vol=0.9):
    for dt,fq in freqs:
        n=int(0.7*SR); t=np.arange(n)/SR
        y=(np.sin(2*np.pi*fq*t)+0.4*np.sin(2*np.pi*fq*2.01*t))*np.exp(-t*6)*np.minimum(1,t/0.004)
        y=y/np.max(np.abs(y))*vol; i=int((t0+dt)*SR); out[i:i+n]+=y
for t in (15.30,38.85,45.65): whoosh(t)
hit(0.02,0.9)
for t in (8.36,9.04,42.84,44.16,44.60): tick(t)
bell(47.02,[(0,988),(0.09,1319),(0.18,1760)])
def key(t0,vol=1.0,pitch=1.0):
    n=int(0.07*SR); t=np.arange(n)/SR
    y=(rng.standard_normal(n)*np.exp(-t*220)*0.8+np.sin(2*np.pi*(1400*pitch)*t)*np.exp(-t*140)*0.6+np.sin(2*np.pi*(180*pitch)*t)*np.exp(-t*90)*0.7)
    y=y/np.max(np.abs(y))*vol; i=int(t0*SR); out[i:i+n]+=y
def mclick(t0):
    for dt,v,fq in ((0,1.0,1500),(0.085,0.7,1100)):
        n=int(0.04*SR); t=np.arange(n)/SR
        y=(rng.standard_normal(n)*np.exp(-t*260)*0.7+np.sin(2*np.pi*fq*t)*np.exp(-t*180)*0.8+np.sin(2*np.pi*240*t)*np.exp(-t*120)*0.5)
        y=y/np.max(np.abs(y))*v; i=int((t0+dt)*SR); out[i:i+n]+=y
def press(t0,vol=1.0):
    n=int(0.12*SR); t=np.arange(n)/SR
    y=np.sin(2*np.pi*(260-200*t)*t)*np.exp(-t*40)+0.4*rng.standard_normal(n)*np.exp(-t*160)
    y=y/np.max(np.abs(y))*vol; i=int(t0*SR); out[i:i+n]+=y
for tt,p in zip((48.36,48.45,48.53,48.60,48.67),(1.0,1.12,0.92,1.05,0.97)): key(tt,0.95,p)
press(48.84,1.0)
mclick(48.00)
tick(47.64,0.5)
n=int(0.09*SR); t=np.arange(n)/SR
pp=np.sin(2*np.pi*(500+2500*t)*t)*np.exp(-t*45); i0=int(1.55*SR); out[i0:i0+n]+=pp/np.max(np.abs(pp))*0.7
def buzz(t0):
    for dt,fq,ln in ((0,190,0.16),(0.17,140,0.30)):
        n=int(ln*SR); t=np.arange(n)/SR
        y=np.sign(np.sin(2*np.pi*fq*t))*0.6+np.sin(2*np.pi*fq*0.5*t)*0.5
        y=y*np.exp(-t*5)*np.minimum(1,t/0.006); y=y/np.max(np.abs(y))*1.0
        i=int((t0+dt)*SR); out[i:i+n]+=y
buzz(3.05)
import json
k=0
for ln in ["YÜZÜNÜ GÖSTERMEDEN","İÇERİK ÜRET"]:
    for ch in ln:
        if ch!=" ":
            tick(0.10+k*0.07+0.01,0.32); k+=1
    k+=1
# başparmak: pop + parlak iki nota
hit(36.76,0.0)
n=int(0.09*SR); t=np.arange(n)/SR
pp=np.sin(2*np.pi*(500+2500*t)*t)*np.exp(-t*45); pp=pp/np.max(np.abs(pp))*0.9; i0=int(36.76*SR); out[i0:i0+n]+=pp
bell(36.84,[(0,1319),(0.08,1760)],0.8)
out=out/np.max(np.abs(out))*0.8*0.35
with wave.open("sfx2.wav","wb") as w:
    w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR); w.writeframes((out*32767).astype(np.int16).tobytes())
print("ok")
