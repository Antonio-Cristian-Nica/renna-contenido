---
fecha: 2026-12-10
hora: 20:00
formato: 9 · Enfoque (el móvil que distrae → modo automático → las redes, fuera)
funcion: Enfoque · bloqueador de apps automático por horario (modo automático + horario fijo + apps fuera + pantalla de enfoque)
musica: money_trees.mp3
inicio_musica: 0
texto: Iba a mirar una cosa. Eran las 19:02. Son las 20:47. Hasta que lo automatizas. Viernes, 19:02. Las redes, fuera hasta las 21:00.
descripcion: Ibas a mirar una cosa y se te fue la tarde. Con Enfoque eliges tu horario de estudio y Renna bloquea las apps que te distraen, sin que tengas que acordarte.
---

# Guion · "Iba a mirar una cosa." · 2026-12-10 20:00

**Mensaje único (sin sonido):** el móvil te roba la tarde, pero Renna bloquea las redes solo, a tu hora de estudio.

## Datos generales

**Duración:** 17,6 s (de 0 a B(21) = 17,62 s).
- La pista se queda casi en silencio a partir de 17 s (energía 0,02), así que el corte cae en el final de frase.

**Lienzo:** 1080×1920.
- Todo el texto va entre y=250 e y=1500, y entre x=60 y x=940.
- El móvil puede pasarse de esa zona, pero ningún texto suyo que haya que leer.

**Paleta:**
- Fondo #0A0A0A.
- UN brillo morado #AC58E2 muy difuminado (950 px, blur 150 px, opacidad 0,18 → 0,35 en el clímax), más grano al 4 %. Como `produccion/modelo`, pero con una sola mancha.
- Texto #F5F5F5 y gris #8A8A8A.
- Acento único morado **#AC58E2**. Nada más tiene color. Las apps inventadas van en grafito con un tinte apagado.
- En el cierre, el punto del wordmark es teal (es la marca).

**Tipografía:** Inter Display 800.
- Palabras sueltas de 150-180 px.
- Titulares de 2 líneas a 104-112 px, letter-spacing -4 px.
- Cejas en Inter 500, 30 px.

## Beats REALES

`money_trees` (71,8 bpm, `inicio_musica` 0, así que no se resta nada). Se usan los beats tal cual y los medios beats para lo rápido. En la escena:
```
const BT=[0.14,0.95,1.79,2.62,3.44,4.27,5.11,5.94,6.78,7.62,8.45,9.31,10.1,10.96,11.77,12.61,13.44,14.28,15.12,15.95,16.79,17.62];
const B=(n)=>{const i=Math.floor(n),f=n-i;return +(BT[i]+(BT[i+1]-BT[i])*f).toFixed(3);};
```

| beat | s | beat | s | beat | s |
|---|---|---|---|---|---|
| B0 | 0,14 | B7,5 | 6,36 (golpe) | B13 | 10,96 (golpe) |
| B1 | 0,95 | B8 | 6,78 | B14 | 11,77 |
| B2 | 1,79 | B8,5 | 7,20 | B14,5 | 12,19 |
| B3 | 2,62 | B9 | 7,62 | B15 | 12,61 |
| B3,5 | 3,03 | B9,5 | 8,04 | B16 | 13,44 |
| B4 | 3,44 | B10 | 8,45 | B17 | 14,28 |
| B4,5 | 3,86 | B10,5 | 8,88 (golpe 8,87) | B18 | 15,12 |
| B5 | 4,27 | B11 | 9,31 | B19 | 15,95 |
| B6 | 5,11 | B12 | 10,10 | B20 | 16,79 (golpe final) |
| B6,5 | 5,53 | B12,5 | 10,53 | B21 | 17,62 = FIN |

**Frases musicales** (compases de 4 beats):
- gancho B0-B4;
- caos B4-B6;
- solución B6-B12;
- remate B12-B16;
- marca B17-B21.

Cada bloque arranca en un cambio de compás o en un golpe fuerte.

---

## ESCENA 1 · Gancho: "Iba a mirar una cosa." (B0 → B3,5 · 0,14-3,03 s)
**Qué se ve:** fondo negro, el brillo morado a la izquierda muy tenue, nada más. Palabras solas en el centro (y≈820-960).

**Fotograma 0:** se ve solo el fondo con el brillo, como en `modelo-pro`. Sin pantalla en blanco: el brillo ya se mueve.

**B0 (0,14) · «Iba a mirar»**
- Blanco, 150 px, centrado en y=860.
- Entra con escala 1,25 → 1 y blur 24 → 0 en 0,32 s.

**B1 (0,95) · «una cosa.»**
- Sale lo anterior: escala 0,85 y blur 16 en 0,22 s, desde B1 − 0,12.
- Entra **«una cosa.»** en **morado #AC58E2**, 170 px, en el mismo sitio y con la misma entrada.
- Es la palabra clave: la ironía.

**B2 (1,79) · el reloj**
- «una cosa.» sale hacia arriba con latigazo (y −300, blur 30) en 0,3 s.
- Entra el bloque de reloj:
  - ceja **«Eran las»** (Inter 500, 40 px, #8A8A8A, en y=700);
  - debajo, **«19:02»** gigante: Inter Display 300 (fino, como el reloj de la pantalla de bloqueo), 300 px, blanco, en y=760-1060.
  - Entra con blur 30 → 0 y escala 1,3 → 1.

**B2,5 → B3 (2,21 → 2,62) · el reloj rueda**
- Los minutos y las horas pasan muy rápido: 19:02 → 19:18 → 19:41 → 20:05 → 20:26 → 20:47.
- Cambian a pasos con TextPlugin (6 valores en 0,4 s), con blur vertical de 8 px mientras rueda.
- A la vez, la ceja hace fundido a **«Son las»**.

**B3 (2,62) · «20:47» clava**
- Pequeño sacudón (x ±12, 5 repeticiones, 0,04 s).
- El brillo morado sube de 0,18 a 0,3 de opacidad.
- **Texto exacto:** «Iba a mirar» · «una cosa.» · «Eran las» · «19:02» → «Son las» · «20:47».

**Salida (B3,5, 3,03)**
- El bloque «Son las 20:47» se encoge (escala 0,22) y sube volando a y≈680, donde estará el reloj de la pantalla de bloqueo del móvil.
- **Transición con intención: el reloj gigante se convierte en el reloj del móvil.**

## ESCENA 2 · El caos: notificaciones que se amontonan (B3,5 → B6 · 3,03-5,11 s)
**Qué se ve:** un iPhone oscuro (`renna.ui.movil`) con la pantalla de bloqueo negra con un brillo morado leve.
- Reloj «20:47» (Inter Display 300, ~150 px dentro del móvil) y fecha «Jueves, 10 de diciembre».

**Entrada del móvil (B3,5 → B4)**
- Sube desde abajo (y +1300 → 0), en `rotationY −22 → −8` y `rotationX 10 → 4`, con blur 26 → 0.
- Latigazo de 0,55 s que **clava en B4 (3,44)**.
- Posición: centrado, x=270, top≈430, escala **1,12** (revisor: así las notificaciones se leen en el lienzo).
- **Legibilidad (revisor):** en el lienzo final, el título de cada notificación mide ≥ 26 px y el cuerpo ≥ 24 px. Como mucho 4 notificaciones nítidas a la vez; el resto, desenfocadas y saliendo por abajo. Ningún texto de notificación por debajo de y=1500.

**Notificaciones**
- Son `.noti-ios` de cristal oscuro, como en `notificaciones_cristal_oscuro.jpg`.
- Caen desde arriba dentro del móvil y empujan a las anteriores. Cada una entra con un rebote corto (`back.out(1.6)`) y blur 12 → 0.
- Ritmo que acelera:

| beat | seg. | app (icono grafito con glifo) | texto exacto |
|---|---|---|---|
| B4 | 3,44 | **Lumo** (▶) | «Lumo · Tienes 12 vídeos nuevos» |
| B4,5 | 3,86 | **Charla** (bocadillo) | «Charla · Grupo "Piso 3º": 48 mensajes» |
| B5 | 4,27 | **Pikko** (círculo) | «Pikko · 3 amigos han subido historias» |
| B5,25 | 4,48 | **Lumo** | «Lumo · En directo ahora» |
| B5,5 | 4,69 | **Vista+** (rombo) | «Vista+ · Sigue viendo: episodio 4» |

- Apps y textos **inventados**, sin logos ni colores de marcas reales. Iconos de 64 px en degradado grafito (#2B2B2E → #1B1B1D) con un glifo blanco al 80 %.

**La pila de notificaciones**
- Desde B4,5, la pila se desborda: las de abajo se desenfocan (profundidad de campo, blur 4-8 px) y salen por el borde inferior del móvil.
- En B5,5, contador en la esquina superior derecha de la pila: **«+37»**. Es una píldora gris, Inter 600, 26 px, que salta con `back.out(3)`.

**Cámara:** muy lenta. Escala 1,0 → 1,06 y `rotationY −8 → −4` entre B4 y B6.

**Sin titular.** Hay aire para que se lean las notificaciones. Son el texto de la escena.

**Salida (B6 − 0,1)**
- Latigazo horizontal de todo el contenido de la pantalla hacia la izquierda (x −700, blur 30, 0,35 s, ease `latigo`).
- El móvil gira rotationY −8 → +10 como un barrido de cámara.

## ESCENA 3 · El interruptor: "Hasta que lo automatizas." (B6 → B8 · 5,11-6,78 s)
**Qué se ve:** dentro del mismo móvil, la pantalla **Enfoque** recreada de `enfoque.jpg`, en oscuro:
- ceja «Bloqueador de apps»;
- título «Enfoque» (Inter Display 700);
- tarjeta «Modo automático» con escudo morado, subtítulo «Apagado», el texto «Las redes campan a sus anchas.» y el interruptor apagado;
- debajo, el segmento «Concentración | Desconexión» con Concentración activa;
- abajo, `tabs("enfoque")`.

**B6 (5,11):** la pantalla entra desde la derecha con latigazo (x +700 → 0, blur 30 → 0). Es la continuación del barrido. Barra de estado: «20:48» (sigue siendo el mismo jueves).

**Móvil**
- Baja a top≈620 para dejar sitio al titular.
- Escala 0,98, `rotationY +10 → −6` lento (1,6 s, `sine.inOut`).

**B6,5 (5,53) · titular**
- Arriba, en y=300-520, 2 líneas, 108 px, blanco: **«Hasta que»** / **«lo automatizas.»**
- «lo automatizas.» va en **morado**.
- Entra con y +40 → 0 y blur 16 → 0, 0,5 s.

**B7 (5,94):** entra el cursor (círculo blanco de 44 px al 85 %, con sombra), deslizándose desde abajo a la derecha hasta el interruptor (0,4 s, ease `power3.out`).

**B7,5 (6,36, golpe fuerte) · PULSA**
- El cursor se encoge (escala 0,8, yoyo).
- El **knob del interruptor** se desliza a la derecha (0,22 s, `back.out(2)`) y el fondo pasa de #3A3A3A a **#AC58E2**.
- Ojo, edición: en el kit el knob es `::after`. Hay que hacerlo con un `<span>` real para poder animarlo.
- El escudo de la tarjeta hace un pulso de brillo (box-shadow morado de 0 a 40 px y vuelta).
- El brillo de fondo late +0,1.
- Textos que cambian con fundido de 0,2 s:
  - subtítulo «Apagado» → **«Encendido»**;
  - texto de la tarjeta → **«Las redes, en pausa en tus horarios.»**

**Cámara:** al pulsar, micro empujón (escala +0,04 en 0,15 s, yoyo).

## ESCENA 4 · El horario: días al beat (B8 → B11,5 · 6,78-9,71 s)
**B8 (6,78)**
- El contenido de la pantalla hace scroll hacia arriba (y −420 en 0,45 s, ease `suave`) hasta la tarjeta **«Horario fijo · Se repite cada semana»**, que tiene su propio interruptor ya en morado.
- A la vez, la cámara se acerca: móvil a escala 1,14, con `rotationX 4` y `rotationY −4`.
- La tarjeta queda centrada en el lienzo, en y≈1000-1300.

**B8 · titular**
- El titular cambia: el anterior sale con blur, y entra el nuevo en y=300-520, 2 líneas, 104 px.
- **Texto:** **«De lunes a viernes,»** / **«de 19:00 a 21:00.»**
- «de 19:00 a 21:00.» va en morado.

**Chips de días (`.dia-chip`, de gris a morado)**
- Uno por medio beat. Cada uno salta con escala 0,6 → 1,15 → 1 (`back.out(3)`) y un mini destello morado.

| chip | beat | seg. |
|---|---|---|
| **L** | B8,5 | 7,20 |
| **M** | B9 | 7,62 |
| **X** | B9,5 | 8,04 |
| **J** | B10 | 8,45 |
| **V** | B10,5 | 8,88 (golpe) |

- S y D se quedan en gris.

**B11 (9,31)**
- Los campos «Desde» y «Hasta» ruedan como un selector de iOS, de --:-- a **«19:00»** y a **«21:00»**.
- Es un TextPlugin de 3 pasos en 0,3 s, con blur vertical.

**Cámara:** deriva lenta (y −20, 1,5 s).

## ESCENA 5 · Apps fuera, bajo llave (B11,5 → B13,5 · 9,71-11,37 s)
**B11,5 (9,71)**
- Sale el titular.
- El móvil se aleja y se desenfoca, para dar profundidad de campo: escala 0,9, blur 6 px, opacidad 0,5, y +80.

**B12 (10,10, golpe) · las 3 apps salen del móvil**
- Los iconos inventados (**Lumo, Charla, Pikko**) salen hacia el espectador, delante del móvil.
- Son de 170 px, grafito con glifo, con un borde de cristal fino rgba(255,255,255,.12) y una sombra suave.
- Quedan en un arco en y≈900: x 250, 540 y 830, con rotaciones −8°, 0° y +8°.
- Entran con blur 20 → 0 y escala 0,4 → 1, con 0,08 s de stagger.

**B12 · titular nuevo**
- En y=300-520, 108 px: **«Tus 3 apps,»** / **«bajo llave.»** («bajo llave.» en morado).

**B12,5 (10,53)**
- Las 3 apps se aspiran hacia el centro (x 540, y 1000): escala → 0,2, blur 10, ease `power3.in`, 0,35 s.
- Desde el centro aparece un **candado grande** (`icono("candado", "#AC58E2", 220)`), con la anilla abierta (desplazada y −30).

**B13 (10,96, golpe) · se cierra**
- La anilla del candado baja y se cierra: y −30 → 0 en 0,12 s.
- Anillo de onda morado (círculo de 220 → 520 px, opacidad 0,5 → 0, 0,6 s).
- Sacudón de 3 px.

**Pequeño en gris bajo el candado** (y=1180, Inter 500, 34 px): **«Apps fuera · 3 apps»**.
- Es el texto real de la app, que ancla que es una función de Renna.

## ESCENA 6 · Clímax: intentas abrir una (B13,5 → B16,75 · 11,37-14,07 s)
**B13,5 (11,37)**
- El candado y el texto salen con blur.
- El móvil vuelve al frente y nítido: escala 1,0, `rotationY −6`, top≈560.
- Ahora muestra una **pantalla de inicio oscura** inventada: rejilla 4×3 de iconos grafito, con Lumo arriba a la izquierda y un candado mini morado en su esquina. Hora **«19:02»** en la barra de estado.
- **Salto al día siguiente (revisor, coherencia y remate):** arriba, en y≈260, entra una ceja **«Viernes, 19:02»** (Inter 500, 34 px; «Viernes,» en #8A8A8A y «19:02» en blanco), con blur 12 → 0 en 0,3 s. Es la MISMA hora del gancho: ayer a las 19:02 se perdió la tarde; hoy, a las 19:02, el bloqueo ya está puesto. Se queda hasta la salida de la escena.
- Así el horario (L-V 19:00-21:00), la ceja («Viernes, 19:02»), la pantalla de enfoque («Hasta las 21:00») y el titular («hasta las 21:00.») cuadran entre sí, y el bloqueo protege la tarde entera, no 9 minutos.

**B14 (11,77) · el cursor pulsa Lumo**
- El cursor entra y pulsa el icono de Lumo (escala 0,8, yoyo).
- El icono se expande a pantalla completa (zoom tipo iOS, 0,3 s).

**B14,5 (12,19) · pantalla de enfoque**
- En vez de abrirse la app, **choca** contra la **pantalla de enfoque**. Es un rebote: el contenido se encoge a 0,96 y vuelve a 1, con un sacudón horizontal de 3 repeticiones.
- La pantalla, nueva, se construye en la escena:
  - fondo negro con un brillo morado arriba;
  - escudo grande `icono("escudo", "#AC58E2", 120)` con resplandor;
  - debajo, «Ahora toca:» (Inter 500, 26 px, #8A8A8A);
  - **«Estudio · tema 4»** (Inter Display 700, 46 px, blanco);
  - «Hasta las 21:00» (Inter 500, 24 px, #8A8A8A);
  - abajo, botón gris «Volver».

**Golpe 12,82 · titular clímax** (revisor: se mueve de B15 = 12,61 al golpe fuerte real 12,82 de musica.json)
- En y=330-550 (debajo de la ceja), 2 líneas, 112 px: **«Las redes, fuera»** / **«hasta las 21:00.»**
- «hasta las 21:00.» va en morado.
- Entra palabra a palabra con blur (SplitText words, stagger 0,06).

**Cámara**
- Empuje lento hacia la pantalla de enfoque: escala 1,0 → 1,1 entre 12,82 y B16,75, con `rotationY −6 → 0`.
- El brillo de fondo llega a su máximo (0,35).

**B16 (13,44):** el escudo late una vez (escala 1,08, yoyo). Es el último acento antes de la marca.

**Salida (B16,75 − 0,2 ≈ 13,87)**
- El titular sale con blur hacia arriba.
- El móvil cae (y +900, blur 20, `power3.in`, 0,5 s).
- **El escudo morado de la pantalla de enfoque se encoge y vuela al sitio del punto del wordmark**, y cambia a teal en el trayecto. Es la transición con intención, igual que el punto de `modelo-pro`.

## ESCENA 7 · Cierre de marca en oscuro (B17 → B21 · 14,28-17,62 s)
**Fondo:** se queda #0A0A0A. El brillo morado baja a 0,15 y aparece un segundo brillo teal muy leve detrás del wordmark (opacidad 0,12).

**Textos IDÉNTICOS a `modelo-pro`**, con la misma maquetación y colores invertidos:

| beat | seg. | elemento | texto exacto | estilo y entrada |
|---|---|---|---|---|
| **B17** | 14,28 | wordmark | **«Renna.»** | claro #F5F5F5, 200 px, y≈820. Punto teal #24B6A9. Las letras entran con SplitText chars, y 60 → 0, blur 18 → 0, stagger 0,06. El punto llega primero, volando desde el escudo. |
| **B18** | 15,12 | lema | **«Reordena tu vida.»** | 64 px, #F5F5F5, top 1010. |
| **B19** | 15,95 | píldora | **«Ya en el App Store»** | fondo #F5F5F5, texto #0B0B0B, 40 px, top 1140. Entra con escala 0,85 → 1 y `back.out(2)`. |
| **B19,5** | 16,37 | subtexto | **«3 días gratis · para iPhone»** | 30 px, #8A8A8A, top 1255. |

**B20 (16,79, golpe final):** el punto teal hace un pulso suave (escala 1,25, yoyo), y nada más.

**B20 → B21 (16,79-17,62):** quieto. La música cierra la frase. **FIN a 17,62 s.**

---

## Notas para edición
- **Privacidad:**
  - apps (Lumo, Charla, Pikko, Vista+), grupo «Piso 3º», «Estudio · tema 4» y horas: todo inventado;
  - los glifos de Lumo (▶) y Pikko (círculo) van en blanco sobre grafito: nada de rojo, ni anillo degradado de historias, ni nada que recuerde a YouTube o Instagram;
  - ninguna marca real ni nada que se le parezca en icono o color;
  - de `enfoque.jpg` solo se copia la estética (sus horas 10:00-12:00 no se usan).
- **Nada aparece antes de tiempo:**
  - todos los `fromTo` posteriores llevan `immediateRender: false`;
  - pantallas, chips y candado empiezan con opacidad 0, o fuera del móvil.
- **Desenfoque de movimiento** en cada latigazo: el reloj volando, la entrada del móvil, el barrido de la Escena 2 a la 3, las apps aspiradas y el escudo que se convierte en punto.
- **Legibilidad:** los textos de las notificaciones y de la pantalla de enfoque tienen que leerse en el móvil a 1080 px de ancho. Si hace falta, se sube la escala del móvil y no se baja la letra.
- Un solo acento morado en todo el vídeo. El teal solo aparece en el punto de la marca.
