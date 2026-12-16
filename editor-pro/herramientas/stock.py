# Stock: buscar candidatos en Pexels, mostrarlos en una página para que el humano elija, bajar los elegidos y recortarlos.
#
#   python3 stock.py buscar <carpeta>              → lee pedidos_stock.json, arma stock/elegir.html con 6 opciones por toma
#   python3 stock.py bajar  <carpeta> "01=3 02=1"  → baja la opción elegida de cada toma a stock/<id>.mp4
#   python3 stock.py cortar <carpeta>              → recorta cada stock/<id>.* a public/stock/<id>.mp4 (1080x1920, 30 fps, sin audio)
#
# pedidos_stock.json: [{"id": "01", "segundo": 1.0, "dur": 1.8, "que": "calle arbolada", "buscar": ["tree lined street", "suburb street"], "desde": 0}]
# "desde" (opcional) = segundo del clip original desde donde se usa. Archivos bajados a mano también sirven: stock/01.mp4.
# Clave de Pexels (gratis, pexels.com/api): variable PEXELS_API_KEY o archivo ~/.config/editor-pro/pexels.key
import glob, html, json, os, subprocess, sys, urllib.parse, urllib.request

ACC, DIR = sys.argv[1], sys.argv[2]
PED = json.load(open(os.path.join(DIR, "pedidos_stock.json")))
SD = os.path.join(DIR, "stock"); os.makedirs(SD, exist_ok=True)
CAND = os.path.join(SD, "candidatos.json")

def clave():
    k = os.environ.get("PEXELS_API_KEY")
    p = os.path.expanduser("~/.config/editor-pro/pexels.key")
    if not k and os.path.exists(p): k = open(p).read().strip()
    if not k: sys.exit("Falta la clave de Pexels: guardala en ~/.config/editor-pro/pexels.key (ver SKILL.md).")
    return k

def api(q, k):
    url = "https://api.pexels.com/videos/search?" + urllib.parse.urlencode({"query": q, "orientation": "portrait", "per_page": 8, "size": "medium"})
    req = urllib.request.Request(url, headers={"Authorization": k, "User-Agent": "editor-pro/1.0"})
    return json.load(urllib.request.urlopen(req, timeout=30)).get("videos", [])

def buscar():
    k = clave(); out = {}
    for p in PED:
        vistos, ops = set(), []
        for q in p["buscar"]:
            for v in api(q, k):
                if v["id"] in vistos or v["duration"] < p["dur"] + 1: continue
                vistos.add(v["id"])
                fs = sorted([f for f in v["video_files"] if f.get("height") and f["height"] > f["width"]], key=lambda f: f["height"])
                if not fs: continue
                prev = next((f for f in fs if f["height"] >= 640), fs[0])
                hd = next((f for f in fs if f["height"] >= 1920), fs[-1])
                ops.append({"pexels": v["id"], "busqueda": q, "img": v["image"], "prev": prev["link"], "hd": hd["link"], "dur": v["duration"], "url": v["url"]})
            if len(ops) >= 6: break
        out[p["id"]] = ops[:6]
        print(f'{p["id"]} {p["que"]}: {len(out[p["id"]])} opciones')
    json.dump(out, open(CAND, "w"), indent=1)
    filas = []
    for p in PED:
        cards = "".join(
            f'<label class="op"><input type="radio" name="{p["id"]}" value="{i + 1}"{" checked" if i == 0 else ""}>'
            f'<video src="{html.escape(o["prev"])}" poster="{html.escape(o["img"])}" muted loop autoplay playsinline></video>'
            f'<b>{i + 1}</b><small>{html.escape(o["busqueda"])} · {o["dur"]}s</small></label>'
            for i, o in enumerate(out[p["id"]]))
        filas.append(f'<section><h2>{p["id"]} · {p["segundo"]:.1f}s · {html.escape(p["que"])}</h2>'
                     f'<p class="dice">{html.escape(p.get("dice", ""))}</p>'
                     f'<label class="op none"><input type="radio" name="{p["id"]}" value="0"><span>Ninguna<br>(la quito / la bajo yo)</span></label>{cards}</section>')
    ids = json.dumps([p["id"] for p in PED])
    page = f"""<!doctype html><html lang="es"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>Elegir stock</title><style>
:root{{--bg:#0f1115;--fg:#eef0f4;--mut:#9aa3b2;--ac:#ff2e40}} body{{margin:0;background:var(--bg);color:var(--fg);font:15px/1.4 system-ui,sans-serif}}
header{{position:sticky;top:0;background:#0f1115ee;padding:14px 16px;border-bottom:1px solid #222;display:flex;gap:12px;align-items:center;flex-wrap:wrap;z-index:2}}
header code{{background:#1b1f27;padding:8px 10px;border-radius:8px;font-size:15px}} button{{background:var(--ac);color:#fff;border:0;border-radius:8px;padding:9px 14px;font-weight:700;cursor:pointer}}
section{{padding:14px 16px;border-bottom:1px solid #1d2129}} h2{{margin:0 0 4px;font-size:17px}} .dice{{margin:0 0 10px;color:var(--mut);font-style:italic}}
section{{display:block}} .op{{display:inline-flex;flex-direction:column;align-items:center;width:150px;margin:0 8px 10px 0;vertical-align:top;cursor:pointer}}
.op video{{width:150px;height:266px;object-fit:cover;border-radius:10px;border:3px solid transparent;background:#000}}
.op input{{display:none}} .op input:checked+video,.op input:checked+span{{border-color:var(--ac)}} .op b{{margin-top:4px}} .op small{{color:var(--mut);text-align:center}}
.none span{{display:flex;align-items:center;justify-content:center;text-align:center;width:150px;height:266px;border-radius:10px;border:3px solid #333;color:var(--mut)}}
</style></head><body><header><b>Elegí una toma por momento</b><code id="out"></code><button id="cp">Copiar</button><span style="color:var(--mut)">y pegáselo a Claude</span></header>
{''.join(filas)}
<script>const ids={ids};function upd(){{document.getElementById('out').textContent=ids.map(i=>i+'='+(document.querySelector('input[name="'+i+'"]:checked')||{{value:0}}).value).join(' ')}}
document.addEventListener('change',upd);upd();document.getElementById('cp').onclick=()=>{{try{{navigator.clipboard.writeText(document.getElementById('out').textContent)}}catch(e){{}}}};</script></body></html>"""
    open(os.path.join(SD, "elegir.html"), "w").write(page)
    print("Página:", os.path.join(SD, "elegir.html"))

def bajar(sel):
    c = json.load(open(CAND))
    for par in sel.split():
        i, n = par.split("=")
        if n == "0": print(f"{i}: sin toma"); continue
        o = c[i][int(n) - 1]
        dst = os.path.join(SD, f"{i}.mp4")
        req = urllib.request.Request(o["hd"], headers={"User-Agent": "editor-pro/1.0"})
        with urllib.request.urlopen(req, timeout=120) as r, open(dst, "wb") as f: f.write(r.read())
        print(f"{i}: opción {n} ({o['url']}) → {dst}")

def cortar():
    os.makedirs(os.path.join(DIR, "public", "stock"), exist_ok=True)
    for p in PED:
        src = next(iter(sorted(glob.glob(os.path.join(SD, p["id"] + ".*")))), None)
        if not src or src.endswith(".json"): print(f'{p["id"]}: falta archivo, se saltea'); continue
        subprocess.run(["ffmpeg", "-hide_banner", "-loglevel", "error", "-y", "-ss", str(p.get("desde", 0.3)), "-t", str(p["dur"] + 0.4), "-i", src, "-an",
                        "-vf", "scale=1080:1920:force_original_aspect_ratio=increase,crop=1080:1920,fps=30,setparams=color_primaries=bt709:color_trc=bt709:colorspace=bt709",
                        "-color_primaries", "bt709", "-color_trc", "bt709", "-colorspace", "bt709", "-c:v", "libx264", "-crf", "19", "-preset", "fast", "-pix_fmt", "yuv420p",
                        os.path.join(DIR, "public", "stock", p["id"] + ".mp4")], check=True)
        print(f'{p["id"]}: listo')

{"buscar": buscar, "bajar": lambda: bajar(sys.argv[3]), "cortar": cortar}[ACC]()
