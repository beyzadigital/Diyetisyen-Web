import numpy as np, wave
SR=44100; rng=np.random.default_rng(5)
out=np.zeros(int(15.3*SR))
def pop(vol):
    n=int(0.14*SR); t=np.arange(n)/SR
    y=np.sin(2*np.pi*(320+900*np.exp(-t*40))*t)*np.exp(-t*34)+0.15*rng.standard_normal(n)*np.exp(-t*120)
    return y/np.max(np.abs(y))*vol
for t in (0.40,0.92,1.50,5.50,10.32,12.04,13.02,14.00):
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
def glass(freq,vol,dur=0.7):
    n=int(dur*SR); t=np.arange(n)/SR
    y=(np.sin(2*np.pi*freq*t)+0.4*np.sin(2*np.pi*freq*2.01*t)+0.15*np.sin(2*np.pi*freq*3.02*t))*np.exp(-t*6)*np.minimum(1,t/0.004)
    return y/np.max(np.abs(y))*vol
# 🧠 (6.66): yumuşak iki notalı "düşünme" çanı, alçaktan yükselen
for dt,fq,v in ((0,523,0.8),(0.16,784,0.9)):
    i=int((6.66+dt)*SR); g=glass(fq,v); out[i:i+len(g)]+=g
# 🎉 (8.62): hafif "ta-da" — yumuşak yükselen çalgı notaları + ince parıltı
def pluck(freq,vol,dur=0.55):
    n=int(dur*SR); t=np.arange(n)/SR
    y=(np.sin(2*np.pi*freq*t)+0.3*np.sin(2*np.pi*freq*2*t)+0.1*np.sin(2*np.pi*freq*4*t))*np.exp(-t*8)*np.minimum(1,t/0.003)
    return y/np.max(np.abs(y))*vol
for dt,fq,v in ((0,523,0.7),(0.09,659,0.75),(0.18,784,0.8),(0.30,1047,1.0)):
    i=int((8.62+dt)*SR); p=pluck(fq,v); out[i:i+len(p)]+=p
i=int(8.92*SR); g=shimmer(0.45); out[i:i+len(g)]+=g
# ✅ (14.56): "tik" + parlak başarı çanı
def tick(vol):
    n=int(0.03*SR); t=np.arange(n)/SR
    y=np.sin(2*np.pi*2400*t)*np.exp(-t*160)+0.3*rng.standard_normal(n)*np.exp(-t*200)
    return y/np.max(np.abs(y))*vol
i=int(14.56*SR); k=tick(0.7); out[i:i+len(k)]+=k
for dt,fq,v in ((0.05,988,0.8),(0.14,1319,1.0)):
    i=int((14.56+dt)*SR); g=glass(fq,v,0.6); out[i:i+len(g)]+=g
out=out/np.max(np.abs(out))*0.8*0.2
with wave.open("sem_sfx.wav","wb") as w:
    w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR); w.writeframes((out*32767).astype(np.int16).tobytes())
