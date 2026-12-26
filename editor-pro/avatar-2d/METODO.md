# Avatar 2D que habla + chat de IA arriba
Video vertical con un personaje dibujado (SVG) abajo y un chat que parece real arriba. `plantilla.html` + `armar.py` son un video completo de 40 s: copiar y cambiar textos.

**El dibujo del personaje NO está acá** (es la imagen de una persona). Vive en la carpeta local `Editor-Pro/avatar-<nombre>/plano.js`: una función `escenaAvatar(opts)` que devuelve el SVG según boca, ojos, cejas, mirada, inclinación y brazo. Copiarlo sin modificar y verificar con `cmp`. Si la función tiene otro nombre, agregar en el HTML `window.escenaAvatar = <su nombre>` antes de `capas.js`.

## Orden
1. `whisper` para las palabras → `python3 v2/alinear.py voz.wav palabras.json boca.json`. Whisper se corre hasta 0,25 s; el alineador por letras corrige los tiempos y da la boca de cada cuadro.
2. `python3 v2/armar.py [segundos]` genera `public/index.html` y `plan.json`. Con pocos segundos sirve de preview: mandarlo y **esperar el ok** antes del completo.
3. Render, `mezcla_anuncio.py` y revisar: transcripción completa, volumen, cuadros congelados.

## Personaje
- Todo es función del tiempo (`pinta(t)`), nunca requestAnimationFrame.
- Boca: mínimo 2 cuadros por forma, cerrada en las pausas (o sonrisa en `rie`). Parpadeo cada 2,5-4 s, nunca en una mirada fija ni en un golpe.
- Una actitud por frase (`AV`): ceja arriba en lo genérico, se acerca a cámara en el secreto, ojos entrecerrados en la ironía, guiño al final.
- El fondo también vive: nubes, mar, cortinas y respiración (`capas.js`).

## Chat que parece real (mejor que gráficos animados)
- `CH` = lista de charlas. El pedido se escribe en el cuadro al ritmo de la voz, se toca enviar, sube como burbuja, puntito, y la respuesta aparece de a palabras.
- La edición va POR ENCIMA: resaltado rojo en lo genérico, color en lo específico, en la palabra exacta. Tachado para lo flojo.
- `previo` = respuesta anterior visible; `tapado` = todo borroso hasta un segundo dado (con el "?" encima); `mas` = segunda burbuja; `scroll` = [[segundo, píxeles]]; `foto` = aparece la imagen del resultado.
- Una sola foto real, en el resultado final. En las demás respuestas distrae.
- Niveles (mal, mejor, bien, perfecto) finitos arriba, como historias; el sello cae grande y vuela a su lugar.
- Las respuestas son texto de ejemplo: avisarlo al usuario y ofrecer poner respuestas reales.
- Texto del chat ≥ 44 px o no se lee en el celular.

## Gancho y cierre
- El texto del cuadro 1 es la frase REAL que dice la voz, completa, y se enciende palabra por palabra.
- Gancho 01 (`../GANCHOS-VISUALES.md`): franja con los ojos que se abre a golpes.
- En la parte del secreto, bajar la música (`callar`) y no mostrar la respuesta.
- Cierre: palabra a comentar gigante + tarjeta con lo que se manda.
