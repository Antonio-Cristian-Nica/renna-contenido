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
