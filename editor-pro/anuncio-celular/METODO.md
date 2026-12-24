# Anuncio "persona + celular" (serio, para vender un servicio)

Persona hablando a cámara, recortada y puesta sobre un fondo cuidado, con un celular 3D al lado que muestra lo que va diciendo.

1. **Tomas**: `herramientas/tomas.py` (transcribe por tramos; evita que Whisper invente repeticiones en las pausas largas) → elegir SIEMPRE la última
   repetición buena → `cortes.json` → `herramientas/cortar_tomas.py crudo.mov carpeta`. Volver a transcribir el corte para confirmar.
   Si el anuncio va a formulario, cortar el "comentá la palabra…" hablado y poner el llamado en pantalla.
2. **Recorte**: `npx hyperframes remove-background base.mp4 -o persona.webm --quality best` (dos a la vez = ~2 fps cada uno; correr en segundo plano).
3. **Borde**: `herramientas/limpiar_borde.sh persona.webm public/p.webm`. Filmado a contraluz queda un halo claro: hay que comer ~5 px.
   Mirar hombros y manos AMPLIADOS después: una limpieza por color demasiado amplia les saca pedacitos (por eso `CORTE` y `MANO`).
4. **Fondo**: una imagen generada, desenfocada, con el centro y el cuarto de arriba oscuros y lisos (ahí van los textos que pasan por detrás).
   Avisar siempre que el fondo no es el real.
5. **Composición**: `motor.css` + `motor.js`. Ayudas: `plano` (encuadre y zoom por pedazo; esconde los cortes), `celular/entraCel/flota`,
   `chat/mensajes` (siempre con "Conversación de ejemplo"), `noti`, `subs`, `cierre` (formulario que se completa solo).
   Persona corrida ~120-250 px y celular de 540 px del otro lado. Si la persona se sale de cuadro, taparla con el celular al centro.
   Si se corre a la derecha, máscara de 110 px a la izquierda para que no se vea el borde del video.
   "inteligencia artificial" en cursiva entra a 104 px; textos detrás de la cabeza, máximo ~185 px con 12 letras.
6. **Sonido**: `mezcla_anuncio.py render.mp4 voz.m4a salida.mp4 plan.json`. Un sonido por aparición, bajito; golpe grave solo en los cambios de idea.
   Resultado de referencia: −16 LUFS, pico −1,5. Si la transcripción del final saltea una frase, transcribir ese tramo solo antes de tocar la mezcla.
7. Perfil de Instagram en el celular: rearmarlo con la foto y las publicaciones reales (capturas), no pegar una captura plana: así se puede deslizar.
