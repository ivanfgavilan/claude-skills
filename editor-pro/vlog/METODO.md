# Vlog corto y entretenido (celular, varias tomas, dos personas)

Para "hicimos un vlogcito, editalo". Primer uso: 3:37 de crudo a 2:49, 77 tramos, sin sacar ninguna escena.

## Antes de cortar
- **Preguntar o deducir si el crudo ya viene elegido.** Si la persona ya dejó lo importante: respetar orden y escenas, sacar solo silencios (>0,35 s) y acelerar lo que no tiene charla (x1,5 a x3,4).
- Buscar el **remate** escondido en la charla y armar todo hacia ahí (ej.: subieron la mesa a la terraza y al final comieron abajo porque no había luz).

## Tono: lindo, pero hasta ahí
Hay dos estilos y **conviene mostrar los dos**: en el primer vlog una persona pidió la sobria y la otra terminó eligiendo la primera.

**A) Juguetón (el elegido), en `con-lista/`:** letra a mano, lista "Misión" que se va tildando, música del tema, chistes con sonido. Ajustes pedidos: la lista **sin hoja de papel, solo las letras** con sombra, y el **título del principio sin emojis**.

**B) Sobrio, en esta carpeta:**
- **Una sola letra limpia** (Poppins 600 para subtítulos, 800 para títulos), blanca, sin rotar ni rebotar.
- **Sin** listas en papel, emojis, stickers, nieve ni dibujitos.
- **Música de vlog estándar** (guitarra acústica, tranquila), no la del tema del día.
- Pocos carteles, uno cada 15-20 s como mucho, y solo si suman: "x3", "mientras tanto…", "mala idea", el precio que cuenta, el buscador con lo que dicen.
- Efectos de sonido contados (unos 15 en casi 3 minutos): pasada suave en cambios de escena, teclado, caja registradora.

## Qué lo hace entretenido
- **El ritmo:** silencios afuera, lo que no tiene charla acelerado, encuadre que cambia apenas en cada corte.
- **Chistes que salen de lo que dicen:** los presentan como expertos en tragos y después "nunca hicimos tragos" -> "experiencia en tragos: 0".
- Imagen al revés para "tuvimos que bajar". La música se corta en el problema y vuelve en "igual está lindo".
- Zoom en 3 golpes y blanco y negro para el papelón, una sola vez.
- Cierre con la foto en marco blanco simple y una línea de texto.

## Subtítulos
- Texto blanco; la palabra clave lleva **un color por persona** (amarillo y rosa), del mismo tamaño que el resto. Quién habla se mide por el tono de voz: `python3 subs.py` imprime los Hz (menos de 185 = voz grave).
- **Nunca subtitular canciones** ni lo que no se entiende seguro (pedido expreso). Los tramos dudosos van sin texto.
- Tiempos por palabra: whisper-cli con `-nfa -dtw medium -ojf`; cada marca cae ~0,15 s después del arranque real. Transcribir pedacitos sueltos de 2 s da disparates: usar tramos largos.
- Ningún cartel sobre los ojos de nadie: revisar una tira de cuadros cada 1 s.

- **Subtitular también las preguntas dichas bajito y las respuestas con gestos** (mueve la cabeza que no -> "no…"). Revisar los tramos marcados como "sin charla" antes de bajarles el volumen: ahí se escondía un chiste.
- Si alguien canta a cámara, sí se subtitula, con ♪. Lo que no se subtitula es la música de fondo.

## Sonido
- Voz de cada tramo emparejada con ganancia fija, sin mejorador. Música más baja cuando hablan y arriba en los tramos sin charla (la curva va horneada en `musica.wav`).
- Si en el crudo suena una canción ajena, silenciar ese tramo y poner música libre.
- Mixkit que calza: 963 (guitarra acústica, tranquila, viaje). Las etiquetas de cada tema en la web dicen instrumento y ánimo: sirven para elegir sin escuchar.

Orden: `corte.py v` -> `subs.py` -> `armar.py` -> render -> `sonido.py` -> mezcla (`anuncio-celular/mezcla_anuncio.py` sin su `loudnorm` en la música).
