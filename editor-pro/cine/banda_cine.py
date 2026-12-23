# Banda sonora navideña dramática, sintetizada: ostinato de "Shchedryk" (Leontovych, 1916, dominio público; NO usar la letra en inglés),
# cuerdas graves que van creciendo, y efectos sobrios. Mezcla con la voz del render.
# Uso: python3 banda_cine.py render.mp4 salida.mp4 plan.json
# plan.json = {"tramos": [[inicio, fin, seg_por_negra, intensidad_inicial, intensidad_final]], "final": segundo_del_acorde, "efectos": [[seg, "impacto|subida|aire|latido", vol]]}
import array, json, math, random, subprocess, sys, wave
R, SAL, PL = sys.argv[1:4]; SR = 44100; P2 = 2 * math.pi; random.seed(4); P = json.load(open(PL)); sin, exp = math.sin, math.exp
dur = float(subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", R], capture_output=True, text=True).stdout)
N = int(SR * dur); mus = array.array("d", bytes(8 * N)); sfx = array.array("d", bytes(8 * N)); hz = lambda m: 440 * 2 ** ((m - 69) / 12)
memo = {}
def nota(tipo, m, d=0):
    k = (tipo, m, round(d, 2))
    if k not in memo:
        f = hz(m)
        if tipo == "piano": o = [sum(a * sin(P2 * f * h * (1 + .0004 * h * h) * i / SR) * exp(-i / SR * (2.6 + 1.7 * h)) for h, a in ((1, 1), (2, .5), (3, .26), (4, .13), (5, .07))) * min(1, i / 130) for i in range(int(1.1 * SR))]
        else:
            o, a, b = [], 0, 0
            for i in range(int(d * SR)):
                t = i / SR; x = sum(2 * ((f * e * t) % 1) - 1 for e in (.996, 1, 1.005)) / 3; c = .05 + .05 * min(1, t); a += c * (x - a); b += c * (a - b)
                o.append(b * min(1, t * 5) * min(1, (d - t) * 6))
        memo[k] = o
    return memo[k]
def poner(b, d, t, g):
    i0 = int(t * SR)
    for i in range(max(0, -i0), min(len(d), N - i0)): b[i0 + i] += d[i] * g
MOT = [(0, 79), (1, 78), (1.5, 79), (2, 76)]  # sol fa# sol mi
BAJ = [40, 38, 36, 35]; ACO = [(52, 59, 64), (50, 57, 66), (48, 55, 64), (47, 59, 66)]
for a, z, q, g0, g1 in P["tramos"]:
    t, n = a, 0
    while t < z - .05:
        g = g0 + (g1 - g0) * (t - a) / (z - a)
        for x, m in MOT:
            if t + x * q < z: poner(mus, nota("piano", m), t + x * q, .5 * g + .12); (g > .55) and poner(mus, nota("piano", m + 12), t + x * q, .22 * g); (g > .3) and poner(mus, nota("piano", m - 12), t + x * q, .28 * g)
        d = min(3 * q + .15, max(.3, z - t)); poner(mus, nota("arco", BAJ[n % 4], d), t, 1.2 * g)
        if g > .3:
            for m in ACO[n % 4]: poner(mus, nota("arco", m, d), t, .55 * g)
        if g > .3: poner(mus, nota("piano", BAJ[n % 4]), t, .7 * g)
        t += 3 * q; n += 1
if P.get("final"):
    d = dur - P["final"]
    for m in (40, 52, 59, 64, 67, 71): poner(mus, nota("arco", m, d), P["final"], .6); poner(mus, nota("piano", m + 12), P["final"], .4)
def impacto():
    o, f, l = [], 0, 0
    for i in range(int(1.7 * SR)):
        t = i / SR; f += (36 + 70 * exp(-t * 16)) / SR; l += .035 * (random.uniform(-1, 1) - l); o.append(sin(P2 * f) * exp(-t * 2.8) * min(1, t * 200) + 1.6 * l * exp(-t * 5))
    return o
def subida(d=1.0):
    o, l, n = [], 0, int(d * SR)
    for i in range(n): k = i / n; l += (.01 + .12 * k * k) * (random.uniform(-1, 1) - l); o.append(l * 2 * k ** 2 * min(1, (n - i) / 700))
    return o
def aire(d=.75):
    o, l, n = [], 0, int(d * SR)
    for i in range(n): s = sin(math.pi * i / n); l += (.02 + .1 * s) * (random.uniform(-1, 1) - l); o.append(l * s * s * 1.5)
    return o
def latido():
    o, f = [], 0
    for i in range(int(.4 * SR)): t = i / SR; f += (42 + 30 * exp(-t * 30)) / SR; o.append(sin(P2 * f) * (exp(-t * 14) * min(1, t * 200) + (.7 * exp(-(t - .17) * 16) if t > .17 else 0)))
    return o
S = {"impacto": impacto(), "subida": subida(), "aire": aire(), "latido": latido()}
for t, n, g in P["efectos"]: poner(sfx, S[n], t - (1.0 if n == "subida" else .37 if n == "aire" else 0), g)  # la subida TERMINA en su segundo
for nom, b in (("musica", mus), ("efectos", sfx)):
    pico = max(1e-6, max(abs(x) for x in b)) if nom == "musica" else max(1.0, max(abs(x) for x in b))
    with wave.open(nom + ".wav", "wb") as w: w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR); w.writeframes(array.array("h", [int(x / pico * 31000) for x in b]).tobytes())
subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", R, "-i", "musica.wav", "-i", "efectos.wav", "-filter_complex",
 f"[0:a]loudnorm=I=-15.5:TP=-2:LRA=11,aresample=44100,asplit[v][k];[1:a]aecho=0.8:0.7:43|71|113|167|251:0.32|0.28|0.23|0.17|0.11,volume={P.get('vol_musica', .4)}[m0];[m0][k]sidechaincompress=threshold=0.05:ratio=2.5:attack=20:release=350[m];[2:a]volume={P.get('vol_efectos', .8)}[s];[v][m][s]amix=inputs=3:normalize=0:duration=first,alimiter=limit=0.8:level=false[a]",
 "-map", "0:v", "-map", "[a]", "-c:v", "libx264", "-crf", "17", "-preset", "medium", "-pix_fmt", "yuv420p", "-color_primaries", "bt709", "-color_trc", "bt709", "-colorspace", "bt709", "-c:a", "aac", "-b:a", "192k", "-movflags", "+faststart", SAL], check=True)
print("Listo:", SAL)
