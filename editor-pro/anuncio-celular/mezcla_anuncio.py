# Mezcla final de un anuncio: voz + música que baja cuando habla + efectos (sintetizados y de la biblioteca propia).
# Uso: python3 mezcla_anuncio.py render.mp4 voz.m4a salida.mp4 plan.json
# plan.json = {"biblioteca": "carpeta", "musica": "musica/x.wav", "desde": seg, "vol_musica": .2, "sube_en": seg del cierre, "efectos": [[seg, "golpe|subida|campana|burbuja|carpeta/archivo.wav", volumen], …]}
import array, json, os, re, subprocess, sys, wave
R, VOZ, SAL, PL = sys.argv[1:5]; P = json.load(open(PL)); SR = 44100; B = os.path.expanduser(P["biblioteca"])
src = open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "../capas/sonidos_capas.py")).read(); src = src[src.index("import array"):src.index("dur = float")].replace("R, SAL, EV = sys.argv[1:4]; ", ""); G = {}; exec(src, G)
dur = float(subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", R], capture_output=True, text=True).stdout)
N = int(SR * dur); buf = array.array("d", bytes(8 * N)); memo = {}
def sonido(n):
    if n not in memo:
        d = list(G["S"][n]) if n in G["S"] else [x / 32768 for x in array.array("h", subprocess.run(["ffmpeg", "-v", "error", "-i", os.path.join(B, n), "-ac", "1", "-ar", str(SR), "-f", "s16le", "-"], capture_output=True, check=True).stdout)]
        p = max(1e-6, max(map(abs, d))); d = [x / p for x in d]
        if n not in G["S"]: k = next(i for i, x in enumerate(d) if abs(x) > .04); d = d[k:]  # sin silencio adelante: suena justo en su segundo
        memo[n] = d
    return memo[n]
for t, n, g in P["efectos"]:
    d = sonido(n); i0 = int(t * SR) - (len(d) if n == "subida" else 0)
    for i in range(max(0, -i0), min(len(d), N - i0)): buf[i0 + i] += d[i] * g
with wave.open(SAL + ".sfx.wav", "wb") as w: w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR); w.writeframes(array.array("h", [int(max(-1, min(1, x)) * 32000) for x in buf]).tobytes())
v, c, FO = P.get("vol_musica", .29), P["sube_en"], P.get("fundido", .45)
MUDO = "".join(f"*(1-{1-(x[2] if len(x)>2 else 0)}*min(1,max(0,(t-{x[0]}+0.15)/0.15))*min(1,max(0,({x[1]}+0.2-t)/0.2)))" for x in P.get("callar", []))   # [ini, fin, resto]: sin musica, o con ese resto (0-1)
CAD = P.get("voz", "highpass=f=70,equalizer=f=170:t=q:w=1:g=1.5,equalizer=f=650:t=q:w=1:g=-3,equalizer=f=3000:t=q:w=1:g=2.5,treble=g=1.5:f=9000,deesser=i=0.25,acompressor=threshold=0.1:ratio=3:attack=6:release=140:knee=4")
# la voz se lleva a nivel con una ganancia FIJA (loudnorm de una pasada bombea y ensucia)
I = float(re.findall(r"I:\s+(-?[\d.]+) LUFS", subprocess.run(["ffmpeg", "-hide_banner", "-i", VOZ, "-af", CAD + ",ebur128", "-f", "null", "-"], capture_output=True, text=True).stderr)[-1]); GV = -15.5 - I
subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", R, "-i", VOZ, "-ss", str(P.get("desde", 0)), "-i", os.path.join(B, P["musica"]), "-i", SAL + ".sfx.wav", "-filter_complex",
 f"[1:a]{CAD},volume={GV}dB,alimiter=limit=0.79:level=false,aresample={SR},apad,atrim=0:{dur},asplit[v][k];"
 f"[2:a]aresample={SR},atrim=0:{dur},loudnorm=I=-16:TP=-2,aresample={SR},volume='(if(lt(t,{c}),{v},{v}+{v}*1.6*min(1,(t-{c})/0.5))){MUDO}':eval=frame,afade=t=in:d=0.3,afade=t=out:st={dur-FO}:d={FO}[m0];[m0][k]sidechaincompress=threshold=0.06:ratio=2:attack=20:release=300[m];"
 f"[v][m][3:a]amix=inputs=3:normalize=0:duration=first,alimiter=limit=0.8:level=false[a]",
 "-map", "0:v", "-map", "[a]", "-c:v", "libx264", "-crf", "17", "-preset", "medium", "-pix_fmt", "yuv420p", "-color_primaries", "bt709", "-color_trc", "bt709", "-colorspace", "bt709", "-c:a", "aac", "-b:a", "192k", "-t", str(dur), "-movflags", "+faststart", SAL], check=True)
os.remove(SAL + ".sfx.wav"); print("Listo:", SAL)
