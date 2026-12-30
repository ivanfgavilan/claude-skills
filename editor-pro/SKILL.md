---
name: editor-pro
description: Edita talking-heads verticales (Reels/TikTok/Shorts) con nivel de editora profesional — encuadre, zooms de golpe, stock literal con transición de desenfoque + whoosh, subtítulos palabra por palabra (serif cursiva + palabra clave grande en color con clic), sonidos puestos solos desde una biblioteca propia, música de fondo y mezcla a nivel Reels. Busca stock en Pexels y arma una página para que el humano elija la toma. Usala cuando Ivan mande una toma cruda de alguien hablando a cámara y pida "editalo", "dale el estilo pro", "como la editora", "ponele stock, subtítulos y sonidos", o mande sonidos nuevos para la biblioteca. También hace videos verticales armados SOLO CON FOTOS (obras, antes/después, trabajos de un oficio): collage animado o línea de tiempo con antes/después, cerrando con el logo. También arma reels de un LUGAR (hostal, local, cabañas) con una voz en off + tomas crudas, al estilo reel de viajes: cortes rápidos, textos 3D que se escriben solos, mapa animado y cierre con perfil de Instagram. Usala cuando Ivan mande un audio de voz + tomas, o un video de referencia "como este". Usala cuando Ivan mande fotos de un cliente y pida "armá un video", "hacé tu magia", "un collage" o "un antes y después". Responder en español rioplatense.
---

# Editor pro de talking-heads

Estilo sacado de los videos "Qyra V24/V9" de una editora profesional y probado en "Erika ad 2" (RE/MAX Devoto).
Todo local y gratis: HyperFrames + GSAP para el render, ffmpeg, Python puro, Whisper local. Stock de Pexels (API gratis).

Herramientas en `herramientas/` (de esta skill). Proyectos en `~/Documents/Editor-Pro/proyectos/<id>/`.
Biblioteca de sonidos en `~/Documents/Editor-Pro/sonidos/` (ver «Biblioteca»).

## Anuncio con celular (persona + maqueta de teléfono)
Cuando pidan un anuncio serio de un servicio, con mockup de Instagram/WhatsApp o "como el de referencia": seguir `anuncio-celular/METODO.md`.

## Regla: ninguna animación que solo actúe la frase
Pedido explícito del usuario: delatan que "lo editó una IA, y medio mal". Antes de poner un gráfico, preguntarse: **si lo saco, se pierde algo?** Si no, va la persona sola con un cambio de plano y el subtítulo.
- **Nunca** inventar contenido para ilustrar lo que ya se escucha: dice "contame en qué zona trabajás" y aparece un chat preguntando eso con una respuesta inventada; dice "que te conozcan" y caen avisos falsos ("Un dueño vio tu video").
- **Sí** suma lo que muestra algo real o que la voz no alcanza a mostrar: un trabajo hecho, el producto, el lugar, un dato o precio verdadero, la pantalla real, la flecha al botón.
- En el llamado final va la persona sola, más cerca: ahí nada compite con ella.
- Dejar tramos sin gráficos es edición, no falta de edición. (No aplica a los videos donde el chat o la pantalla ES el tema.)


## Control obligatorio después de cada render: `herramientas/saltos.py`
`python3 herramientas/saltos.py render.mp4` (3 s). El render se reparte en 4 procesos; si una animación no está del todo definida, uno la dibuja distinta y **tiembla 1 de cada 4 cuadros** (un marco de celular salió así, y las hojas de muestras no lo mostraron).
- Señal de falla: saltos repetidos cada 4 cuadros (0,133 s). Los sueltos suelen ser una mano rápida: mirarlos.
- Para evitarlo: `fromTo` con las MISMAS propiedades en el "desde" y el "hasta" (x, y, scale, rotationY, rotationZ, opacity), en cada tramo. No encadenar `.to()` sueltos sobre el mismo elemento.

## Flujo

### 1 · Preparar
```bash
python3 <skill>/herramientas/preparar.py "<video crudo>" <id>
```
Pedí la toma **cruda, solo con los cortes de silencios**, sin transiciones ni sonidos (si no, se pisan con los nuestros).
Mirá `hoja.jpg`. Corregí `words.json` (homófonos, nombres, barrios, marcas; palabras pegadas tipo "Yotra" → partirlas a mitad de tiempo).
**Si una frase no se entiende, preguntala** — sobre todo el CTA: tiene que quedar perfecto.

### 2 · Decidir (en `proyecto.json`)
- **Encuadre**: si la persona queda chica/baja, `{"escala": 1.26, "recorte": "arriba"}` (preferencia de Ivan: 126 % y se va el techo).
  `origen_zoom` = dónde está la cara en el lienzo final (para que los zooms entren hacia la cara). Verificá con un fotograma.
- **Zooms** `[[segundo, escala], …]`: de golpe (sin animación), cambiando cada frase o remate. Alternar 1.0 ↔ 1.10–1.22.
  El más fuerte (1.18–1.22) en el remate de una idea ("revisá **esto**", "algo **raro** tiene", la palabra del CTA). Volver a 1.0 al empezar idea nueva.
- **Palabras clave** `[[palabra, segundo, cantidad], …]`: una cada ~3–4 s. Sustantivos concretos, números, %, plata, plazos, la
  palabra del CTA. Nunca relleno. Frases de 2–3 palabras valen si son una unidad ("oferta baja", "25 mil dólares", "plan de trabajo").
- **Stock**: 25–35 % del video, clips de 1,5–3,5 s, nunca más de ~3,5 s seguidos sin volver a la persona. Ni en el primer segundo
  ni en el CTA final (ahí se la ve a ella). **Regla de oro: el sustantivo de la frase, mostrado literal.** Si es abstracto, la acción
  (manos tipeando, celular, plata contándose, gente recorriendo). Lugares propios (el barrio del cliente) > stock genérico.
- **Color de palabra clave**: el de la marca, brillante (RE/MAX → `#ff2e40`). Debe leerse sobre fondo oscuro y claro.
- **Altura de subtítulos** (`subs_top`): sobre una zona oscura y sin cara. Si la persona tiene ropa blanca, NO a la altura del pecho:
  bajarlos a la mesa/zona oscura (~1290 px).

### 3 · Stock (humano + máquina)
Escribí `pedidos_stock.json`: por toma `id`, `segundo`, `dur`, `que` (qué mostrar), `dice` (la frase), `buscar` (2–3 búsquedas en inglés,
de la más literal a la más amplia). Después:
```bash
python3 <skill>/herramientas/stock.py buscar <carpeta>     # arma stock/elegir.html con 6 opciones por momento
```
Abrí `stock/elegir.html` en el navegador del usuario (o pasale la ruta). Él elige mirando y te pega algo como `01=3 02=1 03=0`
(0 = ninguna sirve: quitá esa toma o pedile que la baje él). Luego:
```bash
python3 <skill>/herramientas/stock.py bajar <carpeta> "01=3 02=1"
python3 <skill>/herramientas/stock.py cortar <carpeta>
```
Si el usuario baja tomas a mano (CapCut, sus propias del barrio), van en `stock/<id>.mp4` y solo hace falta `cortar`.
Ajustá `desde` en el pedido si la parte buena del clip no está al principio. En `proyecto.json` → `"stock": [["01", 1.0, 1.8], …]`.

**Sin clave de Pexels**: pasale al usuario la lista (`que` + `buscar`) y que las baje él.

### 4 · Armar y revisar
```bash
python3 <skill>/herramientas/armar.py <carpeta> true
npx hyperframes check <carpeta>/public
npx hyperframes snapshot <carpeta>/public -o <carpeta>/snaps --at <un segundo por momento clave> --no-end
```
Mirá la hoja: subtítulo legible, palabra clave no tapa la cara, stock correcto, transiciones. Máx. 2 vueltas.
Los warnings `line_unread` y de contraste en medio de una animación son normales.

### 5 · Render, sonidos y entrega
```bash
cd <carpeta> && export PRODUCER_BROWSER_GPU_MODE=hardware
python3 <skill>/herramientas/armar.py . true  && npx hyperframes render public --skill=talking-head-recut --sdr -o render-con.mp4 --fps 30
python3 <skill>/herramientas/armar.py . false && npx hyperframes render public --skill=talking-head-recut --sdr -o render-sin.mp4 --fps 30
python3 <skill>/herramientas/sonidos.py . render-con.mp4 final-con-subtitulos.mp4
python3 <skill>/herramientas/sonidos.py . render-sin.mp4 final-sin-subtitulos.mp4
```
**Siempre `--sdr`**: si una toma viene en HDR (iPhone, exportes de Instagram), HyperFrames pasa TODO el video a HDR (HEVC 10-bit HLG) y en Facebook/Instagram se ve oscuro. `stock.py cortar` y `preparar.py` ya etiquetan todo como SDR (bt709).
El render de 60 s tarda ~10–14 min cada uno: correlos en segundo plano y entregá el primero apenas esté.
Copiá a `~/Downloads/<tema> - con subtitulos.mp4` / `- sin subtitulos.mp4`.

## Sonidos (los pone `sonidos.py` solo — no preguntar al usuario)
| Momento | Sonido | Volumen |
|---|---|---|
| Entrada/salida de stock (desenfoque) | `whoosh`, el golpe justo en el corte | 0.55 |
| Cada palabra clave | `clic` | 0.9 |
| Palabra clave con número/% y la del CTA | + `swish` | 0.35 |
| Dice "dólares/plata/USD" | `dinero` (1 cada 8 s máx.) | 0.5 |
| Dice "mensaje/WhatsApp/escribime" | `notificacion` | 0.45 |
| Dice "foto/fotos" | `camara` | 0.4 |
| Dice "mentira/falso/error" | `error` | 0.4 |
| A mano (`sonidos_extra`) | ej. `[24.3, "teclado", 0.22]` sobre stock de tipeo, `[x, "impacto", 0.5]` en un dato fuerte, `[x, "riser", 0.3, 1.2]` antes del CTA | — |

Música: `"musica": "<parte del nombre>"` en proyecto.json (si no, la primera de la biblioteca), queda a −27 LUFS (Ivan pidió que se perciba; −33 era demasiado bajo), entra y sale con fade. Ajustable con `"musica_lufs"`.
Voz a −16 LUFS, limitador final. `"sin_auto": true` apaga los sonidos por palabra si en un video no van.
Si falta una categoría, `sonidos.py` avisa y la saltea: decile al usuario qué conviene bajar.

## Biblioteca de sonidos
El usuario tira lo que baja (CapCut, Pixabay Sounds, Mixkit) en `~/Documents/Editor-Pro/sonidos/entrada/`, sin ordenar.
```bash
python3 <skill>/herramientas/catalogar.py
```
Corta cada archivo en sonidos sueltos por silencios (un "pack" de 6 whooshes queda como 6), lo clasifica por el nombre del archivo
(whoosh, swish, clic, pop, ding, notificacion, dinero, teclado, camara, error, impacto, riser, glitch, musica) y anota dónde pega cada uno.
Si algo cae en `otros`, que renombre el archivo con una palabra clara. Kit mínimo recomendado: 3+ whoosh, 3+ clic/pop, 1 swish, 1 ding,
1 notificación, 1 impacto, 1 riser, 2 músicas tranquilas.

## Lo que no hace sola (y está bien)
- No elige stock a ciegas: propone 6 y el humano elige. Muchas tomas de stock "matchean" la palabra pero no el tono.
- Las tipografías son Cormorant (cursiva sintética) + Inter Black; si el cliente tiene tipografía de marca, cambiá `@font-face`.


## Videos de fotos (sin persona hablando)

Para clientes que mandan fotos de un trabajo (ej. JC Refrigeración: obras de aires). Plantillas en `fotos/`:

| estilo | qué es | cuándo |
|---|---|---|
| `collage` | tarjetas tipo polaroid que entran volando y se apilan, portadas por sección, cierre + logo | muchas fotos por etapas, primer video de un cliente |
| `linea-tiempo` | fotos a pantalla completa, línea de meses arriba, contador "9 meses después", **antes/después con cortina**, cierre + logo | obras con fechas (preinstalación → montaje), pares del mismo lugar antes/después |

Si el cliente ya tiene un video con un estilo, usá el otro para no repetir.

### Flujo
1. **Preparar**: `python3 <skill>/fotos/preparar_fotos.py <id> <collage|linea-tiempo> <fotos…>` y `… <id> <estilo> --logo <logo>`.
   Deja `f<n>` (tarjeta), `b<n>` (fondo desenfocado) y `p<n>` (pantalla completa), `hoja.jpg` y `duplicados.txt`.
2. **Mirar todas las fotos** (Read de cada una): sacar las repetidas (ráfagas casi iguales: usar 3 seguidas como stop-motion), y ordenar
   **cronológicamente** según lo que cuente el cliente (audios). Si falta una foto que el cliente nombra, avisar; no inventar con fotos de otra obra.
3. **Editar `build.py`**: la lista de fotos/etiquetas/tiempos (los ejemplos traen las fotos de JC Refrigeración: reemplazalas).
   En `linea-tiempo` los pares antes/después son `kind="slider", after=...` y deben ser **el mismo lugar** (mismo techo/luz/pared).
4. **Textos — estilo del cliente desde el primer intento**: etiquetas de 2–4 palabras, sin artículos, términos de oficio
   ("Cañerías por losa", "Caja para equipo", "Montaje", no "Colocación"). Cierre con su propia frase si la tiene.
5. **Colores**: los del logo (azul `#1677e8` + naranja `#ffa21f` para JC; `python3 build.py azul|rojo` en collage). Fondos claros, no oscuros.
6. `python3 build.py`, `cd public && npx hyperframes check` (los `text_occluded` del cierre bajo el logo son intencionales;
   cualquier otro, arreglarlo: suele ser `z-index` de las tomas por encima de los textos), render con `--sdr`, y `python3 mezcla.py`.
   `linea-tiempo/mezcla.py <musica.mp3> <segundo_de_arranque> <salida.mp4>`: arrancar la música justo en el primer golpe del beat.
7. Hoja de cuadros (ffmpeg `-ss` + `tile`) y mirarla antes de entregar: textos que se pisan (títulos de 2 líneas), legibilidad sobre la foto.

### Música
Electrónica prolija, no "informal": Pixabay Music (licencia libre, sin atribución), búsqueda `electronic corporate`.
Probados: The_Mountain "Corporate Electronic" (beat a los 4,2 s), Orvien "Electronic Corporate" (desde 16,45 s), AtlasAudio "Upbeat Electronic".
Mezcla: música a −19 LUFS, final a −14 LUFS (sin voz).

## Voz en off + tomas (reel de lugar / hostal / local, sin nadie hablando a cámara)

Cuando Ivan manda un audio de voz (ElevenLabs u otro) + varias tomas crudas del lugar + a veces un video de referencia.
Herramientas en `voz-en-off/`: `edl.py` (ejemplo de lista de cortes), `cortar.py`, `mezcla.py`, `ejemplo-index.html`.

**Si hay video de referencia, analizarlo antes de nada** (no adivinar el estilo):
- Cortes: `ffmpeg -i ref.mp4 -vf "select='gt(scene,0.25)',showinfo" -f null -` → ritmo real (el reel de viajes típico corta cada ~0,9 s).
- Hojas de contacto a 2 fps y a 10 fps del arranque para ver cómo entran los textos.
- Transcribir la referencia también: muestra la estructura del guion (gancho con precio/dato → nombre del lugar → recorrido → contacto/perfil → "seguime").

**El estilo "reel de viajes" que pidieron (referencia @sergiotrips):**
- Cortes secos, sin transiciones. Cada toma con zoom lento alterno (push-in / push-out ~8%): da vida sin marear.
- Tomas aceleradas ×1,2–1,6 (los paneos de celular son lentos), recortando trozos distintos de la misma toma.
- Color subido: saturación ×1,3, algo de contraste, un toque cálido (ver `GR` en `cortar.py`). Las tomas de iPhone vienen bt709 y rotadas −90: pasarlas antes a 1080x1920 30fps (`ffmpeg` aplica la rotación solo).
- Textos: Impact blanco, MAYÚSCULAS, borde negro + sombra 3D escalonada (7 px), arriba (~300 px), **escritos letra por letra** con tecleo. 2.ª línea en amarillo `#ffd23f`. Rayitas "\ | /" de destello a los lados del gancho. No hay subtítulos corridos: rótulos cortos que siguen a la voz ("Cocina / bien equipada").
- Gancho con lo más vendedor + nombre del lugar con pin rojo + ciudad.
- Cierre: video desenfocado + tarjeta tipo perfil de Instagram (avatar = recorte del cartel/logo del lugar) + "ESCRIBILES Y CONSULTÁ DISPONIBILIDAD" + flecha que rebota. Fundido a negro el último 0,7 s.
- Lo que la voz nombra y no hay toma (ubicación, paradas, playas, distancias) → **mapa animado a pantalla completa** (mar con olas, costa, sierra, pines que caen al decir cada lugar, rutas punteadas que se dibujan, micro que recorre una ruta, "15 cuadras a la bahía"). Gustó más que meter stock.

**Flujo:**
1. Transcribir la voz (`npx hyperframes transcribe voz.wav --model small`) y anotar el segundo de cada frase.
2. Hoja de contacto de cada toma (6 cuadros) → mapear qué toma va con qué frase. Usar la persona/el cartel en el arranque y antes del cierre.
3. Escribir `edl.py` (inicio, fin, toma, entrada, velocidad; `None` = hueco para animación) cortando en el arranque de cada frase/palabra clave. Verificar que `entrada + duración×velocidad` no pase el largo de la toma.
4. `python3 cortar.py <proyecto>` → `public/base.mp4`. Los cuadros se cuentan acumulados (`round(b*30)-round(a*30)`) para que no se corra el sincro.
5. `index.html` a partir de `ejemplo-index.html` (video muteado + zooms + rótulos + mapa + tarjeta). Las fuentes, siempre con `@font-face` a un archivo local (Impact se copia de `/System/Library/Fonts/Supplemental/Impact.ttf`, Inter 400/700 de los assets de talking-head-recut); sin nombres de fuentes del sistema en el `font-family` o `hyperframes check` falla.
6. En SVG, si GSAP escala un `<g>` que ya tiene `transform="translate() scale()"`, pisa la escala: poner la escala en un `<g>` interior.
7. Render `--sdr`, luego `python3 mezcla.py render.mp4 voz.mp3 musica.mp3 final.mp4 [offset] [intro.mov inicio fin]` (los tiempos de rótulos, sonidos, duración y fin de la voz van en `mezcla.json`, en tiempo de la voz): voz −15 LUFS, música −23 LUFS que sube al terminar la voz, tecleo en cada rótulo, clic en cada pin, whoosh en entradas.
8. Entregar recomprimido (`-crf 19 -preset slow -movflags +faststart`): el render sale de ~100 MB, así queda ~55 MB.

**Correcciones de Ivan en el reel de Belu (aplicar de entrada):**
- **Hacer un RECORRIDO, no saltar.** Ordenar las tomas como si caminaras el lugar (fachada → entrada/patio → galería → sala → cocina → habitaciones) y no volver a un ambiente ya mostrado. Si una toma pasa caminando de un ambiente al otro (galería → cocina), usarla de corrido: se entiende como recorrido. Mejor usar más tramos distintos que repetir.
- **Mirar si alguna toma tiene la voz real de la persona** (transcribir el audio de cada toma, sobre todo las de la persona a cámara). Si dice la primera frase del guion, el video ARRANCA con esa toma y su audio, y la voz en off entra después (`edl.py` con `O` = largo de la intro; `mezcla.py ... intro.mov inicio fin`).
- **Cuando la voz habla de afuera (playas, paseos, la zona), no usar tomas del lugar por dentro**: pedir tomas de afuera o usar mapa animado.
- **Fotos de Google Maps del lugar** suman variedad (fachada, otras habitaciones): bajarlas desde la ficha (`lh3.googleusercontent.com/gps-cs-s/<id>=w1600`), y meterlas en el EDL como `"mXX"` (`tomas/mXX.jpg`): verticales con paneo lateral, apaisadas sobre fondo desenfocado. Cortes rápidos de 0,7–1 s en las habitaciones. Solo si aportan.
- **Mapa: satelital real, no dibujado.** El mapa vectorial "de caricatura" no gustó ("muy feo") y tambaleaba: las etiquetas HTML no seguían al SVG que se escalaba. Hacerlo así:
  - Mosaico de Esri World Imagery (`server.arcgisonline.com/ArcGIS/rest/services/World_Imagery/MapServer/tile/{z}/{y}/{x}`, curl con User-Agent de navegador): z13 para toda la zona + z14 alrededor del lugar para el arranque cerca, con máscara radial para que no se note el borde. Coordenadas = píxeles z13 relativos al origen del mosaico (fórmula Web Mercator). Créditos chicos "Imágenes: Esri, Maxar, Earthstar Geographics".
  - Una sola cámara `{x, y, s}` tweeneada con GSAP y `onUpdate: apply`: `apply()` mueve el mosaico y calcula la posición en pantalla de cada pin y etiqueta (no escalan). Nada de animar `transform` de un elemento que `apply()` también toca: el rebote del pin va en el `<svg>` interior.
  - Movimiento: deriva lenta cerca del lugar → alejarse con `power2.inOut` → deriva lentísima mientras caen los pines. Sin `back.out` en la cámara.
  - Pines estilo Google Maps (rojo, sombra) + etiquetas en píldora blanca (Inter 700). Rutas blancas con `pathLength="1"` y `strokeDashoffset 1→0`. Ícono de micro azul recorriendo la ruta.
  - **Ubicar cada lugar donde lo reconoce la gente, no en el punto más lejano.** Un parque o zona grande (ej. Tayrona) va donde empieza / donde están las playas conocidas más cercanas (Bahía Concha, Neguanje), no en su otra punta: si no, "parece que queda re lejos". Encuadre final lo más cerrado posible que entren todos los pines (s≈0,8, no 0,5): se ve nítido y se entiende la cercanía.
  - El agua de Esri a veces viene en parches morados: pasar los mosaicos a HSV y llevar los tonos 170–245 (PIL) con saturación > 40 a turquesa (135). El mosaico z14 tiene que cubrir todo el encuadre final, con bordes desvanecidos arriba y abajo.
- **Guion: ofrecer acortarlo** si la voz pasa de ~40 s o repite muletillas ("súper", "re", "cómodo", "bien ubicado" dos veces). Con el guion corto (34 s) quedó mejor. Al recibir el audio nuevo: transcribir, rehacer `edl.py` frase por frase, y pasar los tiempos de rótulos, mapa, cierre y `mezcla.json` a la voz nueva.
- Al revisar el guion, preguntar si falta algún lugar que al cliente le importe (en Santa Marta faltaba El Rodadero). Si el audio ya está grabado, sumarlo como pin en el mapa.
- Tomas de la persona disfrutando (lancha, playa) van al final, en la frase emotiva ("nos sentimos como en casa"), usando solo el tramo donde se le ve la cara.
- **No repetir la toma de la persona** que ya se usó en la intro (aunque sea otro tramo): se nota. Buscar otra toma o foto.
- **Fotos con paneo: arrancar CENTRADAS.** Si la foto dura ~1 s, paneo corto alrededor del centro (`x = (iw-1080)*(0.32+0.36*t/d)`), nunca de un costado al otro: si no, se ve la pared y se corta antes de mostrar la habitación.
- **Punto de entrada de cada toma: donde ya se ve lo importante.** Antes de cerrar el EDL, sacar tiras cada 0,5 s de cada toma y la hoja inicio/medio/fin de cada corte (`base.mp4`). Si el primer cuadro es pared, columna o heladera, mover la entrada. Bajar la velocidad (×1,0–1,2) en tomas cortas para que el ambiente se llegue a ver.
- Tarjeta de Instagram con el @ real del lugar (pedirlo si no está) y un dato verificable (ej. "★ 4,9 en Google").
- Mezcla: la intro va CONCATENADA con la voz (`concat`), no con `adelay` + `amix`: así el audio arrancaba 3 s tarde y se perdía la intro. Verificar siempre transcribiendo los primeros 8 s del final y con `ffprobe` que el audio empiece en 0.

**Música para este formato:** tropical house / summer house de Pixabay con energía pareja desde el segundo 0 (medir con `volumedetect` cada 4 s; descartar los que arrancan con intro floja). Usada: "Tropical House" de The_Mountain (`island-tropical-house-593082`). Para bajar de Pixabay: leer la página del tema con `fetch` desde el navegador, sacar `audio/AAAA/MM/DD/audio_xxx.mp3` y bajarlo con curl con User-Agent de navegador y referer pixabay.

## Animaciones 3D (Three.js dentro de HyperFrames)
Para tapar tomas que faltan (pantalla negra, plano que "se nota IA") o explicar algo técnico, hacer planos 3D en vez de 2D planos: se ven de otro nivel.
- `bash <skill>/3d/preparar_3d.sh <proyecto>/anim` → Three.js local (sin CDN), GSAP y fuentes. Partir de `3d/ejemplo-3d.html` (reel de detailing de Manuel: arañazos, corte de capas con cerámico, gotas que resbalan, cierre con precio y tarjeta "ESCRÍBEME").
- Todo es función del tiempo: `renderAt(t)` llamado desde `hf-seek` y desde un tween de GSAP (`onUpdate`) del mismo timeline donde van los textos HTML. Nunca `requestAnimationFrame`.
- Calidad de cine: `ACESFilmicToneMapping`, `MeshPhysicalMaterial` con `clearcoat` (pintura de auto), bloom suave (`UnrealBloomPass` 0.3/0.55/0.82). El entorno se arma con una escena propia (ej. el techo de hexágonos LED del taller del cliente) y se hornea con `pmrem.fromScene(envScene, 0, 0.1, 100, { size: 1024 })` — con el tamaño por defecto (256) los reflejos salen pixelados.
- Un `PointLight` fuerte quema todo: intensidad 2–8 y el brillo que lo den los reflejos del entorno. Para que el reflejo caiga en el centro del cuadro, ubicar la luz con la fórmula espejo (`aimKey`).
- Vertical 9:16: los objetos anchos (un corte de capas) no entran. Cámara cerca y de costado, el objeto saliéndose del cuadro, y las etiquetas en un margen fijo (x=70) a la altura proyectada de cada capa.
- Gotas de agua: semiesfera achatada con `transmission: 1, ior: 1.33`; se leen sobre pintura de color (rojo) con cámara rasante, no mirando de arriba (de arriba solo se ve el reflejo).
- Iterar con `hyperframes snapshot` (1 cuadro por plano) hasta que se entienda sin la voz: la primera versión casi nunca se entiende.
- Render aparte (`--sdr`), cortar cada plano a `public/stock/NN.mp4` y meterlos por `"stock"` en `proyecto.json`.
- Referencia de técnicas de cine en Three.js: skill "threejs-cinematic-scenes" (github.com/michaelheina/threejs-cinematic-skill-for-agents).

## Aprendido en talking-heads (Manuel, dic 2026)
- Si al final la pantalla queda en negro (el cliente no pudo generar su imagen), cubrir ese tramo con animación 3D a pantalla completa con la voz encima, cerrando con la tarjeta del CTA.
- Recortar silencios > 0,3 s dejando 0,06 s de aire a cada lado (`silencedetect=n=-30dB:d=0.2`), con fundidos de 10 ms en el audio para que no haga clic.
- Si una toma "se nota IA" o es floja, taparla ENTERA con animaciones a pantalla completa (no superpuestas), una por cosa que nombra la voz, renderizadas en una composición aparte, cortadas a `public/stock/NN.mp4` y metidas por `"stock"` en `proyecto.json`.
- Remera blanca: los subtítulos no se leen encima. Bajar `subs_top` a la zona oscura (pantalón, ~1570) y reforzar la sombra.
- Si mandan un tema comercial (rap, hits): hacer la versión principal con música libre y la otra aparte, avisando que en anuncios de Meta lo pueden silenciar y que la letra pisa la voz.

## Estilo "capas" (textos por detrás de la persona)
Cuando pidan palabras o gráficos que pasen por detrás de quien habla, o un nivel tipo anuncio de IA: leer `capas/METODO.md`. Trae ejemplo completo (`capas/ejemplo-index.html`), los tiempos exactos de los subtítulos y un generador de sonidos (`capas/sonidos_capas.py`).

## Edición cómica
Cuando pidan algo gracioso, navideño o de campaña: leer `comedia/METODO.md`. Trae ejemplo (`comedia/ejemplo-index.html`, `comedia/ejemplo-plan-audio.json`) y `comedia/banda_comica.py`, que genera música y efectos propios.

## Edición seria tipo anuncio de lujo
Default para marcas que venden calidad: leer `cine/METODO.md` (ejemplo completo y `cine/banda_cine.py` con música navideña dramática propia).

## Pantalla partida (tutoriales y comparaciones)
Animación arriba y persona abajo: seguir `pantalla-partida/METODO.md`.

## Avatar 2D (personaje dibujado con voz) y chat de IA en pantalla
Seguir `avatar-2d/METODO.md`. El chat sirve también en pantalla partida con persona real. Si el guion habla de noticias o cosas que existen, usar la variante con fragmentos reales arriba (`avatar-2d/con-clips/`).

## Gancho visual
Todo video nuevo lleva uno: elegirlo de `GANCHOS-VISUALES.md`.

## Elegir la música
Antes de poner música en un talking-head: leer `MUSICA.md`. Nada de electrónica corporativa con bombo parejo.

## Se edita solo (caja de chat que dispara efectos)
Para videos tipo "esto lo editó una IA": gancho crudo | editado lado a lado, pedidos que se escriben y disparan cada efecto, y pasos con la onda real de la grabación. Ver `se-edita-solo/METODO.md`.

## Vlog corto (varias tomas de celular, entretenido)
Para "hicimos un vlog, editalo": corta silencios sin sacar escenas, dos estilos (juguetón con lista de misión, o sobrio), chistes que salen de lo que dicen. Ver `vlog/METODO.md`.
