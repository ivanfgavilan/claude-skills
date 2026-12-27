# Vlog corto y entretenido (celular, varias tomas, dos personas)

Para "hicimos un vlogcito, editalo". Primer uso: 3:37 de crudo a 2:49, 77 tramos, sin sacar ninguna escena.

## Antes de cortar
- **Preguntar o deducir si el crudo ya viene elegido.** Si la persona ya dejó lo importante: respetar orden y escenas, sacar solo silencios (>0,35 s) y acelerar lo que no tiene charla (x1,5 a x3,4).
- Buscar el **remate** escondido en la charla y armar todo hacia ahí (ej.: subieron la mesa a la terraza y al final comieron abajo porque no había luz).

## Qué lo hace entretenido
- **Un hilo que vuelve:** papelito "Misión" con lista que se va tildando en cada logro. En el remate aparece un ítem nuevo con una cruz: lo que faltaba.
- **Chistes que salen de lo que dicen**, no inventados aparte: "experta en tragos" y 10 s después "nunca hicimos tragos" -> cartel "experiencia: 0".
- Imagen al revés para "tuvimos que bajar" (la misma toma de subir la escalera, en reversa y casi sin color).
- Rayón de disco y música cortada en el problema; vuelve otra música, cálida, en "igual está lindo".
- Zoom de novela en 3 golpes para el papelón. Barra de carga y buscador falso para cuando algo no sale.
- Cierre con la foto en marco de polaroid.
- Letra a mano (Caveat Brush) para comentarios, letra redonda (Fredoka) para subtítulos.

## Subtítulos
- **Un color por persona** (blanco/amarillo y rosa). Quién habla se mide por el tono de voz: `python3 subs.py` imprime los Hz (menos de 185 = voz grave).
- **Nunca subtitular canciones** ni lo que no se entiende seguro (pedido expreso). Los tramos dudosos van sin texto.
- Tiempos por palabra: whisper-cli con `-nfa -dtw medium -ojf`; cada marca cae ~0,15 s después del arranque real. Transcribir pedacitos sueltos de 2 s da disparates: usar tramos largos.
- Ningún cartel sobre los ojos de nadie: revisar una tira de cuadros cada 1 s.

## Sonido
- Voz de cada tramo emparejada con ganancia fija, sin mejorador. Música más baja cuando hablan y arriba en los tramos sin charla (la curva va horneada en `musica.wav`).
- Si en el crudo suena una canción ajena, silenciar ese tramo y poner música libre.
- Navideñas de Mixkit que funcionaron: 862 (alegre, pareja) y 510 (cálida, desde el segundo 11).

Orden: `corte.py v` -> `subs.py` -> `armar.py` -> render -> `sonido.py` -> mezcla (`anuncio-celular/mezcla_anuncio.py` sin su `loudnorm` en la música).
