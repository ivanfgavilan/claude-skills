#!/bin/bash
# Prepara una composición 3D (Three.js) para HyperFrames: copia Three.js local, GSAP y fuentes.
# Uso: bash preparar_3d.sh <carpeta-anim>   (crea <carpeta-anim>/public con index.html de ejemplo)
set -e
D="$1"; AQUI="$(cd "$(dirname "$0")" && pwd)"; T="$(mktemp -d)"
mkdir -p "$D/public/vendor/three/build" "$D/public/vendor/three/jsm" "$D/public/fonts"
(cd "$T" && npm pack three@0.181.2 --silent >/dev/null && tar xzf three-0.181.2.tgz)
cp "$T/package/build/three.module.js" "$T/package/build/three.core.js" "$D/public/vendor/three/build/"
cp -r "$T/package/examples/jsm/postprocessing" "$T/package/examples/jsm/shaders" "$T/package/examples/jsm/environments" "$D/public/vendor/three/jsm/"
cp "$AQUI/../plantilla/public/vendor/gsap.min.js" "$D/public/vendor/" 2>/dev/null || true
cp "$AQUI"/../plantilla/public/fonts/* "$D/public/fonts/" 2>/dev/null || true
[ -f "$D/public/index.html" ] || cp "$AQUI/ejemplo-3d.html" "$D/public/index.html"
rm -rf "$T"; echo "Listo: $D/public"
