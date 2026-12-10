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
