## 2026-12-11 · revisor

**Puntuación (1-5):** gancho 4 · claridad sin sonido 4 · conexión con Renna 5 · potencial de descarga 4 · originalidad 4 · encaje con referencias 4 · viabilidad técnica 4 → **guion-ok** (con los ajustes de abajo, que ya están hechos en `guion.md`).

**Comprobado:**
- **Música:** B0-B24 de `apple_music_concept` coinciden con `musica.json`. B25-B31 los he vuelto a medir como ataques en el mp3: 13,18 / 13,70 / 14,22 / 14,75 / 15,27 / 15,79 / 16,31, bien con un margen de ±0,02 s. La energía cae después de 16,3 (0,29 → 0,08 → 0,03), así que `DUR = 16.60` cae bien. Hacéis bien en no usar la fórmula lineal de `modelo-pro`.
- **Cuentas atrás:** todas cuadran con el reloj (10:02 → 2:57:52; 12:58 → 1:52; 13:05 → 3:25:00; 15:17 → 1:13:00; 16:28 → 2:00; 16:30 → 1:29:58; 17:52 → 7:41).
- **Encabezado y repeticiones:** encabezado completo. El formato 6 no ha salido nunca y no repite el de las 14:00. Sin «Sal en», sin isla con actividad y sin mapa. La pista no es la de las 14:00.
- **Resto:** cierre oscuro con los textos exactos de `modelo-pro`. Datos inventados (Biblioteca, Calle de las Flores, Café Aurora). Un solo acento. Ortografía bien.
- **Frente a las 14:00:** clara contra oscura, app abierta contra pantalla de bloqueo, tipografía contra reloj. Se diferencian bien.

**Ajustes que he hecho en `guion.md`:**
1. **Cena a las 21:30** (antes, 21:00) en el pie del widget «Siguiente» y en la tarjeta 3. «Cena a las 21:00» ya salió ayer (12-11 20:00) y hoy a las 14:00 iba a repetirse por tercera vez. Además, a las 20:31, con la cena a las 21:00, ya tendrías que haber salido.
2. **Icono de la notificación:** `U.icono("chispa")` no existe en el kit (solo `casa`, `calendario`, `escudo` y `cubiertos`). Hay que dibujar un SVG propio de destellos.
3. **Reloj:** el kit usa `scale(0.6, 1.45)`, no 1,3. Si no cabe en y≈315-930 con el móvil a ×1,7, se baja el `font-size`, no la proporción.
4. **Descripción:** fuera el «Mándaselo a quien…», que era la tercera descripción seguida con la misma fórmula.

**Riesgo de originalidad (vigilar al animar):** el reloj que rueda dígitos ya se usó el 12-10 20:00, y el revisor de ayer lo quitó del gancho del 12-11. Aquí vale porque es el reloj de la pantalla de bloqueo y en cada salto cambia el widget. Pero **el protagonista tiene que ser el widget**:
- el cambio de estado (el morph de color y altura y el contenido nuevo) tiene que verse más que la rueda del reloj;
- en ninguna escena el reloj puede ir solo, sin que el widget cambie.

**Para edición:**
- **Gancho:**
  - «Hoy no he / abierto» tiene que leerse en el fotograma de 0,25 s, y «Renna.» en el de 0,75 s;
  - la pantalla de bloqueo de detrás no se lee antes de B4.
- **Fondo de pantalla de la pantalla de bloqueo:** el propio, oscuro (#0B0C14 con lavanda y teal apagados), **no** el degradado morado del kit (`.bloqueo` lo trae por defecto: hay que sobrescribirlo).
- **Zona segura:**
  - la fecha en y≈250 está justo en el límite;
  - la notificación llega a y≈1490;
  - si con la inclinación algo pasa de 1500, se sube el bloque entero.
- **Morphs:** el widget nunca cambia con un corte. Las pastillas «✓ Estudio» y «✓ Regalos» que se esconden en B8 y B15 tienen que verse salir (aunque sea medio segundo), si no, su vuelta en B20 no se entiende.
- **Segundo «Hecho» (B15), sin dedo:** el botón se ilumina solo. Que no parezca un fallo: el pulso del botón y la campanita en el mismo fotograma.
- **Remate:** tarjetas de cristal con `backdrop-filter` sobre el móvil desenfocado; comprobad el contraste del texto gris #8A8F98. «hecho.» en teal.
- **Cierre:** el check teal se convierte en el punto de «Renna.» (posición medida con `getBoundingClientRect`).
