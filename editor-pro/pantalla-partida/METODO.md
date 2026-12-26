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
