import numpy as np, wave
SR=44100; rng=np.random.default_rng(5)
out=np.zeros(int(15.3*SR))
def pop(vol):
    n=int(0.14*SR); t=np.arange(n)/SR
    y=np.sin(2*np.pi*(320+900*np.exp(-t*40))*t)*np.exp(-t*34)+0.15*rng.standard_normal(n)*np.exp(-t*120)
    return y/np.max(np.abs(y))*vol
for t in (0.40,0.92,1.50,5.50,6.66,8.62,10.32,12.04,13.02,14.00):
    i=int(t*SR); p=pop(1); out[i:i+len(p)]+=p
def blip(freq,vol,dur=0.09):
    n=int(dur*SR); t=np.arange(n)/SR
    y=(np.sign(np.sin(2*np.pi*freq*t))*0.35+np.sin(2*np.pi*freq*t))*np.exp(-t*22)
    return y/np.max(np.abs(y))*vol
def shimmer(vol):
    n=int(0.5*SR); t=np.arange(n)/SR
    y=sum(np.sin(2*np.pi*f*t)*np.exp(-t*7) for f in (1760,2349,2794))
    return y/np.max(np.abs(y))*vol
for k,(dt,fq) in enumerate(((0,660),(0.09,880),(0.18,1320))):
    i=int((3.60+dt)*SR); b=blip(fq,0.9); out[i:i+len(b)]+=b
i=int(3.80*SR); sh=shimmer(0.5); out[i:i+len(sh)]+=sh
out=out/np.max(np.abs(out))*0.8*0.2
with wave.open("sem_sfx.wav","wb") as w:
    w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR); w.writeframes((out*32767).astype(np.int16).tobytes())
