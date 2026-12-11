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
