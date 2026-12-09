## 2026-12-09 · revisor

Pieza: «¿Qué ceno hoy?» · formato 8 (Comidas y cocina) · langease.mp3 desde 16,51 s.

### Comprobaciones
- **Beats:** el array `BEATS` coincide con `musica.json` (langease, beat 32 = 16,51; todos los valores = beat − 16,51). Golpes fuertes, bien restados.
- **Mapa de la música: MAL.** Medido con RMS (0,25 s y 0,05 s): el corte de respiración está en rel. **10,74-11,30** (no en 11,74-12,4), la vuelta es el golpe **11,40**, y la pista es silencio digital desde **15,3** (no hay cola hasta 16,2). Con el guion original, la "respiración" caía sobre música llena y el vídeo acababa con 0,7 s de silencio.
- **Formato/función:** no repite función (imprevistos hoy, Enfoque mañana 20:00) ni música. **Pero** la escena 3 (tarjetas en abanico) y la estructura .sub + móvil + abanico calcaban la demo en 4 pasos de hoy 20:00 y modelo-pro.
- **Zona segura:** bien en general. Fallo: en el push-in de la escena 5 (scale 1.35, y −260) la parte alta del móvil sube a y≈140 y se come el titular de top 300 (negro sobre negro).
- **Datos:** inventados. Dos restos cercanos a la captura: "Omnívora · 30 min" (meta de `comidas_menu_ia`) y "Echa: Aceite de oliva" (de `modo_cocina`).
- **Mensaje único, duración y cierre:** bien. Los textos del cierre son idénticos a modelo-pro.
- **Kit:** todo es viable sin 3D. Falta un icono de llama en `renna-ui.js` (hay que hacer un SVG inline).

### Puntuación inicial
| Criterio | Nota |
|---|---|
| Gancho del primer segundo | 4 |
| Claridad sin sonido | 4 |
| Conexión real con función de Renna | 5 |
| Potencial de descarga | 4 |
| Originalidad | **3** (abanico + estructura de demo en 4 pasos repetidos) |
| Encaje con referencias | 4 |
| Viabilidad técnica | **3** (mapa musical erróneo, DUR con silencio, solape en el push-in) |

### Cambios hechos por el revisor en guion.md
1. **Música:** reescrito el mapa (silencio real 10,74-11,30, vuelta 11,40, fin 15,3). `DUR = 15.3`.
2. **Escena 3:** el abanico pasa a ser un **carrusel horizontal**, una cena por beat (b7, b8, b9, b10 y b10+0,25), con latigazo del carril, vecinas desenfocadas (profundidad de campo) y puntos de progreso. Sale del formato demo y suma ritmo.
3. **Escena 5:** el titular sale en b18 − 0,1, antes del push-in. Llama en SVG inline. "Echa: Cebolla · 1 ud".
4. **Escena 2:** meta "Mediterránea · 25 min · 2 personas".
5. **Escenas 6-8, rehechas sobre la música real:**
   - "La cena," en b20 y "resuelta." en el golpe 10,52; quietud total en el silencio de la pista.
   - En la vuelta (11,40) el marcador se convierte en punto, que viaja y se vuelve teal.
   - "Renna" en el golpe 11,80, lema en b24, píldora en b25, "3 días gratis" en b26 y latido del punto en 13,68. Fin en 15,3 con la cola.

### Puntuación final
| Criterio | Nota |
|---|---|
| Gancho del primer segundo | 4 |
| Claridad sin sonido | 4 |
| Conexión real con función de Renna | 5 |
| Potencial de descarga | 4 |
| Originalidad | 4 |
| Encaje con referencias | 4 |
| Viabilidad técnica | 5 |

**Veredicto:** guion-ok.

**Para edición:**
- Vigilar que "¿Qué" se vea nítida a 0,15 s.
- Vigilar que el clímax esté totalmente quieto durante el silencio.
- No alargar más allá de 15,3.

## 2026-12-09 · animación

**Hecho** (`escena.html`, plantilla y contrato de modelo-pro: `window.TL`, `window.DUR = 15.3`, `window.listo`, CustomEase suave/latigo, `B(n)` con el array `BEATS` del guion):
- Fondo #F3F5FA con manchas crema/lavanda/azul (blur 120) que respiran todo el vídeo; zoom lento del fondo en el gancho; la crema sube a #F9E3A0 en el clímax y vuelve en 11,40.
- Marcador amarillo como firma: elementos `.mk` (34 % de la altura, pegados a la línea base, detrás del texto, barrido scaleX en B(n)+0,15) bajo «hoy?», «la semana.», «hecha.», «paso a paso.» y «resuelta.». Nunca texto amarillo sobre claro.
- Gancho «¿Qué / ceno / hoy?» palabra a palabra (176 px, blur/escala), temblor de rotación ±3° en «hoy?», recomposición en titular de 150 px en b3 y latigazo a la izquierda.
- Móvil oscuro del kit: pantalla Comidas (segmentos, tarjeta «Menú con IA» con chispa, botón que se pulsa con dedo + onda amarilla) y pantalla Modo cocina (barra de 5 pasos, paso escrito palabra a palabra, chips «Fuego medio» con llama SVG inline y «8 min», «Echa: Cebolla · 1 ud», consejo con bombilla SVG, temporizador con anillo SVG, ▶→❚❚, flip 08:00→07:59→07:58→07:57, push-in al temporizador).
- Carrusel de 5 cenas (una por beat, latigazo con blur del carril, vecinas a 0,82/0,55/blur 6, chip de día que salta, puntos de progreso con píldora amarilla) que se recoge en pila y se funde en la lista de la compra (contador 0→24, checks amarillos con tachado en b12-b14; filas 4-5 sin marcar).
- Clímax «La cena, / resuelta.» quieto durante el silencio 10,74-11,30; en 11,40 el marcador se recoge en un punto que viaja en arco y se vuelve teal hasta el punto de «Renna.»; cierre idéntico a modelo-pro (11,80 / b24 / b25 / b26, latido 13,68).
- Revisado con `pelicula` (hojas /tmp/peli_2026-12-10_1400_1..4.jpg) y fotogramas sueltos a tamaño completo (1,75 · 3,25 · 6,75 · 9,75 · 11,47 · 11,62): texto legible, dentro de x60-940 / y250-1500, nada antes de tiempo (chips y palabras del paso con `gsap.set` inicial).

**Dudas para montaje / acabado**
- El paso del carrusel a «Vie» (b10+0,25) deja solo ~0,1 s a «Salmón al horno» antes de que empiece la pila (B11−0,2); se lee durante la pila, pero montaje puede adelantar el último paso o retrasar la recogida.
- Hueco vacío en la pantalla del menú bajo la tarjeta y entre el consejo y el temporizador en modo cocina (fiel a la app, pero se podría subir el temporizador).
- El anillo del temporizador solo baja un 6 % (como pide el guion): casi imperceptible; valorar exagerarlo.
- La salida del móvil en la escena 5 (B20−0,25) termina a 10,13, rozando la entrada de «La cena,» en B20.

## 2026-12-09 · montaje

Beats comprobados contra `musica.json` (langease − 16,51): el array `BEATS` coincide. Cambios en `escena.html` tras las notas de la jefa:
- **Carrusel de cenas protagonista:** tarjetas de 560×300 a **760×420** (radio 44, sombra de modelo-pro), centradas en **y 690-1110** y x 160-920; plato en Inter Display 64 px, meta 32 px, chip de día 30 px; paso del carril 720 px (las vecinas asoman ~130 px desenfocadas); puntos en y 1170. La deriva de cámara (rotZ −1,5°→0, scale 1,03) pasa a un envoltorio `#carrilCam`: antes la escala del carril amplificaba su traslación y la última tarjeta quedaba descentrada ~90 px a la derecha.
- **Una cena por beat entero:** Lun b7 · Mar b8 · Mié b9 · Jue b10 · **Vie b11** (antes b10+0,25). En b12−0,25 las otras cuatro vuelan a apilarse detrás de «Salmón al horno», que no se mueve y se lee quieta ~0,4 s, con su pulso; después la pila se funde en la compra.
- **Compra desplazada un beat:** titular, filas y contador en b12; checks en **b13 y b14** (Calabaza, Pasta corta). Quedan 3 filas sin marcar, sigue siendo una lista real. La salida (b15−0,15) no cambia.
- **Temporizador vivo:** en pausa el anillo está vacío; en b18 (▶→❚❚) se carga entero en 0,4 s, **late con brillo amarillo (drop-shadow 16 px, escala 1,22) en b18 y b19** y después se vacía de forma continua (~16 %). Sólo cambia a 07:59 en b19: se quitan 07:58 y 07:57, que caían fuera de beat. El push-in dura 0,62 s.
- **Salida del móvil sin pisar «La cena,»:** latigazo hacia abajo de 9,82 a 10,10 (blur 24) y «La cena,» entra limpia en b20 (10,12).
- **Paso del móvil a «Lun»:** el móvil sale más rápido (0,36 s, blur 26) y la tarjeta nace en b7−0,08, así no se ve texto encima de texto.
- **Legibilidad:** ningún texto por debajo de 22 px en el lienzo. Compra: «Para 5 cenas…» 26 px y cantidades 28 px. Móvil: ceja, meta del Menú con IA, pie, «Paso 3 de 5», cabecera del modo cocina y «Paso 3 · en marcha» suben a 22 px.
- Revisado con `pelicula` (4 hojas) y fotogramas a tamaño completo en 3,5 · 3,75 · 4,5 · 5,75 · 6,0 · 6,25 · 6,75 · 9,25 · 9,75 · 10,0 · 10,5. Duración 15,3 s y zona segura sin cambios. Pendiente leve: el fundido de la pila a la compra (6,1-6,4) se ve algo turbio un instante. Es intencionado (la semana se convierte en la compra), pero acabado puede afinarlo.

## 2026-12-09 · música y acabado

- **Pista y entrada confirmadas:** `langease.mp3` desde 16,51 (beat 32). Medido con RMS cada 0,25 s sobre la pista y sobre el render de prueba (`/tmp/prueba_1400.mp4`, 15,3 s vídeo y audio): silencio de respiración 10,75-11,25 (-29/-34 dB) con «La cena, / resuelta.» quieto; vuelta 11,40; picos de los golpes en el mp4 a ±30 ms de 0,51 · 10,12 · 10,52 · 11,40 · 11,80 · 13,19 · 13,68. La pista se apaga sola 14,5-15,25 (-20 → -59 dB): el final de 15,3 coincide con el final de frase, sin silencio muerto. Fundidos de render.js (0,3 s entrada, 1 s salida) bien.
- **Pila → compra (6,1-6,4), rehecho como transformación limpia:** ya no hay fundido de texto sobre texto. «Vie» vacía su contenido en B12−0,16 (0,14 s) a la vez que la pila de detrás se va; en B12 la tarjeta vacía se cambia por la de la compra en el mismo rectángulo de pantalla (782×433 por la escala 1,03 de `#carrilCam`) y se estira hasta su forma (left/top/width/height/radio, 0,4 s «latigo», `overflow:hidden`); cabecera, contador (desde B12+0,14) y filas (B12+0,18, stagger 0,05) entran ya nítidos. Misma sombra y degradado que las `.cena` para que no haya salto. Corregido un conflicto de opacidad (la tween de apilado devolvía las tarjetas a 0,9 y dejaba un borde asomando). El titular «Renna te propone» sale en B12−0,3 para no cruzarse con «Y la compra,».
- **Textos:** ortografía revisada (¿?, tildes, «Mié», «curri», «guía»). Encabezado: `texto` dice «te prepara la lista de la compra» (antes «te hace la compra», prometía de más); no coincide con ninguna fila de calendario.csv. Descripción humana de 2 frases, sin hashtags. En el móvil, «Luego lo cambias a tu gusto» (copiado de la captura) → «Lo cambias cuando quieras».
- **Datos:** todos inventados. Nada de lubina, lentejas, aceite de oliva, 15:48, 37/11 ni «Omnívora»; horas 14:30/21:00 distintas de la captura; sin marcas ni tiendas; barra de estado 9:41 del kit.
- **Cierre:** textos idénticos a modelo-pro («Renna» + punto teal #24B6A9, «Reordena tu vida.», «Ya en el App Store», «3 días gratis · para iPhone»), mismas posiciones. Comprobado a tamaño completo en 13,75.
- Revisado con `pelicula` (4 hojas) y fotogramas a tamaño completo en 0,25 · 5,9-6,45 (cada 0,05-0,15) · 11,5 · 13,75. Estado: animado.

## 2026-12-09 · encargado (1.ª pasada)

Visto con `pelicula` (4 hojas) y fotogramas a tamaño completo (0,5 · 3,25 · 4,75-5,75 · 6,75 · 7,75 · 8,0 · 9,5 · 10,0). Gancho, menú, compra, modo cocina, clímax y cierre: a nivel modelo-pro. Dos notas concretas:
- **Carrusel 4,0-6,1:** cada cena sólo está nítida ~0,2 s por beat (blur del carril 0,12+0,16 y la tarjeta activa tarda 0,28 en enfocar); en la hoja, la mitad de los fotogramas del carrusel salen desenfocados y el espectador no llega a leer el plato. Acortar el latigazo: blur 0,07 + 0,11 y enfoque de la activa en 0,2 → ~0,3 s nítida por cena.
- **Chip «Fuego medio» en coral (#FF8A8D sobre rojo):** mete un segundo color de acento en un vídeo amarillo. Pasarlo a neutro (fondo blanco 8 %, texto #E6E6E6) con la llama en amarillo.
Lo corrijo yo mismo en `escena.html`.

## 2026-12-09 · encargado: aprobado

Corregido y vuelto a mirar (4 hojas + fotogramas sueltos): carrusel con las 5 cenas nítidas en todos los fotogramas muestreados (latigazo blur 0,07+0,11, enfoque de la activa 0,2 s); chip «Fuego medio» neutro con llama amarilla, el vídeo queda con un único acento (amarillo) más el teal de la marca en el cierre.
Valoración: gancho claro y propio en el primer segundo («¿Qué ceno hoy?» palabra a palabra con marcador), historia que se entiende sin sonido (menú → semana → compra → paso a paso → «La cena, resuelta.»), interfaz protagonista con cámara viva y transiciones que se convierten unas en otras, clímax quieto en el silencio y cierre idéntico a modelo-pro. A la altura del nivel mínimo. Puntos débiles menores: mitad inferior de la pantalla del menú vacía (fiel a la app); 8,0 s el modo cocina se ve un instante sin el título del paso antes de que se escriba.

## 2026-12-09 · sonido: efectos añadidos

`window.SFX` (anim/sfx) tras `window.DUR`, cosido a los tiempos de la línea de tiempo, sin tocar la animación (24 efectos, ≤ 2 por segundo salvo el gancho, volúmenes 0,3-0,85; repetitivos más bajos):
- Gancho: whoosh_corto en «¿Qué» 0,00 · «ceno» 0,51 · «hoy?» 1,02; glitch 0,3 en el temblor 1,14; whoosh 0,8 en el latigazo del titular / entrada del móvil 1,94.
- Menú: clic 0,85 en la pulsación del botón 3,00.
- Carrusel: pop por cena 3,47 · 4,06 · 4,57 · 5,04 · 5,57 (0,45-0,55); whoosh 0,55 en el apilado 5,83.
- Compra: tecla 0,35 al arrancar el contador 6,22; check 0,5 en 6,59 y 7,10.
- Modo cocina: whoosh 0,75 en el latigazo compra→móvil 7,47; tecleo 0,3 en el paso escrito 8,13; pop_agudo en los chips 8,64; toque 0,8 en ▶ 9,15; tick en 07:59 9,64.
- Clímax: riser 0,3 8,62→10,12, whoosh_corto en la salida del móvil 9,82, impacto 0,75 en «La cena,» 10,12 (el silencio 10,74-11,30 queda limpio).
- Marca: swoosh_sale 11,42 (el marcador se hace punto), brillo 11,78 (punto teal / «Renna»), pop en «Ya en el App Store» 12,70.
- En los pasos del carril no hay whoosh aparte del pop (habría 4 efectos/s).
Render final `publicar`: 15,3 s vídeo y audio, 60 fps, 14,9 MB; volumedetect media −17,8 dB, máximo −1,6 dB (no satura). Estado: publicable, en calendario.csv.
