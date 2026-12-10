## 2026-12-10 · revisor

**Puntuación inicial (1-5):** gancho 4 · claridad sin sonido 5 · conexión con Renna 5 · potencial de descarga 4 · originalidad **3** · encaje con referencias 4 · viabilidad técnica 4.

Comprobado: beats y golpes de navidad_3 en `musica.json` (0,07 / 2,02 / 4,09 / 6,15 / 7,48 / 9,80 / 10,31 / 11,33 / 11,87 / 12,38 / 14,44) correctos; energía baja en el segundo 12 (valle real); duración 16,9 s; encabezado completo; formato 4 y navegación + isla nuevos; navidad permitida (hasta el 6 ene) y ninguna navideña usada antes; horas coherentes (20:41 → sal 20:45 → 13 min → 20:58 → cena 21:00 → sobran 2); mapa con semilla nueva 1211 y nombres genéricos sin ciudad (Calle del Olmo, Av. de los Tilos, Plaza de la Luz, Restaurante La Pérgola); sin pantalla de bloqueo ni widget verde (no repite el 12-09); cierre oscuro con los textos exactos.

**Originalidad = 3 → corregido por mí en `guion.md`:** el gancho era un **reloj gigante de 310 px que rueda un dígito y luego vuela al móvil**, que es exactamente el recurso del 12-10 20:00 («Eran las 19:02 → Son las 20:47», reloj de 300 px que vuela al móvil), en la misma franja y al día siguiente. Cambios:
1. **Escena 1:** fuera el reloj. En B3 nace la **isla dinámica compacta a escala de cartel** (● 20:45, halo teal suave para despegarla del negro) y en el golpe B4 se **expande en grande** a «Sal en 4 min» + «Sal a las 20:45 · 13 min en coche» + «Empezar trayecto» (880 px, centrada en x=500, dentro de zona segura). B5 «y sigues en el sofá.». La función protagonista aparece ya en el segundo 2.
2. **Escena 2:** en B6 la isla grande vuela al móvil conservando su estado expandido (ya no hay segunda expansión). B8: titular «Renna te dice / cuándo salir.» + pulso del «4». B9: aire.
3. **Escena 4:** el 20:58 ya no es «el mismo reloj del gancho»: queda como hora de llegada de 240 px con rótulo «Llegas» y, arriba, el eco del gancho «Cena a las 21:00.». El guiño cálido del bokeh cae justo en el golpe B24 (12,38).
4. **Sonido:** `notificacion` pasa a B4 (con impacto 0,3); fuera el `tick`, el `swoosh_sale` de B12+0,1 (iba a 0,12 s del clic) y el `swoosh_entra` de B9.
5. Encabezado `texto` y comprobaciones actualizados.

**Puntuación final:** gancho 4 · claridad 5 · conexión 5 · descarga 4 · originalidad 4 · encaje 4 · viabilidad 4 → **guion-ok**.

**Para edición:** la isla grande es negro sobre casi negro: el borde de 1 px y el halo teal son obligatorios, si no, no se ve en el móvil. «Sal en» ya salió en el widget del 12-09: aquí debe leerse claramente como isla dinámica (forma de píldora que se estira), nunca como widget de bloqueo. Ojo con el texto «Gira a la izquierda · Av. de los Tilos» en el mapa inclinado.

## 2026-12-10 · animación

`escena.html` completa (16,90 s, navidad_3, todos los eventos en `B(n)` sobre los beats reales y los efectos de `window.SFX` tal y como pide el guion). La he comprobado con `pelicula` en 5 pasadas, mirando las hojas una a una.

**Hecho:**
- **Escena 1.** «POV:», «Cena de / empresa» y «a las 21:00.», a 170/150 px con desenfoque y escala. «POV:» ya se lee en el fotograma de 0,25 s. En B3 se compactan en el titular de arriba y nace la isla compacta (● 20:45).
- **Isla (nota del revisor).** Borde de 2 px rgba(255,255,255,.16), halo teal de 110 px al 34 % y un destello del halo en el golpe B4. Se estira de 360×104 a 880×420 con `back.out` y se lee como píldora que crece, no como widget. Fila «Cena de empresa · 20:45», «Sal en 4 min» a 96 px con el 4 teal, subtítulo y botón «Empezar trayecto», todo entre x=60 y 940.
- **Escena 2.** La isla grande vuela con latigazo y desenfoque y aterriza como la actividad en vivo del móvil (el relevo se hace midiendo su posición real). El móvil sube desde abajo, oscuro, con el bokeh cálido desenfocado dentro y sin reloj ni widgets.
  - El dígito rueda 4→3→2→1 y la barra de estado pasa de 20:41 a 20:45.
  - «Sal ahora», entra el dedo y el toque cae en B12: anillo teal, botón teal y un empujón de cámara.
- **Escena 3.** La isla se recoge en ● 20:58 y la pantalla pasa al mapa con un desenfoque cruzado.
  - **Mapa:** `renna.ui.mapa(1211, 1400, 3000)`. Uso la cuadrícula del kit, pero trazo una ruta propia por sus calles, porque la del kit siempre arranca en el borde y debajo del «yo» quedaba hueco.
  - **Inclinación 2,5D:** plano del mapa a 42° con su propia perspectiva, niebla y desenfoque al fondo (profundidad de campo). El móvil va a 16°, no a 26°, para que no se deforme la interfaz.
  - **Ruta:** se dibuja con `stroke-dashoffset` en 3 tramos cosidos a B14-15, B16-17 y B18-19, con un resplandor debajo y la ruta prevista tenue. El «yo» va en la punta, la cámara del mapa lo sigue y el plano gira -6°.
  - **Calles (inventadas):** Calle del Olmo, Av. de los Tilos y Plaza de la Luz, a 28-30 px #93A0B6 con contorno. Las he subido de 20 px #6E7A8F porque inclinadas no se leían.
- **Tarjetas de navegación.** Son tarjetas flotantes delante del móvil (880 px, como el widget de `modelo-pro`) y no dentro de la pantalla. Con el móvil a ×1,45 la barra de llegada caía en y>1550, en la zona que tapa Instagram, y el texto quedaba diminuto. Ahora:
  - la de giro va en y=612-780 y la de llegada en y=1296-1452;
  - cambian con latigazo lateral en B16 y B18;
  - el contador baja de 13 a 1 min y la barra de estado avanza de 20:45 a 20:58;
  - en B19 hay pop de la bandera con onda, sale la píldora «Restaurante La Pérgola» y aparece «✓ Llegas 20:58».
- **Escena 4.** El «20:58» de la tarjeta vuela al centro (240 px) mientras el móvil cae con desenfoque. Después entran «Llegas», «Cena a las 21:00.» en gris y «Te sobran 2 minutos.» con un destello sobre «2 minutos.». El bokeh se enciende en B24.
- **Cierre.** Los dos puntos de «20:58» se vuelven teal, se quedan solos y el punto vuela a «Renna.». Cierre oscuro con los textos exactos y un último latido en B32.
- **Contrato.** `window.TL` en pausa. Sin rAF, setTimeout ni Math.random. Los `fromTo` posteriores llevan `immediateRender:false`. Corregido un fallo que dejaba invisibles el móvil, las tarjetas de giro, la hora y el punto (fromTo sin `opacity` en el «to»).

**Queda flojo / para montaje y encargado:**
- **Interior del móvil en la escena 2.** Por debajo de la isla solo hay negro con bokeh (es lo que pide el guion), y el subtítulo de la isla se ve a unos 25 px. Se lee, pero es lo más pequeño del vídeo.
- **Mapa.** Se ve algo blando al inclinarlo (rasterizado de Chrome en 3D), aunque no pixela. Las etiquetas de calle de arriba quedan pequeñas por la perspectiva.
- **Fotogramas de paso.** En 13,25 s los dos puntos se ven un instante como «20.58» (es el paso teal). En 3,25 s la isla en vuelo y el móvil que sube se cruzan con mucho desenfoque. Montaje puede ajustar las curvas.

## 2026-12-10 · montaje

Revisado contra los beats reales de navidad_3 (`musica.json`): todos los eventos siguen en `B(n)`, la duración es de 16,90 s (final en el valle tras B32 = 16,53, antes del golpe de 17,3) y no aparece nada antes de tiempo (móvil desde B6-0,14, mapa desde B13). Película mirada hoja a hoja (5 hojas) y render de prueba a 30 fps con música y SFX sin errores (`/tmp/prueba_2000.mp4`, 16,9 s).

**Cambios:**
- **Isla más legible.** Subtítulo de 32 → 44 px: dentro del móvil (×0,78) se ve a unos 34 px. Fila superior de 30 → 38 px y botón de 34 → 40 px. Cabe entero en 880 px; en el gancho sigue dentro de x=60-940.
- **Escena 2 con contexto.** Debajo de la isla está ahora la pantalla «Hoy» de Renna en segundo plano (blur 2,2 px, al 62 %, con sombra bajo la isla), así que la isla sigue mandando. Muestra «Hola», «Esta tarde» y cuatro filas inventadas: 18:30 Gimnasio (hecho), **20:45 Salir hacia la cena** (resaltada en teal), 21:00 Cena de empresa · Restaurante La Pérgola y 23:30 Vuelta a casa, más la barra de pestañas. Parallax suave entre B6 y B12, y en el toque (B12) la fila de las 20:45 se enciende. El bokeh del fondo de pantalla baja al 60 %. Las horas cuadran con el guion.
- **Cruce de 3,25 s arreglado.** El móvil llega primero (B6-0,14 → aterriza en B6+0,36, blur 14) y la isla cae dentro después (B6+0,02 → B6+0,52). En 3,25 s la isla queda encima de un móvil ya posado y no se cruzan a media altura. El whoosh pasa a B6-0,14.
- **«20.58» eliminado.** Los dígitos y textos salen antes (B26-0,36, 0,26 s), así que en B26 ya no están. Los dos puntos se vuelven teal en B26-0,4 y el de arriba baja hasta el de abajo (scaleY sobre el punto inferior, B26-0,15). De ahí sale el punto que vuela a «Renna.». El whoosh del vuelo pasa a B26-0,08.
- **Mapa.** Probé a generarlo al doble de resolución (SVG ×2 escalado a 0,5) y a inclinarlo menos (32°). Medí la nitidez de los bordes en el mismo fotograma y ninguna de las dos cosas mejora: el blando viene del rasterizado 3D de Chrome. Dejo los 42° y subo las etiquetas de calle de 28-30 a 34 px, con un color más claro (#A3AEC2). Ahora «Calle del Olmo», «Plaza de la Luz» y «Av. de los Tilos» se leen también en la parte lejana.

**Para el encargado:**
- En 6,5 s se ve un instante la pantalla «Hoy» con la isla ya recogida, antes del mapa. Es un paso de una décima y a mí me parece correcto.
- El SFX `tick` de B10 sigue (está en la lista del guion, aunque el revisor dijo haber quitado «un tick»).
- No he tocado `estado`.

## 2026-12-10 · música y acabado

**Música.** `navidad_3.mp3` desde 0 (es la primera navideña del calendario y la anterior pieza no usa esta pista). He medido la energía (RMS cada 0,1 s): hay un valle real en 16,5-17,1 s, antes del golpe de 17,2. Con `DUR = 16,90`, el vídeo acaba dentro del valle, en final de frase. El fundido de 1 s de `render.js` deja la música en −8 dB a 16,5 s y en casi silencio a 16,8 s. El valle de 12,5-12,9 («Te sobran 2 minutos.») se queda sin efectos.

**Efectos (`window.SFX`).** He medido el pico de cada wav (whoosh 0,24 s · whoosh_corto 0,16 · whoosh_grave 0,43 · riser 1,46 · brillo 0,12; check, ding, clic y pop en el ataque) y he adelantado cada efecto para que el pico caiga en el tramo más rápido de su movimiento.
- **Gancho.** Fuera el whoosh_corto de B1: había tres whoosh en 0,9 s más el swoosh de B3. Quedan B0 y B2−0,06.
- **«y sigues en el sofá.».** Fuera el pop. Es un texto que sube, no una etiqueta, y el silencio deja respirar el chiste.
- **Tick de B10.** Lo quito, como pedía el revisor. Tick (5,13), ding (5,64) y clic (6,13) metían tres efectos en un segundo, y el tick (0,02 s a 0,45) ni se oía bajo la música. La elipsis ya se ve en la rueda de dígitos y la barra de estado.
- **Mapa.** whoosh_grave a B13−0,25 (pico en mitad de la inclinación, 6,87 s). El riser se mueve de B14 a B19−1,46: crece hasta la llegada y no se agota en B17.
- **Vuelo del 20:58.** El whoosh pasa a B21−0,04, con el pico en mitad del vuelo.
- **Cierre.** Whoosh del punto a B26−0,02. El brillo pasa de B26,5 (13,68) a B26+0,43, para que su pico coincida con el aterrizaje del punto en «Renna.» (13,97).
- **Volúmenes.** Whoosh de 0,85 a 0,75/0,7. Check de la llegada de 0,6 a 0,75, por ser golpe clave.

Mezcla medida (render de prueba a 30 fps, `/tmp/prueba_2000.mp4`): media −16,2 dB, igual que la música sola (−16,1 dB); pico −1,1 dB, sin saturar. Comparando la envolvente con la música sola, solo la notificación de B4 sobresale (+5 dB); el resto queda por debajo gracias al ducking. Como mucho hay 2 efectos por segundo; las capas simultáneas (notificación + impacto, check + pop) cuentan como uno.

**Arreglos de imagen:**
- **Anillo del toque.** Salía en la esquina superior izquierda (0,0) en 6,2-6,5 s, en lugar de rodear el dedo: el `fromTo` solo llevaba x/y en el «from». Ahora lleva x/y también en el «to», y está comprobado fotograma a fotograma.
- **Horas.** La barra de estado iba de 20:45 a 20:58 mientras el contador bajaba a «1 min», y quedaba «20:58 · 1 min · Llegas 20:58». Ahora va de 20:45 a 20:57, como pide el guion: a 1 min de llegar a las 20:58. Con eso la cadena cuadra entera: 20:41 → «Sal en 4 min» → 20:45 → 13 min → 20:57 → llegas 20:58 → cena 21:00 → sobran 2.

**Textos.**
- Ortografía y tildes revisadas: cuándo, Pérgola, sofá, días, «Hoy · vie, 11 dic».
- Todos los datos son inventados: Calle del Olmo, Av. de los Tilos, Plaza de la Luz, Restaurante La Pérgola, mapa con semilla 1211. No hay ni ciudad ni comercio real.
- Contraste en oscuro correcto (gris #8A8F98 y #9A9A9A sobre #0A0A0A).
- El cierre es idéntico al oscuro del 12-10, con los textos exactos de `modelo-pro`.
- El encabezado (texto y descripción humana sin hashtags) está bien; no lo toco.
- Lo más pequeño sigue siendo la pantalla «Hoy» desenfocada del fondo de la escena 2. Es decorativa y se queda así a propósito.

**Contrato.** `window.TL` en pausa. Sin rAF, setTimeout ni Math.random. Película mirada hoja a hoja (5 hojas) y 5 fotogramas del mp4 revisados (0,25 · 2,3 · 6,25 · 9,9 · 13,97).

**Para el encargado.** En el guion, la lista de SFX todavía incluye el tick de B10, el whoosh_corto de B1 y el pop de B5. Los he quitado a propósito por los motivos de arriba.

## 2026-12-10 · encargado

Película entera mirada (5 hojas, una a una) y fotogramas a tamaño completo en 3,0 · 7,75 · 9,5 · 10,5 · 12,0 s. Render de prueba a 30 fps con música y SFX (`/tmp/enc_2000.mp4`, 16,9 s, media −16,2 dB, pico −1,1 dB, sin saturar) y 4 fotogramas del mp4 revisados (1,0 · 6,2 · 8,4 · 13,97).

**encargado: aprobado.**

**Por qué:**
- **Gancho.** «POV:» ya se lee a los 0,25 s y «Cena de empresa a las 21:00.» con el 21:00 en teal se entiende al momento. La isla que crece hasta «Sal en 4 min», seguida de «y sigues en el sofá.», es una situación que cualquiera reconoce: me paro.
- **Sin sonido se entiende entero.** La cadena de horas es coherente: 20:41 → sal en 4 → toque → 13 min → llegas 20:58 → cena 21:00 → te sobran 2 minutos. Hay un solo mensaje, «te dice cuándo salir y te lleva».
- **Nivel.** Oscuro contenido con un único acento teal y bokeh cálido sin caer en lo navideño de manual. Las tarjetas flotantes salen nítidas, las transiciones tienen intención (la isla entra en el móvil, el 20:58 vuela al centro y el punto vuela a «Renna.») y el cierre es el correcto. Está a la altura de modelo-pro y de las referencias oscuras.
- **El mapa inclinado** (lo que dejó dicho montaje). A tamaño real se ve algo blando, pero se lee como profundidad de campo intencionada: la parte cercana está definida, las etiquetas Calle del Olmo, Av. de los Tilos y Plaza de la Luz se leen, y todo el texto importante va en las tarjetas nítidas. En un móvil y en movimiento, un espectador no lo percibe como un defecto. **No hace falta reducir inclinación ni zoom**; montaje ya comprobó que hacerlo no mejora la nitidez.
- **Sonido.** `window.SFX` cuadra con la película: whoosh en cada latigazo, notificación en la isla, clic en el toque (6,2 s), riser hasta la llegada, check y pop en «Llegas», brillo al posarse el punto. Con silencio en el chiste y en el valle de «Te sobran 2 minutos.», no satura.
- **Datos inventados.** Mapa con semilla 1211 del kit; Calle del Olmo, Av. de los Tilos, Plaza de la Luz y Restaurante La Pérgola son genéricos y no hay ciudad ni comercio reales.

**Puntos débiles menores (no bloquean):**
- **Escena 2 (3,5-6,5 s).** Son unos 3 s con el móvil quieto. Lo sostiene el dígito que rueda, el dedo y el toque, pero es el tramo más lento.
- **Dos horas en la barra de estado durante el mapa.** La hora actual (20:47…) y la llegada en la isla (20:58) pueden despistar medio segundo; es como lo hace iOS.
- **Etiqueta cortada.** En 10-11 s, la etiqueta cercana «Calle del Olmo» queda cortada por el borde de la pantalla («lle del Olmo»), como en cualquier app de mapas.
- **«y sigues en el sofá.»** Va en gris a unos 56 px; el chiste podría pegar algo más fuerte.
