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

## Variante: fragmentos reales arriba (`con-clips/`)
Para guiones de noticias o predicciones. Arriba (1080x1056) videos reales sin marco, abajo el personaje. Video completo de 59 s.
1. `alinear.py` primero: los cortes van con SUS tiempos, no con los de whisper (difieren hasta 0,5 s). Los años se le pasan en letras (`FIX={'2027':'dosmilveintisiete'}`), y los nombres en inglés como suenan.
2. `arriba.py`: tabla con segundo, archivo, desde, recorte y zoom. Une todo en `arriba.mp4`. Recortar para dejar afuera logos y subtítulos ajenos, y mirar el PRIMER cuadro de cada fragmento (suele colarse el plano anterior).
3. El fragmento muestra literalmente la frase: si dice "el mouse se mueve solo", tiene que verse el mouse moviéndose. Si no, cambiarlo por otro del mismo video.
4. Subtítulo en la unión: cajita blanca + palabra clave en color, mitad sobre el video y mitad sobre la pared del personaje. Bajar el encuadre del personaje para que el pelo quede debajo.
5. Fuente chica en la esquina de cada fragmento ajeno, y nunca su audio debajo.
6. Lo que no tiene material se dibuja (onda con la voz real + pedido que se escribe), con la palabra "Ejemplo". No simular una demo de un producto real.
7. Cambio a serio: corte a negro, sin música, frase grande en blanco y ceja baja.
8. Juego o demo propia: entera, sin cortes, con sus sonidos en el segundo exacto (sacarlos del propio juego, no a ojo).
9. Cierre "Seguime": tarjeta con cara, botón que se toca y pasa a "Siguiendo", y 3 fotos del video. La voz tiene que decirlo: si no lo dice, regrabar solo esa frase, generándola junto con la anterior para que el tono pegue, y cortar en el silencio.
10. Sonidos del juego bajo la voz: bajos (motor .09, ladrido .2). Transcribir la mezcla Y la voz sola por separado: si las dos fallan igual es el transcriptor, si falla solo la mezcla hay un efecto tapando la palabra.

### Gancho de rafaga (`rafaga.py` + `#hk` en la plantilla)
- 0 a 3,4 s a pantalla completa: 15 escenas del propio video (0,17 s cada una mientras dice el año, 0,27 s despues), el personaje recortado (`fondo:false`) adelante y la palabra gigante entre las escenas y su cabeza.
- La palabra gigante es la que dice la voz y esta desde el cuadro 1. Cambia con la frase.
- Corte seco a la pantalla partida en la palabra que lo justifica ("desde tu pieza": aparece la pieza).
- Cada escena entra con zoom de 1,20 a 1,03 y un giro minimo, nunca con flash blanco. Clic bajito por corte, golpe en las palabras gigantes, subida antes del corte.
- El personaje apoyado en el borde de abajo: si se ven los codos, parece que flota. Mirar un cuadro de cada escena: a veces cae uno negro.
