# Pone los efectos de sonido solos (reglas de editor), arma la música de fondo y mezcla con la voz.
# Uso: python3 sonidos.py <carpeta-proyecto> <render.mp4> <salida.mp4>
# Lee plan.json (lo escribe armar.py), words.json y proyecto.json ("musica", "sin_auto", "sonidos_extra").
import json, os, re, struct, subprocess, sys, wave

DIR, RENDER, SALIDA = sys.argv[1], sys.argv[2], sys.argv[3]
BIB = os.path.expanduser("~/Documents/Editor-Pro/sonidos/biblioteca")
SR = 44100
P = json.load(open(os.path.join(DIR, "plan.json")))
PR = json.load(open(os.path.join(DIR, "proyecto.json")))
W = json.load(open(os.path.join(DIR, "words.json")))
CAT = json.load(open(os.path.join(BIB, "catalogo.json")))["sonidos"]
END = P["end"]
buf = [0.0] * int(SR * (END + 2))
uso = {}

def elegir(cat):
    """Va rotando entre las variantes de una categoría para que no suene siempre igual."""
    vs = [s for s in CAT if s["cat"] == cat]
    if not vs: return None
    k = uso.get(cat, 0); uso[cat] = k + 1
    return vs[k % len(vs)]

cache = {}
def muestras(rel):
    if rel not in cache:
        w = wave.open(os.path.join(BIB, rel))
        cache[rel] = [x / 32768 for x in struct.unpack("<%dh" % w.getnframes(), w.readframes(w.getnframes()))]
    return cache[rel]

log = []
def add(t, cat, g, max_dur=None):
    s = elegir(cat)
    if not s: log.append(f"  (falta categoría «{cat}» en la biblioteca, se saltea {t:.1f}s)"); return
    d = muestras(s["archivo"])
    if max_dur: d = d[: int(max_dur * SR)]
    i0 = int((t - s["pico"]) * SR)  # el golpe del sonido cae justo en t
    n = len(d)
    for i, x in enumerate(d):
        j = i0 + i
        if 0 <= j < len(buf):
            fade = min(1, (n - i) / (0.03 * SR))  # cola suave si se recortó
            buf[j] += x * g * fade
    log.append(f"  {t:5.1f}s  {cat:12s} {s['archivo']}")

# 1 · whoosh en cada entrada/salida de stock
cortes = sorted({round(s, 2) for _, s, d in P["stock"]} | {round(s + d, 2) for _, s, d in P["stock"]})
for t in cortes:
    if t < END - 0.2: add(t, "whoosh", 0.55)

# 2 · clic en cada palabra clave; si tiene número/% o es la última (el CTA), suma un swish
claves = P["keys"]
for k, t in enumerate(claves):
    add(t, "clic", 0.9)
    palabra = next((w["t"] for w in W if abs(w["s"] - t) < 0.01), "")
    if re.search(r"\d|%", palabra) or k == len(claves) - 1:
        add(t, "swish", 0.35)

# 3 · sonidos "de objeto" por palabra dicha (máx. 1 por categoría cada 8 s)
AUTO = [("dinero", r"^(d[oó]lares|plata|usd|guita|pesos)", 0.5),
        ("notificacion", r"^(mensajes?|whatsapp|escribime|dm)", 0.45),
        ("camara", r"^(fotos?)$", 0.4),
        ("error", r"^(mentira|falso|error)", 0.4)]
if not PR.get("sin_auto"):
    ultimo = {}
    for w in W:
        t = w["t"].lower().strip("¿?.,!")
        for cat, rx, g in AUTO:
            if re.search(rx, t) and w["s"] - ultimo.get(cat, -99) > 8:
                add(w["s"], cat, g); ultimo[cat] = w["s"]

# 4 · los que pidió Claude a mano: [segundo, categoría, volumen, (duración máx)]
for e in P.get("extra", []):
    add(e[0], e[1], e[2], e[3] if len(e) > 3 else None)

with wave.open(os.path.join(DIR, "sfx.wav"), "wb") as w:
    w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR)
    w.writeframes(b"".join(struct.pack("<h", int(max(-1, min(1, x)) * 32767)) for x in buf))
print("Sonidos puestos:"); print("\n".join(log))

# música: la elegida en proyecto.json o la primera de la biblioteca, a ~ -27 LUFS (se percibe, sin tapar la voz)
ms = [s for s in CAT if s["cat"] == "musica"]
mus = next((s for s in ms if PR.get("musica") and PR["musica"] in s["archivo"]), ms[0] if ms else None)
ff = ["ffmpeg", "-hide_banner", "-loglevel", "error", "-y"]
if mus:
    src = os.path.join(BIB, mus["archivo"])
    r = subprocess.run(["ffmpeg", "-hide_banner", "-i", src, "-af", "ebur128=framelog=quiet", "-f", "null", "-"], capture_output=True, text=True).stderr
    lufs = float(re.findall(r"I:\s+(-?[\d.]+) LUFS", r)[-1])
    gain = PR.get("musica_lufs", -27) - lufs
    subprocess.run(ff + ["-i", src, "-t", str(END + 1), "-af",
                         f"volume={gain:.1f}dB,afade=t=in:d=0.6,afade=t=out:st={END - 1.5:.2f}:d=1.5", "-ar", str(SR), "-ac", "2",
                         os.path.join(DIR, "musica-bed.wav")], check=True)
    print(f"Música: {mus['archivo']} ({gain:+.1f} dB)")
    entradas = ["-i", RENDER, "-i", os.path.join(DIR, "sfx.wav"), "-i", os.path.join(DIR, "musica-bed.wav")]
    fc = "[0:a]loudnorm=I=-16:TP=-1.5:LRA=11,aresample=44100[v];[1:a]volume=0.8,apad[s];[2:a]apad[m];[v][s][m]amix=inputs=3:normalize=0:duration=first,alimiter=limit=0.93[a]"
else:
    entradas = ["-i", RENDER, "-i", os.path.join(DIR, "sfx.wav")]
    fc = "[0:a]loudnorm=I=-16:TP=-1.5:LRA=11,aresample=44100[v];[1:a]volume=0.8,apad[s];[v][s]amix=inputs=2:normalize=0:duration=first,alimiter=limit=0.93[a]"
subprocess.run(ff + entradas + ["-filter_complex", fc, "-map", "0:v", "-map", "[a]", "-c:v", "copy", "-c:a", "aac", "-b:a", "192k", SALIDA], check=True)
print("Listo:", SALIDA)
