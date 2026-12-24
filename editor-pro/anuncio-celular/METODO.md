# Anuncio "persona + celular" (serio, para vender un servicio)

Persona hablando a cámara, recortada y puesta otra vez sobre su propio fondo, con un celular 3D al lado que muestra lo que va diciendo.

1. **Tomas**: `herramientas/tomas.py` (transcribe por tramos; evita que Whisper invente repeticiones en las pausas largas) → elegir SIEMPRE la última
   repetición buena → `cortes.json` → `herramientas/cortar_tomas.py crudo.mov carpeta`. Volver a transcribir el corte para confirmar.
   No sacar el llamado hablado ("comentá la palabra…") aunque el anuncio vaya a formulario: preguntar antes.
2. **Recorte**: `npx hyperframes remove-background base.mp4 -o persona.webm --quality best` (dos a la vez = ~2 fps cada uno; correr en segundo plano).
3. **Borde**: `herramientas/limpiar_borde.sh persona.webm public/p.webm`. Filmado a contraluz queda un halo claro: hay que comer ~5 px.
   Mirar hombros y manos AMPLIADOS después: una limpieza por color demasiado amplia les saca pedacitos (por eso `CORTE` y `MANO`).
4. **Fondo: por defecto, el REAL de la toma** (el propio video detrás de la silueta; los textos igual pasan por detrás de la persona).
   Cambiarlo por uno generado solo si lo piden: con ropa informal, un lobby elegante queda falso. Con fondo real usar la silueta CRUDA de `remove-background`, sin `limpiar_borde.sh` (se come el pelo),
   con el mismo brillo en `#fondo` y `#pers`: el borde desaparece y el pelo queda entero delante de los textos.
   `Motor(DUR, pedazos, true)` mueve fondo y persona pegados. Si se corre a la persona para hacerle lugar al celular, tapar el costado que queda
   vacío con una tira hecha del mismo fondo (mediana de muchos cuadros espejada, o la columna del borde estirada): nunca un cuadro suelto, sale un brazo reflejado.
4b. **Cero silencios y nunca "leyendo"**: quien graba suele mirar el celular o acercarse apenas termina la frase. Cortar donde termina la VOZ, no donde
   empieza la frase siguiente. Ojo: roces del micrófono y movimiento parecen voz en un medidor de volumen (hubo 0,9 s así): escuchar o transcribir
   el tramo dudoso solo. Después mirar SIEMPRE el primer y el último cuadro de cada pedazo. Aplicar con `herramientas/corte_al_ras.py`.
   **No comerse la última sílaba**: las "s" y las vocales finales son tan suaves que en volumen parecen silencio ("días", "ocupadas", "-mente"). Medir cada
   final y cada arranque también con los agudos solos (`highpass=f=3000`) contra el crudo, unos 0,4 s más allá del corte, y dejar que termine la letra.
   Transcribir cada pedazo del resultado por separado. Buscar tartamudeos ("y cua… y cuando"): Whisper los borra, se ven como sílabas de más en el volumen.
   Al apretar el corte, revisar que ningún subtítulo caiga en una pausa eliminada (no llegaría a verse).
5. **Composición**: `motor.css` + `motor.js`. Ayudas: `plano` (encuadre y zoom por pedazo; esconde los cortes), `celular/entraCel/flota`,
   `chat/mensajes` (siempre con "Conversación de ejemplo"), `noti`, `subs`, `cierre` (formulario que se completa solo).
   Persona corrida ~120-250 px y celular de 540 px del otro lado. Si la persona se sale de cuadro, taparla con el celular al centro.
   Si se corre a la derecha, máscara de 110 px a la izquierda para que no se vea el borde del video.
   "inteligencia artificial" en cursiva entra a 104 px; textos detrás de la cabeza, máximo ~185 px con 12 letras.
6. **Sonido**: `mezcla_anuncio.py render.mp4 voz.m4a salida.mp4 plan.json`. Un sonido por aparición, bajito; golpe grave solo en los cambios de idea.
   Resultado de referencia: −16 LUFS, pico −1,5. Si la transcripción del final saltea una frase, transcribir ese tramo solo antes de tocar la mezcla.
7. Perfil de Instagram en el celular: rearmarlo con la foto y las publicaciones reales (capturas), no pegar una captura plana: así se puede deslizar.
8. **Gustos ya confirmados**: sin logo ni placa al final (termina en la última palabra, `fundido` .45), música a `vol_musica` .29.
9. **Textos detrás de la cabeza**: arriba de todo (`top` 20-60 px) y con zoom 1,0-1,04; si la persona está muy cerca de cámara, no ponerlos (se tapan) o pasarlos adelante.
   Tira lateral: estirar una columna de pared lisa, no espejar si hay cuadros. Si baja a leer mientras habla, llevar el celular al centro y taparlo.
   El primer pedazo puede ser puro ruido de acomodarse: transcribir cada pedazo SOLO antes de darlo por bueno.
10. **Voz**: extraer con `pan=mono|c0=c0` (NUNCA `-ac 1`: suma 3 dB y satura los picos) y reducción de ruido suave (`afftdn=nr=6:nf=-50`).
    Después `herramientas/voz_pareja.py` (levanta las sílabas dichas bajito) y recién ahí la mezcla, que ya no usa loudnorm en la voz.
11. **Última palabra**: dejar ~0,3 s de imagen después, sin golpe de sonido encima y con la música bajando recién al final. Si la última sílaba quedó
    más de 8 dB abajo del resto, subirla a mano. Control: transcribir el video YA MEZCLADO; si ahí se pierde una palabra, la gente tampoco la oye.
