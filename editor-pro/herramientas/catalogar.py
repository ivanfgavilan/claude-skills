# Ordena la biblioteca de sonidos.
# Lo que el usuario tira en ~/Documents/Editor-Pro/sonidos/entrada/ (mp3/wav/m4a de CapCut, Pixabay, Mixkit…)
# se corta en sonidos sueltos por silencios, se clasifica por el nombre del archivo y queda en biblioteca/<categoria>/,
# con catalogo.json (duración y en qué milisegundo pega cada sonido, para que el golpe caiga justo en el corte).
# Uso: python3 catalogar.py            (procesa solo lo nuevo)
import json, os, re, struct, subprocess, unicodedata, wave

RAIZ = os.path.expanduser("~/Documents/Editor-Pro/sonidos")
ENT, BIB = os.path.join(RAIZ, "entrada"), os.path.join(RAIZ, "biblioteca")
CAT_PATH = os.path.join(BIB, "catalogo.json")
SR = 44100

# palabra en el nombre del archivo → categoría (la primera que coincide gana)
REGLAS = [
    ("musica", r"music|musica|bed|lofi|lo-fi|chill|corporat|beat|instrumental|fondo"),
    ("dinero", r"caja|cash|ka-?ching|coin|moneda|dinero|money|registr"),
    ("teclado", r"teclad|keyboard|typing|escrib|tipe"),
    ("notificacion", r"notif|mensaje|message|whatsapp|ping|alert|sms|iphone"),
    ("camara", r"camara|cámara|shutter|foto|photo|obtur"),
    ("error", r"error|fail|wrong|buzz|incorrect|denied|bonk"),
    ("ding", r"ding|campan|bell|chime|success|correct|exito|logro"),
    ("riser", r"riser|subida|build|tension|swell|rise"),
    ("impacto", r"impact|golpe|boom|hit|punch|thud|bass|drop|stomp"),
    ("swish", r"swish|bamb|vara|whip|latigo|látigo|swipe"),
    ("whoosh", r"whoosh|woosh|swoosh|transici|transition|aire|wind"),
    ("pop", r"pop|bubble|burbuja|blip"),
    ("clic", r"clic|click|tap|mouse|rat[oó_]n|tick|toque"),
    ("glitch", r"glitch|static|estatica|digital|data"),
]

def cat_de(nombre):
    n = unicodedata.normalize("NFKD", nombre.lower())
    for c, rx in REGLAS:
        if re.search(rx, n): return c
    return "otros"

def a_wav(src, dst):
    subprocess.run(["ffmpeg", "-hide_banner", "-loglevel", "error", "-y", "-i", src, "-ac", "1", "-ar", str(SR), dst], check=True)

def leer(p):
    w = wave.open(p); return list(struct.unpack("<%dh" % w.getnframes(), w.readframes(w.getnframes())))

def escribir(p, d):
    with wave.open(p, "wb") as w:
        w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR)
        w.writeframes(struct.pack("<%dh" % len(d), *d))

def tramos(d, umbral=0.012, min_sil=0.12):
    """Divide en tramos con sonido separados por silencios (ventanas de 10 ms)."""
    hop = SR // 100; lim = umbral * 32768
    act = [max(abs(x) for x in d[i:i + hop]) > lim for i in range(0, len(d) - hop, hop)]
    out, ini, sil = [], None, 0
    for k, a in enumerate(act):
        if a:
            if ini is None: ini = k
            sil = 0
        elif ini is not None:
            sil += 1
            if sil * 0.01 >= min_sil: out.append((ini, k - sil + 1)); ini, sil = None, 0
    if ini is not None: out.append((ini, len(act)))
    return [(a * hop, b * hop) for a, b in out]

def pico(d):
    hop = SR // 100
    e = [sum(abs(x) for x in d[i:i + hop]) for i in range(0, max(1, len(d) - hop), hop)]
    return round(e.index(max(e)) * 0.01, 3) if e else 0

def main():
    os.makedirs(BIB, exist_ok=True)
    cat = json.load(open(CAT_PATH)) if os.path.exists(CAT_PATH) else {"procesados": [], "sonidos": []}
    nuevos = 0
    for f in sorted(os.listdir(ENT)):
        if f.startswith(".") or f in cat["procesados"]: continue
        if not f.lower().endswith((".mp3", ".wav", ".m4a", ".aac", ".ogg", ".flac")): continue
        c = cat_de(f)
        base = re.sub(r"[^a-z0-9]+", "-", unicodedata.normalize("NFKD", os.path.splitext(f)[0].lower()).encode("ascii", "ignore").decode()).strip("-")
        os.makedirs(os.path.join(BIB, c), exist_ok=True)
        tmp = os.path.join(BIB, ".tmp.wav"); a_wav(os.path.join(ENT, f), tmp)
        d = leer(tmp); os.remove(tmp)
        if c == "musica" or len(d) / SR > 20 and c not in ("teclado",):
            dst = os.path.join(BIB, "musica" if c == "musica" else c, base + ".wav")
            os.makedirs(os.path.dirname(dst), exist_ok=True); escribir(dst, d)
            cat["sonidos"].append({"cat": "musica" if c == "musica" else c, "archivo": os.path.relpath(dst, BIB), "dur": round(len(d) / SR, 2), "pico": 0, "origen": f})
        else:
            piezas = [(a, b) for a, b in tramos(d) if 0.04 <= (b - a) / SR <= (4.0 if c == "teclado" else 3.0)]
            if not piezas: piezas = [(0, min(len(d), 3 * SR))]
            for k, (a, b) in enumerate(piezas[:8]):
                a = max(0, a - SR // 200); b = min(len(d), b + SR // 50)  # 5 ms antes, 20 ms de cola
                seg = d[a:b]
                dst = os.path.join(BIB, c, f"{base}-{k + 1}.wav"); escribir(dst, seg)
                cat["sonidos"].append({"cat": c, "archivo": os.path.relpath(dst, BIB), "dur": round(len(seg) / SR, 3), "pico": pico(seg), "origen": f})
        cat["procesados"].append(f); nuevos += 1
        print(f"{c:13s} ← {f}")
    json.dump(cat, open(CAT_PATH, "w"), ensure_ascii=False, indent=1)
    cuenta = {}
    for s in cat["sonidos"]: cuenta[s["cat"]] = cuenta.get(s["cat"], 0) + 1
    print(f"\n{nuevos} archivo(s) nuevo(s). Biblioteca:", ", ".join(f"{k} {v}" for k, v in sorted(cuenta.items())))
    if "otros" in cuenta: print("Hay sonidos en «otros»: renombrá el archivo original con una palabra clara (whoosh, clic, pop, ding…) y volvé a correrlo.")

if __name__ == "__main__":
    main()
