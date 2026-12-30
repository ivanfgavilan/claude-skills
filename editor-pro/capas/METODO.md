# Estilo "capas": textos y gráficos que pasan por detrás de la persona

Usalo cuando pidan "que las palabras pasen por detrás", "nivel anuncio de IA", o un talking-head con gráficos integrados.

## Pasos
1. Cortar silencios y transcribir como siempre (voz limpia primero; el recorte se hace sobre el video YA cortado).
2. Recortar a la persona, gratis y local (~7 cuadros/s en una Mac con CoreML):
   `npx hyperframes remove-background public/base.mp4 -o public/persona.webm --quality best`
   Mirar un cuadro sobre magenta antes de seguir (pelo, manos, reloj). Falla con cámara en mano, movimiento rápido u objetos en la mano.
3. Copiar `ejemplo-index.html` a `public/index.html` (más `dmserif-italic.woff2` e Inter 900 en `fonts/`, y gsap en `vendor/`).
   Capas: fondo (oscurecido) → papel → textos/gráficos → persona.webm (muted) → cinta delante → subtítulos.
4. `check`, `snapshot`, render, y `python3 sonidos_capas.py render.mp4 salida.mp4 eventos.json`.
   `check` marca `content_overlap` entre las letras del anillo: es esperable (son letras sueltas en curva); confirmar a ojo.

## Subtítulos (medido cuadro por cuadro en una referencia, a 30 fps)
- Dos líneas a la altura del pecho: chica blanca (o negra sobre ropa clara) + remate grande. El remate alterna sans muy negra y serif cursiva de color.
- La línea chica aparece palabra por palabra en 1-2 cuadros, SIN moverse. Todo el movimiento es del remate.
- Remate serif: sube ~40 px, casi todo en los primeros 3 cuadros, y frena largo (expo.out, ~0,4 s).
- Remate sans: entra de costado con desenfoque HORIZONTAL, ~4 cuadros.
- El cambio al bloque siguiente es en seco. Nada de fundidos largos de salida.
- El desenfoque va en la dirección del movimiento (feGaussianBlur "x 0" / "0 y"), nunca parejo: es lo que lo hace ver profesional. Ver `mb()`.
- Dejar libres los bordes que tapa Instagram (abajo y columna derecha de botones).

## Anillo de palabras
Cada letra viaja por una elipse alrededor de la cabeza: entra por la derecha, pasa por arriba y se achica a la izquierda. Una o dos veces por video, no más.

## Plano gráfico
Destello de silueta blanca (2 cuadros) → fondo papel + persona en blanco y negro + cinta de color que pasa por detrás y por delante + serif gigante detrás de la cabeza. Uno por video, en la frase más fuerte.

## Sonido
- Golpe grave corto que cae de tono en cada remate importante; no en todas las palabras.
- Subida de ~0,6 s que termina justo en el corte grande.
- Campanita aguda y bajita en la palabra o cifra estrella. Burbujas suaves cuando aparecen tarjetas.
- La voz manda: música apenas perceptible, efectos por debajo de la voz.

## Reglas
- Un gráfico por sustantivo dicho, detrás de la persona. Un solo color de acento + el de marca.
- Cambio de idea visual cada 2-4 s, con un zoom corto al entrar.
- Fondo feo: se puede reemplazar por una imagen fija detrás del recorte (misma luz que la persona). Avisar al cliente que es un decorado.

## Variante "aire libre": anuncio de servicio con cielo despejado (`aire-libre/`)
- Persona chica y mucho cielo arriba: los graficos van en ese hueco, detras de la cabeza, solo donde muestran algo (celulares con trabajos reales, mapa, fotos). La primera version tenia ademas avisos y un chat inventados: el usuario los hizo sacar (ver la regla en SKILL.md). Texto gigante oscuro sobre cielo claro; subtitulos blancos con remate serif amarillo sobre la ropa negra.
- **Pantallazo de trabajos**: tres celulares suben con videos reales ya editados; en "como este" el del medio crece a 1.02 detras de la persona, los otros se corren y el fondo se oscurece 42 %. El montaje de ese celular se arma para que la toma con la persona del rubro caiga justo en el golpe.
- En el celular del medio va una pieza con el titulo en el tercio de arriba: la cabeza tapa el resto. Los demas trabajos, a los costados y al 70 %.
- Elegir de muestra un trabajo del MISMO rubro que el publico del anuncio. Pedir el ok del cliente que aparece.
- Clics solo en remates (~10 en 23 s). Musica .34, y .15 donde habla rapido: probar la mezcla sobre un video negro de 64x64 y pasarla por whisper contra la voz sola; tarda segundos.
- **Muro antes/despues** (`#muro`): "tus redes son puras fotos" = 9 fotos parecidas, casi grises, que entran de a una; en "yo te puedo ayudar" cada una gira y pasa a ser un cuadro de un trabajo real en color. Es el ejemplo de grafico que SI suma: muestra el problema y la solucion. Cada cuadro tiene que leerse solo (titulo o precio), ninguno vacio.
- Segundo anuncio de la misma serie: mismos subtitulos y celulares, cambia el gancho y lo que se ve en los primeros 5 s.
