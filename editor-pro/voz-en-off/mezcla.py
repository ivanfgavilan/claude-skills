# uso: python3 mezcla.py render.mp4 voz.mp3 musica.mp3 salida.mp4 [offset_musica] [intro.mov inicio fin]
# intro opcional: audio real de la persona (p.ej. su toma diciendo la primera frase); la voz en off entra después.
import sys, subprocess, json, os, re, random
R, VOZ, MUS, OUT = sys.argv[1:5]; OFF = float(sys.argv[5]) if len(sys.argv) > 5 else 0.0
BIB = os.path.expanduser("~/Documents/Editor-Pro/sonidos/biblioteca"); CAT = json.load(open(BIB + "/catalogo.json"))["sonidos"]
INTRO = sys.argv[6:9]; O = float(INTRO[2]) - float(INTRO[1]) if INTRO else 0.0
CFG = json.load(open("mezcla.json")) if os.path.exists("mezcla.json") else {}
DUR = CFG.get("dur", 52.0) + O; VOZ_FIN = CFG.get("voz_fin", 49.9) + O
LAB = CFG.get("rotulos", [0.12, 6.15, 8.78, 16.3, 19.55, 20.65, 24.15, 28.05, 32.6, 35.1, 37.4, 39.4, 41.1, 43.0])
LAB = [0.12] + [t + O for t in LAB[1:]]
SFX = [(t, "teclado", 0.30) for t in LAB] + [(t + 0.35, "teclado", 0.22) for t in LAB if t not in (19.55, 37.4)]
SFX += [(t + O, c, vv) for t, c, vv in CFG.get("sfx", [(0.05, "whoosh", .5), (5.65, "whoosh", .45), (5.7, "swish", .6), (6.15, "clic", .8), (8.3, "swish", .5),
        (10.96, "clic", .8), (11.61, "clic", .8), (12.18, "clic", .8), (12.7, "whoosh", .4), (45.3, "whoosh", .5), (46.4, "notificacion", .45)])]
random.seed(3); ins = []; fc = []
for i, (t, cat, v) in enumerate(SFX):
    f = random.choice([s["archivo"] for s in CAT if s["cat"] == cat])
    ins += ["-i", os.path.join(BIB, f)]; ms = int(t * 1000)
    fc.append(f"[{i+3}:a]aresample=44100,aformat=channel_layouts=stereo,volume={v},adelay={ms}|{ms}[s{i}]")
def lufs(f, extra=[]):
    r = subprocess.run(["ffmpeg", "-hide_banner", *extra, "-i", f, "-af", "ebur128=framelog=quiet", "-f", "null", "-"], capture_output=True, text=True).stderr
    return float(re.findall(r"I:\s+(-?[\d.]+) LUFS", r)[-1])
gm = -23 - lufs(MUS, ["-ss", str(OFF), "-t", str(DUR)])
# música: -25 LUFS bajo la voz, sube +6 dB cuando termina la voz, fade final
mus = (f"[2:a]atrim={OFF}:{OFF+DUR},asetpts=PTS-STARTPTS,aresample=44100,aformat=channel_layouts=stereo,volume={gm:.1f}dB,"
       f"volume='if(gt(t,{VOZ_FIN}),2.0,1)':eval=frame,afade=t=in:d=0.3,afade=t=out:st={DUR-1.6}:d=1.6[m]")
ms = int(O * 1000)
voz = f"[1:a]aresample=44100,aformat=channel_layouts=stereo,loudnorm=I=-15:TP=-1.5:LRA=9,aresample=44100[v0]"
if INTRO:
    gi = -15 - lufs(INTRO[0], ["-ss", INTRO[1], "-t", str(O)])
    voz += (f";[{3 + len(SFX)}:a]atrim={INTRO[1]}:{INTRO[2]},asetpts=PTS-STARTPTS,highpass=f=90,aresample=44100,aformat=channel_layouts=stereo,"
            f"volume={gi:.1f}dB,afade=t=in:d=0.05,afade=t=out:st={O-0.12:.2f}:d=0.12[vi];[vi][v0]concat=n=2:v=0:a=1[v]")
    ins += ["-i", INTRO[0]]
else:
    voz += ";[v0]anull[v]"
n = len(SFX)
fc = [voz, mus] + fc + ["".join(f"[s{i}]" for i in range(n)) + f"amix=inputs={n}:normalize=0[sx]",
      f"[v][m][sx]amix=inputs=3:normalize=0:duration=longest,atrim=0:{DUR},alimiter=limit=0.93,asetpts=PTS-STARTPTS[a]"]
subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", R, "-i", VOZ, "-i", MUS, *ins, "-filter_complex", ";".join(fc),
                "-map", "0:v", "-map", "[a]", "-c:v", "copy", "-c:a", "aac", "-b:a", "192k", "-t", str(DUR), OUT], check=True)
print("Listo:", OUT, f"(música {gm:+.1f} dB)")
