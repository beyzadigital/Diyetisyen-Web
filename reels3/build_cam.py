"""Titremesiz kamera: her kare icin float affine (OpenCV warpAffine, bicubic) -> FFmpeg pipe.
Kullanim: python3 build_cam.py SES.wav [cikti.mp4]
Hareketler (KURALLAR.md ile ayni): (n-1)%5 -> 0 zoom-in merkez, 1 soldan saga pan, 2 zoom-out,
3 zoom-in ustte, 4 sagdan sola pan. Son sahne: belirgin zoom-in 1.0 -> 1.30."""
import sys, os, glob, subprocess
import cv2, numpy as np

AUD = sys.argv[1]
OUT = sys.argv[2] if len(sys.argv) > 2 else "reels_final.mp4"
HERE = os.path.dirname(os.path.abspath(__file__))
os.chdir(HERE)
OW, OH, FPS, SEC = 1080, 1920, 30, 3.0
BW, BH = 1620, 2880          # taban gorsel boyutu (9:16)
ZMAX, ZSTEP = 1.18, 0.0017

dur = float(subprocess.check_output(["ffprobe", "-v", "error", "-show_entries", "format=duration",
                                     "-of", "default=nw=1:nk=1", AUD]).decode().strip())
files = sorted(glob.glob("scenes/s*.png"))
N = len(files)
frames_each = [int(SEC * FPS)] * N
frames_each[-1] = int(round((dur - SEC * (N - 1)) * FPS))   # son sahne sesi tamamlar
os.makedirs("clips", exist_ok=True)


def base(path):
    im = cv2.imread(path)
    h, w = im.shape[:2]
    s = BW / w
    im = cv2.resize(im, (BW, int(round(h * s))), interpolation=cv2.INTER_LANCZOS4)
    top = (im.shape[0] - BH) // 2
    return im[top:top + BH]


def cam(idx, n, F):
    """(zoom, x0, y0) -> n. kare, idx 1 tabanli"""
    if idx == N:
        z = min(1.0 + 0.0030 * n, 1.30)
        vw, vh = BW / z, BH / z
        return z, (BW - vw) / 2, (BH - vh) / 2
    k = (idx - 1) % 5
    if k == 0:
        z = min(1.0 + ZSTEP * n, ZMAX)
    elif k == 2:
        z = max(ZMAX - ZSTEP * n, 1.0)
    elif k == 3:
        z = min(1.0 + ZSTEP * n, ZMAX)
    else:
        z = ZMAX
    vw, vh = BW / z, BH / z
    t = n / F
    if k == 1:
        x0 = (BW - vw) * t
    elif k == 4:
        x0 = (BW - vw) * (1 - t)
    else:
        x0 = (BW - vw) / 2
    y0 = (BH - vh) * 0.25 if k == 3 else (BH - vh) / 2
    return z, x0, y0


for i, f in enumerate(files, 1):
    img = base(f)
    F = frames_each[i - 1]
    p = subprocess.Popen(["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "bgr24",
                          "-s", f"{OW}x{OH}", "-r", str(FPS), "-i", "-", "-c:v", "libx264", "-crf", "18",
                          "-preset", "medium", "-pix_fmt", "yuv420p", f"clips/c{i:02d}.mp4"],
                         stdin=subprocess.PIPE)
    for n in range(F):
        z, x0, y0 = cam(i, n, F)
        s = OW / (BW / z)                      # olcek (piksel altı, float)
        M = np.float32([[s, 0, -x0 * s], [0, s, -y0 * s]])
        fr = cv2.warpAffine(img, M, (OW, OH), flags=cv2.INTER_CUBIC, borderMode=cv2.BORDER_REPLICATE)
        p.stdin.write(fr.tobytes())
    p.stdin.close(); p.wait()
    print("sahne", i, "tamam", F, "kare", flush=True)

with open("list.txt", "w") as fh:
    for i in range(1, N + 1):
        fh.write(f"file 'clips/c{i:02d}.mp4'\n")
subprocess.run(["ffmpeg", "-v", "error", "-y", "-f", "concat", "-safe", "0", "-i", "list.txt", "-i", AUD,
                "-map", "0:v", "-map", "1:a", "-c:v", "copy", "-c:a", "aac", "-b:a", "192k", "-shortest", OUT], check=True)
print("bitti", OUT)
