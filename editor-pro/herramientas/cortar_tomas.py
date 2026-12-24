# Une las tomas elegidas (cortes en silencio) en public/base.mp4 y escribe los tiempos de cada pedazo.
# Uso: python3 cortar_tomas.py crudo.mov carpeta-proyecto   (lee cortes.json = [[inicio, fin, "qué dice"], …])
import json, os, subprocess, sys
F, D = sys.argv[1:3]; C = json.load(open(D + "/cortes.json")); n = len(C); q = lambda t: round(t * 30) / 30
C = [[q(a), q(b), t] for a, b, t in C]
fc = f"[0:v]fps=30,scale=1080:1920,split={n}" + "".join(f"[v{i}]" for i in range(n)) + f";[0:a:0]aresample=48000,highpass=f=75,afftdn=nr=10:nf=-45,asplit={n}" + "".join(f"[a{i}]" for i in range(n)) + ";"
for i, (a, b, _) in enumerate(C):
    fc += f"[v{i}]trim={a:.4f}:{b:.4f},setpts=PTS-STARTPTS[w{i}];[a{i}]atrim={a:.4f}:{b:.4f},asetpts=PTS-STARTPTS,afade=t=in:d=0.015,afade=t=out:st={b-a-.025:.4f}:d=0.025[b{i}];"
fc += "".join(f"[w{i}][b{i}]" for i in range(n)) + f"concat=n={n}:v=1:a=1[v][a]"
os.makedirs(D + "/public", exist_ok=True)
subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", F, "-filter_complex", fc, "-map", "[v]", "-map", "[a]", "-c:v", "libx264", "-crf", "15", "-preset", "fast", "-pix_fmt", "yuv420p", "-g", "30",
  "-color_primaries", "bt709", "-color_trc", "bt709", "-colorspace", "bt709", "-c:a", "aac", "-b:a", "192k", "-movflags", "+faststart", D + "/public/base.mp4"], check=True)
t, P = 0, []
for a, b, x in C: P.append({"s": round(t, 3), "e": round(t + b - a, 3), "t": x}); t += b - a; print(f"{P[-1]['s']:6.2f}-{P[-1]['e']:6.2f} {x}")
json.dump(P, open(D + "/pedazos.json", "w"), ensure_ascii=False)
subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", D + "/public/base.mp4", "-ac", "1", "-ar", "16000", D + "/corte.wav"], check=True)
