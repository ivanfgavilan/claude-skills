# uso: python3 mezcla.py render.mp4 voz.mp3 musica.mp3 salida.mp4 [offset_musica]
import sys, subprocess, json, os, re, random
R, VOZ, MUS, OUT = sys.argv[1:5]; OFF = float(sys.argv[5]) if len(sys.argv) > 5 else 0.0
BIB = os.path.expanduser("~/Documents/Editor-Pro/sonidos/biblioteca"); CAT = json.load(open(BIB + "/catalogo.json"))["sonidos"]
DUR = 52.0; VOZ_FIN = 49.9
LAB = [0.12, 6.15, 8.78, 16.3, 19.55, 20.65, 24.15, 28.05, 32.6, 35.1, 37.4, 39.4, 41.1, 43.0]
SFX = [(t, "teclado", 0.30) for t in LAB] + [(t + 0.35, "teclado", 0.22) for t in LAB if t not in (19.55, 37.4)]
SFX += [(4.0, "whoosh", .5), (10.7, "whoosh", .45), (10.75, "swish", .6), (10.96, "clic", .8), (11.61, "clic", .8), (12.18, "clic", .8),
        (14.4, "clic", .8), (15.5, "notificacion", .35), (16.2, "whoosh", .4), (45.3, "whoosh", .5), (46.4, "notificacion", .45)]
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
voz = "[1:a]aresample=44100,aformat=channel_layouts=stereo,loudnorm=I=-15:TP=-1.5:LRA=9,adelay=0|0[v]"
n = len(SFX)
fc = [voz, mus] + fc + ["".join(f"[s{i}]" for i in range(n)) + f"amix=inputs={n}:normalize=0[sx]",
      f"[v][m][sx]amix=inputs=3:normalize=0:duration=longest,atrim=0:{DUR},alimiter=limit=0.93[a]"]
subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", R, "-i", VOZ, "-i", MUS, *ins, "-filter_complex", ";".join(fc),
                "-map", "0:v", "-map", "[a]", "-c:v", "copy", "-c:a", "aac", "-b:a", "192k", "-t", str(DUR), OUT], check=True)
print("Listo:", OUT, f"(música {gm:+.1f} dB)")
