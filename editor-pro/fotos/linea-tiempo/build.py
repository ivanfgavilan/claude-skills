#!/usr/bin/env python3
# "Marzo → Diciembre": fotos a pantalla completa, línea de tiempo arriba, antes/después con cortina.
import json, os
DIR = os.path.dirname(os.path.abspath(__file__))
AZUL, NAR = "#1677e8", "#ffa21f"

S = []   # tomas: {foto, t, d, label, kind}
sfx = []
def shot(f, t, d, label=None, kind="foto", **kw):
    S.append(dict(foto=f, t=round(t, 3), d=round(d, 3), label=label, kind=kind, **kw))
    sfx.append(("whoosh", t + 0.05))
    if label: sfx.append(("clic", t + 0.35))

# gancho
shot("p23", 0.0, 1.25, kind="hook")
shot("p35", 1.25, 1.85, kind="hook")
sfx.append(("ping", 2.1))
HOOK = [{"t": 0.12, "txt": "MARZO", "c": NAR}, {"t": 1.33, "txt": "DICIEMBRE", "c": AZUL}]

CARDS = [{"t": 3.0, "num": "01", "mes": "MARZO", "sub": "Preinstalación"}]
for c in CARDS:
    sfx.append(("swish", c["t"] + 0.05)); sfx.append(("swish", c["t"] + 1.0))

# marzo
t = 4.0
shot("burst", t, 2.0, "Picado de pared", kind="burst"); t += 2.0
for f, lab, d in [("p23", "Caja para equipo", 1.5), ("p19", "Cañerías embutidas", 1.5), ("p24", "Cañerías por losa", 1.5),
                  ("p18", "Desagüe previsto", 1.5), ("p34", "Antes del revoque", 1.4), ("p26", None, 1.2),
                  ("p25", "Revoque terminado", 1.4)]:
    shot(f, t, d, lab); t += d
INTER = round(t, 3)  # 16.0
for i in range(9): sfx.append(("tick", INTER + 0.25 + i * 0.15))
sfx.append(("ping", INTER + 1.75)); sfx.append(("swish", INTER + 2.75))

# diciembre: antes / después
t = 19.0
shot("p22", t, 3.0, "Ménsula y conexión", kind="slider", after="p28", lab2="Equipo montado", rev=1.25)
sfx.append(("swish", t + 1.25)); sfx.append(("clic", t + 2.05)); t += 3.0
shot("p21", t, 3.0, "Equipo protegido", kind="slider", after="p35", lab2="Listo", rev=1.25)
sfx.append(("swish", t + 1.25)); sfx.append(("clic", t + 2.05)); t += 3.0
shot("p17", t, 1.7, "Terminado"); t += 1.7
OUT = round(t, 3)
sfx.append(("swish", OUT + 0.05)); sfx.append(("ping", OUT + 0.9)); sfx.append(("clic", OUT + 1.7))
LOGO = round(OUT + 3.5, 3)
sfx.append(("whoosh", LOGO + 0.05)); sfx.append(("ping", LOGO + 0.6))
DUR = round(LOGO + 3.5, 2)

D = dict(shots=S, hook=HOOK, cards=CARDS, inter=INTER, out=OUT, logo=LOGO, dur=DUR, hud=[4.0, OUT])
html = open(os.path.join(DIR, "index.tpl.html")).read()
html = html.replace("__DUR__", str(DUR)).replace("__DATA__", json.dumps(D, ensure_ascii=False)) \
           .replace("__AZUL__", AZUL).replace("__NAR__", NAR)
open(os.path.join(DIR, "public", "index.html"), "w").write(html)
json.dump({"dur": DUR, "sfx": sfx}, open(os.path.join(DIR, "plan.json"), "w"), indent=0)
print("dur", DUR, "inter", INTER, "out", OUT, "logo", LOGO)
