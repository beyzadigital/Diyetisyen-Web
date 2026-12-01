import sys, subprocess, wave, numpy as np, re
sys.path.insert(0,"/home/user/Diyetisyen-Web/dark-money/tools")
from PIL import Image, ImageDraw
import yazi_ekle as Y
Y.SPACE=1.25
W,H=1080,1920; XD=0.25; GOLD=(240,196,104)
B=[0,9.48,18.79,32.86,41.91,52.42,63.59,76.03,85.58,91.15,95.83]
TXT=[
"Şu an gördüğün kadın gerçek değil ama arkasında gerçek bir hikâye var. Beni siyah şapkamla hatırlayacaksın ama yüzümü hiçbir zaman görmeyeceksin.",
"Çünkü insanların beni fikirlerimle tanımasını, özel hayatımın ise bana ait kalmasını istiyorum. Ama bu hikâye yalnızca gizli kalmakla ilgili değil.",
"Çalıştığım iş yerinde yaşadığım iş stresi, mobbing, sahte ilişkiler, verdiğim onca emek ve çabaya rağmen karşılığını bulmayan emeğim, beni büyük hevesle başladığım mesleğim ve çalıştığım ortamdan soğutmuştu.",
"Ne kadar çabalasam da hak ettiğim değeri ve maddi karşılığı göremedim. İki yılın sonunda artık kendime ait hissetmediğim o yerden ayrıldım.",
"Daha rahat ve daha özgür bir hayatım vardı artık. Ama aklımın bir köşesinde her zaman kendi hayatımın kontrolünü yeniden elime almak, kendi kazancımı oluşturmak vardı.",
"Daha önce yüzü olmayan bir sayfa açıp kendi hikâyemi anlatmak aklımın ucundan bile geçmemişti. Ta ki kendi yarattığı karakterle hikâyesini anlatan o sayfaya denk gelene kadar.",
"Yüzünü hiç göstermiyordu ama hikâyesi milyonlara ulaşıyordu. Sonrasında da bu işi kazanca dönüştürmüştü. O an kendime sordum. Peki ben neden kendi hikâyemi karakterimle anlatmayayım?",
"Kendi karakterimi tasarladım. Lider ruhlu şapkalı kadındım artık. Karakterimi anlatacağım hikâyelerle buluşturuyorum artık ve şu an olduğu gibi karşındayım.",
"Kendi dünyanı kurmak için yüzünü göstermek, özel hayatını gözler önüne sermek zorunda değilsin.",
"Yorumlara KARAKTER yaz, başlangıç için 5 ücretsiz adımı seninle paylaşayım."]
CL=["sahne01_sync.mp4","s02.mp4","s03.mp4","s04.mp4","s05_v2.mp4","s06.mp4","s07_v2.mp4","sahne08_sync.mp4","s09.mp4","sahne10_sync.mp4"]
SYNC={0:0.19,7:0.15,9:0.12}          # dudak senkronlu klipler: kendi sesi var, araç kayması
VDELAY=0.15
# klip süreleri
aud=[B[i+1]-B[i] for i in range(10)]
D=[]
for i in range(10):
    D.append(round(aud[i]+SYNC[i]+0.25,2) if i in SYNC else round(aud[i]+VDELAY+0.25,2))
D[7]=min(D[7],10.0); D[0]=min(D[0],10.0); D[9]=min(D[9],5.0)
S=[sum(D[:i])-XD*i for i in range(10)]
print("klip süreleri",D); print("başlangıçlar",[round(x,2) for x in S]); print("toplam",round(sum(D)-XD*9,2))
# konuşma zarfı (altyazı zamanlaması için)
w=wave.open("madam_ses.wav"); sr=w.getframerate(); a=np.frombuffer(w.readframes(w.getnframes()),dtype=np.int16).astype(float)/32768
n=int(sr*0.01); env=np.array([20*np.log10(np.sqrt((a[i:i+n]**2).mean())+1e-9) for i in range(0,len(a)-n,n)])
sp=env>-42
def span(t0,t1):
    idx=[i for i in range(int(t0*100),min(int(t1*100),len(sp))) if sp[i]]
    return idx[0]/100, idx[-1]/100+0.01
def pauses(t0,t1,minlen=0.18):
    out=[];i=int(t0*100);end=min(int(t1*100),len(sp))
    s0,s1=span(t0,t1); i=int(s0*100)
    while i<int(s1*100):
        if not sp[i]:
            j=i
            while j<int(s1*100) and not sp[j]: j+=1
            if (j-i)/100>=minlen: out.append(((i+j)/200))
            i=j
        else: i+=1
    return out
def chunks(text,maxc=56):
    sents=re.findall(r"[^.?!]+[.?!]?\s*",text); out=[]
    for s in sents:
        s=s.strip()
        if not s: continue
        if len(s)<=maxc: out.append(s); continue
        parts=[p.strip() for p in re.split(r"(?<=,)\s+",s) if p.strip()]; cur=""
        for p in parts:
            if cur and len(cur)+1+len(p)>maxc: out.append(cur); cur=p
            else: cur=(cur+" "+p).strip()
        if cur: out.append(cur)
    # çok uzun parçaları kelimeden ikiye böl
    fin=[]
    for c in out:
        if len(c)<=maxc+14: fin.append(c)
        else:
            ws=c.split(); k=len(ws)//2; fin+= [" ".join(ws[:k])," ".join(ws[k:])]
    return fin
def wrap(c,size,maxw):
    ws=c.split(); lines=[]; cur=""
    for x in ws:
        t=(cur+" "+x).strip()
        if Y.width(t,size)<=maxw or not cur: cur=t
        else: lines.append(cur); cur=x
    lines.append(cur); return lines

trans=["slideleft","slideright","slideleft","smoothleft","slideleft","slideright","slideleft","smoothleft","slideleft"]
cmd=["ffmpeg","-v","error","-y"]
for c in CL: cmd+=["-i",c]
cmd+=["-i","madam_ses.wav"]
fc=[]
for i in range(10):
    fc.append(f"[{i}:v]trim=0:{D[i]},setpts=PTS-STARTPTS,scale={W}:{H}:flags=lanczos,setsar=1,fps=24[v{i}]")
cur="v0"
for i in range(1,10):
    fc.append(f"[{cur}][v{i}]xfade=transition={trans[i-1]}:duration={XD}:offset={S[i]:.2f}[x{i}]"); cur=f"x{i}"
al=[]
for i in range(10):
    if i in SYNC:
        fc.append(f"[{i}:a]atrim=0:{D[i]},asetpts=PTS-STARTPTS,aformat=sample_rates=48000:channel_layouts=stereo,adelay={int(S[i]*1000)}|{int(S[i]*1000)}[a{i}]")
    else:
        fc.append(f"[10:a]atrim={B[i]}:{B[i+1]},asetpts=PTS-STARTPTS,aformat=sample_rates=48000:channel_layouts=stereo,adelay={int((S[i]+VDELAY)*1000)}|{int((S[i]+VDELAY)*1000)}[a{i}]")
    al.append(f"[a{i}]")
fc.append("".join(al)+"amix=inputs=10:normalize=0:duration=longest[am]")
fc.append("[am]loudnorm=I=-16:TP=-1.5:LRA=9[aout]")
cmd+=["-filter_complex",";".join(fc),"-map",f"[{cur}]","-map","[aout]","-t",f"{S[9]+D[9]:.2f}","-c:v","libx264","-preset","veryfast","-pix_fmt","yuv420p","-crf","18","-c:a","aac","-b:a","192k","-movflags","+faststart","reel_final.mp4"]
subprocess.run(cmd,check=True); print("BİTTİ",flush=True)
