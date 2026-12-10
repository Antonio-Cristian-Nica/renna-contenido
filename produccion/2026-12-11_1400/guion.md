---
fecha: 2026-12-11
hora: 14:00
formato: 7 · Integraciones (logos de Apple, Google, Outlook y Moodle entrando en Renna)
funcion: Conexiones de calendario y Moodle en solo lectura («Se guarda solo») → todo cae en la vista mes · Fechas clave
musica: dropbox.mp3
inicio_musica: 0
texto: Moodle. Google. Outlook. Tu cabeza. Cuatro sitios. Ninguno se habla. Conéctalos una vez. Y todo cae en tu mes. Todo junto · nada a mano. Lo que ya tienes, dentro.
descripcion: Las entregas en Moodle, la clase en Google, el trabajo en Outlook y el resto en tu cabeza. Conéctalos una vez y Renna los lee (solo lectura, nunca cambia nada): todo cae en tu mes.
---

# Guion · «Moodle. Google. Outlook. Tu cabeza.» · 2026-12-11 14:00

**Mensaje único (se entiende sin sonido):** lo tienes repartido en cuatro sitios. Conéctalos una vez y Renna los junta en tu mes, sin pasar nada a mano.

## Decisiones generales

### Duración
- **15,9 s** (`window.DUR = 15.9`). La pista dura 16,03 s y su energía cae a partir de 15 s, así que el corte coincide con el final de frase musical.

### Música: `dropbox.mp3`
- 123 bpm, `inicio_musica: 0`.
- Es de la familia producto, tiene golpes claros y no coincide con las tres últimas pistas (apple_music_concept, langease y money_trees).
- Los beats de esta pista **no son regulares** (oscilan entre 0,44 y 0,58 s). Por eso B(n) **lee la tabla real** de `musica.json`, en vez de usar la fórmula de modelo-pro:
  ```js
  const BEATS = [0.07,0.6,1.18,1.67,2.16,2.6,3.09,3.58,4.09,4.57,5.09,5.57,6.08,6.57,7.08,7.59,8.08,8.59,9.08,9.59,10.1,10.59,11.1,11.59,12.07,12.59,13.1,13.58,14.07,14.54,15.02];
  const B = (n) => { const i = Math.floor(n), f = n - i, a = BEATS[i], b = BEATS[i+1] ?? a + 0.49; return +(a + f * (b - a)).toFixed(3); };
  ```
- Golpes fuertes que se aprovechan:
  - 0,07: «Moodle.»
  - 1,18: «Outlook.»
  - 1,93: temblor de «Tu cabeza.»
  - 5,09: Apple
  - 5,57: Google
  - 7,08: latigazo al mes
  - 8,59: tarjeta 2
  - 9,59: tarjeta 4
  - 11,59: «dentro.»
  - 12,07: fusión en el punto
  - 12,84: wordmark
  - 14,07: píldora

### Fondo
- Claro: `#F3F5FA` con las tres manchas de modelo-pro (`#BDEBE5` teal, `#D8D2FF` lavanda y `#BCD3FF` azul, con blur de 120 px).
- Las manchas respiran durante todo el vídeo (`sine.inOut`, 16 s).

### Acento único: teal #12A594
- El vídeo anterior (12-10 20:00, Enfoque) fue morado: usar morado otra vez seguido aplana el feed.
- El teal es el color de la solución y **acaba siendo el punto de «Renna.»**. El punto de «dentro.» vuela y se convierte en el de la marca (#24B6A9), así que el color cuenta la historia hasta el cierre.
- El morado solo aparece como lo que es en la app: el birrete de Moodle dentro de la interfaz, pequeño y apagado. No se usa en ningún texto.
- No hay coral. La tensión de «Tu cabeza.» se consigue con temblor, escala y un leve tinte gris-rosado de la mancha `#b1` (como hizo modelo-pro con «imprevisto.»), no con color de texto.

### Interfaz
- Oscura de Renna (kit `renna-ui.css`) sobre el fondo claro, como modelo-pro.
- Móvil con `U.movil("movil")` (540×1150) en `left:270px; top:620px`, con la sombra suave de modelo-pro.

### Logos (de `anim/logos/`, sin recolorear ni deformar)
- **Formato de las baldosas:** cuadradas de 132×132, `border-radius:34px`, fondo blanco al 92 %, borde `1px rgba(20,30,60,.06)` y sombra `0 30px 60px rgba(40,50,90,.18)`. El logo va dentro a 72 px. Son de tamaño moderado y nunca se presentan como si fueran de Renna.
- **Moodle:** `moodle.svg`.
- **Google:** `google_calendar.png`.
- **Apple:** `apple_calendario.svg`.
- **Outlook:** **no** se usa `outlook_microsoft_calendario.svg`, porque su licencia pide atribución. En su lugar va un **icono propio neutro**: baldosa con un cuadrado azul apagado `#2F6BD8` y radio de 18 px, con `U.icono("calendario", "#FFFFFF", 48)` dentro. La palabra «Outlook.» solo aparece como texto.

### Piezas que el kit no trae (hay que montarlas)
- **Cursor:** círculo de 46 px, blanco al 90 %, con borde `2px rgba(0,0,0,.25)` y sombra. Al pulsar baja a escala 0,8 y vuelve en 0,16 s, con una onda de 70 px que se abre y se desvanece.
- **Pantalla «Tu calendario»:** se monta con `.card` y `.btn`, siguiendo `conectar_calendarios.jpg` y `conectar_moodle.jpg`.
- **Vista mes:** cuadrícula de 7×5 hecha a mano, siguiendo `calendario_mes.jpg`.

### Zona segura
- Todo el texto importante va entre y=250 e y=1500 y entre x=60 y x=940.
- El móvil puede sobresalir por abajo: debajo de y=1500 no hay texto.

### Datos (todos inventados)
- Entregas, asignaturas, horas y planes son ficticios.
- No aparece ningún centro educativo, profesor ni nombre real.

### Clases de texto
- **`.pal`:** palabras gigantes, 170 px Inter Display 600, `letter-spacing:-6px`, `top:860px`, centradas.
- **`.sub`:** titulares de 2 líneas, 84 px Inter Display 600, `letter-spacing:-3px`.

---

## Escena 1 · Gancho (B0 → B8 · 0,07 → 4,09 s)

**Qué se ve:** fondo claro vacío. Las palabras entran una por beat, gigantes, con el mismo tratamiento que «Tu / día. / Un / imprevisto.» de modelo-pro.

**Palabras, una por beat.** Entran con `fromTo { opacity 0, scale 1.25, blur 24 } → { 1, 1, 0 }` en 0,32 s y salen con `scale .85, blur 16` en 0,22 s (`power2.in`) a B(n+1) − 0,12.

| Beat | Tiempo | Texto exacto | Qué pasa |
|---|---|---|---|
| B0 | 0,07 (golpe) | `Moodle.` | Entra la baldosa de Moodle, que nace detrás de la palabra (escala 0,6, blur 20 → nítida). En el beat siguiente se aparca arriba a la izquierda (x≈250, y≈620, rot −6°). |
| B1 | 0,60 | `Google.` | La baldosa de Google se aparca en el centro (x≈474, y≈600, rot 3°). |
| B2 | 1,18 (golpe) | `Outlook.` | La baldosa propia (azul neutro) se aparca a la derecha (x≈698, y≈620, rot −2°). |
| B3 | 1,67 | `Tu cabeza.` | Entra más fuerte: `scale 1.4, blur 30 → 1, 0`, en #0B0B0B. No trae baldosa. |

- **Profundidad de campo:** cuando hay una palabra nueva en pantalla, las baldosas aparcadas se desenfocan (blur 4 px, opacidad 0,85).
- **Temblor de «Tu cabeza.» (golpe 1,93):** la palabra hace `x ±14, 0.04 s, repeat 5, yoyo`. Las tres baldosas tiemblan a la vez, desfasadas 0,02 s, y la mancha `#b1` vira a `#EADDE0` en 0,5 s.
- **B4 (2,16):** latigazo. «Tu cabeza.» sale hacia la izquierda (`x -1400`, blur 30, ease `latigo`, 0,42 s, desde B4 − 0,1) y la mancha `#b1` vuelve a `#BDEBE5`.
- **B5 (2,60):** entra el titular `.sub` en `top:330px` con `y 40 → 0` y blur 16 → 0 en 0,5 s:
  - `Cuatro sitios.` (línea 1, gris #9AA0AE)
  - `Ninguno se habla.` (línea 2, #0B0B0B)
- **B5 → B8:**
  - Las tres baldosas bajan a la fila y≈720 y se separan despacio (cada una deriva hacia fuera unos 40 px y rota ±4° en 1,4 s, `sine.inOut`): están desconectadas.
  - En **B6** y **B7**, la baldosa central y luego la derecha hacen un pequeño «parpadeo» (opacidad 1 → 0,55 → 1 en 0,2 s), como avisos que nadie atiende.
- **Salida:** el titular sale en B8 − 0,15 con `y -30` y blur 14 en 0,3 s.

**Cámara:** quieta. Solo respira el fondo.

**SFX:**
- B0, B1 y B2: `whoosh_corto` a 0,45.
- B3: `impacto` a 0,75. (El temblor de 1,93 va **sin** efecto propio: el impacto ya lo carga.)
- B4 − 0,12: `whoosh` a 0,85.
- B5: `swoosh_entra` a 0,35.
- B6 y B7: `tick` a 0,35.
- **Sin riser** (revisor 12-10: con tres whoosh, impacto y glitch en 2 s saturaba).

## Escena 2 · «Conéctalos una vez.» (B8 → B14 · 4,09 → 7,08 s)

**Qué se ve:** entra el móvil con la pantalla «Tu calendario» (oscura, de la app). Contenido, de arriba abajo:
- Cabecera pequeña `‹` y `Se guarda solo`.
- `Tu calendario` (h1, 44 px).
- Subtítulo gris: `Google, Outlook, iCloud o Moodle: lo que ya tienes, dentro.`
- Tarjeta 1 `.card`:
  - icono de calendario azul + `Calendario de Apple`;
  - texto `Solo lo leo: nunca cambio nada.`;
  - `.btn` claro `Conectar con Apple`.
- Tarjeta 2 `.card`:
  - `Otros calendarios`;
  - `.btn` `Conectar con Google`;
  - `.btn` `Conectar con Microsoft`.
- Tarjeta 3 `.card`:
  - birrete morado apagado + `Conectar Moodle`;
  - gris: `Tus entregas pendientes`;
  - `.btn` pequeño `Conectar`.
- Botón inferior `Listo`.

**Secuencia:**
- **B8 − 0,1 (4,0):** el móvil entra desde la derecha con latigazo y desenfoque de movimiento, igual que modelo-pro:
  - `fromTo { x 1300, rotY -35, rotZ 6, blur 26, scale 1.15 } → { x 0, rotY -10, rotZ 0, blur 0, scale .98 }`;
  - 0,6 s, `latigo`, `immediateRender:false`.
  - Las baldosas aparcadas se apartan hacia los lados del móvil: Moodle a x≈90, y≈880; Google a x≈880, y≈780; Outlook a x≈880, y≈1060.
- **B9 (4,57):** entra el titular `.sub` en `top:330px`:
  - `Conéctalos` (línea 1)
  - `una vez.` (línea 2, teal #12A594)

  En el mismo beat aparece la **baldosa de Apple** (pop, `back.out(2)`) a la izquierda, en x≈90, y≈1160.
- **Cámara durante toda la escena:** empuje lento (`scale .98 → 1.08`, `rotY -10 → 6`, `rotX 0 → 3`) en 3 s, `sine.inOut`.

**Una conexión por beat.** El cursor viaja al botón 0,3 s antes del beat. La baldosa vuela hasta el botón y se encoge hasta desaparecer dentro de él (escala 1 → 0,25, blur 0 → 8, 0,35 s, `latigo`). En el beat, el cursor pulsa y el botón cambia: fondo teal `#12A594`, texto blanco `✓ Conectado` (cambio de texto en 0,01 s) y `scale .93` con yoyo.

| Beat | Tiempo | Baldosa → botón |
|---|---|---|
| B10 | 5,09 (golpe) | Apple → `Conectar con Apple` |
| B11 | 5,57 (golpe) | Google → `Conectar con Google` |
| B12 | 6,08 | Outlook (icono propio) → `Conectar con Microsoft` |
| B13 | 6,57 | Moodle → `Conectar` de la tarjeta de Moodle |

- **B13 (6,57), en el mismo gesto que la última conexión:** encima del móvil, centrada en x≈690 (borde derecho ≤ 930, dentro de la zona segura) e y≈565, salta una etiqueta-píldora oscura `#151515` con texto `#F5F5F5` de 26 px: `Solo lectura · nunca cambia nada`. Entra con `scale 0 → 1`, `back.out(3)`, con origen a la izquierda.
- **Salida:** el titular y la píldora salen en B14 − 0,2 (blur 14, `y -30`).

**SFX:**
- B8 − 0,12: `whoosh` a 0,9.
- B9: `swoosh_entra` a 0,3 y `pop` a 0,4 (baldosa de Apple).
- B10, B11, B12 y B13: `clic` a 0,8. **Sin `check`**: el cambio a «✓ Conectado» es visual (cuatro pares clic + check en 2 s saturaban).
- La píldora de B13 sale **sin efecto propio**: va dentro del clic de Moodle.

## Escena 3 · «Y todo cae en tu mes.» (B14 → B22 · 7,08 → 11,10 s)

**Qué se ve:** latigazo a la vista mes con `.segmento` «Todo | Fechas clave». Contenido:
- cabecera `Calendario` + chip `Ritual 19:00`;
- `Diciembre` / `2026` en 52 px;
- cuadrícula L-M-X-J-V-S-D del 30 de noviembre al 3 de enero;
- **hoy, viernes 11**, marcado con la baldosa clara de la app;
- abajo, `.tabs("calendario")`.

**Secuencia:**
- **B14 (7,08, golpe):** latigazo.
  - El móvil gira rápido (`rotY 6 → -24 → -8`, `scale 1.08 → 1.0`, blur 0 → 18 → 0, en 0,5 s con `latigo`).
  - En el punto de máximo desenfoque (B14 + 0,2) la pantalla cambia de «Tu calendario» a la vista mes con un `set`.
- **B14 + 0,1:** entra el titular `.sub` en `top:300px`:
  - `Y todo cae` (línea 1)
  - `en tu mes.` (línea 2, teal)
- **B15 (7,59):** el cursor pulsa `Fechas clave`. La píldora blanca del segmento se desliza a la derecha (0,3 s, `suave`), los números de los días bajan a opacidad 0,35 y solo quedan nítidos el 11 (hoy) y los cuatro días que van a salir.
- **B16 → B19:** una fecha por beat.
  - En el beat aparece un punto teal de 10 px bajo el número del día (pop).
  - De esa celda sale una **tarjeta** oscura (estilo `.tarjeta` de modelo-pro, 620 px, `#151515`, radio 32): nace en la posición de la celda (escala 0,3, blur 20) y vuela a su sitio en el abanico (0,55 s, `back.out(1.3)`).
  - Las tarjetas van sobre el móvil, que se aleja con profundidad de campo: desde B16, `scale .82`, `y +80`, blur 6 y opacidad 0,55, en 1 s.

**Tarjetas** (x=230, y=510 / 730 / 950 / 1170, rot −5 / 4 / −3 / 5; bajadas 60 px respecto a modelo-pro porque aquí el titular ocupa 2 líneas y acaba en y≈480). Formato de cada una:
- línea pequeña gris: fecha y hora;
- título blanco de 36 px;
- **etiqueta de origen**: chip gris oscuro `rgba(255,255,255,.08)` con el mini logo de 22 px y el nombre en `#B5B5B5`. Así no hace falta una etiqueta amarilla «Nuevo»: el acento sigue siendo único.

| Beat | Tiempo | Línea pequeña | Título | Etiqueta |
|---|---|---|---|---|
| B16 | 8,08 | `Lun 14 dic · 23:59` | `Entrega · Práctica 3` | birrete + `Moodle` |
| B17 | 8,59 (golpe) | `Mié 16 dic · 9:00 – 11:00` | `Parcial · Estadística` | logo + `Google` |
| B18 | 9,08 | `Jue 17 dic · 12:00 – 13:00` | `Revisión del proyecto` | icono propio + `Outlook` |
| B19 | 9,59 (golpe) | `Vie 18 dic · 14:30` | `Comida de empresa` | logo + `Apple` |

- **Detalle de cada tarjeta:** en su beat, la etiqueta salta (`scale 0 → 1`, `back.out(3)`, origen izquierda) y la tarjeta hace `scale 1.05` con yoyo en 0,12 s.
- **Desde B19.5:** las cuatro tarjetas flotan hacia arriba 26 px en 1,6 s, igual que modelo-pro.
- **B20 (10,10):** contador en `top:1420px`, 60 px Inter Display 600, que entra con `scale .8 → 1` y blur 12 → 0 (`back.out(2)`): `Todo junto · nada a mano` («Todo junto» en teal). Revisor: se cambia «4 conectados · 0 cosas a mano» porque calcaba la fórmula «4 cambios · 0 importantes borrados» del 12-09.
- **Salida, en B22 − 0,25:**
  - las tarjetas se van hacia arriba (`y -=200`, blur 20, `scale .9`, stagger 0,04, `power3.in`);
  - el contador y el titular salen con blur;
  - el móvil cae (`y 900`, blur 20).

**SFX:**
- B14 − 0,05: `whoosh_grave` a 0,7 (el titular entra sin efecto propio).
- B15: `clic` a 0,8.
- B16, B17, B18 y B19: `pop` a 0,6.
- B20: `pop_agudo` a 0,45.
- B22 − 0,28: `whoosh` a 0,8.

## Escena 4 · «Lo que ya tienes, dentro.» (B22 → B25 · 11,10 → 12,59 s)

**Qué se ve:** fondo claro y aire. Titular gigante centrado:
- **B22 (11,10):** `Lo que ya tienes,` en 96 px Inter Display 600, #0B0B0B, `top:720px`. Entra con blur 20 y `scale 1.15 → 1`.
- **B23 (11,59, golpe):** `dentro.` en 200 px Inter Display 600, **teal #12A594**, `top:840px`. Entra con `scale 1.4 → 1` y blur 30 → 0.

**Las cuatro baldosas** (Apple, Google, Outlook propio y Moodle):
- Vuelven desde fuera de cuadro en B22: cada una desde una esquina, con blur 16 → 4.
- Orbitan despacio alrededor del titular (radio de unos 360 px).

**B24 (12,07, golpe):**
- Las cuatro baldosas se encogen y vuelan al **punto final de «dentro.»** (0,4 s, `latigo`, escala 1 → 0,1, blur 10).
- El punto late: `scale 1.6` con yoyo, en 0,2 s.

**Cámara:** zoom muy lento hacia el titular, de 1 a 1,04, entre B22 y B25.

**SFX:**
- B23: `impacto` a 0,55 (suave, es el golpe clave).
- B24: `pop` a 0,5.

## Escena 5 · Cierre de marca (B25 → fin · 12,59 → 15,9 s), textos exactos de modelo-pro

- **B25 − 0,2:** «Lo que ya tienes,» y el resto de «dentro» se desvanecen (blur 14, `y -30`). El **punto** se queda.
- **B25 (12,59):** el punto (#12A594 → #24B6A9) vuela hasta la posición del punto de `Renna.`, calculada con `getBoundingClientRect` como en modelo-pro (0,55 s, `latigo`).
- **B25.5 (12,84, golpe):** entra el wordmark `Renna` letra a letra con SplitText (`y 60`, blur 18, stagger 0,06). El punto ya está en su sitio: es el de la marca.
- **B27 (13,58):** `Reordena tu vida.` (64 px, `top:1010px`).
- **B28 (14,07, golpe):** píldora negra `Ya en el App Store` (`back.out(2)`).
- **B29 (14,54):** `3 días gratis · para iPhone` (30 px, gris #7A8090).
- **Hasta 15,9 s:** se sostiene quieto. Solo respiran las manchas. Fin.

**SFX:**
- B25.5: `brillo` a 0,6 (el vuelo del punto va sin whoosh: el pop de B24 y el brillo bastan).
- B28: `pop` a 0,55.

---

## `window.SFX` previsto, en orden (el editor de sonido lo cose con B(n))
| Tiempo | Efecto | Volumen |
|---|---|---|
| B0 | whoosh_corto | 0,45 |
| B1 | whoosh_corto | 0,45 |
| B2 | whoosh_corto | 0,45 |
| B3 | impacto | 0,75 |
| B4 − 0,12 | whoosh | 0,85 |
| B5 | swoosh_entra | 0,35 |
| B6 | tick | 0,35 |
| B7 | tick | 0,35 |
| B8 − 0,12 | whoosh | 0,9 |
| B9 | swoosh_entra | 0,3 |
| B9 | pop | 0,4 |
| B10, B11, B12, B13 | clic | 0,8 |
| B14 − 0,05 | whoosh_grave | 0,7 |
| B15 | clic | 0,8 |
| B16, B17, B18, B19 | pop | 0,6 |
| B20 | pop_agudo | 0,45 |
| B22 − 0,28 | whoosh | 0,8 |
| B23 | impacto | 0,55 |
| B24 | pop | 0,5 |
| B25.5 | brillo | 0,6 |
| B28 | pop | 0,55 |

Como mucho, un efecto por beat (unos 2 por segundo) y nunca dos seguidos a menos de 0,3 s, salvo los pares simultáneos (que suenan como uno).

## Notas para edición
- **Nada antes de tiempo.** Todos los `fromTo` posteriores llevan `immediateRender:false`. Las baldosas, las tarjetas, el cursor, la píldora y el contador arrancan con opacidad 0 mediante `gsap.set`.
- **Cambio de pantalla en el latigazo (B14 + 0,2):** se hace con dos capas dentro de `.pantalla` (`#scrConectar` y `#scrMes`) y `set` de opacidad. Nada de fundidos lentos.
- **Si la fila de 3 baldosas + «Tu cabeza.» se ve recargada en el gancho,** baja las baldosas a 112 px antes de quitar nada.
- **Ortografía:** «Conéctalos», «Mié», «Revisión», «días». Revisa las tildes de todo.
- **Comprobación final:** `python3 anim/herramientas.py pelicula produccion/2026-12-11_1400`.
