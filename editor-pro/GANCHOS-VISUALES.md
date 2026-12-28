# Ganchos visuales (24)
Si el brief dice "gancho visual: 06", usar ese. Si no dice nada, **proponer uno y explicar por qué**. Se copia el recurso, nunca el material de referencia.

Ya hechos como código: **01** (franja que se abre a golpes, `PA` en `avatar-2d/armar.py`), **06** y **07** (niveles de color arriba y marcas rojo/verde, `nivel()` y `sello()` en `avatar-2d/plantilla.html`), **03** (texto o logo detrás de la persona, `capas/`). **Rafaga + 03 + 05** (escenas a toda velocidad, palabra gigante detras de la cabeza y corte seco: `avatar-2d/con-clips/rafaga.py`). Faltan de prioridad A: 04 y 09.

## A. Los hace la edición sola (la persona solo habla a cámara)

| N.º | Gancho | Qué se ve | Cómo hacerlo | Prioridad |
|---|---|---|---|---|
| 06 | **Una línea sincronizada con la voz** | Una barra arriba con un cursor que avanza mientras habla. Cambia de etiqueta: ❌ mal → ⚠️ aburrido → ✅ bien | Un solo gráfico durante todo el video, fijo arriba. El cursor sigue los tiempos de la transcripción | **A** |
| 07 | **Rojo = mal, verde = bien** | Línea o zona roja sobre la imagen mientras dice "nunca"; pasa a verde en "así" | Marcas encima del video, con corte de encuadre en el cambio | **A** |
| 03 | **Logo que cae atrás de la cabeza** | El logo de Claude entra desde arriba y queda detrás de la persona. Abajo, el título; después un contador 60 → 0 | Capa entre fondo y persona (`remove-background`, estilo "capas") | **A** |
| 05 | **El resultado, gigante, atrás** | La persona recortada en chico y atrás van pasando los resultados girando en 3D | Recorte + tarjetas en 3D, una cada 0,5 s | **A** |
| 01 | **Golpe que abre la pantalla** | Arranca en negro con una franja fina. Con cada golpe la franja se abre hasta llenar la pantalla | Máscara rectangular con keyframes en cada golpe. Sonido de golpe en cada uno | **A** |
| 09 | **Comparación en silencio** | "Miren esto" y se calla. Arriba, dos videos lado a lado | Dos cuadros con etiqueta. Dejar el silencio, no rellenarlo | **A** |
| 04 | **Titular de tarjetas** | La frase armada con cajas de distinto color y tamaño, con el logo adentro | Caja blanca, caja roja y texto suelto. Está completa desde el cuadro 1 | **A** |
| 17 | **Pasar entre apps** | Las apps del celular van pasando y cada una tiene una palabra de la frase | Animar el selector de apps del iPhone, 0,4 s por tarjeta | B |
| 11 | **Teclado del teléfono** | Los números se van convirtiendo en fotos y al final aparece "llamar" | Rehacer el teclado. Sirve para listas de herramientas: un logo por tecla | B |
| 12 | **La cámara revela** | Interfaz de cámara, se saca la foto y aparece lo que no estaba | Interfaz + flash + cambio de imagen. Sirve para antes/después | B |
| 16 | **Pasado / presente / futuro** | Pantalla en 3 franjas que se prenden de a una | 3 franjas; la del medio queda última, para generar espera | B |
| 13 | **Rasgar papel** | Se rompe un papel y abajo aparece el tema | Máscara con borde de papel + sonido de papel | B |
| 15 | **Sopa de letras** | Letras encima de la imagen y se marca la palabra | Grilla + trazo a mano que rodea la palabra | C |
| 02 | **Subtítulos que siguen a la persona** | El texto va pegado a la cabeza cuando camina | Seguimiento de cara. Solo si se mueve | C |

## B. Los graba la persona (la edición los acompaña)

| N.º | Gancho | Qué hace la persona | Qué suma la edición |
|---|---|---|---|
| 08 | **Señalar y que aparezca** | Señala a un costado con el dedo, después al otro | El cartel o la imagen aparece justo donde señala |
| 10 | **Mirar la prueba en la compu** | Sentado con la notebook, mira la pantalla y después a cámara | El video o la captura sale flotando arriba de la notebook |
| 23 | **Reacción a la pantalla** | 3 o 4 s de cara de sorpresa mirando la compu, sin hablar | Texto fijo + corte a la pantalla |
| 24 | **Cara de alarma** | Arranca agarrándose la cabeza | Cartel corto arriba |
| 19 | **Sentarse y arrancar** | La silla vacía; entra, se sienta y ya está hablando | Corte seco al sentarse, sonido al apoyar |
| 18 | **Tirar un objeto** | Tira un marcador o un papel a un costado | Transición de barrido en la dirección del objeto |
| 14 | **La mano que trae el texto** | Acerca la mano a cámara y la abre | El texto nace en la mano y crece |
| 20 | **Desde arriba** | El celular alto, él mira para arriba | Texto fijo abajo |
| 21 | **Abrir una puerta** | El celular adentro de un placard; abre y habla | Sonido de puerta, luz que sube |
| 22 | **Fósforo encendido** | Prende un fósforo y habla hasta que se apaga | Sonido de encendido. Funciona como reloj: hay que ver si llega |

---

## Reglas para cualquier video
1. **El cuadro 1 ya tiene que tener algo raro o en movimiento.** Nada de fundidos, logo ni un segundo quieto.
2. **El texto del gancho está completo desde el principio.** Los subtítulos van palabra por palabra; el titular, no.
3. **Un solo gráfico protagonista.** En los reels más vistos analizados hay uno solo, y cambia con lo que dice. Si aparece una cosa nueva por frase sin relación, distrae.
4. **El gráfico va con la voz.** Aparece en la palabra exacta, no "por ahí".
5. **No mostrar la respuesta antes de tiempo.** Si el gancho abre una pregunta, el resultado va tapado o borroso hasta que lo dice.
6. **Zonas** (del reel de 14,8 millones): ojos en el tercio de arriba, texto a la altura del pecho, nada importante abajo ni a la derecha.
7. **El silencio también es un gancho.** Si la persona se calla a propósito, no cortarlo ni taparlo con música.
