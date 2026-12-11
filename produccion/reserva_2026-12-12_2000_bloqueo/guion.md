---
fecha: 2026-12-12
hora: 20:00
formato: 6 · La pantalla de bloqueo cuenta la historia (reloj gigante que salta de hora al beat + widget en vivo + notificación prioritaria)
funcion: Widget en vivo de la pantalla de bloqueo en sus estados nuevos: Ahora · Hecho / No pude, Libre · cuenta atrás, Siguiente, más la notificación prioritaria
musica: apple_music_concept.mp3
inicio_musica: 0
texto: Hoy no he abierto Renna. Y lo he hecho todo. Sábado, hecho. Ahora, a cenar.
descripcion: Un sábado entero sin abrir la app: la pantalla de bloqueo te dice qué toca, cuánto te queda y qué viene después, y tú solo pulsas «Hecho». Y a la cena llegas sin nada pendiente.
---

# Guion · «Hoy no he abierto Renna.» · sábado 2026-12-12 20:00

**Idea:** fusión de A1 y B4 de `idea.md`.
**Mensaje único:** Renna te lleva el día entero desde la pantalla de bloqueo. No tienes que abrirla: miras, pulsas «Hecho» y sigues con tu vida.
**Cómo se cuenta:** después del gancho tipográfico, la cámara **no sale de la pantalla de bloqueo**. El reloj gigante salta de hora en los golpes y en cada salto el widget pasa a otro estado. La historia la cuentan los textos del propio widget, así que se entiende sin sonido. Al final, lo hecho sale del móvil en abanico y llega el remate humano.

**Lo que NO sale (y por qué):**
- Ni el widget «Sal en» / «Sal a las…», ni la isla dinámica, ni la navegación ni los mapas. Fueron protagonistas el 12-09 y el 12-11.
- Ni la app abierta: ni Hoy ni la vista día (las 14:00 van con Hoy).
- La isla del hardware se queda **negra, lisa y sin actividad**. Con el encuadre de la escena queda fuera de cuadro por arriba.
- Diferencia con el 12-10 20:00, que abría con un reloj fino de 300 px que rodaba solo y volaba al móvil: aquí el reloj **no es el gancho**. Es el reloj real de la pantalla de bloqueo (estrecho y alto, como el de iOS) y cada salto cambia el estado del widget. Es la columna del vídeo, no un número suelto.

---

## Fijo para todo el vídeo

**Lienzo:** 1080×1920.

**Fondo del lienzo (escenas 1, 6 y 7):**
- #0A0A0A;
- brillo teal (radial #24B6A9 al 14 %, 1000 px, `blur(150px)`) arriba a la izquierda;
- brillo lavanda (#5B4BC4 al 12 %) abajo a la derecha;
- grano al 4 %, como en `produccion/modelo`;
- los brillos respiran (deriva de 120-160 px en todo el vídeo, `sine.inOut`).

**Fondo de pantalla de la pantalla de bloqueo (versión oscura propia, NO el morado chillón del kit):**
- base #0B0C14;
- mancha lavanda #4C3FA8 al 35 % arriba;
- mancha teal #1D6F68 al 30 % abajo;
- todo muy difuminado (`blur(120px)`).
- **Evoluciona con el día:**
  - por la mañana (10:02-13:05), la mancha lavanda está más clara (#6A5BD0);
  - por la tarde, en el tono base;
  - a las 20:31, el conjunto baja de luz un 25 % y la mancha teal sube un poco.
  - Es la «hora» del cielo, muy sutil, sin colores nuevos.

**Paleta:**
- texto #F5F5F5 y gris #8A8F98;
- **acento ÚNICO: teal #24B6A9**: punto vivo del widget, check de «Hecho», «todo.», «hecho.» y el punto de la marca;
- widget «Ahora», en el verde del kit (`.widget-vivo.verde`, #0F5B4D), que es de la familia teal;
- widgets «Libre» y «Siguiente», en negro #050508;
- notificación, en cristal oscuro (rgba(40,40,48,.72) con `backdrop-filter: blur(30px)`, borde de 1 px rgba(255,255,255,.12) y brillo superior suave, como en `notificaciones_cristal_oscuro.jpg`);
- **nada de naranja, amarillo, coral ni morado como acento.** El icono de cubiertos va en blanco.

**Tipografía:**
- gancho: Inter Display 600, 150-200 px, `letter-spacing` -5 px;
- remate: titulares de 150 px (2 líneas como mucho) y subtítulo de 84 px;
- reloj: el del kit (`.bloqueo .reloj`: Inter Display 600 con `scale(0.6, 1.45)` en el CSS actual; si con el móvil a ×1,7 no cabe en y≈315-930, se baja el `font-size` del reloj, no la proporción), que da la cifra estrecha y alta de iOS. Relleno de cristal:
  - degradado vertical de rgba(235,240,255,.92) a rgba(170,190,255,.70);
  - `text-shadow: 0 2px 0 rgba(255,255,255,.35)`;
  - un brillo interior suave;
  - números tabulares, para que no bailen al cambiar.

**El móvil y el encuadre (escenas 2-5):**
- `U.movil("movil")` con la `.bloqueo` dentro, a **escala 1,7** y centrado en x=540: el móvil mide unos 918 px de ancho (x≈81-999) y la pantalla va de x≈101 a x≈978;
- el borde superior de la pantalla, en y≈60; el móvil sigue por debajo del cuadro;
- inclinación 2,5D solo con CSS: `perspective` de 2400 px, rotateY entre -4° y 4°, rotateX entre 0° y 6°.
- **Disposición en el lienzo** (el editor ajusta el `top` de los elementos de la `.bloqueo` para que caigan aquí):
  - fecha «Sáb 12 dic», en y≈250-290 (28 px × 1,7 ≈ 48 px);
  - reloj, en y≈315-930;
  - widget, desde y≈990 (en `.bloqueo`, top ≈ 545 en lugar de 640):
    - el verde, con botones, llega hasta y≈1420;
    - el negro, hasta y≈1240;
  - notificación (solo en la escena 4), en y≈1265-1490;
  - texto del widget entre x≈176 y x≈904: dentro de la zona segura.
- **Fuera de cuadro o eliminados:** clima, accesos (linterna y cámara) y barra de estado. No aportan y se meterían bajo la interfaz de Instagram.

**Movimiento:**
- curvas `suave` (0.22,1,0.36,1) y `latigo` (0.7,0,0.2,1);
- **todo lo rápido, con `blur` de 14-30 px**;
- profundidad de campo: lo que queda detrás, desenfocado.
- **Salto de hora (el recurso del vídeo):**
  - cada dígito que cambia **rueda en vertical**: el viejo sale hacia arriba (y -60 %, `blur` 18 px, opacidad 0) y el nuevo entra desde abajo (y +60 % → 0, `blur` 18 → 0), en 0,30 s con `latigo` y un desfase de 0,03 s entre dígitos;
  - los dígitos que no cambian se quedan quietos;
  - a la vez, la cámara da un **golpe de escala** (1 → 1,025 → 1, 0,35 s) y el widget hace su cambio de estado (ver cada escena).
- **Cambio de estado del widget:**
  - el contenido viejo sale con `blur` 12 px y opacidad 0 en 0,15 s;
  - la caja se transforma (alto, color de fondo y radio con morph, 0,35 s, `back.out(1.4)`);
  - el contenido nuevo entra escalonado (0,05 s por línea, y +16 → 0, `blur` 10 → 0).
  - **Nunca es un corte seco.**

**El dedo:**
- círculo blanco al 85 %, de 74 px, con sombra suave (como el 12-11);
- solo aparece en el primer «Hecho»;
- al pulsar se hunde (scale 0,85) y suelta un anillo teal que se expande y se desvanece (0,5 s).

**Datos (todos inventados):**
- sábado 12 de diciembre;
- «Estudio · tema 4 · Biblioteca», de 10:00 a 13:00;
- «Libre», de 13:00 a 16:30;
- «Regalos · Calle de las Flores», de 16:30 a 18:00;
- «Cena con amigos · Café Aurora», a las **21:30** (no a las 21:00: «cena a las 21:00» ya salió en el reel de ayer, 12-11 20:00; y la pieza de las 14:00 usa una cena a las 20:30).
- Ningún nombre ni sitio real.

**Coherencia de las cuentas atrás.** Cada «Quedan» cuadra con el reloj de ese momento:

| Reloj | Estado | Quedan |
|---|---|---|
| 10:02 | Ahora · Estudio | 2:57:52 → 2:57:51 |
| 12:58 | Ahora · Estudio | 1:52 |
| 13:05 | Libre | 3:25:00 |
| 16:28 | Libre | 2:00 |
| 16:30 | Ahora · Regalos | 1:29:58 |
| 17:52 | Ahora · Regalos | 7:41 |
| 20:31 | Siguiente · Cena | (sin cuenta atrás) |

Formato: h:mm:ss si queda más de una hora y m:ss si queda menos, como en las capturas («Quedan 58:08», «Quedan 1:44»).

*(Montaje, 12-11: fuera el salto a 15:17. En B10 el reloj salta directo de 13:05 a 16:28 y B11 queda para la notificación. Secuencia real en pantalla: 10:02 · 12:58 · 13:05 · 16:28 · 16:30 · 17:52 · 20:31.)*

---

## Música y tiempos

**Pista:** `apple_music_concept.mp3`, desde **0** (`inicio_musica: 0`).
- No es la de las 14:00 (`gta_how_long_1`).
- La última vez que salió fue el 12-09 20:00, hace cinco piezas.
- Es de la familia producto, y viene después de dos piezas de producto y una de navidad.

**Por qué desde 0:**
- La pista dura 16,78 s. Cualquier otro punto de entrada recorta el vídeo por debajo de lo que pide la historia.
- Desde 0, **el gancho cae en el primer golpe (0,14 s)**.
- La pista cierra la frase sola:
  - su último golpe es B31 (16,30 s);
  - después la energía cae de 0,18 a 0,03 entre 16,25 y 16,5 s.
- El vídeo termina ahí: **`window.DUR = 16.60`**.

**OJO, montaje:**
- La fórmula de `modelo-pro` (`0.14 + n*0.5106`) **se desfasa**: el pulso real es de ~0,5225 s y en B24 ya va 0,28 s tarde.
- Hay que usar la tabla de beats reales e interpolar `B(n)` (con fracciones, como en `2026-12-11_2000`).
- B0-B24 vienen de `musica.json`. B25-B31 los he medido como ataques de energía en el mp3 (ffmpeg, ventanas de 25 ms).

```
const BT=[0.14,0.67,1.21,1.72,2.23,2.76,3.27,3.81,4.32,4.85,5.36,5.90,6.41,6.94,7.45,7.99,8.50,9.03,9.54,10.08,10.59,11.10,11.63,12.17,12.68,13.17,13.68,14.20,14.73,15.25,15.78,16.30];
```

| n | s | n | s | n | s | n | s |
|---|---|---|---|---|---|---|---|
| 0 | 0,14 | 8 | 4,32 | 16 | 8,50 | 24 | 12,68 |
| 1 | 0,67 | 9 | 4,85 | 17 | 9,03 | 25 | 13,17 |
| 2 | 1,21 | 10 | 5,36 | 18 | 9,54 | 26 | 13,68 |
| 3 | 1,72 | 11 | 5,90 | 19 | 10,08 | 27 | 14,20 |
| 4 | 2,23 | 12 | 6,41 | 20 | 10,59 | 28 | 14,73 |
| 5 | 2,76 | 13 | 6,94 | 21 | 11,10 | 29 | 15,25 |
| 6 | 3,27 | 14 | 7,45 | 22 | 11,63 | 30 | 15,78 |
| 7 | 3,81 | 15 | 7,99 | 23 | 12,17 | 31 | 16,30 |

**Estructura de la música:**
- compases de 4 beats, que empiezan en B0, B4, B8, B12, B16, B20, B24 y B28;
- **cada escena empieza en un comienzo de compás**;
- golpes fuertes:
  - todos los beats hasta B10;
  - después, B12, B14, B16, B18, B20, B22, B24 y B28 (14,73-14,77 s);
- **valles de energía** en 4,0-4,5 s y en 10,25 s: los aprovecho para el estado «Libre» (descanso) y para la pausa antes del remate.

---

## ESCENA 1 · Gancho · B0-B4 (0,14-2,23 s)

**Qué se ve:** el fondo negro con el brillo, y palabras gigantes en el centro, una idea por beat. Detrás, desde B2, la pantalla de bloqueo empieza a aparecer **muy desenfocada** (`blur` 40 px, opacidad 0 → 0,25): se intuye el reloj gigante, pero no se lee.

| Tiempo | Qué pasa | Texto exacto | Entrada / salida | SFX |
|---|---|---|---|---|
| **B0** (0,14 · golpe) | Dos líneas de 150 px, blancas, centradas en y≈800. **Tienen que leerse ya en el fotograma de 0,25 s.** | `Hoy no he` / `abierto` | Desde scale 1,25 y `blur` 24 → 1 / 0, en 0,28 s. | whoosh_corto 0,45 |
| **B1** (0,67 · golpe) | Sale lo anterior (scale 0,85, `blur` 16, 0,2 s, desde B1-0,1). Entra «Renna.» a 200 px en y≈860, como el wordmark, con el **punto en teal**. | `Renna.` | Desde scale 1,4 y `blur` 30 → 1 / 0, 0,32 s. El punto llega 0,08 s después con `back.out(3)`. | swoosh_entra 0,4 |
| **B2** (1,21 · golpe) | «Renna.» sube a y≈640 y baja a 120 px (0,35 s, `suave`). Debajo, en y≈880, a 96 px, sin «todo.» todavía. La pantalla de bloqueo desenfocada asoma detrás. | `Y lo he hecho` | Sube desde y+40, `blur` 16 → 0, 0,35 s. | whoosh_corto 0,4 |
| **B3** (1,72 · golpe) | **El remate del gancho:** en y≈1010, a 150 px, en **teal**. Micro-temblor de 0,15 s (x ±8, 4 repeticiones). El brillo teal del fondo sube un instante (+8 %). | `todo.` | Desde scale 1,5 y `blur` 30 → 1 / 0, 0,3 s, `back.out(2)`. | **impacto 0,7** |
| B3-B4 | Quietud de 0,5 s para leer la frase entera: «Renna. / Y lo he hecho / todo.» (junto a «Hoy no he abierto», que ya se leyó). | — | — | — |

**Cámara:** fija. Solo respira el fondo.
**Lectura sin sonido:** «Hoy no he abierto Renna. Y lo he hecho todo.» Paradoja en menos de 2 s.

---

## ESCENA 2 · 10:02 · «Ahora · Estudio» → Hecho · B4-B8 (2,23-4,32 s)

**Transición con intención (B4 - 0,1):**
- las palabras del gancho salen **hacia la cámara** (scale 1,15, `blur` 24, opacidad 0, 0,3 s, `power2.in`);
- a la vez, la pantalla de bloqueo, que estaba detrás desenfocada, **se enfoca y viene hacia delante**: `blur` 40 → 0, opacidad 0,25 → 1, scale 0,92 → 1, rotateX 8° → 3°, rotateY -6° → -3°, en 0,5 s con `latigo`;
- se pasa del texto a la pantalla sin corte.

| Tiempo | Qué pasa | Texto exacto | Entrada / salida | SFX |
|---|---|---|---|---|
| **B4** (2,23 · golpe, compás) | Pantalla de bloqueo enfocada:<br>- fecha;<br>- reloj **10:02**;<br>- **widget verde «Ahora»** con barra de progreso y los botones «Hecho / No pude», como en `bloqueo_widget_ahora_hecho.jpg`.<br>El widget entra 0,1 s después que el reloj (y +40, scale 0,94 → 1, `back.out(1.5)`). | Fecha: `Sáb 12 dic` · Reloj: `10:02`<br>Widget: ● `Ahora` `Quedan 2:57:52`<br>`Estudio · tema 4` (título, 30 px × 1,7)<br>`Biblioteca · hasta las 13:00` (gris)<br>Barra al 1 %<br>Botones: `Hecho` (píldora blanca, texto negro) · `No pude` (píldora rgba blanca al 12 %) | — | **whoosh 0,85** (en B4-0,12) |
| **B5** (2,76) | El segundero del widget hace tic: «2:57:52» → «2:57:51». El punto teal de «Ahora» late (scale 1 → 1,4 → 1). | `Quedan 2:57:51` | Cambio de cifra con rueda corta (0,12 s). | tick 0,4 |
| **B6** (3,27 · golpe) | **Primer salto de hora**: el reloj rueda de 10:02 a **12:58** (cambian los tres últimos dígitos). La barra corre en un latigazo del 1 % al 96 % (0,35 s, `latigo`, con estela: el borde derecho de la barra lleva `blur` 6 px mientras corre). El dedo entra desde abajo a la derecha (con `blur`, 0,35 s, `suave`) y se posa sobre «Hecho». | Reloj: `12:58` · Widget: `Quedan 1:52` | Salto de hora estándar (ver «Fijo»). | whoosh_corto 0,55 |
| **B7** (3,81 · golpe) | **Toque en «Hecho»:**<br>- el dedo se hunde y suelta el anillo teal;<br>- el botón hace 0,93 yoyo;<br>- **la fila de botones se convierte en una sola fila de confirmación**: check teal de 34 px (scale 0 → 1,2 → 1, `back.out(3)`) + «Hecho»;<br>- la barra se llena al 100 % y se vuelve teal;<br>- el título se queda.<br>El dedo sale (0,25 s, con `blur`). | Fila: ✓ `Hecho` | Morph de los botones a la fila, 0,3 s. | **clic 0,8** (B7) + **check 0,6** (B7 + 0,12) |

**Cámara:** deriva lenta en toda la escena (scale 1 → 1,04, rotateY -3° → 0°). En B6, golpe de escala.

---

## ESCENA 3 · 13:05 · «Libre» con la cuenta atrás · B8-B12 (4,32-6,41 s)

Es el respiro del día. La música tiene aquí sus valles (4,0-4,5 s), así que todo es más suave: los saltos llevan menos golpe de escala (1,015).

| Tiempo | Qué pasa | Texto exacto | Entrada / salida | SFX |
|---|---|---|---|---|
| **B8** (4,32 · golpe, compás) | Salto de hora de 12:58 a **13:05**. **El widget pasa de verde a negro y se encoge** (morph de altura ~430 → ~250 px en lienzo, fondo #0F5B4D → #050508). Contenido nuevo como en `bloqueo_widget_libre.jpg`.<br>El check «Hecho» de la mañana no desaparece: **se desprende del widget** como una pastilla pequeña (✓ Estudio · tema 4) y se esconde arriba a la derecha del widget con `blur`, desvaneciéndose. **La recuperamos en la escena 6.** | Reloj: `13:05`<br>Widget: ● `Libre` `Quedan 3:25:00`<br>`Libre` (título)<br>`Hasta las 16:30` (gris)<br>`Luego · Regalos` (pie, gris claro) | Salto de hora + cambio de estado (ver «Fijo»). | **whoosh_grave 0,55** |
| **B9** (4,85) | Respira. El punto teal de «Libre» late una vez. | — | — | — |
| **B10** (5,36 · golpe) | Salto de hora **13:05 → 16:28** de una vez (montaje quitó el 15:17). La cuenta atrás cae a «2:00», se pone un instante en teal (0,3 s) y vuelve al gris; el widget late con ella. La pastilla «✓ Estudio» se guarda hacia abajo. | Reloj: `16:28` · `Quedan 2:00` | Salto de hora suave. | whoosh_corto 0,55 |
| **B11** (5,90) | **Llega la notificación prioritaria** (adelantada desde B12 para que se lea ~1 s; ver escena 4). | — | — | notificacion 0,75 (B11-0,05) |

**Cámara:** muy quieta. Deriva de rotateY 0° → 3° y nada más. Aire.

---

## ESCENA 4 · 16:28 · notificación → «Ahora · Regalos» → Hecho · B12-B16 (6,41-8,50 s)

| Tiempo | Qué pasa | Texto exacto | Entrada / salida | SFX |
|---|---|---|---|---|
| **B12** (6,41 · golpe, compás) | *(Montaje: la notificación llega ya en B11-0,05; en B12 se adelanta hacia la cámara ×1,03 y la recorre el brillo.)* **La notificación prioritaria** debajo del widget Libre (y≈1265-1490), en cristal oscuro, como en `bloqueo_widget_y_notificacion.jpg`:<br>- cabecera con el icono de destellos en blanco (**SVG propio dibujado en la escena**: el kit solo trae `casa`, `calendario`, `escudo` y `cubiertos`; no existe `U.icono("chispa")`) y «Notificaciones prioritarias»;<br>- debajo, el icono de la app (cuadrado redondeado negro con el punto teal) y el texto. | Cabecera: `Notificaciones prioritarias`<br>Título: `Regalos · Calle de las Flores`<br>Texto: `Hasta las 18:00. Deja lo que estés haciendo y empieza.` | Entra desde abajo (y +80, `blur` 16 → 0, scale 0,96 → 1, 0,4 s, `back.out(1.4)`). Un brillo recorre el borde superior del cristal (0,5 s). La cámara se inclina un poco hacia ella (rotateX 3° → 5°). | **notificacion 0,75** |
| **B13** (6,94) | Salto de hora **16:28 → 16:30**. La notificación **se pliega dentro del widget**: sube, se encoge y se funde con él (0,35 s, `latigo`, `blur` 12). El widget pasa de negro a **verde «Ahora»** y crece (con barra y botones). | Reloj: `16:30`<br>Widget: ● `Ahora` `Quedan 1:29:58`<br>`Regalos`<br>`Calle de las Flores · hasta las 18:00`<br>Barra al 0 %<br>`Hecho` · `No pude` | Cambio de estado (ver «Fijo»). | swoosh_sale 0,35 + pop 0,4 (B13 + 0,15) |
| **B14** (7,45 · golpe) | Salto de hora **16:30 → 17:52**. La barra corre del 0 % al 92 % en un latigazo con estela. | Reloj: `17:52` · `Quedan 7:41` | Salto de hora estándar. | whoosh_corto 0,5 |
| **B15** (7,99) | **Segundo «Hecho», sin dedo y más rápido** (el ritmo se acelera): el botón «Hecho» se ilumina solo (pulso 1,06 yoyo), los botones se convierten en la fila ✓ «Hecho» y la barra se llena y se vuelve teal. Igual que en B8, la pastilla «✓ Regalos» se desprende y se esconde arriba a la derecha. | Fila: ✓ `Hecho` | Morph, 0,25 s. | **check 0,65** |

**Cámara:** en B12 se inclina hacia la notificación; en B13-B15, deriva de rotateY 3° → -2° y scale 1,04 → 1,07.

---

## ESCENA 5 · 20:31 · «Siguiente · Cena con amigos» · B16-B20 (8,50-10,59 s)

La noche: es justo el momento en que el espectador ve el reel (sábado, 20:00).

| Tiempo | Qué pasa | Texto exacto | Entrada / salida | SFX |
|---|---|---|---|---|
| **B16** (8,50 · golpe, compás) | **El salto más grande**: de 17:52 a **20:31**, con todos los dígitos rodando y más `blur` (24 px). En el mismo golpe, el fondo de pantalla **baja de luz** (ver «Fijo», 0,6 s). El widget pasa de verde a **negro «Siguiente»** y se encoge. | Reloj: `20:31` | Salto de hora + cambio de estado; golpe de escala más fuerte (1,035). | **whoosh 0,8** |
| **B17** (9,03) | Entra el contenido del widget: primero la cabecera y luego el título. A la izquierda del título, el icono de cubiertos (`U.icono("cubiertos")` en **blanco**). | ● `Siguiente`<br>`Cena con amigos` | Escalonado, como en «Fijo». | pop 0,4 |
| **B18** (9,54 · golpe) | Entra el pie. Es la única información nueva. Arranca un empuje de cámara lento hacia el widget (scale 1,07 → 1,12 hasta B20, `sine.inOut`). | `A las 21:30 · Café Aurora` | Sube desde y+16, `blur` 10 → 0. | riser 0,25 (desde B18, que crece hasta B20) |
| **B19** (10,08) | Quietud. El punto del widget late una vez. **Fíjate:** no hay cuenta atrás ni «Sal en»; solo lo que viene. | — | — | — |

---

## ESCENA 6 · Remate · B20-B26 (10,59-13,68 s)

**Qué se ve:**
- la cámara se aleja y por fin se ve el móvil entero, inclinado y desenfocado detrás;
- **lo hecho del día sale del móvil** en tres tarjetas de cristal oscuro, en abanico (como `langease_tipografia_cinetica.jpg`);
- encima, el remate en tipografía gigante.

**Tarjetas:**
- 820×150 px, radio 36, fondo rgba(28,28,34,.78) con `backdrop-filter` y borde de 1 px rgba(255,255,255,.12), como `notificaciones_cristal_oscuro.jpg`;
- título en Inter 600, 40 px; segunda línea en Inter 400, 28 px, #8A8F98.

| # | Icono a la izquierda | Título | Segunda línea |
|---|---|---|---|
| 1 | Check teal de 44 px | `Estudio · tema 4` | `10:00 – 13:00 · Hecho` |
| 2 | Check teal de 44 px | `Regalos · Calle de las Flores` | `16:30 – 18:00 · Hecho` |
| 3 | Punto gris de 16 px (no está hecha, es lo siguiente) | `Cena con amigos` | `21:30 · Café Aurora` |

**Posiciones finales:**
- tarjeta 1: centro en (540, 740), rotación -4°;
- tarjeta 2: centro en (540, 900), rotación 3°;
- tarjeta 3: centro en (540, 1060), rotación -2°.

| Tiempo | Qué pasa | Texto exacto | Entrada / salida | SFX |
|---|---|---|---|---|
| **B20** (10,59 · golpe, compás) | **Transición con intención.** La cámara se aleja: el móvil pasa de escala 1,7 a 0,8, baja (centro en y≈1250), se inclina (rotateX 16°, rotateY -12°) y se desenfoca (`blur` 0 → 14, opacidad → 0,45), en 0,6 s con `latigo`. A la vez:<br>- **el widget «Siguiente» se separa del móvil y se convierte en la tarjeta 3** (morph a cristal);<br>- las pastillas «✓ Estudio» y «✓ Regalos», que se escondieron en B8 y B15, **vuelven** desde arriba a la derecha y crecen hasta ser las tarjetas 1 y 2 (desfase de 0,13 s, `blur` 20 → 0, `back.out(1.3)`). | (tarjetas) | El fondo de la pantalla de bloqueo se funde con el negro del lienzo. | **whoosh_grave 0,6** + swoosh_entra 0,35 (B20 + 0,13) |
| **B21** (11,10) | Las tarjetas se asientan en el abanico (rebote de 1,04 → 1). Los dos checks teal hacen un pulso a la vez. | — | — | — |
| **B22** (11,63 · golpe) | Arriba (y≈300-440), 150 px, blanco. | `Sábado,` | Desde scale 1,25 y `blur` 24 → 1 / 0, 0,3 s. | **impacto 0,5** |
| **B23** (12,17 · golpe) | Debajo de «Sábado,» (y≈450-590), 150 px, en **teal**. En el mismo instante, los checks de las tarjetas 1 y 2 hacen un destello (brillo blanco 0,2 s). | `hecho.` | Desde scale 1,4 y `blur` 30 → 1 / 0, `back.out(2)`, 0,32 s. | **check 0,55** |
| **B24** (12,68 · golpe, compás) | Bajo el abanico (y≈1210-1300), 84 px, Inter Display 600, #F5F5F5. La tarjeta 3 (la cena) sube un poco y se ilumina (borde a rgba(255,255,255,.22)): es lo que toca ahora. | `Ahora, a cenar.` | Sube desde y+30, `blur` 14 → 0, 0,4 s. | pop 0,45 |
| B24-B26 | Respira: las tarjetas flotan (y -20, rotación × 0,5, `sine.inOut`). Nada nuevo entra. | — | — | — |
| **B26 - 0,2** | Sale todo hacia arriba con `blur` 16 (0,3 s, `power2.in`), con un desfase de 0,04 s entre elementos. **Se queda el check teal de la tarjeta 2**, que pasa a la escena 7. | — | — | **whoosh 0,8** |

**Alternativa de remate (si el revisor la prefiere):** `Sábado, hecho.` / `Sal tranquilo.`. He elegido «Ahora, a cenar.» por tres motivos:
- remata la tarjeta de la cena que se ve en pantalla;
- es neutra en género;
- no repite la palabra «Sal», que el público puede asociar con el «Sal en» del 12-09.

---

## ESCENA 7 · Cierre de marca (oscuro, textos fijos de `modelo-pro`) · B26-B31 (13,68-16,60 s)

**Textos exactos (no se cambian):** `Renna.` · `Reordena tu vida.` · `Ya en el App Store` · `3 días gratis · para iPhone`.

**Estilo oscuro (como `modelo` y el 12-11):**
- wordmark #F5F5F5 de 200 px en y=780;
- lema de 64 px en y=1010;
- píldora #F5F5F5 con el texto negro en y=1140;
- «3 días gratis · para iPhone» en #9A9A9A, y=1255.

| Tiempo | Qué pasa | SFX |
|---|---|---|
| **B26** (13,68) | El **check teal** que se quedó se encoge hasta ser un punto de 34 px y vuela con `latigo` (0,55 s) hasta el sitio del punto de «Renna.» (cálculo con `getBoundingClientRect`, como en `modelo-pro`). | (lo cubre el whoosh de B26 - 0,2) + swoosh_sale 0,4 (B26) |
| **B26,5** (13,94) | «Renna» entra letra a letra (stagger de 0,06 s, `blur` 18 → 0, y+60) y el punto aterriza en su sitio. | **brillo 0,6** |
| **B27** (14,20) | `Reordena tu vida.` (`blur` y subida, 0,5 s). | — |
| **B28** (14,73 · golpe) | Píldora `Ya en el App Store` (scale 0,85 → 1, `back.out(2)`). | pop 0,55 |
| **B29** (15,25) | `3 días gratis · para iPhone`, fundido. | — |
| **B31** (16,30) | Último latido suave del punto teal (scale 1 → 1,2 → 1), en el último golpe de la frase musical. | — |
| **16,60** | Fin (`window.DUR = 16.60`), mientras la música se apaga. | — |

---

## Lista de efectos de sonido (`window.SFX`, definitiva tras montaje y sonido)

Cada efecto se adelanta lo que tarda su .wav en llegar al pico (whoosh +0,24 s, whoosh_corto +0,14, whoosh_grave +0,44, swoosh_entra +0,35, riser +1,48, check +0,10, notificacion +0,14, brillo +0,19), para que el pico caiga en el instante más rápido del movimiento. La columna «Pico» es cuándo se oye, medida en el mp4 de prueba.

| Arranca | Pico | Efecto | Vol. | Qué pasa en la escena |
|---|---|---|---|---|
| B0-0,10 | 0,18 | whoosh_corto | 0,45 | entra «Hoy no he / abierto» |
| B1-0,30 | 0,70 | swoosh_entra | 0,40 | entra «Renna.» |
| B2-0,06 | 1,29 | whoosh_corto | 0,40 | «Renna.» sube, entra «Y lo he hecho» |
| B3 | 1,72 | **impacto** | 0,70 | «todo.» en teal |
| B4-0,12 | 2,34 | **whoosh** | 0,85 | el texto sale y la pantalla de bloqueo se enfoca |
| B5 | 2,76 | tick | 0,80 | 2:57:52 → 2:57:51 |
| B6 | 3,41 | whoosh_corto | 0,60 | salto 10:02 → 12:58, barra y dedo |
| B7-0,02 | 3,79 | **clic** | 0,90 | el dedo pulsa «Hecho» |
| B7+0,08 | 3,98 | **check** | 0,60 | aparece el check |
| B8-0,15 | 4,52 | whoosh_grave | 0,55 | salto 12:58 → 13:05 + morph a «Libre» + sale la pastilla |
| B10 | 5,50 | whoosh_corto | 0,55 | salto 13:05 → 16:28, «2:00» en teal |
| B11-0,05 | 5,98 | **notificacion** | 0,75 | llega la notificación prioritaria |
| B13+0,10 | 7,05 | swoosh_sale | 0,50 | salto a 16:30: la notificación se pliega y el widget pasa a verde |
| B14 | 7,59 | whoosh_corto | 0,60 | salto 16:30 → 17:52 + barra |
| B15-0,04 | 8,04 | **check** | 0,65 | segundo «Hecho» |
| B16-0,08 | 8,65 | **whoosh** | 0,80 | salto 17:52 → 20:31 + morph a «Siguiente» |
| B17 | 9,03 | pop | 0,40 | entra «A las 21:30 · Café Aurora» |
| B20-1,45 | 10,59 | riser | 0,35 | tensión que acaba en el latigazo de B20 |
| B18-0,20 | 9,69 | swoosh_entra | 0,32 | vuelve la pastilla «✓ Estudio» |
| B20-0,14 | 10,65 | whoosh_grave | 0,60 | la cámara se aleja |
| B20+0,10 | 10,86 | swoosh_entra | 0,35 | las pastillas crecen hasta ser tarjetas |
| B22 | 11,63 | **impacto** | 0,65 | «Sábado,» |
| B23-0,03 | 12,23 | **check** | 0,55 | «hecho.» + destello de los checks |
| B24 | 12,68 | pop | 0,55 | «Ahora, a cenar.» |
| B26-0,12 | 13,80 | **whoosh** | 0,80 | sale todo y el check arranca hacia «Renna.» |
| B26+0,40 | 14,26 | **brillo** | 0,60 | el punto aterriza en «Renna.» |
| B28 | 14,73 | pop | 0,70 | píldora «Ya en el App Store» |

- Fuera respecto al primer guion: el whoosh_corto de B11 (ya no hay salto), el pop de B13+0,25 (el swoosh_sale ya marca el cambio y se saturaba) y el swoosh_sale de B26 (su pico coincidía con el whoosh de salida: un solo whoosh cubre la salida y el vuelo del punto).
- Aire: B9, B12, B19, B21, B25, B27 y B29-B31.

---|---|---|
| B0 (0,14) | whoosh_corto | 0,45 |
| B1 (0,67) | swoosh_entra | 0,40 |
| B2 (1,21) | whoosh_corto | 0,40 |
| B3 (1,72) | **impacto** | 0,70 |
| B4 - 0,12 (2,11) | **whoosh** | 0,85 |
| B5 (2,76) | tick | 0,40 |
| B6 (3,27) | whoosh_corto | 0,55 |
| B7 (3,81) | **clic** | 0,80 |
| B7 + 0,12 (3,93) | **check** | 0,60 |
| B8 (4,32) | whoosh_grave | 0,55 |
| B10 (5,36) | whoosh_corto | 0,40 |
| B11 (5,90) | whoosh_corto | 0,40 |
| B12 (6,41) | **notificacion** | 0,75 |
| B13 (6,94) | swoosh_sale | 0,35 |
| B13 + 0,15 (7,09) | pop | 0,40 |
| B14 (7,45) | whoosh_corto | 0,50 |
| B15 (7,99) | **check** | 0,65 |
| B16 (8,50) | **whoosh** | 0,80 |
| B17 (9,03) | pop | 0,40 |
| B18 (9,54) | riser (crece hasta B20) | 0,25 |
| B20 (10,59) | whoosh_grave | 0,60 |
| B20 + 0,13 (10,72) | swoosh_entra | 0,35 |
| B22 (11,63) | **impacto** | 0,50 |
| B23 (12,17) | **check** | 0,55 |
| B24 (12,68) | pop | 0,45 |
| B26 - 0,2 (13,48) | whoosh | 0,80 |
| B26 (13,68) | swoosh_sale | 0,40 |
| B26,5 (13,94) | **brillo** | 0,60 |
| B28 (14,73) | pop | 0,55 |

- Nunca hay más de 2 efectos por segundo. Los pares clic + check, swoosh_sale + pop y whoosh_grave + swoosh_entra van separados por 0,12-0,15 s.
- B9, B19, B21, B25, B27 y B29-B31: sin efectos (aire).
- Todos los efectos suenan en el mismo fotograma que su animación.

---

## Comprobaciones para edición y encargado
1. En el fotograma de 0,25 s ya se lee «Hoy no he / abierto». En el de 0,75 s, «Renna.». En el de 1,9 s, la frase entera, con «todo.» en teal.
2. Antes de B4 la pantalla de bloqueo **no se lee** (solo una sombra desenfocada al 25 %).
3. Las horas del reloj y los «Quedan» cuadran con la tabla de coherencia. No hay ni un «Sal en», ni isla con actividad, ni un mapa.
4. Fecha, reloj, widget y notificación caen en y=250-1500, y el texto del widget entre x≈176 y x≈904. Ojo con la fila de botones del widget verde (por encima de y≈1420) y con la notificación (por encima de y≈1490).
5. Cada salto de hora cae exactamente en su beat (B6, B8, B10, B13, B14 y B16; el de B11 se quitó en montaje) y lleva `blur` de rueda. Ningún dígito cambia sin animación.
6. Los cambios de estado del widget son morphs, nunca cortes. Los «Hecho» dejan una pastilla que vuelve en B20 (la transición con intención del vídeo).
7. Un solo acento (teal). Ningún icono en naranja, amarillo ni morado. El cubierto, en blanco.
8. El final cae en 16,60 s, con la música apagándose después de B31. Ni pantalla negra muda ni corte a mitad de frase.
