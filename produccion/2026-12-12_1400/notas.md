## 2026-12-11 · revisor

**Puntuación inicial (1-5):** gancho 4 · claridad sin sonido 5 · conexión con Renna **3** · potencial de descarga 4 · originalidad **3** · encaje con referencias 4 · viabilidad técnica 4.

**Comprobado:**
- Beats de `gta_how_long_1` con `inicio_musica: 0.9`: la tabla B0-B35 coincide con `musica.json` (beat − 0,9) y los golpes fuertes también (0,95 → 0,05 … 17,37 → 16,47).
- Valle de 17,0-17,6 s y pico de 17,75 medidos en el mp3 (RMS 0,13 / 0,12 / 0,11 → 0,22): `DUR = 16.65` cierra en el final de frase.
- Encabezado completo. Formato 2: no se repite seguido (antes, 4 y 7). Tiempo libre nunca ha sido protagonista. La pista no se ha usado nunca y no coincide con la de las 20:00.
- Cierre claro con los textos exactos de `modelo-pro`. Zona segura definida. Datos inventados. Sin frases de anuncio. Ortografía bien.

**Conexión = 3 → corregido por mí en `guion.md`:**
1. El contador de la tarjeta «Tiempo libre» bajaba de 4 h 10 a 2 h 10 y luego a 40 min según se repartían las pastillas. La app no hace eso: la tarjeta solo dice el tiempo libre hasta lo siguiente, así que era enseñar una función que no existe. **Ahora el contador se queda en `4 h 10 min`** después de B16, y el reparto pasa fuera del móvil con tres pastillas:
   - B19 `Tema 4 · 2 h`;
   - B20 `Regalos · 1 h 30`;
   - B21 `✓ + 40 min libres`, en teal y centrada (y≈1390-1470).
2. En `hoy.jpg`, «Hasta las …» y «Después · …» llevan la misma hora. El guion tenía «Hasta las 20:30» con «Después · 21:00». **La cena pasa a las 20:30**: «toda la tarde» = 6 h 30, el contador rueda de 6 h 30 a 4 h 10, y los 40 min de sofá siguen saliendo.

**Originalidad = 3 → corregido:** «Cena a las 21:00.» era texto literal del reel de ayer (12-11 20:00, «cena de empresa a las 21:00»), y además la pieza de las 20:00 de hoy también cenaba a las 21:00. Con la cena a las 20:30 desaparece el eco. También he quitado el «Mándaselo a quien…» de la descripción: era la tercera descripción seguida con esa fórmula.

**Puntuación final:** gancho 4 · claridad 5 · conexión 4 · descarga 4 · originalidad 4 · encaje 4 · viabilidad 4 → **guion-ok**.

**Para edición:**
- **Fotograma 0,25 s:** «Tengo toda / la tarde.» tiene que leerse entero. En t=0 ya hay frase a opacidad 0,35, nunca pantalla vacía.
- **Pila de la escena 2:**
  - 4 filas de 64 px con pastilla entre y=330 y y≈640, y la pregunta empieza en y≈880. Comprobad en la hoja que no se tocan.
  - «Comida familiar» a 64 px junto a su pastilla puede pasar de x=940: si no cabe, la pastilla de la pila va debajo de la palabra, no al lado.
- **Relevo «tiempo?» → «Tiempo libre» (B12):** es la transición con intención del vídeo. Medid la posición real del rótulo con `getBoundingClientRect` después de colocar el móvil, como el punto de `modelo-pro`. Si queda un salto, se nota.
- **Contador:**
  - la cifra mide ≥ 120 px a escala de lienzo;
  - la rueda solo se mueve en B15-B16 y en ningún otro momento;
  - quitad las filas «Redes libres» y «Deja Renna a tu medida» y el botón «Tengo un imprevisto».
- **Pastillas:** la tercera, la teal, es el único color hasta el remate; dentro de la app no hay teal. Ninguna pastilla pasa de y=1500 ni de x=940.
- **Interfaz:** icono de cubiertos en gris claro, no naranja.
- **Remate:** «Te da.» a 190 px y «40 min de sofá.» con «40 min» en teal. Respiro sin efectos de B26 a B28.

## 2026-12-11 · Animación y diseño

**Hecho (`escena.html`):**
- Plantilla técnica de `modelo-pro`: `window.TL` en pausa, `BT`/`B(n)` interpolado con la tabla del guion, `DUR = 16.65`, fondo #F3F5FA con 3 manchas que respiran (la lavanda pasa a #CFC7FF en B11 y vuelve en B16), curvas `suave`/`latigo`, cierre de marca con los textos exactos.
- Sin rAF, setTimeout ni Math.random. Todos los `fromTo` posteriores llevan `immediateRender: false`. Las medidas se toman con `getBoundingClientRect` y `gsap.set` antes de crear la TL; después se restaura el estado inicial.
- Escena 1: la cita ya está a 0,35 de opacidad en t=0 y se lee entera en 0,25 s. Ocupa x≈80-920.
- Escena 2: una palabra por golpe y una pastilla por contratiempo. Cada palabra sube a la pila (filas 330/410/490/570, en gris, con blur 2) y las filas de arriba rebotan 8 px. En B10 la pila se desenfoca (blur 6, opacidad 0,45) y entra «¿Te da / tiempo?» con temblor.
- Relevo B12: «tiempo?» es un clon medido que vuela al rótulo «Tiempo libre». La palabra «tiempo» encaja sobre «Tiempo», se apaga a gris y hace un cruce de 0,15 s. El móvil entra con `expo.out` (y no con `latigo`) para que esté colocado cuando llega la palabra; si no, aterrizaba sobre «Hola».
- Pantalla Hoy recreada: barra a las 16:20, «● Tiempo libre · sáb, 12 dic», «Hola», «Ahora», tarjeta #151515 con brillo azul tenue, contador de 130 px (≈123 px de cifra a escala de lienzo), «Hasta las 20:30», «Luego: cena con amigos» y tarjeta «Después · 20:30 / Cena con amigos» con cubiertos en gris #C9CCD3. Pestañas del kit. Sin el botón de imprevisto ni las filas de abajo. Dentro de la app no hay teal.
- Contador: tres ruedas reales de dígitos (6→4, 3→1 y unidades girando), que solo se mueven entre B15 y B16. En B16 hace pop y se tacha «Toda la tarde».
- Pastillas B19-B21 (Inter 44 px, algo más grandes que los 38 px del guion para llegar a los anchos x≈90-520 que pide): salen disparadas del contador medido. Las tres quedan dentro de x≤925 y y≤1496.
- Remate y cierre como en el guion: el punto de «sofá.» se sustituye por `#punto` en el mismo sitio, pasa a teal #24B6A9 y vuela al punto de «Renna.».
- `window.SFX`: la tabla del guion completa (31 efectos).

**Desviaciones del guion (por composición):**
- En B12 la tarjeta «Tiempo libre» queda en y≈755-1180, no en 640-1000. Y en B14 el móvil baja solo 40 px. Con `transform-origin` arriba (50 % 10 %), la deriva hasta 1,36 crece hacia abajo y el borde del móvil (y≈390) nunca toca el titular (262-350).
- Desenfoque del móvil en B19: 4,5 px en vez de 3. Con 3 px se leían trozos sueltos («…on amigos») asomando entre las pastillas.
- El fondo del remate (móvil y pastillas) va a opacidad 0,2 y blur 18, en vez de 0,3 y blur 16, para que no parezca un bloque gris detrás de «Te da.».

**Dudoso, para montaje y encargado:**
- Las pastillas de B19-B21 tapan a propósito la tarjeta «Después» y «Luego: …», que solo se leen limpias de B17-B18 a B19 (≈0,5 s). Es lo que pide el guion (pastillas por delante del móvil desenfocado), pero conviene valorarlo.
- Entre B13 y B18, la mitad inferior de la pantalla del móvil es negro vacío hasta las pestañas (se quitaron las filas para dejar aire).
- En el remate, la silueta del móvil sigue viéndose detrás de «Te da.» como una mancha gris lavanda. Si molesta, bajad la opacidad a 0,1.
- Transiciones palabra → pila: la palabra saliente y la entrante solo coinciden unas centésimas. En las hojas ya no se solapan, pero en el fotograma 4,0 «Regalos» aún asoma desenfocado en la pila.

## 2026-12-11 · Montaje y ritmo

**Comprobado:**
- `BT` de la escena = beats de `musica.json` (gta_how_long_1) − 0,9, uno a uno (B0 0,05 … B35 16,96). Los golpes fuertes caen en las palabras (B2, B4, B6, B8), la pregunta (B10), el móvil (B12), el aterrizaje del contador (B16), la 1.ª pastilla (B19), «Te da.» / «Y aún quedan» / «40 min de sofá.» (B24-B26) y el cierre (B30-B32). Las pastillas de la lista caen en sus contratiempos (B3, B5, B7).
- `DUR = 16.65`, en el valle del final de frase. Nada aparece antes de su beat (hojas de 0,25 s revisadas una a una). Zona segura: textos entre y=262 y y≈1496, x≈62-935.
- Mp4 de prueba con música y SFX (30 fps), sin errores, 16,65 s: `/tmp/claude-0/-home-claude-renna-contenido/eea319b1-1535-5e00-9225-5d3ca0356843/scratchpad/prueba_1400.mp4`.

**Cambios en `escena.html`:**
1. **Relevo palabra → pila (B4, B6, B8, B10).** Antes, en el golpe se veían a la vez la palabra encogiéndose y la fila llegando desde +260 px: doble imagen en el centro (fotograma 2,0). Ahora la palabra sale con latigazo (0,2 s, blur 16, `power2.in`) y desaparece 0,02 s antes del golpe. La fila se posa casi en su sitio (desde +70 px, scale 1,25, blur 12 → 2, 0,3 s, desde tn − 0,07). La palabra nueva entra en un centro limpio.
2. **Pastillas B19-B21: blur fuera del `back.out`.** El rebote de `back.out(1.6)` llevaba el `filter` a blur negativo. Ahora el movimiento con rebote va sin filter, y el desenfoque va en otro tween (18 → 0, 0,24 s, `power2.out`). Además salen 0,06 s antes del beat, así el latigazo aterriza en el golpe (antes se veían borrosas hasta ~0,3 s después del pop). El pop sigue en B19/B20/B21.
3. **Lectura de «Luego…» y «Después» antes de que los tapen las pastillas.** «Hasta las 20:30 / Luego: cena con amigos» pasan a B16,5 (antes B17), con blur 6 → 0. La tarjeta «Después» pasa a B17 (antes B18). El desenfoque del móvil empieza en B19 + 0,06 y tarda 0,4 s. Se leen limpias unos 0,9 s («Después») y 1,2 s («Luego»). El swoosh_entra pasa de B18 a B17. La deriva de cámara empieza en B17. B18 queda de respiro para leer antes del golpe B19.
4. **Mitad inferior del móvil (B12-B18).** Añadidas dos filas discretas y fieles a `hoy.jpg`, en gris (sin color nuevo):
   - «Redes libres · Ningún bloqueo activo ahora», con escudo gris;
   - «Deja Renna a tu medida · 2 de 5 pasos», con anillo de progreso gris.
   
   Ocupan el hueco de «Después» hasta B17. Cuando entra la tarjeta, las **empuja hacia abajo** (0,4 s, `power3.out`) y la segunda queda bajo la barra de pestañas, como en la captura. La pantalla ya no tiene negro vacío y la entrada de «Después» tiene más intención. El botón «Tengo un imprevisto» sigue fuera.
5. **Silueta del móvil detrás de «Te da.».** El fondo del remate cae más atrás y más abajo: scale 0,72, y +420, blur 24, opacidad 0,07 (antes 0,78 / +160 / 18 / 0,2). Queda solo como profundidad: ya no hay una mancha gris detrás del texto.

**Sin cambios (valorado):**
- Vuelo de «tiempo?» → «Tiempo libre» (B12): aterriza en el rótulo y el cruce con «Tiempo» no da salto. A 6,0 s se ve grande sobre el móvil, pero en tránsito y con blur, como debe.
- El respiro de B26-B28 (~0,95 s) y el plano fijo del cierre (B32 → fin, ~1,15 s) son intencionados, no momentos muertos.

## 2026-12-11 · Música y acabado

**Música (confirmado):**
- `gta_how_long_1.mp3`, `inicio_musica: 0.9`. `publicar` pasa `--inicio` desde el encabezado del guion (`herramientas.py`, l. 99): el mp4 de prueba se renderizó igual (`--inicio 0.9`).
- Rotación correcta: la pieza anterior publicada (12-11 20:00) lleva `navidad_3` y la de las 20:00 de hoy, `apple_music_concept`. La pista no se ha usado nunca en `calendario.csv`.
- Final de frase: RMS de la pista medida en 17,00-17,75 = 0,17-0,18 (valle) y el golpe de la frase nueva llega en 17,75 (0,33). El vídeo acaba en 17,55 de pista: cierra en el valle, sin cortar un golpe.
- Ojo: `render.js` hace un fundido de entrada de 0,3 s, así que el golpe de la pista en t=0,05 llega apagado. Por eso el impacto del gancho sube de 0,35 a 0,5.

**Efectos (`window.SFX`, 32), revisados uno a uno contra la TL real y la forma de onda de cada .wav:**
- **whoosh_corto** tiene su pico a +0,17 s. Los de las palabras de la lista se adelantan 0,13 s (B4/B6/B8, ahora a v 0,42) y el de B2, 0,12 s: el pico cae en el latigazo (salida en tn − 0,02 / entrada en tn), no 0,17 s tarde. En B19 se adelanta 0,06 s, como la pastilla.
- **riser** (1,5 s, pico al final): antes empezaba en B11 y subía hasta 6,9 s, por encima de la tecla y del titular. Ahora termina justo en B12 (t = B12 − 1,5), el relevo «tiempo?» → móvil, como en `modelo-pro`.
- **swoosh_entra** crece hasta +0,37 s: se adelanta 0,1 s en B14, B17 y B25, para que el pico coincida con el aterrizaje del texto o de la tarjeta.
- **B21**: la pastilla teal no tenía pop. Ahora lleva pop 0,5 al aterrizar, y la campanita (check 0,55) pasa a B21 + 0,12, cuando se dibuja el check.
- **Sin cambios** (ya estaban en su sitio): el whoosh del relevo (pico 6,00, entre la entrada del móvil y el vuelo de «tiempo?»), whoosh_grave (pico 11,90 = final de la caída `power3.in`), impacto B10/B24, pops, ticks, tecla, pop_agudo + tachón, whoosh del cierre y brillo (pico 14,0, cuando se posa el punto). No se escribe nada, así que no hay tecleo.
- Densidad: 1-2 por segundo (los pares B0, B16, B19 y B21 suenan como uno solo). Sin efectos en B22-B23, B26-B28 ni B32-fin.

**Análisis del mp4 de prueba** (`/tmp/claude-0/-home-claude-renna-contenido/eea319b1-1535-5e00-9225-5d3ca0356843/scratchpad/prueba_1400_snd.mp4`, 30 fps):
- Detección de ataques (flujo espectral de la mezcla menos el de la música sola): los 32 efectos aparecen en la mezcla a ±0,05 s de su pico previsto.
- Sin clipping: pico −1,38 dBFS, true peak −1,4 dBFS, 0 muestras a fondo de escala. −13,9 LUFS integrados (loudnorm −14).
- La música no queda tapada: en conjunto, los efectos van 8,9 dB por debajo de la música. El ducking del sidechain (banda < 150 Hz) da −0,4 dB de media, más de 3 dB solo el 22 % del tiempo y como mucho −8,9 dB, en el whoosh del relevo (6,1 s), que es un golpe clave.

**Acabado:**
- Ortografía: «Tengo toda la tarde.» → **«Tengo toda la tarde»** (en español el punto no va dentro de las comillas de cierre; quitarlo deja la cita limpia). También en `texto:` del guion. El resto está bien: tildes («aún», «sofá», «Después», «Ningún», «días», «sábado»), «h»/«min» sin punto, rayas y comillas latinas.
- Contraste: «— tú, cada sábado» pasa de #9AA0AE (≈2,4:1 sobre el fondo) a #7A8090 (≈3,7:1, el gris de «3 días gratis»).
- Tamaños: palabras de 160-190 px, titulares de 84 px, pastillas de 44 px, contador de ≈123 px a escala de lienzo. Todo dentro de la zona segura (solo el cuerpo del móvil, que es fondo, baja de y=1500).
- Datos inventados: tema 4, regalos, comida familiar, cena con amigos, 16:20 / 20:30. Ninguna persona, calle ni negocio real. Las cuentas cuadran (6 h 30 → 4 h 10 = 2 h + 1 h 30 + 40 min).
- Cierre: los mismos textos y estilos que `modelo-pro` («Renna.» con punto teal #24B6A9, «Reordena tu vida.», «Ya en el App Store», «3 días gratis · para iPhone»).
- Descripción: humana, sin hashtags ni fórmulas de anuncio. Se queda igual.
- Película revisada (5 hojas): sin solapes ni nada antes de tiempo.

## 2026-12-11 · Encargado

**Mirada de espectador (película completa, antes de leer guion y notas):**
- **Primer segundo:** «Tengo toda la tarde» entre comillas ya está en pantalla en t=0 y se lee entero en 0,25 s. Es una frase que todos decimos: para el scroll.
- **Sin sonido se entiende:** la lista va cayendo al beat (comida, tema 4, regalos, cena) → «¿Te da tiempo?» → el móvil saca el número real (6 h 30 → 4 h 10) y tacha «Toda la tarde» → las pastillas lo reparten → «Te da. Y aún quedan 40 min de sofá.» Hay tensión y alivio, y un solo mensaje.
- **Ritmo:** no hay huecos muertos. El relevo «tiempo?» → «Tiempo libre» es una transición con intención, al nivel de la del punto en `modelo-pro`. El cierre de marca es el bueno.
- **Nivel:** a la altura de `modelo-pro` (tipografía cinética con blur, interfaz real como protagonista, profundidad de campo, una sola tinta de acento).

**Lo que fallaba y he arreglado en `escena.html`:**
1. **Fila asomando bajo las pestañas (B17-B19, ≈8,3-9,3 s):** «Deja Renna a tu medida / 2 de 5 pasos» quedaba empujada debajo de la barra de pestañas y se leía entre los iconos (a resolución completa parecía un solape). Ahora esa fila (`#fila3`) se desvanece con blur al ser empujada en B17, y la barra lleva `z-index` y `backdrop-filter`. La pantalla queda limpia como en la app.
2. **Mancha gris detrás del remate:** con opacidad 0,07, el móvil desenfocado seguía viéndose como un rectángulo lavanda detrás de «Y aún quedan / 40 min de sofá.». Ahora `#mundo` cae a opacidad 0 con el mismo movimiento (la profundidad se nota durante la caída). El remate queda limpio.
3. **El remate se leía muy poco:** «40 min de sofá.», que es la frase clave, solo estaba completo unos 0,75 s. La salida del remate y el vuelo del punto pasan de B28 a B29, y la deriva de cámara y los SFX (whoosh y brillo) se mueven con ellos. Ahora se lee ≈1,25 s. Lema, pastilla y «3 días gratis» siguen en B30, B31 y B32, que son golpes fuertes de la pista. La duración no cambia (16,65 s).

**Sonido:** he revisado `window.SFX` contra la TL: cada latigazo, pop, check, impacto y el brillo caen en su animación, y nunca suenan más de 1-2 efectos por segundo. Mp4 nuevo con música y SFX: `/tmp/claude-0/-home-claude-renna-contenido/eea319b1-1535-5e00-9225-5d3ca0356843/scratchpad/enc_1400_snd.mp4` (pico −1,4 dBFS, sin clipping).

**Fotogramas a resolución completa (mp4 nuevo):** 0,25 s (gancho), 6,1 s (relevo «tiempo»), 8,5 s (pantalla Hoy limpia), 10,5 s (pastillas), 13,3 s (remate limpio) y 15,8 s (cierre). Todo está nítido, dentro de la zona segura y sin solapes.

**Veredicto: publicable.**
