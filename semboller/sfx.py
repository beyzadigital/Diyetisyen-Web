import numpy as np, wave
SR=44100; rng=np.random.default_rng(5)
out=np.zeros(int(15.3*SR))
def pop(vol):
    n=int(0.14*SR); t=np.arange(n)/SR
    y=np.sin(2*np.pi*(320+900*np.exp(-t*40))*t)*np.exp(-t*34)+0.15*rng.standard_normal(n)*np.exp(-t*120)
    return y/np.max(np.abs(y))*vol
for t in (0.40,0.92,1.50,3.60,5.50,6.66,8.62,10.32,12.04,13.02,14.00):
    i=int(t*SR); p=pop(1); out[i:i+len(p)]+=p
out=out/np.max(np.abs(out))*0.8*0.2
with wave.open("sem_sfx.wav","wb") as w:
    w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR); w.writeframes((out*32767).astype(np.int16).tobytes())
