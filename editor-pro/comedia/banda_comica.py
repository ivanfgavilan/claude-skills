# Banda sonora cómica 100% sintetizada (sin librerías): música + efectos, y mezcla con la voz del render.
# Uso: python3 banda_comica.py render.mp4 salida.mp4 plan.json
# plan.json = {"musica": [[inicio, "navidad"|"puntitas"|"final", segundos_por_negra, fin]], "efectos": [[segundo, nombre, volumen]], "vol_musica": 0.2}
# "Jingle Bells" (1857) es de dominio público. "puntitas" es la misma melodía en menor y pellizcada, para la parte de los problemas.
import array, json, math, random, subprocess, sys, wave
R, SAL, PL = sys.argv[1:4]; SR = 44100; P2 = 2 * math.pi; random.seed(5); P = json.load(open(PL))
dur = float(subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", R], capture_output=True, text=True).stdout)
N = int(SR * dur); mus = array.array("d", bytes(8 * N)); sfx = array.array("d", bytes(8 * N))
sin, exp = math.sin, math.exp; hz = lambda m: 440 * 2 ** ((m - 69) / 12); rnd = lambda: random.uniform(-1, 1)
def gen(d, f): return [f(i / SR) for i in range(int(d * SR))]
def barrido(d, frec, amp, forma=sin):
    o, f = [], 0
    for i in range(int(d * SR)): t = i / SR; f += frec(t) / SR; o.append(forma(P2 * f) * amp(t))
    return o
def ruido(d, corte, amp, alto=False):
    o, l = [], 0
    for i in range(int(d * SR)): t = i / SR; x = rnd(); l += corte(t) * (x - l); o.append((x - l if alto else l) * amp(t))
    return o
def suma(*c):
    o = [0.0] * max(len(x) for x in c)
    for x in c:
        for i, v in enumerate(x): o[i] += v
    return o
memo = {}
def nota(inst, m):
    if (inst, m) not in memo:
        f = hz(m)
        if inst == "campanita": d = gen(.8, lambda t: (sin(P2 * f * t) * exp(-t * 6) + .35 * sin(P2 * f * 2.76 * t) * exp(-t * 14) + .15 * sin(P2 * f * 5.4 * t) * exp(-t * 26)) * min(1, t * 900))
        elif inst == "pizz": d = gen(.3, lambda t: sum(sin(P2 * f * k * t) * exp(-t * (13 + 7 * k)) / k for k in range(1, 6)) * min(1, t * 700))
        else: d = gen(.32, lambda t: (sin(P2 * f * t) + .5 * sin(P2 * 2 * f * t) + .2 * sin(P2 * 3 * f * t)) * exp(-t * 9) * min(1, t * 300))
        memo[inst, m] = d
    return memo[inst, m]
cascabel = gen(.11, lambda t: (sum(sin(P2 * f * t) for f in (5230, 6410, 7790, 9120)) * .16 + rnd() * .25) * exp(-t * 38))
def poner(buf, d, t, g, fin=1e9):
    i0 = int(t * SR); lim = min(N, int(fin * SR) if fin < 1e8 else N)
    for i, v in enumerate(d):
        if 0 <= i0 + i < lim: buf[i0 + i] += v * g
E, D, C, F, G = 76, 74, 72, 77, 79
A = [[(E,1),(E,1),(E,2)], [(E,1),(E,1),(E,2)], [(E,1),(G,1),(C,1.5),(D,.5)], [(E,4)]]
B = [[(F,1),(F,1),(F,1.5),(F,.5)], [(F,1),(E,1),(E,1),(E,.5),(E,.5)]]
MEL = A + B + [[(E,1),(D,1),(D,1),(E,1)], [(D,2),(G,2)]] + A + B + [[(G,1),(G,1),(F,1),(D,1)], [(C,4)]]
AC = "C C C C F C D G C C C C F C G C".split(); BAJ = {"C": (48, 43), "F": (41, 48), "G": (43, 50), "D": (50, 45)}; TRI = {"C": (64, 67), "F": (65, 69), "G": (65, 71), "D": (66, 69)}
men = lambda m: m - 1 if m % 12 in (4, 9, 11) else m
for ini, modo, q, fin in P["musica"]:
    comp = list(range(16)) if modo != "final" else list(range(4)) + list(range(8, 16)); t = ini; pt = modo == "puntitas"
    for k in comp:
        x = t
        for m, d in MEL[k]:
            if x < fin: poner(mus, nota("pizz" if pt else "campanita", men(m) - 12 if pt else m), x, 1.0 if pt else .8, fin)
            if x < fin and not pt: poner(mus, nota("pizz", m - 12), x, .45, fin)
            x += d * q
        for b in range(4):
            if t + b * q >= fin: break
            if modo == "final" and k == 15 and b: break
            poner(mus, nota("bajo", BAJ[AC[k]][b // 2]) if b % 2 == 0 else suma(*[nota("pizz", men(v) if pt else v) for v in TRI[AC[k]]]), t + b * q, (.8 if b % 2 == 0 else .3), fin)
            if not pt:
                poner(mus, cascabel, t + b * q, .9, fin); poner(mus, cascabel, t + (b + .5) * q, .45, fin)
        t += 4 * q
sierra = lambda x: 2 * ((x / P2) % 1) - 1
def acorde(ms, d, br, amp): return ruidoso([sum(sierra(P2 * hz(m) * (1 + e) * i / SR) for m in ms for e in (-.004, .004)) / (2 * len(ms)) * amp(i / SR) for i in range(int(d * SR))], br)
def ruidoso(d, k):
    o, a, b = [], 0, 0
    for x in d: a += k * (x - a); b += k * (a - b); o.append(b)
    return o
S = {
 "pop": lambda: barrido(.09, lambda t: 420 + 7000 * t, lambda t: exp(-t * 40) * min(1, t * 900)),
 "aviso": lambda: suma(nota("campanita", 88), [0.0] * int(.11 * SR) + nota("campanita", 93)),
 "boing": lambda: barrido(.6, lambda t: 170 + 120 * t + 70 * sin(P2 * 13 * t) * exp(-t * 3), lambda t: exp(-t * 6) * min(1, t * 500), lambda x: sin(x) + .4 * sin(2 * x) + .2 * sin(3 * x)),
 "fiu": lambda: ruido(.3, lambda t: .05 + .5 * sin(math.pi * t / .3), lambda t: sin(math.pi * t / .3) ** 2 * 1.3),
 "caida": lambda: barrido(.34, lambda t: 1700 - 3600 * t, lambda t: .6 * min(1, t * 60) * min(1, (.34 - t) * 40)),
 "plaf": lambda: suma(ruido(.32, lambda t: .35 * exp(-t * 14) + .03, lambda t: 1.9 * exp(-t * 13)), barrido(.2, lambda t: 210 * exp(-t * 14) + 55, lambda t: exp(-t * 15)), [0.0] * int(.05 * SR) + ruido(.12, lambda t: .12 + .1 * sin(P2 * 34 * t), lambda t: 1.4 * exp(-t * 22))),
 "sello": lambda: suma(barrido(.2, lambda t: 60 + 120 * exp(-t * 40), lambda t: exp(-t * 17)), ruido(.05, lambda t: .4, lambda t: .7 * exp(-t * 70))),
 "tachan": lambda: suma(acorde((36, 43, 48, 51, 54), 1.0, .12, lambda t: 2.4 * exp(-t * 3) * min(1, t * 90)), barrido(.4, lambda t: 45 + 90 * exp(-t * 20), lambda t: 1.1 * exp(-t * 8))),
 "coro": lambda: acorde((60, 64, 67, 72, 76), 1.15, .09, lambda t: 1.5 * min(1, t * 9) * min(1, (1.15 - t) * 3) * (1 + .12 * sin(P2 * 5.5 * t))),
 "rayon": lambda: suma(barrido(.36, lambda t: 500 + 1500 * abs(sin(P2 * 3.2 * t)), lambda t: .4 * min(1, (.36 - t) * 12), sierra), ruido(.36, lambda t: .2 + .3 * abs(sin(P2 * 3.2 * t)), lambda t: .9 * min(1, (.36 - t) * 12))),
 "grillos": lambda: gen(1.0, lambda t: sin(P2 * 4300 * t) * max(0, sin(P2 * 24 * t)) * (1 if (t % .5) < .24 else 0) * .7),
 "pitido": lambda: gen(.11, lambda t: sin(P2 * 990 * t) * min(1, t * 300) * min(1, (.11 - t) * 100)),
 "brillo": lambda: suma(*[[0.0] * int(k * .055 * SR) + nota("campanita", 84 + n) for k, n in enumerate((0, 4, 7, 12, 16))]),
 "clic": lambda: ruido(.03, lambda t: .6, lambda t: 1.4 * exp(-t * 160)),
 "rueda": lambda: suma(*[[0.0] * int(k * .042 * SR) + gen(.025, lambda t: sin(P2 * 1500 * t) * exp(-t * 150)) for k in range(20)]),
 "chorro": lambda: barrido(1.0, lambda t: 240 + 90 * sin(P2 * 7 * t) + 160 * t, lambda t: .6 * abs(sin(P2 * 7 * t)) * min(1, (1 - t) * 5)),
}
hecho = {}
for t, n, g in P["efectos"]:
    if n not in hecho: hecho[n] = S[n]()
    poner(sfx, hecho[n], t, g)
for nom, b in (("musica", mus), ("efectos", sfx)):
    pico = max(1.9, max(abs(x) for x in b))
    with wave.open(f"{nom}.wav", "wb") as w: w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR); w.writeframes(array.array("h", [int(max(-1, min(1, x * .95 / pico)) * 32767) for x in b]).tobytes())
subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", R, "-i", "musica.wav", "-i", "efectos.wav", "-filter_complex",
 f"[0:a]loudnorm=I=-15.5:TP=-2:LRA=11,aresample=44100,asplit[v][k];[1:a]volume={P.get('vol_musica', .4)}[m0];[m0][k]sidechaincompress=threshold=0.04:ratio=3:attack=15:release=260[m];[2:a]volume={P.get('vol_efectos', 1)}[s];[v][m][s]amix=inputs=3:normalize=0:duration=first,alimiter=limit=0.8:level=false[a]",
 "-map", "0:v", "-map", "[a]", "-c:v", "libx264", "-crf", "17", "-preset", "medium", "-pix_fmt", "yuv420p", "-color_primaries", "bt709", "-color_trc", "bt709", "-colorspace", "bt709", "-c:a", "aac", "-b:a", "192k", "-movflags", "+faststart", SAL], check=True)
print("Listo:", SAL)
