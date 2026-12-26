# Pantalla partida: animación arriba (60%), persona abajo (40%)
Para tutoriales por pasos y comparaciones. `plantilla.html` es un video completo de ejemplo (49 s): copiar la estructura y cambiar las escenas.
- Marcadores a reemplazar: `@@V@@` duración, `@@T@@` {evento: segundo}, `@@ENV@@` volumen de la voz por cuadro (0-1), `@@SUB@@` [[ini, fin, [[palabra, seg]…], clave, seg, color v|m|b|r, etiqueta, traducción]].
- Cámara horizontal: recortar 1520x1080 centrado en la cara y encuadrar con `cam(ini, fin, zoom0, zoom1, x, y)`; para gestos con el brazo, zoom .74.
- `ola()` dibuja la onda con el volumen REAL de la voz. Verde = real, violeta = IA.
- Subtítulos en la costura (y≈1040-1260), nunca sobre la cara. Traducciones con fondo oscuro.
- Si suena otra voz (clon, audio de cliente): mostrar a la persona callada, tomada de los silencios entre tomas, y poner ese tramo en `"callar"` del plan de mezcla.
- **Comparar voces: sin mejorador** (`"voz":"anull"` en el plan); procesarlas agranda la diferencia. Solo igualar volumen, medido sobre la mezcla final (±1 dB).
- Nunca dejar una ventana o tarjeta vacía más de 1 s.
- Si el brief pide preview, mandar los primeros segundos y esperar el visto bueno.

## Que no parezca hecho solo con IA (obligatorio en TODO formato)
Un video prolijo pero sin sonido ni golpes se siente automático. Antes de entregar, revisar que tenga:
- **Clic en CADA palabra clave** (`clic`, .72; .34 si tapa otra voz) + golpe de zoom de cámara (`#kick`, 1.085 y vuelve) en el mismo instante.
- Palabras clave con entrada que rebota, y una de cada dos en caja de color apenas inclinada.
- **Música que se note** (cuál: ver `../MUSICA.md`): `vol_musica` .6 con voz sin comprimir (.39 con voz procesada). En los huecos sin voz, la mezcla ronda los -28 dB; a -39 no se oye.
- Cada cambio de escena con barrido lateral + destello + whoosh (.35), y golpe grave en los pasos (número gigante que se viene encima).
- Subida antes de los momentos fuertes (comparación, primer paso, CTA). Guía: ~2 efectos por segundo de video.

## Interfaz real antes que íconos
Si la voz explica pasos en una app, mostrar esa app (recreada en HTML), no íconos ni tarjetas genéricas. En los dos videos donde se probó, gustó más.
- Copiar de la documentación oficial los nombres exactos de botones y menús, y los colores (claro u oscuro). No inventar pantallas.
- Un solo clic por palabra clave, con el cursor llegando justo en esa palabra. Escritura con sonido de teclado.
- Grabar = grabadora del iPhone con la onda roja que sigue la voz real. Mensajes = WhatsApp (con "grabando audio…" mientras llega). IA = chat (`../avatar-2d/plantilla.html`).
- La edición va encima: resaltados, banderas, carteles de paso.
- Sobre pantallas claras, oscurecer la zona del subtítulo o el blanco se pierde.
- Dejar las tarjetas propias solo para ideas sin pantalla (usos, cierre).
