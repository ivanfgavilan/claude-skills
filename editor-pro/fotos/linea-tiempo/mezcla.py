import json, subprocess, os, sys
MUS = sys.argv[1] if len(sys.argv) > 1 else None
OFF = float(sys.argv[2]) if len(sys.argv) > 2 else 40.0
OUTF = sys.argv[3] if len(sys.argv) > 3 else "final.mp4"
B = os.path.expanduser("~/Documents/Editor-Pro/sonidos/biblioteca/")
cat = {s["archivo"]: s for s in json.load(open(B + "catalogo.json"))["sonidos"]}
P = json.load(open("plan.json")); dur = P["dur"]
pool = {"whoosh": ["whoosh/whoosh-cl-sico-1.wav", "whoosh/whoosh-cl-sico-2.wav", "whoosh/whoosh-cl-sico-3.wav"],
        "swish": ["swish/whoosh-de-vara-de-bamb-1.wav", "swish/whoosh-de-vara-de-bamb-3.wav"],
        "clic": ["clic/clic-de-rat-n-apple-1.wav"], "ping": ["notificacion/ping-sintetico.wav"], "tick": ["teclado/teclado-apple-escritura-8.wav"]}
vol = {"tick": 0.7, "whoosh": 0.55, "swish": 0.8, "clic": 0.9, "ping": 0.6}
cnt = {}; ins = []; fl = []
for i, (k, t) in enumerate(P["sfx"]):
    a = pool[k][cnt.get(k, 0) % len(pool[k])]; cnt[k] = cnt.get(k, 0) + 1
    st = max(0, t - cat[a]["pico"]); ins += ["-i", B + a]
    fl.append(f"[{i}:a]aformat=sample_rates=44100:channel_layouts=stereo,volume={vol[k]},adelay={int(st*1000)}:all=1[s{i}]")
n = len(P["sfx"])
fl.append("".join(f"[s{i}]" for i in range(n)) + f"amix=inputs={n}:normalize=0,apad,atrim=0:{dur}[sfx]")
mi = n; ins += ["-i", MUS or (B + "musica/musica-chill-corporativa.wav")]
fl.append(f"[{mi}:a]atrim={OFF}:{OFF+dur},asetpts=PTS-STARTPTS,aformat=sample_rates=44100:channel_layouts=stereo,loudnorm=I=-19:TP=-2:LRA=11,afade=t=in:d=0.05,afade=t=out:st={dur-1.6}:d=1.6[m]")
fl.append("[m][sfx]amix=inputs=2:normalize=0,loudnorm=I=-14:TP=-1.2:LRA=11,aresample=44100[a]")
vi = mi + 1; ins += ["-i", "render.mp4"]
subprocess.run(["ffmpeg", "-hide_banner", "-loglevel", "error", "-y"] + ins + ["-filter_complex", ";".join(fl),
  "-map", f"{vi}:v", "-map", "[a]", "-c:v", "copy", "-c:a", "aac", "-b:a", "192k", "-shortest", "-movflags", "+faststart", OUTF], check=True)
