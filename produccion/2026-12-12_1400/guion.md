---
fecha: 2026-12-12
hora: 14:00
formato: 2 · Tipografía cinética pura + 1 pantalla (palabras gigantes al beat → la pantalla Hoy en el clímax → remate → marca)
funcion: Hoy · tarjeta «Tiempo libre» (cuánto tiempo libre te queda de verdad hasta lo siguiente, y cómo se reparte)
musica: gta_how_long_1.mp3
inicio_musica: 0.9
texto: «Tengo toda la tarde.» Comida familiar. Tema 4. Regalos. Cena a las 20:30. ¿Te da tiempo? Toda la tarde → 4 h 10 min libres. Tema 4 · 2 h. Regalos · 1 h 30. + 40 min libres. Te da. Y aún quedan 40 min de sofá.
descripcion: «Tengo toda la tarde», dices. Luego llegan la comida familiar, el tema 4, los regalos y la cena de las 20:30, y ya no sabes si te da. Renna te enseña cuánto tiempo libre te queda de verdad, y así lo repartes sin agobios.
---

# Guion · «Tengo toda la tarde.» · sábado 2026-12-12 14:00

**Idea:** fusión de A1 («Tengo toda la tarde.») y B1 («¿Te da tiempo?») de `idea.md`, elegida por la jefa.
**Mensaje único (se entiende sin sonido):** crees que tienes toda la tarde; Renna te dice cuánto tiempo libre te queda de verdad, y te da.

**Mejoras sobre la idea:**
- El gancho es la frase que todos decimos el sábado a mediodía, entre comillas. El vídeo entero la desmonta y luego te tranquiliza: tensión → número → alivio.
- El contador **empieza en 6 h 30 min** («toda la tarde» = de 14:00 a 20:30) y **baja** hasta los 4 h 10 min reales. Arriba, «Toda la tarde» se tacha. Es la falacia de la planificación (lo que más retuvo en la cuenta) contada con un número.
- El remate **no** dice «te sobran X minutos», porque ayer (12-11 20:00) el vídeo cerró con «Te sobran 2 minutos.». Aquí: «Te da. / Y aún quedan / 40 min de sofá.», más humano y distinto.

## Fijo para todo el vídeo
- **Lienzo:** 1080×1920.
- **Fondo claro tipo `modelo-pro`:**
  - #F3F5FA con tres manchas muy difuminadas (`blur(120px)`): teal #BDEBE5 arriba a la izquierda, lavanda #D8D2FF a la derecha y azul #BCD3FF abajo;
  - las manchas respiran todo el vídeo (deriva de 120-200 px, `sine.inOut`);
  - en la pregunta (B10-B12), la mancha lavanda se oscurece un pelo (#CFC7FF) para crear tensión, y vuelve en B16 al aparecer el número.
- **Paleta:**
  - texto #0B0B0B; gris #9AA0AE para lo secundario;
  - **acento ÚNICO teal #12A594** («tiempo?», la tercera pastilla «+ 40 min libres» y «40 min» del remate);
  - interfaz oscura como la app (`hoy.jpg`): pantalla #000, tarjetas #151515 / #1C1C1E con borde 1 px rgba(255,255,255,.06), texto #F5F5F5 y gris #8A8F98;
  - el icono de cubiertos de la tarjeta «Después» va en gris claro #C9CCD3, no en naranja (para que solo haya un color de acento);
  - el punto de la marca sigue siendo el teal de marca #24B6A9 (cierre fijo).
- **Tipografía:**
  - Inter Display 600 con números tabulares (`font-variant-numeric: tabular-nums`);
  - palabras gigantes de 160-190 px (`letter-spacing` -6 px);
  - titulares y subtítulos de 84 px, de 2 líneas como mucho;
  - pastillas de etiqueta: Inter 600, 38 px.
- **Zona segura:**
  - todo el texto importante entre y=250-1500 y x=60-940;
  - los textos centrados van en x=500 (no en 540), con un ancho máximo de 880 px.
- **Movimiento:**
  - curvas `suave` (0.22,1,0.36,1) y `latigo` (0.7,0,0.2,1);
  - todo lo rápido lleva `blur` de 14-30 px;
  - lo de atrás va desenfocado (profundidad de campo);
  - inclinación 2,5D solo con CSS (`perspective` 2400 px, `rotateX/Y` ≤ 25°); **nada de 3D**.
- **Música:** `gta_how_long_1.mp3`, con `inicio_musica: 0.9`.
  - **Por qué 0,9:**
    - el primer golpe fuerte (0,95) cae en t=0,05 del vídeo: el gancho entra con el golpe;
    - la pista hace un golpe cada 2 beats (≈0,97 s) de 0,95 a 6,76, así que hay una palabra por golpe;
    - la sección se enciende en 7,0 (t=6,1), justo cuando entra el móvil;
    - el triple golpe de 12,54 / 13,03 / 13,51 (t=11,64 / 12,13 / 12,61) da una palabra por golpe del remate;
    - la frase musical termina en el valle de 17,0-17,6 (RMS 0,53-0,55) antes del pico máximo de 17,75: el vídeo acaba ahí, en t=16,65.
  - **Beats relativos al vídeo** (beat de `musica.json` − 0,9; B0 = beat 0,95 de la pista):

  | n | s | n | s | n | s | n | s |
  |---|---|---|---|---|---|---|---|
  | 0 | 0,05 | 10 | 4,90 | 20 | 9,71 | 30 | 14,54 |
  | 1 | 0,56 | 11 | 5,39 | 21 | 10,20 | 31 | 15,01 |
  | 2 | 1,03 | 12 | 5,88 | 22 | 10,66 | 32 | 15,49 |
  | 3 | 1,54 | 13 | 6,37 | 23 | 11,15 | 33 | 15,98 |
  | 4 | 2,00 | 14 | 6,83 | 24 | 11,64 | 34 | 16,47 |
  | 5 | 2,49 | 15 | 7,32 | 25 | 12,13 | 35 | 16,96 |
  | 6 | 2,98 | 16 | 7,78 | 26 | 12,61 | | |
  | 7 | 3,47 | 17 | 8,27 | 27 | 13,10 | | |
  | 8 | 3,95 | 18 | 8,76 | 28 | 13,57 | | |
  | 9 | 4,44 | 19 | 9,25 | 29 | 14,05 | | |

  - En la escena: `const BT=[0.05,0.56,1.03,1.54,2.0,2.49,2.98,3.47,3.95,4.44,4.9,5.39,5.88,6.37,6.83,7.32,7.78,8.27,8.76,9.25,9.71,10.2,10.66,11.15,11.64,12.13,12.61,13.1,13.57,14.05,14.54,15.01,15.49,15.98,16.47,16.96]`, con `B(n)` interpolado como en `2026-12-10_2000`.
  - **Golpes fuertes (relativos):** B0 0,05 · B2 1,03 · B4 2,00 · B6 2,98 · B8 3,93 · B10 4,90 · B12 5,86 · B16 7,78 · B19 9,25 · **B24 11,64 · B25 12,13 · B26 12,61** · B30 14,54 · B31 15,01 · B32 15,49 · B34 16,47.
  - **Energía (RMS cada 0,25 s, relativa):**
    - golpes regulares de 0 a 5,9;
    - la sección se enciende en 6,1 (pico 0,93);
    - picos en 7,1, 10,1 y 11,6;
    - bajón en 12,6 (respiro tras el remate);
    - **valle final en 16,1-16,6**.
- **Duración:** `window.DUR = 16.65` (pista 0,9 → 17,55), en el valle del final de frase, antes del pico de 17,75.
- **Coherencia de datos (inventados):**
  - sábado 12 de diciembre;
  - «toda la tarde» = 14:00 → 20:30 = 6 h 30 min;
  - la comida familiar va de 14:00 a 16:20;
  - en el móvil son las **16:20** (barra de estado);
  - la cena con amigos es a las 20:30 (en la app, «Hasta las 20:30» y «Después · 20:30» coinciden, como en `hoy.jpg`);
  - **no se usa 21:00**: «Cena a las 21:00.» fue texto literal del reel de ayer (12-11 20:00);
  - por eso, **tiempo libre: 4 h 10 min** (16:20 → 20:30);
  - Tema 4 · 2 h + Regalos · 1 h 30 = 3 h 30, así que **quedan 40 min**.
  - Ningún nombre, sitio ni dato real.

---

## ESCENA 1 · Gancho · B0-B2 (0,00-1,03 s)
**Qué se ve:** fondo claro y aire. Una sola frase enorme, entre comillas: la mentira del sábado.

| Tiempo | Qué pasa | Texto exacto | Entrada / salida | Efecto |
|---|---|---|---|---|
| **t=0** | **El primer fotograma no puede estar vacío.** La frase ya está a opacidad 0,35, con blur 14 y scale 1,12. | — | — | — |
| **B0** (0,05 · golpe) | Frase en 2 líneas, centrada en x=500, y≈800-1120; 160 px, #0B0B0B. Las comillas «» van en gris #9AA0AE. **Se lee entera en el fotograma de 0,25 s.** | `«Tengo toda` / `la tarde.»` | Llega a scale 1, blur 0 y opacidad 1 en 0,22 s (`suave`). | whoosh_corto 0,5 + impacto 0,35 |
| **B1** (0,56) | Debajo (y≈1200), en gris, 48 px, Inter Display 500. | `— tú, cada sábado` | Sube desde y+30 con blur 12 → 0, 0,3 s. | pop 0,3 |
| B1 → B2 | La frase hace un zoom de cámara muy lento (scale 1 → 1,03). | — | — | — |

**Cámara:** fija, con un empuje mínimo.

---

## ESCENA 2 · La lista cae al beat · B2-B10 (1,03-4,90 s)
**Qué se ve:**
- una palabra gigante por golpe en el centro (y≈880);
- en el contratiempo siguiente, bajo la palabra, salta su **pastilla de dato**: fondo #FFFFFF, texto #5E6472, radio 30, sombra `0 18px 40px rgba(40,50,90,.12)`;
- cuando entra la siguiente palabra, la anterior **se encoge y sube a una pila** arriba, en gris (64 px, #9AA0AE, con su pastilla al lado en pequeño) y con un blur de 2 px;
- la pila crece hacia abajo, de y=330 a y≈640, y se nota el peso: cada fila nueva empuja un poco a las anteriores (rebote de 8 px).
- **Ritmo:** golpe = palabra (whoosh), contratiempo = pastilla (pop).

| Tiempo | Qué pasa | Texto exacto | Entrada / salida | Efecto |
|---|---|---|---|---|
| **B2** (1,03 · golpe) | La cita y «— tú, cada sábado» salen con un **latigazo hacia arriba** (y −600, blur 24, 0,3 s, `latigo`, desde B2−0,12). Entra la palabra 1 en 2 líneas, 160 px. | `Comida` / `familiar.` | Desde scale 1,3 y blur 26 → 1 / 0, 0,3 s. | whoosh_corto 0,5 |
| **B3** (1,54) | Pastilla bajo la palabra (y≈1130). | `14:00 – 16:20` | Pop de escala 0 → 1, `back.out(3)`, 0,28 s. | pop 0,45 |
| **B4** (2,00 · golpe) | «Comida familiar.» y su pastilla suben a la fila 1 de la pila (y=330, 0,35 s, `latigo`, blur 10 en tránsito). Entra la palabra 2, 190 px. | `Tema 4.` | Ídem B2. | whoosh_corto 0,5 |
| **B5** (2,49) | Pastilla. | `2 h` | Pop. | pop 0,45 |
| **B6** (2,98 · golpe) | «Tema 4.» sube a la fila 2 (y≈410). Entra la palabra 3, 190 px. | `Regalos.` | Ídem. | whoosh_corto 0,5 |
| **B7** (3,47) | Pastilla. | `1 h 30` | Pop. | pop 0,45 |
| **B8** (3,95 · golpe) | «Regalos.» sube a la fila 3 (y≈490). Entra la palabra 4 en 2 líneas, 160 px. | `Cena a` / `las 20:30.` | Ídem. | whoosh_corto 0,5 |
| **B9** (4,44) | Sin pastilla (la hora ya está en la palabra). Las cifras «20:30» hacen un micro tic: un pulso de escala de 1,04, una vez. | — | — | tick 0,4 |
| **B10** (4,90 · golpe) | «Cena a las 20:30.» sube a la fila 4 (y≈570). **La pila entera se desenfoca** (blur 6, opacidad 0,45): profundidad de campo. En el centro (y≈880-1220), en 2 líneas y 180 px, la pregunta, con «tiempo?» en **teal #12A594**. | `¿Te da` / `tiempo?` | Desde scale 1,4 y blur 30 → 1 / 0, 0,35 s. Después, un micro temblor de 4 px (5 vaivenes, 0,2 s), como en «imprevisto.» de `modelo-pro`. | **impacto 0,6** |

**Pila final (B10), de arriba abajo:**
- `Comida familiar` · `14:00 – 16:20`
- `Tema 4` · `2 h`
- `Regalos` · `1 h 30`
- `Cena a las 20:30`

**Cámara:** de B2 a B10, un empuje continuo y muy lento (scale 1 → 1,05) y una rotación de −0,6° → 0,6°. Que se sienta que la lista te cae encima.

---

## ESCENA 3 · La pregunta aguanta y se convierte en la app · B10-B13 (4,90-6,37 s)

| Tiempo | Qué pasa | Texto exacto | Entrada / salida | Efecto |
|---|---|---|---|---|
| **B11** (5,39) | Tensión: la cámara hace un empuje rápido a la pregunta (scale +0,06, 0,4 s) y la mancha lavanda se oscurece (#CFC7FF). | — | — | riser 0,3 (desde B11, hasta B12) |
| **B12 − 0,15** | **Transición con intención.** La pila y «¿Te da» revientan hacia fuera (scale 1,3, blur 24, opacidad 0, 0,3 s, `power3.in`). **«tiempo?» se queda**, se encoge y viaja (0,5 s, `latigo`, blur 12 en tránsito) hasta el rótulo de la tarjeta del móvil. Allí se funde con el rótulo «Tiempo libre» de la app: un cruce de 0,15 s, y el teal se apaga al gris de la app. | — | — | whoosh 0,85 (en B12 − 0,12) |
| **B12** (5,88 · golpe) | **El móvil entra desde abajo** (`U.movil("movil")`, y +1300 → 0, rotateX 24 → 6, rotateY −10, blur 24 → 0, 0,6 s, `latigo`). Va grande (scale ≈ 1,3) y encuadrado en la tarjeta «Tiempo libre», que queda en y≈640-1000 del lienzo. | (pantalla Hoy, ver abajo) | — | (lo cubre el whoosh) |
| **B13** (6,37) | Se asienta: micro rebote de scale 1,32 → 1,3. El contador arranca en **`6 h 30 min`** (lo que tú crees). | Contador: `6 h 30 min` | Las cifras entran con blur 10 → 0. | tecla 0,35 |

**Pantalla Hoy recreada** (estética de `hoy.jpg`, datos inventados):
- **Barra de estado:** `16:20`.
- **Cabecera:**
  - `● Tiempo libre · sáb, 12 dic` (gris, con un punto gris);
  - `Hola` (Inter 700, grande).
- **Sección:** `Ahora`.
- **Tarjeta grande #151515 (radio 36), con un brillo azul muy tenue abajo:**
  - rótulo `Tiempo libre` (gris);
  - **contador**: cifras enormes en blanco y unidades `h` / `min` más pequeñas en gris, como en la captura;
  - `Hasta las 20:30` (entra en B17);
  - `Luego: cena con amigos` (gris claro; entra en B17).
- **Tarjeta «Después»** (entra en B18):
  - icono de cubiertos gris claro;
  - `Después · 20:30` (gris);
  - `Cena con amigos` (blanco, 600).
- **Barra de pestañas:** `Hoy` (activa) · `Calendario` · `Enfoque` · `Comidas`.
- **Se quitan, para dejar aire:** el botón «Tengo un imprevisto» y las filas «Redes libres» y «Deja Renna a tu medida».
- El contador, a escala de lienzo, tiene que medir **≥ 120 px** de alto de cifra.

---

## ESCENA 4 · El número de verdad y el reparto · B14-B23 (6,83-11,15 s)

| Tiempo | Qué pasa | Texto exacto | Entrada / salida | Efecto |
|---|---|---|---|---|
| **B14** (6,83) | Titular arriba (y=280, 84 px, #0B0B0B), por encima del móvil. Para dejarle aire, el móvil baja 40 px. | `Toda la tarde` | Blur y subida, 0,4 s. | swoosh_entra 0,3 |
| **B15** (7,32) | **El contador rueda hacia abajo**, de 6 h 30 a 4 h 10. Es una rueda vertical de dígitos: cada cifra cae con blur 8 y frena con ease `power3.out` hasta B16. | `6 h 30` → … → `4 h 10` | — | tick 0,4 |
| **B16** (7,78 · golpe) | **Aterriza `4 h 10 min`**: pop de escala 1,08 → 1 (`back.out(2)`). A la vez, una línea #0B0B0B de 6 px **tacha «Toda la tarde»** de izquierda a derecha (0,3 s), y el titular pasa a gris #9AA0AE. La mancha lavanda vuelve a su color. | Contador: `4 h 10 min` | — | **pop_agudo 0,6** + swoosh_sale 0,25 |
| **B17** (8,27) | Dentro de la tarjeta, escalonadas 0,08 s. | `Hasta las 20:30` · `Luego: cena con amigos` | Fundido con subida de 12 px. | — |
| **B18** (8,76) | La tarjeta «Después» sube por debajo (y +60 → 0, blur 10 → 0). Arranca la deriva de cámara. | `Después · 20:30` / `Cena con amigos` | 0,35 s. | swoosh_entra 0,25 |
| **B19** (9,25 · golpe) | **El tiempo se reparte.** Del contador sale disparada (0,4 s, `latigo`, blur 16 → 0) una pastilla **clara** (fondo #FFFFFF, texto #0B0B0B, punto gris, sombra suave) que flota por delante del móvil, abajo a la izquierda (x≈90-520, y≈1200). **El contador de la app NO cambia** (sigue en `4 h 10 min`: la tarjeta real solo dice el tiempo libre hasta lo siguiente; el reparto se hace fuera, con las pastillas). El móvil se desenfoca un poco (blur 3): profundidad de campo. | Pastilla: `Tema 4 · 2 h` | Aterriza con `back.out(1.6)`, rotación −3°. | **pop 0,65** + whoosh_corto 0,35 |
| **B20** (9,71) | Segunda pastilla, abajo a la derecha (x≈470-920, y≈1300, rotación 3°). El contador sigue quieto en `4 h 10 min`. | Pastilla: `Regalos · 1 h 30` | Ídem. | **pop 0,65** |
| **B21** (10,20) | **Lo que sobra.** Tercera pastilla, centrada en x=500 bajo las otras dos (y≈1390-1470, rotación 0°): fondo teal #12A594 con texto blanco, check blanco a la izquierda y un brillo suave detrás (`box-shadow 0 0 80px rgba(18,165,148,.25)`). Sale del contador igual que las otras. Es lo único teal desde «tiempo?». La app no cambia de color. | Pastilla: `✓ + 40 min libres` | Latigazo desde el contador, aterriza con `back.out(1.6)`; check con escala 0 → 1, `back.out(3)`. | **check 0,55** |
| **B22** (10,66) | El titular tachado sale (blur 14, y −30, 0,3 s). Las pastillas flotan muy despacio (y −14, `sine.inOut`). | — | — | — |
| **B23** (11,15) | Respiración: la cámara empuja lento hacia la pastilla «+ 40 min libres» (scale 1,3 → 1,36, rotateY −6 → −2). | — | — | — |

**Cámara:** de B18 a B23, deriva suave (rotateY −10 → −2, rotateX 6 → 3, scale 1,3 → 1,36). Que se note que hay cámara, sin marear.

**Cuidado (montaje):**
- el titular (y ≤ 340) no puede tocar el borde superior del móvil;
- las pastillas (y 1200-1470) no tapan el contador ni pasan de y=1500;
- nada de la escena 4 puede asomar antes de su beat (`immediateRender: false` en todos los `fromTo` posteriores).

---

## ESCENA 5 · Remate humano · B24-B28 (11,64-13,57 s)
Tres golpes seguidos en la pista (B24, B25, B26): un trozo de texto por golpe.

| Tiempo | Qué pasa | Texto exacto | Entrada / salida | Efecto |
|---|---|---|---|---|
| **B24 − 0,12** | El móvil y las pastillas caen hacia atrás: scale 0,78, y +160, blur 16, opacidad 0,3. Se quedan como fondo desenfocado (profundidad de campo), no desaparecen. | — | 0,4 s, `power3.in`. | whoosh_grave 0,6 |
| **B24** (11,64 · golpe) | En el centro (y≈760), 190 px, #0B0B0B. | `Te da.` | Desde scale 1,4 y blur 30 → 1 / 0, 0,3 s. Golpe de cámara: scale 1,02 → 1 en 0,2 s. | **impacto 0,75** |
| **B25** (12,13 · golpe) | Debajo (y≈1010), 84 px, en gris #5E6472. | `Y aún quedan` | Sube desde y+30 con blur 14 → 0, 0,3 s. | swoosh_entra 0,3 |
| **B26** (12,61 · golpe) | Segunda línea (y≈1110), 84 px. «40 min» en **teal #12A594** y «de sofá.» en #0B0B0B. | `40 min de sofá.` | Desde scale 1,2 y blur 20 → 1 / 0, 0,3 s. | pop_agudo 0,5 |
| B26 → B28 | Quietud (coincide con el bajón de energía de 12,6). El texto respira (scale 1 → 1,02). | — | — | — |

**Lectura sin sonido:** «Te da. / Y aún quedan / 40 min de sofá.» responde a «¿Te da tiempo?» y cierra el círculo del «Tengo toda la tarde.».

---

## ESCENA 6 · Cierre de marca (claro, como `modelo-pro`) · B28-fin (13,57-16,65 s)
**Textos exactos (no se cambian):** `Renna.` · `Reordena tu vida.` · `Ya en el App Store` · `3 días gratis · para iPhone`.
**Estilo:** el de `modelo-pro`:
- wordmark #0B0B0B de 200 px en y=780;
- lema de 64 px en y=1010;
- píldora negra con texto claro en y=1140;
- «3 días gratis» en #7A8090, en y=1255.

| Tiempo | Qué pasa | Efecto |
|---|---|---|
| **B28 − 0,2** | Sale todo hacia arriba con blur 16 (0,3 s, `power2.in`), salvo **el punto de «sofá.»**. Ese punto se tiñe de teal de marca #24B6A9 y se queda solo un instante. El móvil del fondo se va del todo (opacidad 0). | whoosh 0,8 |
| **B28** (13,57) | **El punto vuela** con `latigo` (0,55 s) y aterriza como el punto de «Renna.». Mientras vuela, «Renna» entra letra a letra (stagger 0,06, blur 18 → 0, y+60), como en `modelo-pro`. | — |
| **B28,5** (13,81) | El punto se asienta en el wordmark. | **brillo 0,6** |
| **B30** (14,54 · golpe) | `Reordena tu vida.` (blur y subida). | — |
| **B31** (15,01 · golpe) | Píldora `Ya en el App Store` (`back.out(2)`). | pop 0,55 |
| **B32** (15,49 · golpe) | `3 días gratis · para iPhone`, fundido. | — |
| B32 → B34 | Quieto. Solo respiran las manchas del fondo. En **B34** (16,47) el punto de «Renna.» late una vez, suave (scale 1 → 1,15 → 1): es el último golpe antes del valle. | (sin efecto) |
| **16,65** | Fin (`window.DUR = 16.65`), en el valle del final de frase (pista 17,55), antes del pico de 17,75. | — |

---

## Lista de efectos de sonido (`window.SFX`, tiempos relativos al vídeo)
| t (beat) | s | Efecto | v |
|---|---|---|---|
| B0 | 0,05 | whoosh_corto | 0,5 |
| B0 | 0,05 | impacto | 0,35 |
| B1 | 0,56 | pop | 0,3 |
| B2 − 0,02 | 1,01 | whoosh_corto | 0,5 |
| B3 | 1,54 | pop | 0,45 |
| B4 | 2,00 | whoosh_corto | 0,5 |
| B5 | 2,49 | pop | 0,45 |
| B6 | 2,98 | whoosh_corto | 0,5 |
| B7 | 3,47 | pop | 0,45 |
| B8 | 3,95 | whoosh_corto | 0,5 |
| B9 | 4,44 | tick | 0,4 |
| B10 | 4,90 | **impacto** | 0,6 |
| B11 | 5,39 | riser (hasta B12) | 0,3 |
| B12 − 0,12 | 5,76 | **whoosh** | 0,85 |
| B13 | 6,37 | tecla | 0,35 |
| B14 | 6,83 | swoosh_entra | 0,3 |
| B15 | 7,32 | tick | 0,4 |
| B16 | 7,78 | **pop_agudo** | 0,6 |
| B16 + 0,05 | 7,83 | swoosh_sale (tachón) | 0,25 |
| B18 | 8,76 | swoosh_entra | 0,25 |
| B19 | 9,25 | **pop** | 0,65 |
| B19 | 9,25 | whoosh_corto | 0,35 |
| B20 | 9,71 | **pop** | 0,65 |
| B21 | 10,20 | **check** | 0,55 |
| B24 − 0,12 | 11,52 | whoosh_grave | 0,6 |
| B24 | 11,64 | **impacto** | 0,75 |
| B25 | 12,13 | swoosh_entra | 0,3 |
| B26 | 12,61 | pop_agudo | 0,5 |
| B28 − 0,2 | 13,37 | whoosh | 0,8 |
| B28,5 | 13,81 | **brillo** | 0,6 |
| B31 | 15,01 | pop | 0,55 |

- Como mucho, 2 efectos por segundo, salvo los pares que caen en el mismo instante (B0, B16 y B19), que suenan como uno solo.
- B22-B23 y B26-B28 quedan sin efectos (respiración); B32-fin, también.
- Todos los efectos suenan en el mismo fotograma que su animación, y por debajo de la música salvo los marcados en negrita.

## Comprobaciones para edición y encargado
1. En el fotograma de 0,25 s ya se lee entero «Tengo toda la tarde.», y en t=0 no hay pantalla vacía.
2. Cada palabra de la lista cae en su golpe (B2, B4, B6, B8) y cada pastilla en su contratiempo (B3, B5, B7).
3. «tiempo?» es lo único teal hasta B21. Después, solo la pastilla «+ 40 min libres» y «40 min» del remate. Dentro de la app no hay teal. El punto de la marca es el teal de marca.
4. Las cuentas cuadran en pantalla: 6 h 30 → 4 h 10 (contador de la app, que ya no se mueve) = Tema 4 · 2 h + Regalos · 1 h 30 + **40 min libres**; barra de estado a las 16:20, «Hasta las 20:30» y «Después · 20:30».
5. El contador nunca se lee a medias en un fotograma quieto: la rueda solo se mueve en B15-B16 (después se queda fija en 4 h 10 min).
6. Todo el texto está entre y=250-1500 y x=60-940. Las pastillas de B19-B21 no pasan de x=940 ni de y=1500.
7. Duración de 16,65 s; el final cae en el valle de la frase musical, sin cortar un golpe.
