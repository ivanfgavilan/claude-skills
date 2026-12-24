#!/usr/bin/env python3
"""Segundo corte, sin silencios: aplica la MISMA lista de pedazos al video, a la silueta y a la voz (quedan alineados al cuadro).

uso: corte_al_ras.py pedazos.json base.mp4 persona.webm carpeta_salida ["filtro de color para el fondo"]
pedazos.json = [[desde, hasta], …] en segundos de base.mp4 (múltiplos de 1/30). Deja fondo.mp4, p.webm y voz.m4a.
La misma lista va como 2.º parámetro de Motor(DUR, pedazos, true): la línea de tiempo se sigue escribiendo en tiempos viejos.
"""
import array, json, subprocess, sys
if len(sys.argv) < 5: sys.exit(__doc__)
K = json.load(open(sys.argv[1])); base, per, out = sys.argv[2:5]; color = sys.argv[5] if len(sys.argv) > 5 else "null"
fr = [(round(a * 30), round(b * 30)) for a, b in K]; n = len(fr)
sel = "+".join(f"between(n,{a},{b - 1})" for a, b in fr)
bt = "-color_primaries bt709 -color_trc bt709 -colorspace bt709".split()
subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", base, "-vf", f"select='{sel}',setpts=N/30/TB,{color},format=yuv420p", "-an", "-r", "30", "-c:v", "libx264", "-crf", "16", "-preset", "fast", "-g", "30", *bt, out + "/fondo.mp4"], check=True)
# silueta: el color sale del MISMO fondo ya corregido y de persona.webm solo la transparencia -> el borde del pelo no se nota
P = subprocess.Popen(["ffmpeg", "-v", "error", "-y", "-c:v", "libvpx-vp9", "-i", per, "-i", out + "/fondo.mp4", "-filter_complex", f"[0:v]setpts=N/30/TB,select='{sel}',setpts=N/30/TB,format=yuva420p,alphaextract,format=gray,lut='clip((val-36)*1.22,0,255)'[a];[1:v]setpts=N/30/TB[c];[c][a]alphamerge,format=yuva420p[v]", "-map", "[v]", "-r", "30", "-c:v", "libvpx-vp9", "-crf", "18", "-b:v", "0", "-g", "30", "-deadline", "realtime", "-cpu-used", "6", "-row-mt", "1", "-tile-columns", "2", "-auto-alt-ref", "0", *bt, out + "/p.webm"])
# voz: la cola de cada pedazo (90 ms) se funde sobre el comienzo del siguiente, asi no se come la ultima silaba
SR = 48000; X = array.array("h", subprocess.run(["ffmpeg", "-v", "error", "-i", base, "-ac", "1", "-ar", str(SR), "-f", "s16le", "-"], capture_output=True, check=True).stdout)
N = sum(b - a for a, b in fr) * SR // 30; o = [0.0] * N; pos = 0; m = int(.09 * SR)
for a, b in fr:
    i0, o0, L = a * SR // 30, pos * SR // 30, (b - a) * SR // 30 + m
    for k in range(min(L, N - o0, len(X) - i0)): o[o0 + k] += X[i0 + k] * min(1, k / (.012 * SR), (L - k) / (.07 * SR))
    pos += b - a
raw = array.array("h", [int(max(-32767, min(32767, v))) for v in o]).tobytes()
subprocess.run(["ffmpeg", "-v", "error", "-y", "-f", "s16le", "-ar", str(SR), "-ac", "1", "-i", "-", "-c:a", "aac", "-b:a", "192k", out + "/voz.m4a"], input=raw, check=True)
if P.wait(): sys.exit("falló la silueta")
print(f"Listo: {sum(b - a for a, b in fr) / 30:.2f} s en {n} pedazos")
