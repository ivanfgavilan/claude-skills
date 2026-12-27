# "Se edita solo": la caja de chat que dispara cada efecto

Para videos donde alguien dice "esto lo editó una IA". Tres piezas que se pueden usar juntas o sueltas.

## 1. Gancho crudo | editado (0 a 3 s)
`gancho.html` + `gancho.js`. Dos cuadros 510x907 lado a lado con la MISMA toma: izquierda cruda y lejos, derecha recortada y con un golpe visual por palabra
(letras detrás de la cabeza, blanco y negro con trazo, fondo de rayos, texto en arco, onda). Arriba, en grande, lo que dice la voz.
Salida: el editado vuela y el crudo se agranda a pantalla completa (escala 1080/510). Resultado primero, proceso después.
- El primer cuadro tiene que estar ya armado: es la portada.
- El usuario prefirió este gancho antes que arrancar crudo a pantalla completa.

## 2. Pedido -> efecto
`plantilla.html`. Lista `PE` = {x: texto, a: empieza a escribir, z: termina, e: envía}. El texto se escribe en menos de 0,8 s mientras lo dice,
se envía al terminar la frase y el efecto cae 0,05 a 0,1 s después del clic. La caja no cambia nunca de lugar (y 1424 a 1562).
- Zoom de golpe: la capa de cerca es un recorte ampliado aparte, puesto en las coordenadas del crudo y con la misma cámara. Así no se pixela.
- La música entra en el golpe del último pedido (`callar` en el plan hasta ese segundo; `desde` elegido para que caiga un golpe de la música ahí).

## 3. Pasos con datos reales
`final.html` + `final.js`. Número gigante detrás de la cabeza que se achica a la etiqueta "Paso N"; onda de la grabación entera (150 barras; rojo = lo que se cortó,
celeste = lo que quedó) que tira lo rojo y se junta; archivos que entran al chat; tira de fotos del propio video; "más rápido" acelera de verdad la frase (atempo 1,25).

## Lo que hay que cuidar
- **Falsas largadas escondidas:** la transcripción entera las tapa. Transcribir de a pedazos cortos alrededor de cada silencio ("mirá, le pido su… mirá, le pido subtítulos").
- **Contar cuadros, no segundos** al cortar (`cortar_c.py`): con varias tomas, `-t` suma cuadros y la boca se desfasa al final.
- **Silueta:** sumar dos máscaras (encuadre abierto + cerrado) da brazos firmes y bordes finos. Un objeto quieto que parpadea (una silla) se fija con la máscara de un solo cuadro.
- El render no sigue accesos directos (symlinks): copiar `fonts/` y `vendor/`.
- En zsh, `$1:end` se lee mal: usar `${1}:end`.
- Color: revisar que la piel no quede rosada ni el pelo azul.
- Terminar antes de que la persona baje la vista. Nunca un video ajeno en "REFERENCIA".

Orden: `cortar_c.py voz|video` -> `alinear.py` (en `avatar-2d/`) -> `siluetas.sh` -> `armar_c.py` -> render -> `anuncio-celular/mezcla_anuncio.py`.
Los tiempos y textos de los archivos son los del primer video: cambiarlos por los de la voz nueva.
