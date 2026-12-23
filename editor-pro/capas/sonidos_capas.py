# Fabrica los sonidos del estilo "capas" (golpe grave, subida, campanita, burbuja) y los mezcla con la voz del render.
# Uso: python3 sonidos_capas.py render.mp4 salida.mp4 eventos.json   eventos = [[segundo, "golpe|subida|campana|burbuja", volumen], …]
# "subida" termina justo en el segundo indicado (va antes del corte grande). Los demás arrancan ahí.
import array, json, math, random, subprocess, sys, wave
R, SAL, EV = sys.argv[1:4]; SR = 44100; random.seed(3); PI2 = 2 * math.pi
def golpe():
    o, f = [], 0
    for i in range(int(.42 * SR)):
        t = i / SR; f += (48 + 130 * math.exp(-t * 26)) / SR
        o.append(math.sin(PI2 * f) * math.exp(-t * 9) * min(1, t * 400) + .12 * random.uniform(-1, 1) * math.exp(-t * 120))
    return o
def subida():
    o, lp, f, n = [], 0, 0, int(.6 * SR)
    for i in range(n):
        k = i / n; lp += (.02 + .16 * k * k) * (random.uniform(-1, 1) - lp); f += (55 + 60 * k) / SR
        o.append((lp * 1.5 + .5 * math.sin(PI2 * f)) * k ** 2.2 * min(1, (n - i) / 500))
    return o
def campana():
    return [sum(a * math.sin(PI2 * fr * i / SR) * math.exp(-i / SR * d) for fr, a, d in ((2100, .5, 7), (4200, .35, 5), (8450, .15, 4))) * min(1, i / 60) for i in range(int(.9 * SR))]
def burbuja():
    o, f = [], 0
    for i in range(int(.07 * SR)):
        t = i / SR; f += (700 + 9000 * t) / SR; o.append(math.sin(PI2 * f) * math.exp(-t * 55) * min(1, t * 900))
    return o
S = {"golpe": golpe(), "subida": subida(), "campana": campana(), "burbuja": burbuja()}
dur = float(subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", R], capture_output=True, text=True).stdout)
buf = [0.0] * int(SR * (dur + 1))
for t, n, g in json.load(open(EV)):
    d = S[n]; i0 = int(t * SR) - (len(d) if n == "subida" else 0)
    for i, x in enumerate(d):
        if 0 <= i0 + i < len(buf): buf[i0 + i] += x * g
with wave.open(SAL + ".sfx.wav", "wb") as w:
    w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR); w.writeframes(array.array("h", [int(max(-1, min(1, x)) * 32767) for x in buf]).tobytes())
subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", R, "-i", SAL + ".sfx.wav", "-filter_complex",
    "[0:a]loudnorm=I=-16:TP=-1.5:LRA=11,aresample=44100[v];[1:a]apad[s];[v][s]amix=inputs=2:normalize=0:duration=first,alimiter=limit=0.8:level=false[a]",
    "-map", "0:v", "-map", "[a]", "-c:v", "libx264", "-crf", "17", "-preset", "medium", "-pix_fmt", "yuv420p", "-color_primaries", "bt709", "-color_trc", "bt709", "-colorspace", "bt709", "-c:a", "aac", "-b:a", "192k", "-movflags", "+faststart", SAL], check=True)
print("Listo:", SAL)
