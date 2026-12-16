#!/usr/bin/env python3
# Collage animado de fotos de obra (aires acondicionados). Genera public/index.html y plan.json (sonidos).
import json, os, random, sys
random.seed(7)
DIR = os.path.dirname(os.path.abspath(__file__))
VAR = sys.argv[1] if len(sys.argv) > 1 else "azul"
PAL = {"rojo": {"BG": "#e0262e", "PILL": "#e0262e", "ACC": "#e0262e", "INK": "#e0262e", "SUB": "#fff", "NUM": "rgba(255,255,255,.18)"},
       "azul": {"BG": "linear-gradient(165deg,#3aa0ff 0%,#1272e6 100%)", "PILL": "#1677e8", "ACC": "#ffa21f", "INK": "#1677e8",
                "SUB": "#ffd08a", "NUM": "rgba(255,190,90,.30)"}}[VAR]

# (foto, etiqueta) por sección, en orden cronológico
SECCIONES = [
    ("01", "Preinstalación", "La obra desde cero", [(15, "Cañerías por losa"), (13, "Salidas a la terraza"), (12, None),
                                                    (14, "Caños embutidos"), (11, "Paredes picadas"), (10, "Caja lista para el equipo")]),
    ("02", "Retiro de equipos", "De la casa anterior", [(2, "Desmontaje en altura"), (3, None), (1, "Equipos cargados")]),
    ("03", "Montaje", "En la obra nueva", [(4, "Llegamos a la obra"), (9, "Montaje"), (8, "Funcionando"),
                                             (7, None), (6, "Listo"), (5, "Exteriores en la terraza")]),
]
PORTRAIT = {1, 2, 3, 4, 5, 6, 7, 8, 9}
T_FOTO, T_ULT, T_TIT = 1.6, 1.9, 1.35

def card_size(f):
    return (860, 1147) if f in PORTRAIT else (960, 720)

cards, bgs, titles, sfx = [], [], [], []
t = 0.0
# gancho: "De esto…" (obra picada) → "…a esto." (equipo funcionando)
hook = [{"foto": 14, "t": 0.0, "txt": "De esto…", "kind": "sf"}, {"foto": 8, "t": 1.35, "txt": "…a esto.", "kind": "kw"}]
for i, h in enumerate(hook):
    w, hh = card_size(h["foto"])
    cards.append({"id": f"h{i}", "foto": h["foto"], "w": w, "h": hh, "rot": [-3, 2.5][i], "tin": h["t"], "tout": 2.7,
                  "dir": [0, 1][i], "label": None})
    bgs.append({"foto": h["foto"], "t": h["t"]})
    sfx.append(("whoosh", h["t"] + 0.12 if i else 0.05))
t = 2.7
n = 0
for num, tit, sub, fotos in SECCIONES:
    titles.append({"num": num, "tit": tit, "sub": sub, "t": t, "d": T_TIT})
    sfx.append(("swish", t + 0.05)); sfx.append(("swish", t + T_TIT - 0.25))
    t += T_TIT - 0.25
    sec_start = t
    for k, (f, lab) in enumerate(fotos):
        d = T_ULT if k == len(fotos) - 1 else T_FOTO
        w, h = card_size(f)
        rot = round(random.uniform(-4, 4), 1)
        cards.append({"id": f"c{n}", "foto": f, "w": w, "h": h, "rot": rot, "tin": round(t, 3), "tout": None,
                      "dir": n % 3, "label": lab, "sec": num})
        bgs.append({"foto": f, "t": round(t, 3)})
        sfx.append(("whoosh", t + 0.12))
        if lab: sfx.append(("clic", t + 0.42))
        n += 1
        t += d
    for c in cards:
        if c.get("sec") == num: c["tout"] = round(t, 3)
    t = round(t, 3)

# cierre
OUT = t
sfx.append(("swish", OUT + 0.05)); sfx.append(("ping", OUT + 0.75)); sfx.append(("clic", OUT + 1.9))
sfx.append(("whoosh", OUT + 4.2)); sfx.append(("ping", OUT + 4.75))
DUR = round(OUT + 7.6, 2)

D = {"cards": cards, "bgs": bgs, "titles": titles, "hook": hook, "out": OUT, "dur": DUR}

html = open(os.path.join(DIR, "index.tpl.html")).read()
cards_html = "\n".join(
    f'<div class="card" id="{c["id"]}" style="width:{c["w"]+28}px;height:{c["h"]+28}px;margin-left:{-(c["w"]+28)//2}px;margin-top:{-(c["h"]+28)//2}px">'
    f'<div class="ph" style="width:{c["w"]}px;height:{c["h"]}px"><img src="fotos/f{c["foto"]}.jpg" style="width:{c["w"]}px;height:{c["h"]}px"></div><div class="dim"></div></div>'
    for c in cards)
bgs_html = "\n".join(f'<img class="bg" id="bg{i}" src="fotos/b{b["foto"]}.jpg">' for i, b in enumerate(bgs))
html = html.replace("__DUR__", str(DUR)).replace("__CARDS__", cards_html).replace("__BGS__", bgs_html) \
           .replace("__DATA__", json.dumps(D, ensure_ascii=False))
for k, v in PAL.items(): html = html.replace("__" + k + "__", v)
open(os.path.join(DIR, "public", "index.html"), "w").write(html)
json.dump({"dur": DUR, "sfx": sfx}, open(os.path.join(DIR, "plan.json"), "w"), indent=0)
print("dur", DUR, "cards", len(cards), "out", OUT)
