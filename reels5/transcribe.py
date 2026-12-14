import sys, json, subprocess, numpy as np
from faster_whisper import WhisperModel
a = np.frombuffer(subprocess.check_output(["ffmpeg","-v","error","-i",sys.argv[1],"-f","f32le","-ac","1","-ar","16000","-"]), dtype=np.float32)
m = WhisperModel("small", device="cpu", compute_type="int8")
seg, _ = m.transcribe(a, language="tr", word_timestamps=True, vad_filter=False)
W = [{"w": w.word.strip(), "s": round(w.start,2), "e": round(w.end,2)} for s in seg for w in s.words]
json.dump(W, open("words.json","w"), ensure_ascii=False, indent=1)
print(" ".join(x["w"] for x in W))
