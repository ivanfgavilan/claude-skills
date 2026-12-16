#!/usr/bin/env python3
# Prepara un video de FOTOS: crea ~/Documents/Editor-Pro/proyectos/<id>/ con public/ (fuentes, GSAP) y las fotos listas.
#   python3 preparar_fotos.py <id> <estilo: collage|linea-tiempo> <foto1> <foto2> ...   (las numera 1..N en el orden dado)
#   python3 preparar_fotos.py <id> <estilo> --logo <logo.jpg>                          (agrega fotos/logo.jpg)
# Por cada foto n deja:  f<n>.jpg (tarjeta, lado mayor 1600)  b<n>.jpg (fondo 1080x1920 desenfocado)  p<n>.jpg (pantalla completa 1080x1920)
# Además: originales/, hoja.jpg (contacto numerado) y duplicados.txt (pares casi iguales: revisalos antes de usarlos).
import os, sys, shutil, subprocess, itertools

SKILL = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
ID, ESTILO, args = sys.argv[1], sys.argv[2], sys.argv[3:]
DIR = os.path.expanduser(f"~/Documents/Editor-Pro/proyectos/{ID}")
PUB, FOT, ORI = f"{DIR}/public", f"{DIR}/public/fotos", f"{DIR}/originales"
for d in (FOT, ORI): os.makedirs(d, exist_ok=True)

def ff(*a): subprocess.run(["ffmpeg", "-hide_banner", "-loglevel", "error", "-y", *a], check=True)

# base: fuentes, GSAP, plantilla del estilo
for x in ("fonts", "vendor"):
    if not os.path.exists(f"{PUB}/{x}"): shutil.copytree(f"{SKILL}/plantilla/public/{x}", f"{PUB}/{x}")
shutil.copy(f"{SKILL}/plantilla/public/hyperframes.json", PUB)
for x in ("build.py", "index.tpl.html", "mezcla.py"):
    if not os.path.exists(f"{DIR}/{x}"): shutil.copy(f"{SKILL}/fotos/{ESTILO}/{x}", DIR)

if args[:1] == ["--logo"]:
    ff("-i", args[1], "-vf", "scale=1080:-2", "-q:v", "2", f"{FOT}/logo.jpg"); print("logo listo"); sys.exit()

for n, src in enumerate(args, 1):
    o = f"{ORI}/{n}.jpg"
    ff("-i", src, "-vf", "scale='min(2000,iw)':-2", "-q:v", "2", o)
    ff("-i", o, "-vf", "scale='if(gt(iw,ih),1600,-2)':'if(gt(iw,ih),-2,1600)',eq=contrast=1.05:saturation=1.1", "-q:v", "3", f"{FOT}/f{n}.jpg")
    ff("-i", o, "-vf", "scale=1080:1920:force_original_aspect_ratio=increase,crop=1080:1920,boxblur=40:2,eq=brightness=-0.12:saturation=1.1", "-q:v", "4", f"{FOT}/b{n}.jpg")
    ff("-i", o, "-vf", "scale=1080:1920:force_original_aspect_ratio=increase,crop=1080:1920,eq=contrast=1.06:saturation=1.12", "-q:v", "3", f"{FOT}/p{n}.jpg")
N = len(args)

# hoja de contacto numerada (para ordenar cronológicamente)
cols = 6
ins = sum((["-i", f"{ORI}/{n}.jpg"] for n in range(1, N + 1)), [])
fl = ";".join(f"[{i}]scale=200:300:force_original_aspect_ratio=decrease,pad=200:300:(ow-iw)/2:(oh-ih)/2[v{i}]" for i in range(N))
try:
    ff(*ins, "-filter_complex", fl + ";" + "".join(f"[v{i}]" for i in range(N)) +
       f"xstack=inputs={N}:layout=" + "|".join(f"{(i % cols) * 200}_{(i // cols) * 300}" for i in range(N)) + ":fill=black", f"{DIR}/hoja.jpg")
except Exception:
    pass
print(f"hoja: {DIR}/hoja.jpg (de izquierda a derecha y de arriba abajo = 1, 2, 3…)")

# duplicados casi iguales (miniatura 16x16 en gris)
try:
    from PIL import Image
    px = {n: list(Image.open(f"{ORI}/{n}.jpg").convert("L").resize((16, 16)).get_flattened_data() if hasattr(Image.Image, "get_flattened_data") else Image.open(f"{ORI}/{n}.jpg").convert("L").resize((16, 16)).getdata()) for n in range(1, N + 1)}
    dup = [(a, b) for a, b in itertools.combinations(px, 2) if sum(abs(x - y) for x, y in zip(px[a], px[b])) / 256 < 8]
    open(f"{DIR}/duplicados.txt", "w").write("\n".join(f"{a} ~ {b}" for a, b in dup))
    print("casi iguales:", dup or "ninguna")
except ImportError:
    print("(sin Pillow: no se buscaron duplicados)")
print("listo:", DIR)
