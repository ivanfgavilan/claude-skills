# Edición cómica (campañas, fiestas, sketches)

Usala cuando pidan "gracioso", "no tan serio", Navidad/Halloween, o cuando el guion ya sea un chiste.

## Qué lo hace gracioso
- Leer el guion como un sketch: cada frase = UN gag visual en la palabra exacta. Elegir un hilo que lo recorra todo (ej. "parte de daños" que se va llenando).
- Repetir un gag tres veces y que la tercera sea el remate y venda (ej. cae caca de reno → rebota en el escudo → rebota en el auto: "Con PPF, hasta esto rebota").
- Exagerar con cara seria: carteles "Último lavado 1823", "Próxima revisión 4026".
- Silencio antes del chiste: cortar la música con rayón de disco y dejar grillos.
- Zoom de telenovela: congelar 0,9 s, blanco y negro, 3 saltos de zoom (x1,5 / x2,15 / x3,1) con un "tachán" en cada uno. Congelar en la mejor cara.
- Dejar los gestos y pausas que dan risa; recortar solo los silencios muertos.

## Técnica
- Objetos 3D gratis y de una misma familia (Fluent Emoji de Microsoft, licencia MIT), 256 px, se bajan de
  `https://cdn.jsdelivr.net/npm/@lobehub/fluent-emoji-3d/assets/<codigo>.webp` (ej. 1f385 Papá Noel, 1f98c reno, 1f4a9 caca; algunos llevan `-fe0f`). No pasar de ~450 px en pantalla.
- Entradas con rebote (`elastic.out`), golpes con aplastar/estirar + temblor de cámara de 4-5 cuadros.
- Letra gordita (Lilita One, OFL) con borde oscuro; palabra clave en amarillo y torcida.
- Recortar a la persona solo en los planos donde algo pasa por detrás (ver `capas/METODO.md`).
- No tapar la cara ni el subtítulo: revisar cada gag en un cuadro.
- Sonido: `banda_comica.py` fabrica música y efectos (rayón, grillos, plaf, boing, tachán, coro...) sin descargar nada. Dejar limpio el arranque de las palabras: ningún efecto fuerte encima de la primera sílaba.
- Transcribir el resultado final: si una palabra sale mal, un efecto la está tapando.
