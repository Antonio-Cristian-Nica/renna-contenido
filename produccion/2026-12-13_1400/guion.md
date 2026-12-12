---
fecha: 2026-12-13
hora: 14:00
formato: 5 · 3 cosas que Renna hace y no sabías (contador grande 1/3, 2/3, 3/3 + marcador final «_/3»)
funcion: Bloques fijos con candado, Horario que se repite cada semana e imprevisto contado por voz («Hablar» → «0 importantes borrados»)
musica: langease.mp3
inicio_musica: 16.51
texto: ¿Cuántas de estas 3 sabías? Ve contando. 1/3 Con candado, no se mueve. 2/3 Lo pones una vez. Se repite cada semana. 3/3 Cuéntale el imprevisto en voz alta. 0 importantes borrados. ¿Cuántas sabías? _/3 Dímelo en comentarios.
descripcion: Sin trampas: ¿cuántas de estas 3 sabías? La del imprevisto por voz casi nadie la conoce. Dímelo en comentarios con un número del 0 al 3.
---

# Guion · «¿Cuántas de estas 3 sabías?» · domingo 2026-12-13 14:00

**Idea:** la ELEGIDA de `idea.md`. Gancho: el n.º 1 de `notas.md` (reto), confirmado por el revisor.

**Revisión 12-12 (revisor):** se quitan interacciones que no se pueden comprobar en las capturas (arrastrar bloques con el dedo, pantalla «Tu horario» inventada, «hasta junio») y se respetan los amarillos nativos del asistente. Ver «Revisor» en `notas.md`.

**Mensaje único (se entiende sin sonido):** hay 3 cosas que tu agenda puede hacer y probablemente no sabías. Ve contando y dime cuántas.

**Mejora del día aplicada:**
- reto con el texto **entero y legible en el fotograma 0**, sin entrada;
- recompensa al final: el marcador «_/3» aguanta en el silencio real de la música;
- 14,70 s.

**Estructura:**

| Bloque | Beats | Segundos |
|---|---|---|
| Gancho | B0-B3 | 0-1,53 |
| 1/3 · candado | B3-B7 | 1,53-3,55 |
| 2/3 · Horario | B7-B11 | 3,55-5,57 |
| 3/3 · imprevisto por voz | B11-B19 | 5,57-9,64 |
| Marcador | B19-B22,33 | 9,64-11,36 |
| Marca | 11,36-14,70 | |

La 3/3 dura el doble que las otras: es «la que casi nadie conoce» y lleva la recompensa.

---

## Fijo para todo el vídeo

**Lienzo:** 1080×1920.

**Fondo claro, como `modelo-pro`:**
- #F3F5FA con tres manchas `blur(120px)`: teal #BDEBE5 arriba a la izquierda, lavanda #D8D2FF a la derecha y azul #BCD3FF abajo;
- las manchas respiran todo el vídeo (deriva de 140-200 px, `sine.inOut`);
- en el marcador (B19-B22,33), la lavanda sube un pelo (#CFC7FF) y vuelve en la marca.

**Paleta:**
- texto #0B0B0B; gris #9AA0AE para lo secundario y para el «/3» del contador;
- **acento ÚNICO: morado #AC58E2**, solo en:
  - el «3» del gancho;
  - la cifra del contador (1, 2, 3 y «_»);
  - la palabra clave de cada titular;
  - el anillo que suelta el candado (efecto superpuesto, no parte de la app);
  - el check y el «0» de la píldora grande «0 importantes borrados» (fuera del móvil);
- interfaz oscura como la app: pantalla #000 / hoja #151515, texto #F5F5F5, gris #8A8F98;
- **bloques de la vista día** con los tonos apagados de `dia_bloques.jpg`:
  - azul petróleo #1B2A36 con filo #4A8FC0;
  - marrón #3A2A1C con filo #C98A3E;
  - verde oliva #2A3320 con filo #7FA65A;
  - (son los de la app y van muy oscuros; no cuentan como acento);
- **dentro del asistente se respetan los colores nativos de la app** (decisión del revisor): rayo, checks y línea de resumen en el amarillo de la app #F2C230; etiquetas `Movido` en azul y `Nuevo` en amarillo, como en `imprevisto_4`/`_5`. Igual que los tonos de los bloques, son interfaz real y **no cuentan como acento**: viven solo dentro de la hoja oscura, son pequeños y salen ≈2,5 s. **No se pintan en gris**: en la app, el check gris significa «pendiente» (`imprevisto_3`, «Moviendo bloques»), y unos checks grises contarían lo contrario.
- El punto de la marca, en el teal de marca #24B6A9 (cierre fijo).

**Tipografía:**
- Inter Display 600, números tabulares;
- gancho: «3» a 560 px y frases a 110-150 px (`letter-spacing` -5 px);
- contador: 200 px;
- titulares: 72 px, 2 líneas como mucho, centrados en x=500, ancho máximo 880 px;
- dentro del móvil, Inter como la app.

**Contador persistente (el hilo del vídeo):**
- de B3 a B19, arriba, centrado en x=500, entre y≈270 y y≈450;
- cifra en morado y «/3» en gris;
- cuando cambia, la cifra **rueda en vertical**: la vieja sale hacia arriba (y -60 %, blur 18, opacidad 0) y la nueva entra desde abajo (blur 18 → 0), en 0,3 s con `latigo`, y un pop de escala de 1,12 → 1 (`back.out(2.5)`);
- el «/3» no se mueve.

**Disposición de cada cosa:**
- contador, y 270-450;
- titular, y 490-650;
- móvil: `U.movil("movil")` a escala ≈1,15, centrado en x=540, con el borde superior de la pantalla en y≈720; se sale por abajo del cuadro;
- lo importante de la pantalla, entre y=760 y y=1480.

**Movimiento:**
- curvas `suave` (0.22,1,0.36,1) y `latigo` (0.7,0,0.2,1);
- todo lo rápido, con `blur` de 14-30 px;
- lo de atrás, desenfocado;
- 2,5D solo con CSS (`perspective` 2400 px, rotateX/Y ≤ 12°); **nada de 3D**.

**Transiciones entre cosas** (siempre en B(k) − 0,12):
- el móvil y el titular salen en latigazo hacia la izquierda (x -1300, blur 28, 0,35 s, `latigo`);
- el nuevo móvil entra desde la derecha (x +1300 → 0, blur 24 → 0, rotateY -14° → -6°, 0,5 s, `latigo`);
- el contador se queda y rueda su cifra en B(k).

**El dedo:**
- círculo blanco al 85 %, de 74 px, con sombra suave (como en el 12-11 y el 12-12);
- al tocar se hunde (scale 0,85) y suelta un anillo que se expande y se desvanece (0,45 s).

**Datos (todos inventados), lunes 14 de diciembre:**

| Momento | Bloques |
|---|---|
| Día (1/3), antes | 🔒 Clase · Química 09:00-11:00 · Estudio · tema 4 11:30-13:30 · Comida 14:00-15:00 · 🔒 Gimnasio 18:00-19:00 |
| Tras reordenar (1/3) | Comida 13:00-14:00 · Estudio · tema 4 15:30-17:30 · los dos fijos, intactos |
| Horario (2/3) | `Clase` L-V: franja azul en las filas del 7, 14, 21 y 28 de diciembre de 2026 |
| Imprevisto (3/3) | «Me ha salido una tutoría a las 17:00» → Tutoría 17:00-18:00 (Nuevo); Estudio · tema 4 15:00-17:00 (Movido, «Antes 15:30-17:30»); 🔒 Gimnasio 18:00-19:00, sin tocar |

- Resumen del asistente: `1 nuevo · 1 movido · 0 importantes borrados`.
- Barra de estado: `13:52` en la 1/3 y la 2/3, y `16:07` en la 3/3.
- Ningún nombre, sitio ni dato real.

---

## Música y tiempos

**Pista:** `langease.mp3`, desde **16,51 s** (beat 32 de `musica.json`), con `inicio_musica: 16.51`.
- No es la de ayer a las 14:00 (gta) ni a las 20:00 (apple_music_concept). La última vez que sonó fue el 12-10 14:00.
- Es de la familia producto y es la que propone `idea.md`.

**Por qué 16,51** (RMS medido en el mp3 con ventanas de 50 ms):
- El gancho no necesita entrada: ya está en pantalla en t=0. El **primer golpe fuerte** (17,02) cae en **t=0,51 (B1)**: ahí entra «Ve contando.» y late el «3».
- La pista tiene un **silencio real de 27,20 a 27,83** (RMS 0,04-0,12) → **t=10,69-11,32**. Cae encima del marcador «¿Cuántas sabías? _/3»: es la pausa del quiz.
- El **golpe que rompe el silencio** (27,87, RMS 0,49) cae en **t=11,36** (= B22,33): ahí salta la marca.
- Después:
  - la frase final suena hasta 29,38 (t=12,87);
  - quedan cuatro remates sueltos (29,67 / 30,17 / 30,68 / 31,05 → t=13,16 / 13,66 / 14,17 / 14,54);
  - la canción se apaga en 31,20.
- **El vídeo acaba ahí: `window.DUR = 14.70`** (pista 31,21), en el final real de la canción. Ni corte a mitad de frase ni negro mudo.
- Pico de energía máximo del tramo: 24,75 (RMS 1,00) → **t=8,24**, pegado a **B16 (8,13)**. Ahí cae la recompensa de la 3/3, «0 importantes borrados».
- Valle de 23,75-24,25 (t=7,24-7,74): es el «Un segundo…» de la 3/3, la tensión justo antes del pico.

**Beats relativos al vídeo** (beat de `musica.json` − 16,51):

| n | s | n | s | n | s | n | s |
|---|---|---|---|---|---|---|---|
| 0 | 0,00 | 8 | 4,06 | 16 | 8,13 | 24 | 12,19 |
| 1 | 0,51 | 9 | 4,57 | 17 | 8,64 | 25 | 12,70 |
| 2 | 1,02 | 10 | 5,04 | 18 | 9,15 | 26 | 13,19 |
| 3 | 1,53 | 11 | 5,57 | 19 | 9,64 | 27 | 13,68 |
| 4 | 2,04 | 12 | 6,08 | 20 | 10,12 | 28 | 14,19 |
| 5 | 2,55 | 13 | 6,59 | 21 | 10,66 | 29 | 14,58 |
| 6 | 3,04 | 14 | 7,10 | 22 | 11,19 | | |
| 7 | 3,55 | 15 | 7,62 | 23 | 11,70 | | |

```
const BT=[0.00,0.51,1.02,1.53,2.04,2.55,3.04,3.55,4.06,4.57,5.04,5.57,6.08,6.59,7.10,7.62,8.13,8.64,9.15,9.64,10.12,10.66,11.19,11.70,12.19,12.70,13.19,13.68,14.19,14.58];
const B=(n)=>{const i=Math.floor(n),f=n-i;return i>=BT.length-1?BT[BT.length-1]:+(BT[i]+f*(BT[i+1]-BT[i])).toFixed(3);};
```

- **Ojo:** B21 (10,66) y B22 (11,19) caen **dentro del silencio**. No se anima nada fuerte en ellos.
- El golpe de vuelta es **B22,33 = 11,36**.
- **Golpes fuertes (relativos):**
  - B1 0,51;
  - B20 10,12 y 10,52;
  - 11,36-11,40 (la vuelta tras el silencio) y 11,80;
  - B26 13,19 · B27 13,68 · B28 14,19 (remates finales, suaves).
- **Energía:** regular y alta de 0 a 6,7; valle en 7,24-7,74; pico en 8,24; regular hasta 10,6; **silencio en 10,69-11,32**; vuelve en 11,36; la frase acaba en 12,87; remates sueltos hasta 14,54; apagada en 14,69.

---

## ESCENA 1 · Gancho · B0-B3 (0,00-1,53 s)

**Qué se ve:** fondo claro, mucho aire, y el reto en tres pisos. El «3» es enorme y morado: es lo primero que ve el ojo.

| Tiempo | Qué pasa | Texto exacto | Entrada / salida | Efecto |
|---|---|---|---|---|
| **t=0 (fotograma 0)** | **El gancho ya está ENTERO, a opacidad 1 y blur 0.** Solo respira: scale 1,05 → 1 entre 0 y B1, con `suave`. Tres pisos centrados en x=500:<br>- y≈330-450: «¿Cuántas de estas», 110 px, #0B0B0B;<br>- y≈470-1010: **«3»**, 560 px, **morado #AC58E2**, con sombra suave `0 40px 90px rgba(172,88,226,.18)`;<br>- y≈1030-1180: «sabías?», 150 px, #0B0B0B. | `¿Cuántas de estas` / `3` / `sabías?` | Sin entrada. | — |
| **B1** (0,51 · golpe) | El «3» late (scale 1 → 1,08 → 1, 0,3 s, `back.out(2)`). Debajo, en y≈1250, aparece «Ve contando.», en gris #5E6472, 56 px, Inter Display 500. | `Ve contando.` | Sube desde y+30 con blur 12 → 0, 0,3 s. | **impacto 0,45** |
| B1 → B3 | Empuje de cámara mínimo (scale 1 → 1,02). | — | — | — |

**Lectura sin sonido:** «¿Cuántas de estas 3 sabías? Ve contando.»

---

## ESCENA 2 · 1/3 · El candado · B3-B7 (1,53-3,55 s)

**Transición con intención (B3 − 0,12):**
- «¿Cuántas de estas», «sabías?» y «Ve contando.» salen hacia arriba (y -300, blur 24, opacidad 0, 0,3 s, `power2.in`, desfase de 0,03 s entre ellos);
- **el «3» no sale: viaja y se encoge** (0,4 s, `latigo`, blur 12 en tránsito) hasta ser el «/3» del contador arriba (200 px, y≈270-450). En el camino pasa de morado a gris #9AA0AE;
- **en B3**, a su izquierda, cae rodando la cifra «1» en morado: el contador lee **«1/3»**.

| Tiempo | Qué pasa | Texto exacto | Entrada / salida | Efecto |
|---|---|---|---|---|
| **B3 − 0,12** (1,41) | La transición de arriba. | — | — | **whoosh 0,8** |
| **B3** (1,53) | El contador aterriza en «1/3». Titular en y≈490-650 («no se mueve.» en morado). El móvil entra desde abajo (y +1100 → 0, rotateX 14° → 4°, rotateY -6°, blur 24 → 0, 0,5 s, `latigo`), con la **vista día** de `dia_bloques.jpg`. | Contador: `1/3`<br>Titular: `Con candado,` / `no se mueve.` | Titular: subida desde y+30, blur 16 → 0, 0,35 s, desde B3 + 0,08. | pop_agudo 0,5 |
| **B4** (2,04) | **El día se reordena solo** (sin dedo: la app no enseña arrastrar bloques, así que no se inventa). Los bloques sin candado se levantan un pelo (scale 1,03, sombra) y se recolocan: «Estudio · tema 4» baja de 11:30 a 15:30 y «Comida» sube de 14:00 a 13:00 (0,4 s, `latigo`, blur 8 en tránsito). Los dos bloques con candado **no se mueven ni un píxel**. | Estudio, a `15:30–17:30`; Comida, a `13:00–14:00` | Las horas del bloque cambian con un fundido cruzado de 0,15 s. | swoosh_entra 0,4 |
| **B5** (2,55) | Los dos candados («Clase · Química» y «Gimnasio») laten a la vez y sueltan su **anillo morado** (scale 1 → 2,2, opacidad 0,9 → 0, 0,45 s). | — | — | pop 0,4 |
| B6 → B7 | Empuje lento de cámara hacia «Clase · Química» (scale 1,15 → 1,2, rotateY -6° → -2°). | — | — | — |

**Pantalla recreada** (estética de `dia_bloques.jpg`, datos inventados):
- barra de estado `13:52`;
- hoja oscura con asa;
- cabecera `Lunes, 14 de diciembre`, con las flechas ‹ › y el botón «+» blanco;
- subtítulo gris `Toca un hueco para añadir · un bloque para verlo`;
- rejilla de 09:00 a 19:00 (≈68 px por hora en el lienzo; 09:00 en y≈800 y 19:00 en y≈1480);
- bloques: `🔒 Clase · Química` 09:00–11:00 (azul) · `Estudio · tema 4` 11:30–13:30 (azul) · `Comida` 14:00–15:00 (marrón) · `🔒 Gimnasio` 18:00–19:00 (verde);
- el candado es `U.icono("candado", "#F5F5F5", 22)` delante del nombre, como en la captura (allí lo llevan «Trabajo» y «Peluquería»; y en `imprevisto_4` «la peluquería… sigue intacta»: lo del candado se protege al reordenar).
- **No se enseña cómo se pone el candado** (no hay captura de ese control): solo el efecto.
- **Nada borroso inventado:** se quitan los bloques difuminados de la captura.

**Lectura sin sonido:** lo que lleva candado no se mueve aunque se reordene el resto del día.

---

## ESCENA 3 · 2/3 · El Horario que se repite · B7-B11 (3,55-5,57 s)

| Tiempo | Qué pasa | Texto exacto | Entrada / salida | Efecto |
|---|---|---|---|---|
| **B7 − 0,12** (3,43) | El móvil y el titular salen en latigazo a la izquierda (ver «Fijo»). | — | — | whoosh_corto 0,6 |
| **B7** (3,55) | El contador rueda **1 → 2**. Titular nuevo («cada semana» en morado). Entra desde la derecha la **tarjeta del Calendario**, recreada de `calendario_mes.jpg` (pantalla real, no una inventada):<br>- 860×900 px, radio 44, #151515, centrada en x=540, entre y≈700 y y≈1460;<br>- sombra `0 60px 120px rgba(40,50,90,.28)`;<br>- inclinación rotateY -6°, rotateX 4°. | Contador: `2/3`<br>Titular: `Lo pones una vez.` / `Se repite cada semana.` | Tarjeta: x +1300 → 0, blur 24 → 0, 0,5 s, `latigo`. Titular: subida con blur, desde B7 + 0,08. | pop_agudo 0,5 |
| **B8** (4,06) | **Toque en el chip «⟳ Horario»** (arriba a la derecha, como en la captura). El dedo pulsa, el chip se invierte (fondo #F5F5F5 y texto negro) y su icono ⟳ gira 360° en 0,4 s. | Chip: `⟳ Horario` | Dedo: entra con blur, 0,25 s, y sale con blur en B9. | clic 0,6 |
| **B9** (4,57) | **La semana se repite en el mes.** Semana a semana (filas del 7, 14, 21 y 28; desfase 0,08 s por fila), detrás de las columnas L-V aparece una **franja azul** del tono de los bloques (rgba(74,143,192,.22), radio 18) con un punto azul #4A8FC0 de 12 px bajo cada día. Es la misma franja en cada fila: se lee «cada semana, igual» sin leer nada. Abajo, la leyenda pasa de `• Comida` a `• Clase` (punto azul). | Leyenda: `• Clase` | Cada franja crece de izquierda a derecha (scaleX 0 → 1, 0,3 s, `suave`); los puntos, pop `back.out(3)`. | whoosh_corto 0,45 (B9) + pop 0,4 (B9 + 0,2) |
| **B10** (5,04) | Empuje lento de cámara (scale 1 → 1,04) hacia la rejilla. | — | — | — |

**Contenido de la tarjeta** (estética y estructura de `calendario_mes.jpg`, datos inventados):
- arriba, `Calendario` en gris y los chips `◷ Ritual 19:00` (al 45 % de opacidad, para no robar foco) y `⟳ Horario` (píldora #2A2A2E, texto #F5F5F5, 26 px);
- título `Diciembre` / `2026` (Inter 700, 2 líneas) con ‹ ›;
- segmento `Todo` · `Fechas clave`;
- rejilla `L M X J V S D` con el mes real de diciembre de 2026 (el 1 cae en martes; 30 gris delante; 1-3 de enero en gris al final); números ≥ 30 px en el lienzo;
- leyenda abajo: `• Comida` (que pasa a `• Clase` en B9).
- **No se inventan controles ni pantallas**: no hay captura de lo que abre el chip «Horario», así que no se enseña su editor; solo el chip real y el resultado en el mes. **Nada de «hasta junio»** ni de fechas límite.

**Prudencia:** «se repite cada semana» se apoya en el icono ⟳ del chip y en que la app usa ese mismo patrón («Se repite cada semana» en `enfoque_horario.jpg`). Pendiente pedir al dueño una captura de Horario (ya apuntado en aprendizajes del 12-12).

**Lectura sin sonido:** lo apuntas una vez y aparece solo en todas las semanas siguientes.

---

## ESCENA 4 · 3/3 · El imprevisto contado por voz · B11-B19 (5,57-9,64 s)

| Tiempo | Qué pasa | Texto exacto | Entrada / salida | Efecto |
|---|---|---|---|---|
| **B11 − 0,12** (5,45) | La tarjeta, las copias y el titular salen en latigazo a la izquierda. | — | — | **whoosh 0,75** |
| **B11** (5,57) | El contador rueda **2 → 3**. Titular nuevo («en voz alta.» en morado). Entra el móvil desde la derecha con la **hoja del asistente** de `imprevisto_1_que_ha_pasado.jpg`. | Contador: `3/3`<br>Titular: `Cuéntale el imprevisto` / `en voz alta.` | Ver «Fijo». | pop_agudo 0,5 |
| **B11,5** (5,83) | **Pegatina** en diagonal sobre la esquina superior derecha del contador (x≈640-930, y≈255-320, rotación 5°): píldora #0B0B0B con texto blanco, 30 px. | `la que casi nadie sabe` | Pop de escala 0 → 1,1 → 1 con `back.out(3)`, 0,3 s. | pop 0,35 |
| **B12** (6,08) | **Toque en «Hablar».** El dedo pulsa el segmento (real, `imprevisto_1`): la píldora blanca se desliza de «Escribir» a «Hablar» (0,25 s, `suave`). Dentro de la **misma caja de texto** de la captura aparece una **onda de voz** discreta, 24 barras finas grises #8A8F98 que suben y bajan. Sin botones nuevos ni micrófono gigante: no hay captura del modo voz, así que se insinúa, no se diseña. | Segmento: `Escribir` · **`Hablar`** | — | clic 0,6 |
| **B13** (6,59) | **Habla.** La onda se mueve y, debajo, la transcripción aparece palabra a palabra (de B13 a B14,8; una palabra cada ≈0,14 s, cada una con blur 8 → 0). | `Me ha salido una tutoría a las 17:00` | Texto blanco, Inter 500, ≥ 28 px en el lienzo. | tecleo 0,3 |
| **B15** (7,62) | **«Un segundo…»** (valle de la música, tensión). La hoja pasa con un fundido cruzado y blur de 0,2 s a la pantalla de `imprevisto_3_un_segundo.jpg`. Tres checks en el **amarillo nativo** de la app, escalonados 0,12 s: `Leyendo tu agenda`, `Protegiendo lo importante`, `Moviendo bloques`. | `Un segundo…` | — | tick 0,35 |
| **B16** (8,13 · pico de la pista) | **La recompensa.**<br>- La hoja pasa a «Así quedaría hoy» (estética de `imprevisto_4` y `_5`), con la lista «Después» (ver abajo).<br>- **De la línea de resumen sale disparada una píldora grande** hacia la cámara: fondo #FFFFFF, radio 48, sombra `0 40px 90px rgba(172,88,226,.25)`, check morado de 52 px a la izquierda y texto #0B0B0B de 64 px con el «0» en morado. Queda centrada en x=500, y≈1150-1290.<br>- El móvil se desenfoca detrás (blur 4, scale −0,03): profundidad de campo. | Píldora: `✓ 0 importantes borrados` | Píldora: desde la línea de resumen (scale 0,4, blur 20) → scale 1, blur 0, 0,4 s, `back.out(1.6)`. El check se dibuja (stroke-dashoffset) 0,1 s después. | **impacto 0,6** (B16) + **check 0,55** (B16 + 0,1) |
| **B17** (8,64) | **Guiño a la 1/3:** en la lista del móvil (desenfocado, pero se reconoce), la fila `🔒 Gimnasio` suelta un anillo morado, igual que en la 1/3: lo fijo sigue fijo. | — | — | tick 0,35 |
| B17 → B19 | Respiración: la píldora flota (y −12, `sine.inOut`) y la cámara empuja lento hacia ella (scale 1 → 1,04). | — | — | — |

**Hoja «¿Qué ha pasado?»** (de `imprevisto_1`, datos inventados):
- barra de estado `16:07`;
- cabecera: rayo **amarillo nativo** y `Asistente de imprevistos`, más `Cerrar`;
- título `¿Qué ha pasado?`;
- subtítulo gris `Cuéntamelo como te salga. Reorganizo el resto sin borrar nada importante.`;
- segmento `Escribir` · `Hablar`;
- caja de texto;
- botón `Reorganizar`.
- **Se quitan** las sugerencias y el pie «te quedan … imprevistos», para dejar aire.

**Hoja «Así quedaría hoy»** (de `imprevisto_4` y `_5`):
- `Propuesta · hoy` (gris) y título `Así quedaría hoy`;
- línea de resumen en el **amarillo nativo**, entera: `1 nuevo · 1 movido · 0 importantes borrados` (de ahí sale la píldora grande, que fuera del móvil ya es blanca con check morado);
- segmento `Antes` · **`Después`**;
- filas:
  - `15:00 / 17:00` · `Estudio · tema 4` · tachado `Antes 15:30–17:30` · etiqueta `Movido` (azul nativo);
  - `17:00 / 18:00` · `Tutoría` · etiqueta `Nuevo` (amarillo nativo);
  - `18:00 / 19:00` · `🔒 Gimnasio` (sin etiqueta: no se toca);
- botón `Aplicar cambios`.
- **Se quita el párrafo largo de explicación**: no se leería.

**Lectura sin sonido:** le dices el imprevisto en voz alta y te rehace el día sin borrar nada importante.

---

## ESCENA 5 · El marcador · B19-B22,33 (9,64-11,36 s)

**Transición con intención (B19 − 0,12):**
- el móvil y el titular caen hacia atrás y desaparecen (scale 0,8, y +200, blur 20, opacidad 0, 0,35 s, `power3.in`);
- la píldora «0 importantes borrados» sale hacia arriba con blur;
- la pegatina sale con ella;
- **el contador «3/3» baja al centro y crece** (0,45 s, `latigo`) hasta el marcador gigante.

| Tiempo | Qué pasa | Texto exacto | Entrada / salida | Efecto |
|---|---|---|---|---|
| **B19 − 0,12** (9,52) | La transición de arriba. | — | — | **whoosh 0,8** |
| **B19** (9,64) | Arriba (y≈420-740), en 2 líneas, 150 px, #0B0B0B: la pregunta. El contador aterriza en el centro, a 380 px (y≈800-1180). **El «3» de la izquierda rueda y se convierte en «_»**, un guion bajo morado y grueso (16 px de alto, 170 px de ancho), y el «/3» se queda en gris. La lavanda del fondo sube a #CFC7FF. | `¿Cuántas` / `sabías?`<br>Marcador: `_/3` | Pregunta: desde scale 1,3 y blur 28 → 1 / 0, 0,32 s. | **impacto 0,55** |
| **B20** (10,12 · golpe) | Debajo (y≈1290), en gris #5E6472, 56 px. Al lado, un bocadillo de comentario dibujado en línea gris (SVG propio, 48 px). | `Dímelo en comentarios.` | Sube desde y+30 con blur 12 → 0, 0,3 s. | pop 0,45 |
| **10,40 → 11,32** | **La pausa del quiz.** La música cae en silencio de verdad (10,69-11,32). Todo se congela; **solo el «_» parpadea** como un cursor esperando tu número: visible / invisible / visible / invisible, cambios secos cada 0,25 s, desde 10,62. | — | — | **(ninguno: silencio)** |

**Lectura sin sonido:** «¿Cuántas sabías? _/3 · Dímelo en comentarios.» Se queda en pantalla 1,7 s, y 0,6 s de ellos en silencio.

---

## ESCENA 6 · Cierre de marca (claro, como `modelo-pro`) · 11,36-14,70 s

**Textos exactos (no se cambian):** `Renna.` · `Reordena tu vida.` · `Ya en el App Store` · `3 días gratis · para iPhone`.

**Estilo de `modelo-pro`:**
- wordmark #0B0B0B de 200 px en y=780;
- lema de 64 px en y=1010;
- píldora negra con el texto claro en y=1140;
- «3 días gratis» en #7A8090, en y=1255.

| Tiempo | Qué pasa | Efecto |
|---|---|---|
| **11,36** (B22,33 · golpe que rompe el silencio) | Sale todo hacia arriba con blur 16 (0,3 s, `power2.in`, desfase de 0,03 s), salvo **el «_»**. El guion bajo se encoge hasta ser un punto de 34 px, pasa de morado a **teal de marca #24B6A9** y vuela con `latigo` (0,5 s) hasta el punto de «Renna.» (posición medida con `getBoundingClientRect`, como en `modelo-pro`). A la vez, «Renna» entra letra a letra (stagger 0,06 s, blur 18 → 0, y+60). La lavanda del fondo vuelve a #D8D2FF. | **whoosh 0,8** (pico en 11,36) |
| **11,80** (golpe) | El punto aterriza en «Renna.». | **brillo 0,6** |
| **B24** (12,19) | `Reordena tu vida.` (blur y subida, 0,45 s). | — |
| **B25** (12,70) | Píldora `Ya en el App Store` (scale 0,85 → 1, `back.out(2)`). | pop 0,55 |
| **B26** (13,19 · remate) | `3 días gratis · para iPhone`, fundido. | — |
| **B27** (13,68) y **B28** (14,19) · remates | El punto de «Renna.» late dos veces, suave (scale 1 → 1,15 → 1), una con cada remate de la pista. | (sin efecto) |
| **14,70** | Fin (`window.DUR = 14.70`), cuando la canción se apaga (pista 31,21). | — |

---

## Lista de efectos de sonido (`window.SFX`, tiempos relativos al vídeo)

Montaje adelanta cada .wav lo que tarde en llegar a su pico (como en el 12-12 20:00: whoosh +0,24, whoosh_corto +0,14, swoosh_entra +0,35, check +0,10, brillo +0,19), para que el pico caiga en el instante de la animación. La columna «s» es cuándo se tiene que **oír**.

| Beat | s | Efecto | v | Qué pasa |
|---|---|---|---|---|
| B1 | 0,51 | **impacto** | 0,45 | el «3» late y entra «Ve contando.» |
| B3 − 0,12 | 1,41 | **whoosh** | 0,80 | sale el gancho y el «3» vuela al contador |
| B3 | 1,53 | pop_agudo | 0,50 | el contador marca 1/3 |
| B4 | 2,04 | swoosh_entra | 0,40 | Estudio y Comida se recolocan solos |
| B5 | 2,55 | pop | 0,40 | laten los dos candados con su anillo |
| B7 − 0,12 | 3,43 | whoosh_corto | 0,60 | latigazo de salida |
| B7 | 3,55 | pop_agudo | 0,50 | el contador marca 2/3 |
| B8 | 4,06 | **clic** | 0,60 | toque en «⟳ Horario» |
| B9 | 4,57 | whoosh_corto | 0,45 | las franjas de cada semana crecen |
| B9 + 0,2 | 4,77 | pop | 0,40 | los puntos y la leyenda «• Clase» |
| B11 − 0,12 | 5,45 | **whoosh** | 0,75 | latigazo de salida |
| B11 | 5,57 | pop_agudo | 0,50 | el contador marca 3/3 |
| B11,5 | 5,83 | pop | 0,35 | pegatina «la que casi nadie sabe» |
| B12 | 6,08 | **clic** | 0,60 | toque en «Hablar» |
| B13 | 6,59 | tecleo | 0,30 | la transcripción aparece (dura hasta ≈7,5) |
| B15 | 7,62 | tick | 0,35 | «Un segundo…» |
| B16 | 8,13 | **impacto** | 0,60 | sale la píldora «0 importantes borrados» |
| B16 + 0,1 | 8,23 | **check** | 0,55 | se dibuja el check morado |
| B17 | 8,64 | tick | 0,35 | anillo en «🔒 Gimnasio» |
| B19 − 0,12 | 9,52 | **whoosh** | 0,80 | sale la 3/3 y el contador va al centro |
| B19 | 9,64 | **impacto** | 0,55 | «¿Cuántas sabías?» y el «_/3» |
| B20 | 10,12 | pop | 0,45 | «Dímelo en comentarios.» |
| — | 10,40-11,32 | — | — | **silencio total** (pausa del quiz) |
| B22,33 | 11,36 | **whoosh** | 0,80 | el «_» se hace punto y vuela a la marca |
| — | 11,80 | **brillo** | 0,60 | el punto aterriza en «Renna.» |
| B25 | 12,70 | pop | 0,55 | píldora «Ya en el App Store» |

**Densidad y aire:**
- Nunca más de 2 efectos por segundo, salvo los pares que caen casi juntos (whoosh + pop_agudo en cada cambio de cosa, impacto + check en B16), que se oyen como un solo gesto.
- Sin efectos en B1-B3 (solo el impacto inicial), B6, B10, B17-B19, el silencio de 10,4-11,32 y de B26 al final.
- Todos por debajo de la música, salvo los marcados en negrita.

---

## Comprobaciones para edición y encargado
1. **Fotograma 0:** «¿Cuántas de estas / 3 / sabías?» se lee entero, a opacidad 1 y sin blur. Nada de entrada.
2. Cada cifra del contador cae en su beat: B3 (1/3), B7 (2/3), B11 (3/3) y B19 (_/3). El «3» del gancho **se convierte** en el «/3» del contador, y el «_» del marcador **se convierte** en el punto de la marca. Son las dos transiciones con intención del vídeo.
3. **Un solo acento morado (fuera del móvil).**
   - Morado: el «3», el contador, la palabra clave de cada titular, el anillo de los candados y la píldora grande «0 importantes borrados».
   - Dentro del móvil, los colores son los de la app tal cual: bloques apagados, y en el asistente el amarillo nativo (rayo, checks, resumen, «Nuevo») y el azul de «Movido». No se repintan.
   - El punto de la marca, en teal de marca.
4. **Coherencia de datos:**
   - en la 1/3, Estudio queda en 15:30-17:30;
   - en la 3/3, aparece «Antes 15:30–17:30» → 15:00-17:00 (Movido), la Tutoría a las 17:00 (Nuevo) y el Gimnasio a las 18:00 sin tocar;
   - resumen `1 nuevo · 1 movido · 0 importantes borrados`.
   - Todo es inventado.
5. **Zona segura:**
   - texto importante entre y=250 y y=1500 y entre x=60 y x=940: la pegatina, hasta x≈930; la leyenda del mes, por encima de y≈1440; «Dímelo en comentarios.», en y≈1290;
   - el móvil puede salirse por abajo, pero nada que haya que leer pasa de y=1500.
6. **Legibilidad:** el texto de la app que cuenta la historia («Clase · Química», «🔒», «⟳ Horario», los números del mes, «Hablar», la transcripción, «Así quedaría hoy») mide ≥ 26 px de alto de letra a escala de lienzo. Lo que no se lea, mejor quitarlo.
7. **Silencio de la pista** (10,69-11,32): no suena ningún efecto y nada se mueve salvo el parpadeo del «_». La marca salta exactamente en 11,36.
8. **Duración de 14,70 s:** el vídeo acaba cuando se apaga la canción, sin cortar un remate. Nada asoma antes de su beat (`immediateRender: false` en los `fromTo` posteriores).
