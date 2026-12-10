---
fecha: 2026-12-11
hora: 20:00
formato: 4 · POV / situación (isla dinámica + navegación con mapa inventado)
funcion: Cuándo salir · isla dinámica «Sal en 4 min» + «Empezar trayecto» + navegación paso a paso con ruta teal
musica: navidad_3.mp3
inicio_musica: 0
texto: POV: cena de empresa a las 21:00. Sal en 4 min. Y sigues en el sofá. Renna te dice cuándo salir. Y te lleva calle a calle. Llegas 20:58. Te sobran 2 minutos.
descripcion: Cena de empresa a las 21:00 y tú todavía en el sofá. Renna calcula cuándo tienes que salir, te avisa desde la isla dinámica y te lleva hasta la puerta. Mándaselo a quien siempre llega el último.
---

# Guion · «POV: cena de empresa a las 21:00» · viernes 2026-12-11 20:00

**Idea:** idea 1 de `idea.md`. **Mensaje único:** Renna te dice cuándo salir y te lleva, así que llegas a tiempo.

## Fijo para todo el vídeo
- **Lienzo:** 1080×1920.
- **Fondo:**
  - #0A0A0A con un brillo teal muy suave (radial #24B6A9 al 10-14 %, 1100 px, desenfoque de 160 px) arriba a la izquierda, que respira todo el vídeo;
  - **luces bokeh navideñas**: 6-7 círculos de 60-180 px, cálidos (#F2C48D y #E8B070, opacidad 0,10-0,22) y uno teal, con `blur(28-60px)`, en una diagonal suave como una guirnalda desenfocada;
  - las luces derivan despacio (parallax de 40-80 px en todo el vídeo);
  - nada de árboles, gorros, emojis ni rojo y verde.
- **Paleta:**
  - texto #F5F5F5 y gris #8A8F98;
  - acento ÚNICO teal #24B6A9;
  - interfaz como las capturas: negro #000 en la isla, tarjetas #151515 / #1C1C1E y mapa #1E2430.
- **Tipografía:**
  - Inter Display 600, con números tabulares (`font-variant-numeric: tabular-nums`);
  - palabras sueltas de 150-170 px;
  - titulares de 84 px a 2 líneas como mucho (como `modelo-pro`);
  - isla dinámica a escala de cartel en el gancho (ver escena 1) y hora de llegada de 240 px en la escena 4.
- **Zona segura:**
  - todo el texto importante entre y=250-1500 y x=60-940;
  - los titulares se centran en x=500 (no en 540), o con un ancho máximo de 880 px empezando en x=60.
- **Movimiento:**
  - curvas `suave` (0.22,1,0.36,1) y `latigo` (0.7,0,0.2,1);
  - todo lo rápido, con `blur` de 14-30 px;
  - lo de atrás, desenfocado (profundidad de campo);
  - inclinación 2,5D solo con CSS (`perspective` 2400 px, `rotateX/Y` ≤ 30°); **nada de 3D**.
- **Música:** `navidad_3.mp3`, desde 0.

  Beats reales (`musica.json`):

  | n | s | n | s | n | s | n | s |
  |---|---|---|---|---|---|---|---|
  | 0 | 0,07 | 9 | 4,62 | 18 | 9,26 | 27 | 13,93 |
  | 1 | 0,51 | 10 | 5,13 | 19 | 9,80 | 28 | 14,44 |
  | 2 | 1,00 | 11 | 5,64 | 20 | 10,31 | 29 | 14,95 |
  | 3 | 1,51 | 12 | 6,15 | 21 | 10,84 | 30 | 15,49 |
  | 4 | 2,02 | 13 | 6,69 | 22 | 11,35 | 31 | 16,00 |
  | 5 | 2,55 | 14 | 7,22 | 23 | 11,87 | 32 | 16,53 |
  | 6 | 3,07 | 15 | 7,71 | 24 | 12,38 | 33 | 17,04 |
  | 7 | 3,58 | 16 | 8,24 | 25 | 12,91 | | |
  | 8 | 4,09 | 17 | 8,75 | 26 | 13,42 | | |

  - En la escena: `const BT=[0.07,0.51,1.0,1.51,2.02,2.55,3.07,3.58,4.09,4.62,5.13,5.64,6.15,6.69,7.22,7.71,8.24,8.75,9.26,9.8,10.31,10.84,11.35,11.87,12.38,12.91,13.42,13.93,14.44,14.95,15.49,16.0,16.53,17.04]`, con `B(n)` interpolado como en `2026-12-10_2000`.
  - **Golpes fuertes:** 0,07 · 2,02 (B4) · 4,09 (B8) · 6,15 (B12) · 7,48 · 9,80 (B19) · 10,31 (B20) · 11,33 (B22) · 11,87 (B23) · 12,38 (B24) · 14,44 (B28).
  - **Energía medida (RMS cada 0,25 s):**
    - la sección se enciende en 7,0-7,75;
    - pegada en 9,0-9,75 y en 11,0-11,75;
    - **valle en 12,5-12,9**: un respiro, justo para «Te sobran 2 minutos.»;
    - **final de frase en 16,5-17,0** (valle antes del golpe de 17,25).
- **Duración:** `window.DUR = 16.90`. El vídeo termina en el valle del final de frase, después de B32, antes del golpe de 17,25.
- **Coherencia de horas:**
  - hoy es viernes 11 de diciembre;
  - la cena es a las 21:00;
  - son las 20:41 (barra de estado del móvil);
  - toca salir a las 20:45 (Sal en 4 min);
  - el trayecto son 13 min en coche y 4,6 km;
  - llegas a las 20:58, así que te sobran 2 min;
  - la barra de estado del móvil: 20:41 en la escena 2, 20:45 desde el toque y 20:5x durante la navegación.
- **Datos inventados:**
  - Restaurante La Pérgola, Calle del Olmo, Av. de los Tilos, Plaza de la Luz;
  - mapa `renna.ui.mapa(1211, …)` con semilla nueva y sin una sola calle real.

---

## ESCENA 1 · Gancho POV · B0-B6 (0,07-3,07 s)
**Qué se ve:** fondo negro con la guirnalda de bokeh. Palabras gigantes al beat y, después, la **isla dinámica en grande**, que es el gancho visual (revisor 12-10: se quita el reloj gigante porque el 12-10 20:00 abrió con el mismo recurso: reloj de 300 px que rueda y vuela al móvil).

| Tiempo | Qué pasa | Texto exacto | Entrada / salida | Efecto |
|---|---|---|---|---|
| **B0** (0,07) | Palabra gigante en el centro (y≈860), 170 px, blanca. **Tiene que leerse ya en el fotograma de 0,3 s.** | `POV:` | Entra desde scale 1,25 y blur 24 → 1 / 0 en 0,28 s. | whoosh_corto 0,45 |
| **B1** (0,51) | Sale «POV:» (scale 0,85 y blur 16, 0,2 s, desde B1-0,1) y entra en dos líneas a 150 px, centradas en y≈800. | `Cena de` / `empresa` | Blur y escala, como `modelo-pro`. | whoosh_corto 0,45 |
| **B2** (1,00) | Sale la anterior y entra a 150 px. «21:00» en **teal**. | `a las 21:00.` | Ídem. | whoosh_corto 0,5 |
| **B3** (1,51) | Las palabras se compactan en un **titular arriba** (y=330, 84 px, 2 líneas). Un latigazo corto hacia arriba con blur 10. A la vez, en el centro (y≈820), nace la **isla dinámica compacta a escala de cartel**: píldora #000 de 360×104 px (radio 52), borde 1 px rgba(255,255,255,.12) y un halo teal muy suave detrás (box-shadow 0 0 90px rgba(36,182,169,.22)) para que se despegue del negro. Dentro: punto teal de 22 px a la izquierda y `20:45` a la derecha (Inter Display 600, 52 px, tabular). Viene de scale 1,4 y blur 30. | Titular: `Cena de empresa` / `a las 21:00.` (con «21:00.» teal). Isla: ● `20:45` | El titular se queda. La isla, con ease `suave` de 0,4 s. | swoosh_entra 0,35 |
| **B4** (2,02 · golpe) | **La isla se expande** en actividad en vivo, en grande (morph de 360×104 a 880×400, radio 52 → 64, `back.out(1.4)`, 0,45 s; ocupa x=60-940, centrada en x=500 → el texto queda entre x=110 y x=890). El contenido aparece escalonado 0,06 s. | Fila superior: ● `Cena de empresa` (gris claro, 30 px) · derecha `20:45`<br>Grande (Inter Display 600, 96 px): `Sal en 4 min` («4» en teal)<br>Debajo (32 px, gris): `Sal a las 20:45 · 13 min en coche`<br>Botón píldora blanca, texto negro: `Empezar trayecto` | Expansión con overshoot. Brillo interior sutil en el borde. | **notificacion 0,7** + impacto 0,3 |
| **B5** (2,55) | Bajo la isla (y≈1180), en gris, 56 px, Inter Display 500. | `y sigues en el sofá.` | Sube desde y+30 con blur 14 → 0, 0,4 s. | pop 0,35 |
| B5,5-B6 | Respiración: la isla hace un zoom muy lento (scale 1 → 1,03) y el punto teal late una vez. | — | — | — |

**Cámara:** fija. Solo hay parallax de las luces bokeh (se mueven ~20 px hacia la izquierda).

---

## ESCENA 2 · La isla grande entra en el móvil · B6-B12 (3,07-6,15 s)
**Qué se ve:**
- un iPhone oscuro (`U.movil("movil")`) con un fondo de pantalla negro muy sobrio: el mismo bokeh cálido, dentro de la pantalla y desenfocado;
- barra de estado «20:41»;
- la isla dinámica es la protagonista.
- **NO** sale la pantalla de bloqueo con reloj ni el widget verde. El fondo de pantalla del móvil no lleva reloj grande ni widgets: solo el bokeh y la barra de estado.

| Tiempo | Qué pasa | Texto exacto | Entrada / salida | Efecto |
|---|---|---|---|---|
| **B6** (3,07) | **Transición con intención.** Pasan tres cosas a la vez:<br>1. El titular y «y sigues en el sofá.» salen hacia arriba con blur 14 (0,3 s, desde B6-0,15).<br>2. **La isla expandida se encoge y viaja** (0,5 s, `latigo`, blur 16 en tránsito) hasta la posición de la isla del móvil, **sin perder su estado expandido**: aterriza como la actividad en vivo del móvil (~600×300 px dentro del móvil), con el mismo contenido.<br>3. A la vez, el **móvil sube desde abajo** (y +1300 → 0, rotateX 18 → 6 y rotateY -8, blur 20 → 0, `latigo`, 0,6 s). Barra de estado: «20:41». | (el mismo contenido de la isla) | El móvil queda grande y encuadrado por arriba: scale ≈ 1,5, con la isla en y≈420 del lienzo y la mitad inferior del móvil fuera de cuadro. | whoosh 0,85 |
| **B7** (3,58) | Pausa breve: la actividad vive dentro del móvil y el punto teal late (scale 1 → 1,3 → 1, 0,5 s). | — | — | — |
| **B8** (4,09 · golpe) | Entra un titular arriba del lienzo (y=270, 84 px; el móvil escala a 1,35 y baja ~60 px para dejar aire). En el mismo golpe, el «4» de la isla hace un pulso (scale 1,15 yoyo, 0,2 s). | `Renna te dice` / `cuándo salir.` («cuándo salir.» en teal) | Blur y subida, 0,5 s. | swoosh_entra 0,35 |
| **B9** (4,62) | Aire: arranca la deriva de cámara. Nada nuevo entra. | — | — | — |
| **B10** (5,13 · valle) | **Elipsis de tiempo.** Va todo a la vez:<br>- el «4» de la isla rueda a 3 → 2 → 1 (un dígito cada 0,12 s, rodando con blur 8);<br>- la barra de estado del móvil pasa de 20:41 a 20:45 a la vez. | `Sal en 3 min` → `2` → `1` | Rueda vertical de dígitos. | tick 0,45 (uno, en B10) |
| **B11** (5,64) | El texto grande cambia a `Sal ahora` («ahora» en teal) con un pop de escala 1,06. Aparece el **dedo**: un círculo blanco al 85 %, de 74 px, con sombra suave. Entra desde abajo a la derecha con blur y se posa sobre el botón. | `Sal ahora` | El dedo, `suave`, 0,4 s. | ding 0,5 |
| **B12** (6,15 · golpe) | **Toque:** el dedo se hunde (scale 0,85, anillo teal que se expande y se desvanece). El botón hace 0,93 yoyo y pasa a teal con el texto blanco. | — | — | **clic 0,9** |

**Cámara:** a partir de B9, deriva lenta de rotateY -8 → -3 y scale 1,35 → 1,4 (que se note que hay cámara, sin marear).

---

## ESCENA 3 · Navegación en el mapa inventado · B12-B19 (6,15-9,80 s)
**Qué se ve:**
- la pantalla del móvil se convierte en la **navegación** (estética de `navegacion_ruta.jpg`);
- un mapa oscuro `renna.ui.mapa(1211, 1200, 2200)`, dibujado a 2× y escalado (que no pixele al inclinar);
- encima del mapa, 3 etiquetas de calle en SVG (Inter 500, 20 px, #6E7A8F, giradas con la calle): `Calle del Olmo`, `Av. de los Tilos` y `Plaza de la Luz`;
- etiqueta de destino junto a `#destino`: `Restaurante La Pérgola` (Inter 600, 22 px, blanco, en una píldora #151515).

| Tiempo | Qué pasa | Texto exacto | Entrada / salida | Efecto |
|---|---|---|---|---|
| **B12 + 0,1** | La isla expandida se recoge a compacta (● `20:58`; ahora marca la hora de llegada). El titular «Renna te dice / cuándo salir.» sale con blur. El dedo se desvanece. | Isla: ● `20:58` | 0,3 s. | — (lo cubre el clic de B12) |
| **B13** (6,69) | **La cámara entra.** El móvil cae hacia atrás en 2,5D (rotateX 6 → 26°, rotateY -3 → 0, scale 1,4 → 1,55, y +80) y el contenido de la pantalla pasa al mapa con un desenfoque cruzado (la pantalla anterior pasa de blur 0 a 20 y de opacidad 1 a 0; el mapa, de blur 20 a 0, en 0,4 s). Entran dos tarjetas:<br>- **arriba**: cuadrado teal de 76 px con flecha blanca → (gira a la derecha);<br>- **abajo**: barra de llegada. | Tarjeta de arriba: `350 m` (Inter 700, 44 px) / `Gira a la derecha · Calle del Olmo` (22 px, gris)<br>Tarjeta de abajo: `13` (Inter Display 700, 60 px) `min` · `Llegas 20:58` / `4,6 km` | Las tarjetas entran con latigazo desde arriba y desde abajo (y ±120, blur 16 → 0, 0,4 s). Barra de estado: «20:45». | whoosh_grave 0,6 |
| **B14** (7,22 · se enciende la sección) | **La ruta teal se dibuja** (`stroke-dashoffset` de la longitud total `getTotalLength()` a 0). Va **por tramos cosidos a beats**: 35 % en B14-B15, 70 % en B16-B17 y 100 % en B18-B19 (ease `power2.inOut` en cada tramo). Un punto blanco de posición (el «yo», 22 px, con halo teal) avanza en la punta de la ruta. La cámara de dentro del mapa sigue al punto (traslación del SVG, que no salga del encuadre). | Titular arriba (y=270, 84 px): `Y te lleva` / `calle a calle.` («calle a calle.» teal) | El titular entra con blur y subida en B14. Durante B14-B19 el móvil gira muy despacio (rotateZ -2 → 2). | riser 0,25 (desde B14, que crece hasta B19) |
| **B14-B19** | El contador de la tarjeta de abajo **baja de 13 a 1 min** de forma continua (números enteros, tabular). La barra de estado avanza de 20:45 a 20:57. | — | — | — |
| **B16** (8,24) | **Cambio de tarjeta de arriba** con latigazo lateral: la vieja sale a la izquierda con blur 20 y la nueva entra desde la derecha (0,35 s). La flecha pasa a ← (gira a la izquierda). | `120 m` / `Gira a la izquierda · Av. de los Tilos` | — | whoosh_corto 0,5 |
| **B18** (9,26) | Segundo cambio de tarjeta: flecha ↑ y bandera. | `50 m` / `Restaurante La Pérgola · a la derecha` | Ídem. | whoosh_corto 0,5 |
| **B19** (9,80 · golpe) | **Llegada.** La ruta se completa. La bandera `#destino` hace un pop (scale 0 → 1,25 → 1, `back.out(3)`) con un anillo teal que se expande. Aparece la etiqueta «Restaurante La Pérgola». La tarjeta de abajo se transforma: el contador desaparece y queda una fila con un check teal que entra con escala. | Tarjeta de abajo: ✓ `Llegas 20:58` | Pop y check, 0,35 s. | **check 0,6** + pop 0,4 |

**Cuidado (montaje):**
- antes de B13 no puede verse nada del mapa;
- las etiquetas de calle tienen que leerse aunque el mapa esté inclinado: deben quedar en la mitad cercana del mapa;
- el título y la tarjeta de arriba no pueden solaparse: el título por encima de y=420, y la tarjeta del móvil por debajo de y≈520.

---

## ESCENA 4 · «Te sobran 2 minutos.» · B20-B26 (10,31-13,42 s)

| Tiempo | Qué pasa | Texto exacto | Entrada / salida | Efecto |
|---|---|---|---|---|
| **B20** (10,31 · golpe) | Pequeño empujón de cámara al check (scale +0,05, 0,3 s). El titular «Y te lleva / calle a calle.» sale con blur. | — | — | — |
| **B21** (10,84) | **Transición con intención.** El «20:58» de la tarjeta de abajo se separa de la tarjeta, crece y vuela al centro del lienzo (0,5 s, `latigo`, blur en tránsito), donde queda como **hora de llegada** grande (240 px, blanca, tabular, y≈840). Al mismo tiempo el móvil cae hacia abajo y hacia atrás (y +900, rotateX 30, blur 24, opacidad 0, `power3.in`, 0,5 s). | `20:58` | — | whoosh 0,85 |
| **B22** (11,35 · golpe) | Aterriza la hora (micro-rebote 1,04 → 1). Encima (y≈760), rótulo «Llegas» (40 px, gris #8A8F98). Arriba (y=330, 84 px), el **eco del gancho** en gris: «Cena a las 21:00.» | Rótulo: `Llegas` · Titular: `Cena a las 21:00.` | Blur y subida. | impacto 0,45 |
| **B23** (11,87 · golpe) | Bajo la hora (y≈1180), 84 px, Inter Display 600, «2 minutos.» en **teal**. Un único destello suave recorre «2 minutos.» (brillo de izquierda a derecha, 0,5 s). | `Te sobran 2 minutos.` | Desde scale 1,2 y blur 20 → 1 / 0, 0,4 s. | pop_agudo 0,5 |
| **B24** (12,38 · golpe suave) → B25 (12,91 · **valle de la música**) | Justo en B24, las luces bokeh se encienden un poco (opacidad +0,06 en 0,4 s): el guiño cálido de la cena cae en el golpe. Después, quietud: nada entra ni sale; la hora y el texto respiran (scale 1 → 1,02). | — | — | (sin efectos) |
| **B26 - 0,2** | Sale todo con blur 16 hacia arriba (0,3 s, `power2.in`). Los dos puntos «:» de «20:58» se quedan un instante. | — | — | — |

**Detalle:** el gancho dice «a las 21:00.» y el final responde «Cena a las 21:00. / Llegas 20:58 / Te sobran 2 minutos.»: el círculo se cierra con la promesa de la isla y se lee sin sonido.

---

## ESCENA 5 · Cierre de marca (oscuro, como `2026-12-10_2000`) · B26-B32+ (13,42-16,90 s)
- **Textos exactos (no se cambian):** `Renna.` · `Reordena tu vida.` · `Ya en el App Store` · `3 días gratis · para iPhone`.
- **Estilo oscuro:**
  - wordmark #F5F5F5 de 200 px en y=780;
  - lema 64 px en y=1010;
  - píldora clara #F5F5F5 con el texto negro en y=1140;
  - «3 días gratis» en #9A9A9A, y=1255.

| Tiempo | Qué pasa | Efecto |
|---|---|---|
| **B26** (13,42) | El **punto teal** sale del sitio de los dos puntos de «20:58» (el que se quedó), vuela con `latigo` (0,55 s) y aterriza como el punto de «Renna.». Mientras vuela, «Renna» entra letra a letra (stagger 0,06, blur 18 → 0, y+60). | whoosh 0,8 → **brillo 0,6** en B26,5 |
| **B27** (13,93) | `Reordena tu vida.` (blur y subida). | — |
| **B28** (14,44 · golpe) | Píldora `Ya en el App Store` (`back.out(2)`). | pop 0,55 |
| **B29** (14,95) | `3 días gratis · para iPhone`, fundido. | — |
| B29-B32 | Quieto. Solo el brillo teal del fondo y las luces bokeh respiran. Antes de terminar, el punto de «Renna.» hace un último latido suave en B32 (16,53), cuando termina la frase musical. | (ningún efecto) |
| **16,90** | Fin (`window.DUR = 16.90`), en el valle de la música antes del golpe de 17,25. | — |

---

## Lista de efectos de sonido (`window.SFX`, resumen)
- B0, B1 y B2: whoosh_corto 0,45-0,5
- B3: swoosh_entra 0,35
- B4: **notificacion 0,7** + impacto 0,3
- B5: pop 0,35
- B6-0,1: whoosh 0,85
- B8: swoosh_entra 0,35
- B10: tick 0,45
- B11: ding 0,5
- B12-0,02: **clic 0,9**
- B13: whoosh_grave 0,6
- B14: riser 0,25
- B16: whoosh_corto 0,5
- B18: whoosh_corto 0,5
- B19: **check 0,6** + pop 0,4
- B21-0,1: whoosh 0,85
- B22: impacto 0,45
- B23: pop_agudo 0,5
- B24-B25: nada (valle)
- B26-0,2: whoosh 0,8
- B26,5: **brillo 0,6**
- B28: pop 0,55

Sale como mucho a 2 por segundo. Todos los efectos suenan en el mismo fotograma que su animación.

## Comprobaciones para edición y encargado
1. En el fotograma de 0,25 s ya se lee «POV:».
2. A los 2,3 s la isla grande ya dice «Sal en 4 min» y se lee entera dentro de x=60-940.
3. Nada del móvil antes de B6, y nada del mapa antes de B13.
4. Las horas cuadran en todo el vídeo: barra de estado 20:41 → sal a las 20:45 → 13 min → 20:58 → cena a las 21:00 → sobran 2 min.
5. Ni pantalla de bloqueo, ni widget verde, ni rojo y verde navideño, ni 3D.
6. El texto no sale de y=250-1500 / x=60-940. Ojo con «Gira a la izquierda · Av. de los Tilos»: si no cabe, se baja a 20 px o se parte en dos líneas.
7. Todas las calles y el restaurante son inventados. El mapa usa la semilla 1211.
8. La duración es de 16,9 s y termina en el final de la frase musical.
