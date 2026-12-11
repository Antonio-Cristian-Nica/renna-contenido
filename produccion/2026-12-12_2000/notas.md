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

## 2026-12-11 · Animación y diseño

**Hecho (`escena.html`):**
- `B(n)` interpola la tabla `BT` del guion (beats reales; nada de la fórmula lineal). `window.DUR = 16.60`. Contrato: `window.TL` en pausa, sin rAF/setTimeout/Math.random, `fromTo` con `immediateRender:false` (helper `F`).
- **Gancho:** «Hoy no he / abierto» se lee en 0,25 s, «Renna.» (punto teal con `back.out`) en 0,75 s, frase completa con «todo.» en teal en 1,9 s. La pantalla de bloqueo asoma desde B2 con `blur(40px)` al 25 %: no se lee.
- **Pantalla de bloqueo:** `U.movil` a ×1,7 con fondo de pantalla propio oscuro (#0B0C14 + lavanda/teal muy difuminados; la lavanda pasa de #6A5BD0 a #4C3FA8 al acabar la mañana y a las 20:31 baja la luz un 25 % y sube el teal). Sin barra de estado, clima ni accesos; la isla, negra y lisa.
- **Reloj:** proporción del kit `scale(0.6, 1.45)` a 280 px, relleno de cristal en degradado, cifras tabulares; cada cifra que cambia rueda (−60 %/+60 %, `blur` 18, 24 en B16) y las demás se quedan quietas. Golpe de cámara en cada salto (1,025; 1,012-1,015 en «Libre»; 1,035 en B16).
- **Widget (protagonista):** una sola caja que hace morph de alto, color y sombra (verde «Ahora» ↔ negro «Libre»/«Siguiente»), con el contenido viejo saliendo con `blur` y el nuevo entrando escalonado. Los negros llevan borde de 1,5 px y un brillo teal suave para que no se pierdan sobre el fondo. «Hecho»: «No pude» se recoge, «Hecho» ocupa la fila, se tiñe de teal y aparece el check; la barra se llena y se vuelve teal. Barra con estela en los latigazos. Cuentas atrás con rueda corta, todas según la tabla de coherencia; «2:00» parpadea en teal.
- **Notificación:** cristal oscuro (rgba(40,40,48,.72) + `backdrop-filter`), icono de destellos con SVG propio, icono de la app negro con punto teal, brillo que recorre el borde superior. En B13 se pliega dentro del widget.
- **Pastillas «✓ Estudio · tema 4» (B8) y «✓ Regalos» (B15+0,34):** se desprenden de la fila «Hecho» y se esconden arriba a la derecha del widget (se ven ~0,5 s); en B20 vuelven desde ahí y crecen hasta las tarjetas 1 y 2. El widget «Siguiente» se convierte en la tarjeta 3 (posición medida con `getBoundingClientRect`).
- **Remate y cierre:** abanico de tarjetas de cristal sobre el móvil desenfocado (×0,8, `blur` 18, 32 %), «Sábado, / hecho.» y «Ahora, a cenar.». El check de la tarjeta 2 se queda, se encoge y vuela hasta el punto de «Renna.». Cierre oscuro con los textos exactos de modelo-pro.
- **Detalle técnico:** el desenfoque nunca va en un tween con `back.out` (el rebote daba `blur` negativo, que el navegador ignora, y el elemento se quedaba borroso); va aparte con `power2.out`.
- **Zona segura (medida):** fecha desde y≈265, notificación hasta y≈1500 como mucho, widget verde hasta y≈1390, texto del widget entre x≈165 y x≈920.
- `window.SFX` básico con la lista del guion (el de B15 adelantado 0,04 s para que coincida con el pulso del botón). Lo pule el agente de sonido.

**Dudas para montaje/encargado:**
- La notificación solo está ~0,5 s entera (de B12 a B13, como dice el guion): se entiende la cabecera y el título, pero el cuerpo apenas da tiempo a leerlo.
- En B17 el widget «Siguiente» se queda medio beat solo con la cabecera (cumple el guion, pero se ve algo vacío).
- Las pastillas son pequeñas (28 px a escala 0,7 cuando se esconden): se ven salir, pero son discretas.
- La mitad de abajo del móvil (y>1400) queda vacía en las escenas 2-5. Cae bajo la interfaz de Instagram, así que lo he dejado así.

## 2026-12-11 · Montaje y ritmo

**Beats comprobados** (con `B(n)` interpolando la tabla `BT`; hojas de `pelicula` revisadas una a una): gancho en B0-B3, la pantalla se enfoca en B4-0,1, tic en B5, saltos de reloj en B6 · B8 · B10 · B13 · B14 · B16, «Hecho» en B7 (dedo) y B15 (solo), notificación en B11, morphs del widget en B8 · B13 · B16, latigazo de la cámara en B20, remate en B22-B24, salida en B26-0,2, marca en B26,5-B31. `DUR = 16.60` (fin de la frase musical, tras B31). Nada aparece antes de tiempo: la pantalla no se lee antes de B4.

**Cambios en `escena.html`:**
1. **Notificación leíble ~1 s** (antes 0,5 s). Fuera el salto a **15:17**: en **B10** el reloj salta directo de 13:05 a 16:28 y la cuenta atrás cae de 3:25:00 a «2:00» (en teal). La coherencia se mantiene. Así **B11** queda libre para que llegue la notificación. En B12 (golpe) se adelanta un poco hacia la cámara (×1,03, sombra más honda) y la recorre el brillo. Se pliega en B13+0,1. Se ve entera de ~6,15 a 7,04 s. Además se quita un salto en el que solo cambiaba el reloj, que era lo que pedía el revisor.
2. **Widget «Siguiente» lleno:** la cabecera y el título entran con el propio morph (B16+0,14, escalonados), y el pie en B17. Ya no se queda medio vacío.
3. **Pastillas «Hecho» que se entienden:**
   - ahora viven dentro de la pantalla de bloqueo (la cámara las lleva) y miden 46 px × 1,7, con un borde teal;
   - la fila «✓ Hecho» **se convierte** en la pastilla: el texto de la fila se apaga en el mismo instante, así que nunca hay dos checks a la vez;
   - la pastilla se queda **aparcada bajo el widget**:
     - «✓ Estudio · tema 4», de B8 a B10, cuando se guarda hacia abajo con desenfoque;
     - «✓ Regalos», desde B15+0,3;
   - en **B18** «✓ Estudio» vuelve desde abajo y se apila. De B18 a B20 se ve «Siguiente: Cena» encima y lo hecho debajo;
   - en B20 las dos crecen **desde donde están** hasta ser las tarjetas 1 y 2. Antes venían de un escondite junto al reloj y cruzaban por encima de él.
4. **B16 limpio:** la segunda pastilla ya no anda cerca del reloj cuando rueda. Se queda bajo el widget mientras este encoge.
5. **El widget manda sobre el reloj:**
   - en cada cambio de estado, la caja da un rebote propio (0,95 → 1, `back.out`, sin blur) y un brillo la recorre;
   - en B10, el widget late con el «2:00»;
   - la rueda del reloj recorre menos (±45 % en lugar de ±60 %);
   - el golpe de cámara nace del widget (`transform-origin` en y=1150), no del reloj.
6. **Composición:** las pastillas aparcadas y la notificación ocupan la franja y≈1250-1490, que antes estaba vacía. No he acercado más la cámara: el reloj ya ocupa todo el ancho, y lo que queda por debajo de y≈1500 lo tapa Instagram.
7. **Desenfoque de movimiento:**
   - el paso de pastilla a tarjeta lleva un blur en yoyo (0 → 14 → 0), aparte del `back.out`;
   - las salidas de las pastillas van con blur;
   - he revisado que ningún tween con `back.out` lleva `filter`.

**Zona segura (medida con `getBoundingClientRect`):**
- fecha desde y≈248 (la caja de línea; la letra empieza en ~260);
- notificación hasta y≈1499 como mucho, con el texto en x≈236-947. Eso es la caja del bloque: las líneas reales acaban antes de x=940;
- pastillas en y≈1256-1457;
- widget verde hasta y≈1385.

**Para sonido (`window.SFX` ya ajustado a los nuevos tiempos):**
- fuera el whoosh_corto de B11;
- notificación en B11-0,05;
- swoosh_sale y pop en B13+0,1 y B13+0,25;
- swoosh_entra 0,30 en B18 (vuelve la pastilla), con el riser 0,05 s después;
- swoosh_entra de las tarjetas en B20+0,1.

**Para el encargado:** el guion sigue diciendo 15:17 en la tabla de coherencia. En pantalla ya no sale; la secuencia real es 10:02 · 12:58 · 13:05 · 16:28 · 16:30 · 17:52 · 20:31.

## 2026-12-11 · Música y acabado

**Música:** `apple_music_concept.mp3` desde 0, confirmada. No repite la de las 14:00 (`gta_how_long_1`) ni la de la pieza anterior (12-11 20:00, `navidad_3`). La pista dura 16,78 s; su último golpe es B31 (16,30 s) y después la energía cae (RMS 0,37 → 0,03 entre 16,3 y 16,4 s), así que `DUR = 16.60` cierra en final de frase. Ojo: `render.js` hace fundido de salida de 1 s desde 15,6 s, así que B31 suena ya bajito (es lo normal en todas las piezas).

**Efectos (`window.SFX`, rehecho evento a evento contra el `TL` real, no contra el guion):**
- Cada efecto se adelanta lo que tarda su .wav en llegar al pico (whoosh +0,24 s, whoosh_corto +0,14, whoosh_grave +0,44, swoosh_entra +0,35, riser +1,48, check +0,10…), para que el pico caiga en el fotograma del movimiento. Tabla definitiva en `guion.md` (sección «Lista de efectos de sonido»).
- Cambios: gancho y transiciones adelantados (B0-0,10, B1-0,30, B16-0,08, B20-0,14); check de B7 en B7+0,08 (con el back.out del icono); riser recolocado para que acabe justo en el latigazo de B20 (antes acababa en B21); el swoosh de la pastilla de B18 adelantado; brillo en B26+0,40, cuando el punto aterriza en «Renna.».
- Quitados: el pop de B13+0,25 (con el swoosh_sale sobraba y saturaba ese segundo) y el swoosh_sale de B26 (su pico coincidía con el whoosh de salida). Sin el whoosh de B11 (ya no hay salto).
- Volúmenes: tick 0,8 (a 0,4 no se oía), saltos de reloj 0,55-0,6, clic 0,9, impacto de «Sábado,» 0,65 y pop de la píldora 0,7 (se perdían bajo la música).
- Densidad: 1-2 golpes por segundo. El único segundo con más es B6-B8 (whoosh_corto, clic + check y whoosh_grave), pero clic + check se oye como un solo toque.

**Mp4 de prueba** (`node anim/render.js … --musica anim/musica/apple_music_concept.mp3 --inicio 0 --fps 30`, como `publicar`, que pasa `inicio_musica` con `--inicio`): 16,6 s, -14,0 LUFS, pico -1,9 dBFS, ninguna muestra saturada. Picos de los efectos medidos en el audio en 0,18 · 0,70 · 1,29 · 1,72 · 2,34 · 2,76 · 3,41 · 3,79/3,98 · 4,52 · 5,50 · 5,98 · 7,05 · 7,59 · 8,04 · 8,65 · 9,03 · 9,69 · 10,65 · 10,86 · 11,63 · 12,23 · 12,68 · 13,80 · 14,26 · 14,73 s: todos en su movimiento. La música queda por encima (RMS de la música con el ducking ≈ -10 dB frente a ≈ -21 dB de los efectos). Los efectos solo la igualan en los golpes clave (impacto, whoosh de transición, notificación, checks).

**Acabado:**
- **Notificación:** la caja `.tx` llegaba a x≈950 con el golpe de B12 y el pliegue de B13. Con `margin-right: 24px` se queda en x ≤ 940 todo el rato (medido cada 0,05 s); las líneas no cambian de corte. El cristal de fondo sí pasa de 940, pero no lleva texto.
- **Zona segura (medido cada 0,05 s, solo texto visible):** todo dentro, salvo la fecha «Sáb 12 dic» en el golpe de cámara de B16 (8,55-8,8 s), que sube hasta y≈233 (la letra), y «Sábado,» cuando sale con desenfoque en 13,8 s. Las dos cosas duran un instante y no son texto clave, así que las dejo.
- **Ortografía y tildes:** bien («Sáb», «Sábado», «días», «estés», «Café»). **Datos:** todos inventados (Biblioteca, Calle de las Flores, Café Aurora); sin calles, negocios ni personas reales.
- **Contraste en oscuro:** grises de tarjeta #8A8F98 sobre cristal oscuro ≈ 5,3:1; #BBD3CD sobre el verde #0F5B4D ≈ 5,1:1 (y «Quedan», #AFC6C0, ≈ 4,4:1); #9A9A9A sobre negro ≈ 7:1; cuerpo de la notificación ≈ 9,8:1. Letra más pequeña en el lienzo: cuerpo de la notificación ≈ 26 px y pie del widget ≈ 29 px, que se leen bien.
- **Cierre:** «Renna.» con punto teal (el check vuela hasta él), «Reordena tu vida.», «Ya en el App Store», «3 días gratis · para iPhone». Textos exactos de modelo-pro.
- **guion.md:** tabla de coherencia sin el 15:17 (con nota de montaje), filas B10-B12 al día y lista de efectos definitiva. La descripción está bien: humana, sin hashtags y sin la fórmula «Mándaselo a…».

## 2026-12-11 · Encargado

**Veredicto: publicable.**

**Visto como espectador que no conoce Renna** (película fotograma a fotograma, antes de leer guion y notas):
- **Primer segundo:** «Hoy no he / abierto» se lee ya en 0,25 s, blanco sobre negro a 150 px; «Renna.» con el punto teal en 0,75 s. La frase «Y lo he hecho todo.» (con «todo.» en teal) plantea la promesa antes de los 2 s. Para.
- **Sin sonido se entiende:** después del gancho la cámara no sale de la pantalla de bloqueo. El reloj salta de hora en cada golpe (10:02 → 12:58 → 13:05 → 16:28 → 16:30 → 17:52 → 20:31) y el widget cambia de estado con él: Ahora · Estudio → dedo en «Hecho» → Libre → notificación prioritaria → Ahora · Regalos → Hecho → Siguiente · Cena. Lo hecho sale del móvil en abanico: «Sábado, hecho.» y «Ahora, a cenar.». El mensaje «un sábado entero desde la pantalla de bloqueo, sin abrir la app» llega sin una sola palabra de voz.
- **Ritmo:** no hay ningún tramo muerto. Entre 2,5 y 11 s cambia algo en cada beat, y el riser de B18-B20 sostiene el único momento más tranquilo (20:31).
- **Legibilidad:** a resolución completa se lee todo, incluido el cuerpo de la notificación y las cuentas atrás, que además cuadran con el reloj.
- **Nivel:** en pulido y en ritmo está a la altura de modelo-pro, y su lenguaje (cristal oscuro, brillo de marca, morphs que convierten una cosa en la siguiente) es el de `notificaciones_cristal_oscuro`. El cierre usa los textos exactos y el check vuela hasta el punto de «Renna.».
- **Sonido:** he revisado `window.SFX` contra la película: cada salto lleva su whoosh, el toque lleva clic y check, la notificación su ding, el remate su impacto y check, la píldora su pop y el logo su brillo. Hay 1-2 efectos por segundo como mucho. El mp4 da -14,0 LUFS con un pico de -1,9 dBFS.

**Lo que he cambiado (`escena.html`, escena 6-7):**
- Entre las tarjetas del remate y «Ahora, a cenar.» se veían 4 manchas borrosas: era el reloj «20:31» del móvil de atrás. En la salida de 13,75 s además asomaba un «20:31» fantasma. Ahora el móvil de fondo baja al 16 % de opacidad (antes 32 %) con `blur(28px)` (antes 18 px), y en la salida se va antes y más desenfocado (0,3 s, `blur(32px)`). El abanico queda limpio sobre el oscuro, como en la referencia de cristal oscuro. No cambia ningún tiempo ni ningún efecto de sonido.

**Comprobado en el mp4 final de prueba** (`scratchpad/encargado_2000.mp4`, 30 fps, con música): fotogramas en 0,3 · 3,9 · 7,0 · 12,9 · 15,5 s a 1080×1920. Todo nítido, sin cortes ni solapes, y el texto dentro de la zona segura.

**Notas menores que no impiden publicar (para próximas piezas):**
- La mitad inferior del móvil (y > 1400) está vacía durante 8 s. Cae bajo la interfaz de Instagram y es lo realista en una pantalla de bloqueo, pero en otra pieza se podría aprovechar.
- El gancho depende de la palabra «Renna». Quien no conozca la app lo entiende por la pantalla de bloqueo que viene después, no por la frase.
