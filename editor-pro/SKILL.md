---
name: editor-pro
description: Edita talking-heads verticales (Reels/TikTok/Shorts) con nivel de editora profesional — encuadre, zooms de golpe, stock literal con transición de desenfoque + whoosh, subtítulos palabra por palabra (serif cursiva + palabra clave grande en color con clic), sonidos puestos solos desde una biblioteca propia, música de fondo y mezcla a nivel Reels. Busca stock en Pexels y arma una página para que el humano elija la toma. Usala cuando Ivan mande una toma cruda de alguien hablando a cámara y pida "editalo", "dale el estilo pro", "como la editora", "ponele stock, subtítulos y sonidos", o mande sonidos nuevos para la biblioteca. También hace videos verticales armados SOLO CON FOTOS (obras, antes/después, trabajos de un oficio): collage animado o línea de tiempo con antes/después, cerrando con el logo. Usala cuando Ivan mande fotos de un cliente y pida "armá un video", "hacé tu magia", "un collage" o "un antes y después". Responder en español rioplatense.
---

# Editor pro de talking-heads

Estilo sacado de los videos "Qyra V24/V9" de una editora profesional y probado en "Erika ad 2" (RE/MAX Devoto).
Todo local y gratis: HyperFrames + GSAP para el render, ffmpeg, Python puro, Whisper local. Stock de Pexels (API gratis).

Herramientas en `herramientas/` (de esta skill). Proyectos en `~/Documents/Editor-Pro/proyectos/<id>/`.
Biblioteca de sonidos en `~/Documents/Editor-Pro/sonidos/` (ver «Biblioteca»).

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
