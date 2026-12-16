# Arma public/index.html de un proyecto a partir de proyecto.json + words.json.
# Uso: python3 armar.py <carpeta-proyecto> [true|false]   (true = con subtítulos)
import json, os, shutil, sys

DIR = sys.argv[1]
SUBS = (sys.argv[2] if len(sys.argv) > 2 else "true") == "true"
AQUI = os.path.dirname(os.path.abspath(__file__))
PLANT = os.path.join(AQUI, "..", "plantilla")
P = json.load(open(os.path.join(DIR, "proyecto.json")))
W = json.load(open(os.path.join(DIR, "words.json")))
END = P["duracion"]

# assets fijos de la plantilla (fuentes, gsap, hyperframes.json)
for sub in ("fonts", "vendor"):
    shutil.copytree(os.path.join(PLANT, "public", sub), os.path.join(DIR, "public", sub), dirs_exist_ok=True)
shutil.copy(os.path.join(PLANT, "public", "hyperframes.json"), os.path.join(DIR, "public"))

# encuadre: escala sobre 1080x1920 y qué se recorta ("arriba" = se va el techo, "centro")
e = P.get("encuadre", {"escala": 1.0, "recorte": "centro"})
s = e["escala"]; w, h = 1080 * s, 1920 * s
left = -(w - 1080) / 2
top = -(h - 1920) if e.get("recorte") == "arriba" else -(h - 1920) / 2
encuadre = f"left: {left:.1f}px; top: {top:.1f}px; width: {w:.1f}px; height: {h:.1f}px;"
ox, oy = P.get("origen_zoom", [540, 600])

STOCK = P.get("stock", [])
ZOOM = P.get("zoom", [[0, 1.0]])
KEYS = P.get("claves", [])

key_at = {}
for t, sec, n in KEYS:
    i = next((i for i, w_ in enumerate(W) if w_["t"] == t and abs(w_["s"] - sec) < 0.35), None)
    if i is None: sys.exit(f"No encuentro la palabra clave «{t}» cerca de {sec}s en words.json")
    key_at[i] = n

# bloques de subtítulo: hasta 4 palabras; el texto chico queda arriba de la palabra clave
chunks, buf, i = [], [], 0
def flush():
    global buf
    if buf: chunks.append({"serif": buf, "kw": []}); buf = []
while i < len(W):
    if i in key_at:
        n = key_at[i]
        while len(buf) > 3: chunks.append({"serif": buf[:len(buf) - 3], "kw": []}); buf = buf[len(buf) - 3:]
        chunks.append({"serif": buf, "kw": W[i:i + n]}); buf = []; i += n; continue
    w_ = W[i]; nxt = W[i + 1] if i + 1 < len(W) else None
    buf.append(w_)
    punct = w_["t"][-1] in ".,?!"
    brk = not nxt or punct or len(buf) >= 4 or nxt["s"] - w_["e"] > 0.4
    if brk and nxt and (i + 1) in key_at and not punct and len(buf) <= 3:
        brk = False
    if brk: flush()
    i += 1
flush()
for k, c in enumerate(chunks):
    ws = c["serif"] + c["kw"]
    c["t0"] = ws[0]["s"]
    nx = chunks[k + 1]["serif"] + chunks[k + 1]["kw"] if k + 1 < len(chunks) else None
    c["t1"] = min(nx[0]["s"] if nx else END, ws[-1]["e"] + 0.8, END)
    c["serif"] = [{"t": x["t"].rstrip(".,"), "s": x["s"]} for x in c["serif"]]
    c["kw"] = [{"t": x["t"].strip("¿?.,!"), "s": x["s"]} for x in c["kw"]]

# plan.json lo usa sonidos.py
json.dump({"stock": STOCK, "keys": [c["kw"][0]["s"] for c in chunks if c["kw"]], "end": END,
           "extra": P.get("sonidos_extra", [])}, open(os.path.join(DIR, "plan.json"), "w"))

stock_html = "\n".join(
    f'        <div class="sw" id="w{n}"><video id="v{n}" class="clip" src="stock/{n}.mp4" muted playsinline data-start="{st}" data-duration="{d}" data-track-index="{3 + k % 2}"></video></div>'
    for k, (n, st, d) in enumerate(STOCK))
html = open(os.path.join(PLANT, "index.tpl.html")).read()
for a, b in {"__STOCK_HTML__": stock_html, "__ENCUADRE__": encuadre, "__ORIGEN__": f"{ox}px {oy}px",
             "__SUBS_TOP__": str(P.get("subs_top", 1300)), "__COLOR__": P.get("color_clave", "#ff2e40"), "__DUR__": str(END),
             "__DATA__": json.dumps({"subs": SUBS, "chunks": chunks, "stock": STOCK, "zoom": ZOOM, "end": END}, ensure_ascii=False)}.items():
    html = html.replace(a, b)
open(os.path.join(DIR, "public", "index.html"), "w").write(html)
for c in chunks:
    print(f'{c["t0"]:5.1f}-{c["t1"]:5.1f}  {" ".join(x["t"] for x in c["serif"])}  {"|| " + " ".join(x["t"] for x in c["kw"]) if c["kw"] else ""}')
