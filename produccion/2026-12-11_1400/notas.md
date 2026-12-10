## 2026-12-10 · revisor

**Puntuación inicial (1-5):** gancho 4 · claridad sin sonido 4 · conexión con Renna 5 · potencial de descarga 4 · originalidad 4 · encaje con referencias 4 · viabilidad técnica **3**.

Comprobado: beats y golpes citados existen en `musica.json` (dropbox: 0,07 / 1,18 / 1,93 / 5,09 / 5,57 / 7,08 / 8,59 / 9,59 / 11,59 / 12,07 / 12,84 / 14,07); duración 15,9 s con la energía cayendo en el segundo 15; encabezado completo; formato 7 y función nuevos (no repiten 12-09, 12-10 ni las 20:00); calendario coherente (viernes 11, lun 14 … dom 3 ene); datos inventados; cierre con los textos exactos de modelo-pro; Outlook con icono propio (licencia).

**Viabilidad = 3 → corregido por mí en `guion.md`:**
1. **Solape:** el titular de 2 líneas de la escena 3 (top 300, acaba en y≈480) pisaba la 1.ª tarjeta (y=450). Tarjetas bajadas a y=510 / 730 / 950 / 1170; contador en 1420.
2. **Zona segura:** la píldora «Solo lectura · nunca cambia nada» empezaba en x≈600 y se salía por la derecha (~1020). Ahora centrada en x≈690 con el borde derecho ≤ 930, y sale en B13 dentro del gesto de Moodle (sin efecto propio).
3. **Sonido saturado:** quitados `glitch` (1,93) y `riser` (había impacto + glitch + whoosh en 0,4 s), los cuatro `check` de la escena 2 (eran 4 efectos/s), `swoosh_entra` de B14+0,1 y de B22, `swoosh_sale` de B24 y el `whoosh` de B25−0,22. Tabla `window.SFX` actualizada.

**Textos (claridad/originalidad):**
- «Ninguno te avisa.» → **«Ninguno se habla.»** (Google y Outlook sí avisan; lo que es verdad y duele es que no se hablan entre ellos).
- «4 conectados · 0 cosas a mano» → **«Todo junto · nada a mano»** («Todo junto» en teal): la otra calcaba la fórmula «4 cambios · 0 importantes borrados» del 12-09.

**Puntuación final:** gancho 4 · claridad 5 · conexión 5 · descarga 4 · originalidad 4 · encaje 4 · viabilidad 4 → **guion-ok**.

**Para edición:** el gancho abre con «Moodle.» a 0,07 s: que se lea ya en el fotograma de 0,25. Las baldosas de logo, pequeñas y sobrias (nunca como si fueran de Renna). Si la fila de baldosas + «Tu cabeza.» se ve recargada, bajarlas a 112 px. El abanico de tarjetas recuerda a modelo-pro: diferenciadlo con las etiquetas de origen y el nacimiento desde la celda del día, que es lo nuevo.

## 2026-12-10 · animación
- `escena.html` montada entera sobre el esqueleto de modelo-pro: B(n) con la tabla real de dropbox, manchas que respiran, kit renna-ui, cierre con los textos exactos y `window.SFX` = tabla del guion (sin glitch, riser ni check). DUR 15,9. Sin rAF/setTimeout/Math.random; fromTo posteriores con `immediateRender:false`.
- Gancho: «Moodle.» legible ya a 0,25 s. Cada baldosa nace detrás de la palabra (blur 20 → nítida, escala 1,2) y se aparca en la fila al beat siguiente, desenfocada (profundidad de campo). Temblor de 1,93 con baldosas desfasadas y mancha #EADDE0.
- Baldosa de Moodle **apaisada** (196×112): su logo es el wordmark completo y en 132×132 no se leía. Outlook = baldosa con cuadrado #2F6BD8 + icono propio (nunca su logo).
- «Cuatro sitios. / Ninguno se habla.»: las baldosas bajan al centro (y≈930-1010) a escala 1,35 en vez de y≈720; con la fila alta la mitad inferior quedaba vacía 1,5 s.
- Escena 2: pantalla «Tu calendario» calcada de las capturas (cabecera, tres tarjetas, Listo). Las baldosas vuelan a su botón (posición calculada con el empuje de cámara) y el botón pasa a teal. Textos cambiados a «✓ Apple conectado / ✓ Google conectado / ✓ Microsoft conectado» (Moodle: «✓ Conectado»), porque con cuatro «✓ Conectado» iguales sin sonido no se sabía qué se había conectado. Píldora «Solo lectura» anclada con `right:150px` (borde 930) y back.out(1.7) para que el rebote no salga de la zona segura.
- Escena 3: latigazo con desenfoque y cambio de pantalla en B14+0,2. Vista mes hecha a mano (nov 30 → ene 3, hoy vie 11 en baldosa clara). En B15 el segmento se desliza y se atenúan los días salvo 11/14/16/17/18. Las tarjetas nacen de su celda (ease propio «nace», arranque 0,06 s antes para que se vea el origen) con etiqueta de origen y logo mini. Tarjetas a y=530/738/946/1154.
- Cambio respecto al guion: el móvil **sale en B20−0,15**, antes del contador. Detrás de «Todo junto» (teal) estaba el móvil gris y no se leía. Las tarjetas salen más rápido (B22−0,3, 0,34 s) para que no se crucen con «Lo que ya tienes,».
- Escena 4: las cuatro baldosas entran desde las esquinas, orbitan 8° (separadas para no pisar «dentro.») y se funden en el punto en B24. Ese punto se queda solo y es el de «Renna.»: está casi en el mismo sitio, así que el vuelo es corto y limpio.
- Para montaje y acabado:
  - el «scale 1.05 yoyo» de cada tarjeta lo sustituye el rebote del ease «nace»;
  - el fundido de salida de «Lo que ya tienes, dentro.» (power2.in) a 12,5 s aún está casi entero, así que se podría adelantar 0,05;
  - el cursor tapa un instante el texto del botón al pulsar.

## 2026-12-10 · montaje
- Todo sigue en B(n) con la tabla real de dropbox; render de prueba con música 15,9 s (inicio_musica 0), el corte cae donde la energía baja (15 s). Golpes fuertes aprovechados: 0,07 · 1,18 · 1,93 · 5,09 · 5,57 · 7,08 · 8,59 · 9,59 · 11,59 · 12,07 · **12,84** (barrido del punto) · 14,07 · **15,35** (pulso final del punto, sin efecto).
- **Latigazo al mes:** antes el cambio de pantalla caía 0,2 s después del golpe 7,08. Ahora el latigazo arranca en B14−0,2 (power3.in, blur 20) y la pantalla cambia y «Y todo cae en tu mes.» entra justo en B14. `whoosh_grave` movido a B14−0,2.
- **Cursor:** pulsa en el extremo derecho de cada botón (ancho medido) y, en Moodle, en el borde inferior derecho: el texto «✓ … conectado» ya se lee entero en el fotograma de la pulsación.
- **Píldora «Solo lectura · nunca cambia nada»:** en B13 duraba ~0,3 s antes de salir con el latigazo (ilegible). Ahora sale con el clic de Apple (B10+0,06, cuya tarjeta dice «Solo lo leo»), se lee ~1,8 s y se va con «Conéctalos una vez.» en B14−0,3. Subida a top 522 para no rozar el borde del móvil. Sin efecto propio (como pidió el revisor).
- **«Lo que ya tienes, dentro.»** sale ahora en B24,5 (12,33) con power1.in en 0,22 s: a 12,5 ya está medio fundido (antes seguía entero).
- **Vuelo del punto:** antes recorría ~45 px. Ahora va en dos tiempos: se suelta del «dentro.» y cruza en arco hacia la izquierda con estiramiento y blur (B25,5−0,36, `whoosh_corto` 0,3), y en el golpe 12,84 barre de izquierda a derecha (power2.inOut, estirado 2,4×); cada letra de «Renna» aparece justo cuando el punto pasa por ella y él se queda como punto final.
- Primer fotograma ya no vacío: «Moodle.» arranca desde opacidad 0,45 con blur 12 (portada y gancho).
- Comprobado: nada aparece antes de tiempo ni se queda colgado; textos dentro de x 60-940 / y 250-1500; contrato intacto (TL en pausa, sin rAF/setTimeout/Math.random, fromTo posteriores con immediateRender:false).
- Pendiente para acabado: densidad de efectos entre 12,0 y 12,9 (pop 12,07 · whoosh_corto 12,49 · brillo 12,84): si se oye cargado, bajar o quitar el whoosh_corto.

## 2026-12-10 · música y acabado
- **Pista:** `dropbox.mp3` con `inicio_musica: 0`, la misma que el encabezado, y DUR 15,9 s. La energía por segundo baja de 0,52 a 0,33 en el segundo 15, así que el corte cae en final de frase. `render.js` hace además un fade de 1 s. En el render de prueba a 30 fps (15,9 s, audio y vídeo iguales) la mezcla da −15,7 dB de media y −3,3 dB de pico, después del loudnorm a −14 LUFS.
- **Tramo 12,0-12,9:** quitado el `whoosh_corto` de 12,48. El cruce del punto cae en un golpe fuerte de la pista (12,47), así que ya lo suena la música. Quedan dos efectos: `pop` 12,07 (las baldosas se funden en el punto, en el golpe) y `brillo` 12,84 (el barrido del wordmark), separados 0,77 s.
- **Revisado `window.SFX` contra la película,** efecto a efecto. Todos caen en el mismo instante que su animación:
  - whoosh_corto en Moodle, Google y Outlook;
  - impacto en «Tu cabeza.»;
  - whoosh en los latigazos de 2,04 y 3,97;
  - un clic por botón y un clic en «Fechas clave»;
  - whoosh_grave en el latigazo al mes;
  - un pop por cada fecha y tarjeta;
  - pop_agudo en el contador;
  - whoosh en la salida de las tarjetas;
  - impacto en «dentro.», pop en la fusión, brillo en el logo y pop en la píldora de App Store.
- **Píldora «Solo lectura» (ahora en B10 + 0,06):** sigue sin efecto propio. Entra 0,06 s después del clic de Apple, así que suena como un solo gesto, y añadir otro efecto cargaría 5,1-5,6 s. Tampoco llevan efecto propio la salida del móvil (9,95) ni la fusión en vuelo (11,77): quedan a menos de 0,2 s de otro efecto.
- **Densidad:** hay 27 efectos en 15,9 s. Nunca hay más de 2 por beat ni dos distintos a menos de 0,3 s, salvo el par simultáneo de B9.
- **Volúmenes:** los efectos tienen una media de −17 a −26 dB antes de aplicarles el volumen y la música −10 dB, así que todo queda por debajo de la música. Solo destacan los golpes clave: impacto 0,75 en «Tu cabeza.», whoosh 0,9 en la entrada del móvil, y clics a 0,8, que son muy cortos (0,04 s).
- **Textos:** ortografía y tildes bien (Conéctalos, Mié, Revisión, Práctica, Estadística, días). El calendario cuadra: el viernes 11, el lunes 14 y el miércoles 16 de diciembre de 2026 son correctos.
- **Contraste:**
  - teal sobre claro y blanco sobre `#151515`: bien;
  - «Cuatro sitios.» en gris #9AA0AE: legible a 84 px, con intención.
- **Datos:** todos inventados. Solo son reales los nombres de las integraciones, y Outlook lleva icono propio, nunca su logo.
- **Encabezado:** `texto` y `descripcion` bien (2 frases humanas, sin hashtags).
- **Cierre:** los textos son exactamente los de modelo-pro: «Renna.», «Reordena tu vida.», «Ya en el App Store» y «3 días gratis · para iPhone».
- **Contrato:** TL en pausa, sin rAF, setTimeout ni Math.random.
- **Para el encargado:** prueba con sonido en `/tmp/prueba_1400.mp4` (30 fps) y hojas en `/tmp/peli_2026-12-11_1400_{1..4}.jpg`.

## 2026-12-10 · encargado
**encargado: aprobado**

Visto entero en la película (64 fotogramas, uno cada 0,25 s), con fotogramas a tamaño completo en 0,25 · 3,5 · 6,5 · 8,5 · 9,25 · 12,0 · 13,0, y en 4 fotogramas del mp4 de prueba con sonido (0,3 · 5,2 · 9,9 · 14,8; 30 fps, 15,9 s, pico −3,3 dB, RMS −15,7 dB).

**Por qué se aprueba (como espectador que no conoce Renna):**
- **Me para:** «Moodle.» se lee nítido a 0,25 s, con su baldosa encima. «Moodle. Google. Outlook. Tu cabeza.» es un dolor que un estudiante reconoce en un segundo, y el temblor de «Tu cabeza.» funciona.
- **Sin sonido se entiende:** «Cuatro sitios. Ninguno se habla.» → «Conéctalos una vez.» (cada botón pasa a «✓ Apple / Google / Microsoft conectado») → «Y todo cae en tu mes.», con cuatro tarjetas que llevan su etiqueta de origen → «Lo que ya tienes, dentro.» → marca. Hay un solo mensaje y llega claro.
- **Nivel:** iguala a modelo-pro. Tiene las mismas manchas, la misma tipografía, la interfaz oscura sobre fondo claro y profundidad de campo real: el móvil desenfocado detrás de las tarjetas en 8,5-9,75 s queda muy de producto. La paleta es contenida (solo teal) y no hay 3D de juguete. Lo nuevo frente a modelo-pro (tarjetas que nacen de su celda y el punto de «dentro.» que se convierte en el de «Renna.») le da una identidad propia.
- **Nada cortado ni solapado** en la zona segura. La píldora «Solo lectura» queda dentro (borde ≈ 930) y los textos se leen.
- **Sonido:** window.SFX va cosido a B(n), igual que la animación. Lleva whoosh en cada latigazo, clic en cada botón, pop en cada tarjeta y brillo en el logo. Son 27 efectos sin amontonarse, y el tramo 12-13 s ya está descargado.
- **Contrato:** sin rAF, setTimeout ni Math.random, y con immediateRender:false en los fromTo posteriores.

**Puntos débiles menores (no bloquean):**
1. Entre 3,0 y 4,0 s, la mitad inferior se queda vacía con las baldosas pequeñas a media altura. Se aguanta porque es el momento de «desconexión», pero con baldosas a escala 1,5 ganaría.
2. Entre 12,9 y 13,0 s, el punto barre por encima de la «R» desenfocada y se ve una mancha teal sobre la letra. Son ~0,1 s y en movimiento no se nota.
3. En la vista mes, los números atenuados y la interfaz del móvil se leen pequeños. Es contexto y no hace falta leerlos.
4. Las baldosas que se funden en el punto (12,0 s) rozan la «o» de «dentro»: es un instante.
