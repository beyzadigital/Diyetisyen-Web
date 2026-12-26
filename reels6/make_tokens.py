"""words.json -> tokens.json (kucuk harf, noktasiz, '?' ayri, +0.06 sn gecikme, Whisper yazim duzeltmeleri)"""
import json, re
FIX = {"hala": "hâlâ", "mademın": "madamın", "madem": "madam", "almış": "kalmış", "derantisi": "garantisi", "etleştir": "netleştir", "kağıda": "kâğıda", "kağıt": "kâğıt", "hedefinin": "hedefini", "videonu": "videon"}
SPLIT = {"hikayemi": ("hikâye", "mi")}
LAG = 0.06
W = json.load(open("words.json"))
def clean(t):
    t = t.replace("I", "ı").replace("İ", "i").lower().replace(".", "").replace(",", "")
    return re.sub(r"\s*\?", " ?", t).strip()
W = [w for w in W if w["w"] != ".000"]
for w in W:
    if w["w"] == "280": w["w"] = "280 bin"; w["e"] = 7.14
for i, w in enumerate(W):
    if w["w"] == "karakterin" and W[i+1]["w"] == "ne":
        w["w"] = "karakterinle"; w["e"] = W[i+1]["e"]; W[i+1]["w"] = ""
W = [w for w in W if w["w"]]
raw = []
for w in W:
    t = clean(w["w"]); core = t.replace(" ?", "")
    if core in FIX: t = t.replace(core, FIX[core])
    if core in SPLIT:
        a, b = SPLIT[core]; mid = w["s"] + (w["e"] - w["s"]) * len(a) / (len(a) + len(b))
        raw.append({"t": a, "s": w["s"], "e": mid}); raw.append({"t": b, "s": mid, "e": w["e"]})
    else:
        raw.append({"t": t, "s": w["s"], "e": w["e"]})
out = []
for i, c in enumerate(raw):
    nxt = raw[i+1]["s"] if i+1 < len(raw) else c["e"]
    out.append({"t": c["t"], "s": round(c["s"] + LAG, 2), "e": round(min(nxt, c["e"] + 0.35) + LAG, 2)})
json.dump(out, open("tokens.json", "w"), ensure_ascii=False, indent=1)
print(len(out), "token;", [c["t"] for c in out if "mağaza" in c["t"] or c["t"] in ("fiyata", "mı")])
