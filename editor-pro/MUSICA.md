# Qué música poner en un reel de alguien hablando
Medido sobre 33 reels virales de IA/tutoriales (y la ficha de 45 de los más vistos).
- **45 de 45 declaran "sonido original"**: nadie depende de un audio de moda; la música va mezclada adentro del video.
- **Casi ninguno tiene un bombo parejo y fuerte de fondo** (medido con la voz encima: no distingue si hay una batería suave). La electrónica "corporativa/upbeat" a 128 es lo que suena a música de stock. No usarla en talking-heads.
- Fondo entre 10 y 20 dB por debajo de la voz (los hay casi sin música). Con voz sin comprimir: `vol_musica` .5-.6.
- Tres estilos para probar (criterio nuestro, no nombres sacados de los virales): **ambiente oscuro sin batería** (explicar, tecnología), **lo-fi hip hop ~80 bpm** (tutorial cercano), **hip hop con actitud ~95 bpm** (más energía).
- Elegir pistas parejas desde el segundo 0 (medir cada 4 s, variación < 3 dB) y sin voz cantada (pasarles whisper).
- Fuente: Mixkit, "Stock Music Free License" (redes, YouTube y anuncios online; no TV/radio, CD ni videojuegos). Archivo directo: `assets.mixkit.co/music/<id>/<id>.mp3`. Probadas: 184 Vastness, 494 Chill Bro, 738 Hip Hop 02.
- Ofrecer 2-3 opciones cambiando SOLO el audio: mezclar sobre un video negro de la misma duración y pegar el resultado con `-map 0:v -map 1:a -c copy` al video ya aprobado. Tarda segundos y no toca la imagen.
- Reconocer temas ajenos: Shazam por programa corta enseguida (error 429) y solo lee WAV; TikTok bloquea tras unas 16 páginas. Más rápido: Shazam en el celular mientras suena el reel.
- Si suena una voz clonada en otro idioma, apagar la música del todo en ese tramo: hasta con 12% la transcripción confundía nombres.
- **Elegida en la primera prueba: lo-fi hip hop (494 Chill Bro, `vol_musica` .55).** Es el punto de partida para tutoriales a cámara.
