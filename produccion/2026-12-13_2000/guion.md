---
fecha: 2026-12-13
hora: 20:00
formato: 3 · Antes / después (reto con reloj de 3 s → cabeza en caos, a oscuras → cortina que enciende la luz → la vista mes se enfoca y la semana se coloca → el miércoles en la vista Día → giro: el punto coral del 16 → recompensa → marca)
funcion: Ritual del domingo (chip «Ritual 19:00» de la vista mes) + vista Día + Fechas clave (punto y leyenda en la vista mes)
musica: chill_1.mp3
inicio_musica: 4.05
texto: Di qué tienes el miércoles. Sin mirar el móvil. 3 · 2 · 1. ¿Nada? Normal. Domingo, 19:00. La semana, colocada. El miércoles: Entrega del informe · Estudio · tema 5 · Cena con amigos. ¿Y el examen? ¿Has acertado? Guárdalo para el domingo que viene.
descripcion: ¿Te ha salido a la primera o te has quedado en blanco? Un rato el domingo a las 19:00 con la semana delante y el miércoles deja de pillarte por sorpresa. Guárdalo para el domingo que viene, o mándaselo a quien siempre pregunta «¿eso era esta semana?».
---

# Guion · «Di qué tienes el miércoles.» · domingo 2026-12-13 20:00

**Idea:** la ELEGIDA de `idea.md`. **Gancho:** el n.º 1 de `notas.md` (reto).
**Mensaje único (se entiende sin sonido):** sin mirar no sabes qué tienes el miércoles; con el ritual del domingo, sí. Y además te recuerda lo que se te había olvidado.
**Mejora del día que aplica:**
- reto con el texto **entero y legible en el fotograma 0**, sin entrada lenta;
- 3 s para intentarlo;
- respuesta y recompensa al final, que obligan a llegar al último segundo;
- 13,85 s.

**Lo que NO se repite:**
- ni contador numerado 1/3, ni lista, ni marcador (son de las 14:00);
- ni pantalla de bloqueo, ni widget, ni reloj gigante de iOS (fueron de ayer a las 20:00);
- ni «Tiempo libre» (ayer a las 14:00);
- acento coral, no teal (ayer, teal en las dos).

---

## Fijo para todo el vídeo

- **Lienzo:** 1080×1920.
- **Dos mundos de luz** (el antes/después se lee también por la luz):
  - **ANTES (escenas 1-2), oscuro:**
    - fondo #0A0A0A con un brillo coral muy tenue (radial #E5484D al 10 %, 1100 px, `blur(160px)`) abajo a la izquierda y otro lavanda (#5B4BC4 al 10 %) arriba a la derecha;
    - grano al 4 % (como `produccion/modelo`);
    - los brillos respiran (deriva de 120 px, `sine.inOut`).
  - **DESPUÉS y CIERRE (escenas 3-6), claro, como `modelo-pro`:**
    - #F3F5FA con tres manchas `blur(120px)`: teal #BDEBE5 arriba a la izquierda, lavanda #D8D2FF a la derecha y azul #BCD3FF abajo; respiran todo el rato.
- **Paleta:**
  - textos #F5F5F5 sobre oscuro y #0B0B0B sobre claro; gris #8A8F98 (oscuro) / #9AA0AE (claro);
  - **acento ÚNICO: coral #E5484D**. Solo en: «miércoles» del gancho, el arco del reloj, el punto del 16 y la leyenda «Examen de inglés» de la vista mes, y «¿Y el examen?»;
  - el punto de la marca, teal #24B6A9 (cierre fijo).
- **Interfaz de Renna recreada** (estética de `dia_bloques.jpg` y `calendario_mes.jpg`, datos inventados):
  - tarjeta oscura #111 / #151515, radio 44, borde 1 px rgba(255,255,255,.06), sombra `0 60px 120px rgba(40,50,90,.30)`;
  - bloques de día como en `dia_bloques.jpg`: relleno oscuro tintado y **barra de color de 6 px a la izquierda**. Para contener la paleta, **todos los bloques normales van en la misma familia gris azulada**: relleno #1C2731, barra #5C8BAE, texto #F5F5F5, hora #8A8F98, candado opcional en gris. **El coral queda solo para la Fecha clave.**
  - chip «Ritual 19:00» como en `calendario_mes.jpg`: píldora rgba(255,255,255,.08) con icono de reloj y texto #E6E6E6, junto al chip `Horario`.
  - **Revisor · fidelidad:** solo se usan pantallas que existen en las capturas: **vista mes** (`calendario_mes.jpg`) y **vista Día** como hoja (`dia_bloques.jpg`). El Ritual del domingo solo existe en la app como el chip «Ritual 19:00»: se ilumina, pero **no se inventa su pantalla ni lo que hace al pulsarlo**.
  - **Sin teléfono:** la interfaz va como tarjetas flotantes en 2,5D, al estilo `relay_producto_tarjetas.jpg` / modelo-pro escena 4. Así se lee más grande.
- **Tipografía:**
  - Inter Display 600 con `tabular-nums`;
  - gancho de 120-130 px (`letter-spacing` -5 px; **cada línea ≤ 860 px de ancho**, ajustar el tamaño hasta que quepa);
  - titulares de 84-110 px, 2 líneas como mucho;
  - interfaz en Inter 500/600 (a escala de lienzo: títulos de bloque ≥ 34 px y horas ≥ 26 px).
- **Zona segura:** todo el texto importante en y=250-1500 y x=60-940. Los textos centrados van en x=500 (no en 540), con ancho máximo de 880 px.
- **Movimiento:**
  - curvas `suave` (0.22,1,0.36,1) y `latigo` (0.7,0,0.2,1);
  - todo lo rápido, con `blur` de 14-30 px;
  - profundidad de campo: lo de atrás, desenfocado;
  - inclinación 2,5D solo con CSS (`perspective` 2400 px, rotateX/Y ≤ 20°). **Nada de 3D.**
  - `immediateRender: false` en todos los `fromTo` posteriores: nada de las escenas 3-5 puede asomar antes de tiempo.
- **Datos (inventados, sin nombres de personas):**
  - domingo 13 → **semana del 14 al 20 de diciembre**; **miércoles 16 de diciembre**;
  - miércoles:
    - `09:00 – 10:00 · Entrega del informe`;
    - `17:00 – 19:00 · Estudio · tema 5`;
    - `20:45 · Cena con amigos · Café Aurora`;
    - Fecha clave: `Examen de inglés` (todo el día; sin hora, como marca de fecha clave).
  - No se usan 21:00, 20:30 ni 21:30 (ya salieron como texto en reels anteriores).

---

## Música y tiempos

**Pista:** `chill_1.mp3` (familia chill: ritual del domingo), con **`inicio_musica: 4.05`**.
- No es la de las 14:00 (langease o dropbox) ni la de ayer a las 20:00 (apple_music_concept). Es la primera chill de la semana.
- **Por qué 4,05:**
  - la pista se para en seco en 3,50-4,05 y vuelve con un golpe en 4,10-4,11: el vídeo arranca justo en ese ataque (fotograma 0,06), y no hay silencio al principio;
  - en 9,75-10,15 la pista **se para del todo** (vídeo 5,70-6,10) y vuelve con un golpe en 10,25 (vídeo **6,20**). Ese silencio es la **cortina**: el caos de la cabeza se calla y vuelve la música con el orden;
  - la frase se apaga en 17,25-17,90 y la siguiente arranca en 18,20. El vídeo acaba en 17,90 de la pista, **`window.DUR = 13.85`**, en el final de frase y sin cortar ningún golpe.
- **Beats relativos al vídeo** (beat de `musica.json` − 4,05). B10 cae dentro del silencio: no suena, pero se usa como marca de tiempo. **R** = golpe de vuelta (pista 10,25).

```
const BT=[0.06,0.66,1.24,1.78,2.36,2.92,3.50,4.10,4.66,5.26,5.84,6.40,6.96,7.51,8.09,8.70,9.26,9.84,10.42,11.02,11.53,12.04,12.60,13.11,13.64];
const R = 6.20;   // golpe de vuelta tras el silencio
// B(n) interpolado (fracciones permitidas), como en 2026-12-12_2000
```

| n | s | n | s | n | s | n | s |
|---|---|---|---|---|---|---|---|
| 0 | 0,06 | 7 | 4,10 | 14 | 8,09 | 21 | 12,04 |
| 1 | 0,66 | 8 | 4,66 | 15 | 8,70 | 22 | 12,60 |
| 2 | 1,24 | 9 | 5,26 | 16 | 9,26 | 23 | 13,11 |
| 3 | 1,78 | 10 | 5,84 *(silencio)* | 17 | 9,84 | 24 | 13,64 |
| 4 | 2,36 | **R** | **6,20** | 18 | 10,42 | fin | **13,85** |
| 5 | 2,92 | 11 | 6,40 | 19 | 11,02 | | |
| 6 | 3,50 | 12 | 6,96 | 20 | 11,53 | | |

- **Golpes fuertes (vídeo):** 0,06 (B0) · 1,24 (B2) · 1,96 · 4,24 · 5,03 · **6,20 (R)** · 7,51 (B13) · 8,07 (B14) · **9,81 (B17)** · 10,58 · **11,04 (B19)** · 13,55.
- **Energía:** constante de 0 a 5,5; la música cae en 5,5-5,7; **silencio en 5,70-6,10**; vuelve en 6,20; se apaga suave en 13,2-13,85.

**Mapa del vídeo:**

| Escena | Beats | Segundos |
|---|---|---|
| 1 · Reto + reloj | B0-B6 | 0-3,50 |
| 2 · Antes: la cabeza | B6-B10 | 3,50-5,84 |
| Cortina | silencio | 5,70-6,20 |
| 3 · Después: domingo 19:00, la semana se coloca (vista mes) | B10-B13 | 5,84-7,51 |
| 4a · El miércoles (vista Día) | B13-B15,5 | 7,51-8,98 |
| 4b · Giro: ¿Y el examen? | B15,5-B18 | 8,98-10,42 |
| 5 · Recompensa | B18-B20 | 10,42-11,55 |
| 6 · Marca | B20-fin | 11,55-13,85 |

---

## ESCENA 1 · Reto + reloj de 3 s · B0-B6 (0,00-3,50 s) · OSCURO

**Fotograma 0 (t = 0,000): el gancho YA ESTÁ entero, quieto y nítido.** Sin entrada, sin fundido y sin blur. Lo único que se mueve después es el reloj.

| Elemento | Posición | Texto exacto | Estilo |
|---|---|---|---|
| Etiqueta | centrada en x=500, y≈300 | `RETO` | píldora con borde 1,5 px rgba(255,255,255,.25), Inter 600, 30 px, `letter-spacing` 4 px, #F5F5F5 |
| Titular, línea 1 | y≈420-550 | `Di qué tienes` | Inter Display 600, 120-130 px, #F5F5F5 |
| Titular, línea 2 | y≈560-690 | `el miércoles.` | igual; **«miércoles» en coral #E5484D** |
| Subtítulo | y≈760 | `Sin mirar el móvil.` | Inter Display 500, 64 px, #8A8F98 |
| Reloj | centro en (500, 1120), Ø 300 px | número `3` dentro | anillo de 10 px: pista rgba(255,255,255,.10) y **arco coral** que empieza lleno; número Inter Display 600, 150 px, #F5F5F5, `tabular-nums` |

**Cuenta (el arco coral se vacía en sentido horario, de forma lineal, de B0 a B6; los números cambian en golpe):**

| Tiempo | Qué pasa | Texto | Entrada / salida | SFX |
|---|---|---|---|---|
| **B0** (0,06 · golpe) | El arco empieza a vaciarse. «miércoles» hace un pulso mínimo (scale 1 → 1,03 → 1, 0,3 s). | `3` (ya estaba) | — | tick 0,55 |
| **B2** (1,24 · golpe) | El 3 rueda hacia arriba y sale (y -60 %, `blur` 14, 0,22 s, `latigo`). El 2 entra desde abajo. El anillo late (scale 1,04 → 1). | `2` | Rueda vertical. | tick 0,55 |
| **B4** (2,36) | Igual que en B2. El brillo coral del fondo sube un 4 %. | `1` | Rueda vertical. | tick 0,6 |
| B4 → B6 | El arco termina de vaciarse. La cámara empuja muy lento (scale 1 → 1,03 desde B0). | — | — | riser 0,25 (arranca en B6-1,45 para que el pico caiga en B6) |

**Lectura sin sonido:** «RETO · Di qué tienes el miércoles. Sin mirar el móvil. 3, 2, 1». Hay 3,4 s para intentarlo.
**Comprobación:** el fotograma 0 de la película ya muestra las 4 piezas legibles.

---

## ESCENA 2 · Antes: la cabeza en caos · B6-B10 (3,50-5,84 s) · OSCURO

**Transición con intención (B6 - 0,08):**
- el reloj llega a 0 y **revienta hacia fuera** (scale 1,4, `blur` 24, opacidad 0, 0,3 s);
- «Di qué tienes el miércoles.» **se deshace**: cada palabra sale disparada en una dirección distinta con `blur` 20 (0,35 s, `latigo`, con semilla `renna.rng(13)`);
- **esas palabras rotas se convierten en los fragmentos de duda** (escena siguiente).
- Sale también «RETO» y el subtítulo.

| Tiempo | Qué pasa | Texto exacto | Entrada / salida | SFX |
|---|---|---|---|---|
| **B6** (3,50) | En el centro (y≈760), 170 px, #F5F5F5. Micro temblor de 0,15 s (x ±8). | `¿Nada?` | Desde scale 1,4 y `blur` 30 → 1 / 0, 0,3 s. | **impacto 0,6** |
| **B6,5** (3,80) | Debajo (y≈930), 84 px, gris #8A8F98. | `Normal.` | Sube desde y+30 con `blur` 14 → 0, 0,3 s. | — |
| **B7** (4,10 · golpe 4,24) | **La cabeza en caos.** «¿Nada? Normal.» retrocede (scale 0,9, `blur` 4, opacidad 0,7). Empiezan a flotar fragmentos de duda alrededor, a **distintas profundidades**: los de delante, grandes y casi nítidos (`blur` 1-2); los de detrás, pequeños y muy borrosos (`blur` 8-14, opacidad 0,35). Todos derivan despacio y se cruzan (x/y ±60, rotación ±4°, `sine.inOut`). | Fragmento 1 (delante, 64 px, arriba a la izquierda, y≈380): `¿era el jueves?` | Cada fragmento entra desde scale 1,3 y `blur` 24 → su `blur` de profundidad, 0,35 s. | whoosh_corto 0,45 |
| **B7,5** (4,38) | Segundo fragmento (detrás, 48 px, derecha, y≈1180, `blur` 6). | `¿la entrega cuándo era?` | Ídem. | — |
| **B8** (4,66) | Tercer fragmento (delante, 60 px, abajo a la izquierda, y≈1320). | `¿cena… o comida?` | Ídem. | whoosh_corto 0,4 |
| **B8,5** (4,96) | Cuarto fragmento (detrás, 44 px, arriba a la derecha, y≈300, `blur` 10). | `¿tenía gym?` | Ídem. | — |
| **B9** (5,26) | Quinto fragmento (delante, 56 px, centro-derecha, y≈1050). **Todos los fragmentos aceleran la deriva** (la cabeza se agobia). Se añaden 6-8 «fantasmas» ilegibles (rayas de texto gris de 20-40 px, `blur` 16) para llenar sin saturar. | `mañana lo miro` | Ídem. | glitch 0,3 |

**Composición:** como mucho 5 fragmentos legibles a la vez. Todos dentro de x=60-940 e y=280-1460.
**Cámara:** deriva lenta con un ligero balanceo (rotateZ -0,8° → 0,8°, scale 1,03 → 1,07). Da sensación de mareo, sin pasarse.

### Cortina · el silencio (5,50-6,20)

La música cae en 5,5 y **se calla del todo en 5,70-6,10**. Es el corte del vídeo:

| Tiempo | Qué pasa | Texto exacto | Entrada / salida | SFX |
|---|---|---|---|---|
| **5,55** | Todos los fragmentos y «¿Nada? Normal.» **son absorbidos hacia el centro** (scale 0,2, `blur` 24, 0,3 s, `power3.in`). Queda un punto de luz blanco en (500, 900). | — | — | whoosh_grave 0,55 (arranca en 5,15 para que el pico caiga en 5,6) |
| **B10** (5,84 · silencio) | **Cortina:** desde ese punto, un panel claro (el fondo #F3F5FA con sus manchas) **se abre como un iris/cortina vertical**: primero una franja de 8 px de alto que cruza la pantalla y luego se abre hacia arriba y hacia abajo hasta cubrirlo todo (0,35 s, `latigo`). **Se enciende la luz.** En el centro del panel, escrito en negro: | `Domingo, 19:00.` (110 px, #0B0B0B, centrado en x=500, y≈380). Detrás, la tarjeta del mes ya asoma desenfocada (escena 3). | Entra con la apertura: `blur` 16 → 0, y+30 → 0. | **tick 0,7** (en el silencio, solo: el reloj del domingo) + swoosh_entra 0,3 |
| **R** (6,20 · golpe de vuelta) | Vuelve la música. Debajo del titular, en gris (#9AA0AE, 64 px, y≈500): | `La semana, colocada.` | Sube con `blur` 14 → 0, 0,3 s. | (lo cubre el golpe de la música) |

---

## ESCENA 3 · Después: la semana, colocada (vista mes REAL) · B10-B13 (5,84-7,51 s) · CLARO

> **Revisor:** la «vista Semana» de 7 columnas no existe en la app y contradecía `calendario_mes.jpg`. La sustituye la **vista mes real** (la misma estética de la captura y de la escena 3 de `2026-12-11_1400`), pero **sin pulsar el segmento «Fechas clave»** (eso ya salió el 11-12). El Ritual se enseña solo como lo que es en la app: el chip `Ritual 19:00`. No se inventa una pantalla del Ritual ni un comportamiento al pulsarlo.

**Qué se ve:**
- una tarjeta grande de la app (x 90-910, y 560-1460, radio 44, #111) con inclinación suave 2,5D (rotateX 8°, rotateY -6°), **copia de la estética de `calendario_mes.jpg`**:
  - cabecera: `Calendario` (gris, 26 px) y, a la derecha, los dos chips reales `Ritual 19:00` (icono de reloj) y `Horario` (icono de flechas);
  - `Diciembre` / `2026` (Inter Display 700, 64 px, 2 líneas);
  - el segmento `Todo | Fechas clave` con **«Todo» seleccionado y quieto todo el vídeo**;
  - la cuadrícula L-M-X-J-V-S-D del 30 de noviembre al 3 de enero; **hoy, domingo 13**, con la baldosa clara de la app;
  - debajo de la cuadrícula, la zona de leyenda vacía (ahí saldrá el giro).
- Sin barra de pestañas (no hace falta y quita aire).

| Tiempo | Qué pasa | Texto exacto | Entrada / salida | SFX |
|---|---|---|---|---|
| **B10** (5,84 · silencio) | Con la apertura de la cortina, la tarjeta ya está **detrás, desenfocada** (`blur` 18, scale 0,94, opacidad 0,6). | `Domingo, 19:00.` (titular, ver cortina) | Entra con la cortina. | (los de la cortina) |
| **R** (6,20 · golpe de vuelta) | **Enfoque**: la tarjeta pasa a `blur` 0, scale 1, opacidad 1 (0,4 s, `suave`). Entra `La semana, colocada.` | — | — | (lo cubre el golpe de la música) |
| **B11** (6,40) | El chip `Ritual 19:00` **se ilumina** (fondo rgba(255,255,255,.08) → .22, scale 1 → 1,08 → 1, 0,35 s). Sin cursor y sin pulsar. | — | — | toque 0,4 |
| **B11,5** (6,68) | La **fila 14-20** se marca con una banda suave (rgba(255,255,255,.06), radio 18) que se dibuja de izquierda a derecha (0,3 s). | — | — | — |
| **B12** (6,96) | **La semana se coloca**: bajo cada número del 14 al 19 cae un punto gris azulado #5C8BAE de 8 px (desde y -40, `blur` 8 → 0, `back.out(2)`, stagger 0,06). En el **16** cae, además, un **punto coral de 8 px** al lado del gris. Es la fecha clave: discreto, sin explicar. **El giro queda sembrado aquí.** | — | — | pop 0,4 |
| B12 → B13 | Todo se asienta. La cámara empuja muy lento hacia el 16 (scale 1 → 1,05). Aparece el cursor-dedo (círculo blanco al 85 %, 64 px, sombra suave) desde abajo y se posa en el 16. | — | — | — |

**Lectura sin sonido:** «Domingo, 19:00. La semana, colocada.» + el chip del Ritual que se ilumina y la semana que se llena.

---

## ESCENA 4 · El miércoles (respuesta) y el giro · B13-B18 (7,51-10,42 s) · CLARO

### 4a · La respuesta (B13-B15,5 · 7,51-8,98)

**Vista Día** como hoja que sube (estética `dia_bloques.jpg`, con su tirador arriba; x 90-910, y 560-1460, #111, radio 44, rotateY -3°, rotateX 4°):
- **cabecera:** `Miércoles, 16 de dic.` (Inter 700, 46 px) y debajo **el subtítulo real de la app** en gris (24 px): `Toca un hueco para añadir · un bloque para verlo`. (**Fuera** la línea inventada «Fechas clave · 1».)
- **eje de horas** a la izquierda (`09:00`, `17:00`, `20:45`, gris de 26 px), con líneas guía. Las horas vacías se comprimen para que los bloques se lean grandes.
- **bloques** (relleno #1C2731, barra izquierda #5C8BAE de 6 px, radio 16):

| Bloque | Título (Inter 600, 38 px) | Línea 2 (Inter 400, 26 px, gris) |
|---|---|---|
| 1 | `Entrega del informe` | `09:00 – 10:00` |
| 2 | `Estudio · tema 5` | `17:00 – 19:00` |
| 3 | `Cena con amigos` | `20:45 · Café Aurora` |

**Titular encima de la tarjeta** (y≈300-400, 96 px, #0B0B0B): `Tu miércoles:`

| Tiempo | Qué pasa | Texto exacto | Entrada / salida | SFX |
|---|---|---|---|---|
| **B13** (7,51 · golpe) | El dedo **pulsa el 16** (scale 0,85, anillo blanco que se expande). La vista mes se hunde un poco (scale 0,96, `blur` 6) y **la hoja del día sube** desde abajo (y +1200 → 0, `blur` 24 → 0, 0,4 s, `latigo`). «Domingo, 19:00.» y «La semana, colocada.» salen hacia arriba con `blur` 14. | — | — | **clic 0,8** + **whoosh 0,7** (pico en B13 + 0,1) |
| **B13 + 0,15** (7,66) | Entra el titular. | `Tu miércoles:` | Desde scale 1,2 y `blur` 20 → 1 / 0, 0,3 s. | — |
| **B13,5** (7,80) | **Los 3 bloques se encienden en cascada** (stagger 0,1): su texto entra (y +16, `blur` 10 → 0) y la barra izquierda brilla un instante (#5C8BAE → #9CC3E0 → #5C8BAE, 0,3 s). | los 3 bloques | Escalonado. | pop 0,45 |
| **B14** (8,09 · golpe) | La hoja hace un pulso mínimo (scale 1 → 1,015 → 1). Quietud para leer **hasta 8,98 (≈1 s con los 3 bloques enteros)**. | — | — | — |

### 4b · El giro (B15,5-B18 · 8,98-10,42)

> **Revisor:** antes el giro duraba 0,58 s y dependía de una línea inventada. Ahora vuelve al **punto coral que ya se sembró en la vista mes** (UI real: punto bajo el día + leyenda bajo la cuadrícula, como «• Comida» en `calendario_mes.jpg`) y queda **legible ≈1 s (0,75 s quieto)**. Se entiende sin sonido por tres cosas a la vez: el titular coral gigante, el punto coral del 16 y la leyenda grande.

| Tiempo | Qué pasa | Texto exacto | Entrada / salida | SFX |
|---|---|---|---|---|
| **B15,5** (8,98) | **La hoja del día baja** y se va (y +1200, `blur` 20, 0,3 s, `power3.in`). A la vez, **latigazo de cámara al 16 de la vista mes** (scale 1 → 1,7 sobre el 16 y la zona de leyenda, `blur` 18 en tránsito, 0,35 s, `latigo`). «Tu miércoles:» sale hacia arriba con `blur`. | — | — | whoosh_corto 0,5 |
| **B16** (9,26) | **EL GIRO.**<br>- El punto coral del 16 late (scale 1 → 2,2 → 1,4) y deja un anillo coral que se expande.<br>- Bajo la cuadrícula aparece la **leyenda** (con el zoom se lee a ≥ 60 px efectivos): punto coral + `Examen de inglés` (blanco, Inter 600) y debajo, en gris, `Fecha clave · mié 16`.<br>- Encima de la tarjeta (y≈300-420), el **titular coral** de 120 px con micro temblor (x ±6, 4 repeticiones). | Leyenda: `Examen de inglés` / `Fecha clave · mié 16`<br>Titular: `¿Y el examen?` | Leyenda: sube desde y+20 con `blur` 12 → 0, 0,25 s. Titular: desde scale 1,4 y `blur` 30 → 1 / 0, 0,3 s. | **impacto 0,6** |
| **B17** (9,84 · golpe 9,81) | «¿Y el examen?» hace un segundo pulso (scale 1 → 1,06 → 1) con el golpe. Quietud: **titular y leyenda enteros y quietos de 9,56 a 10,30**. | — | — | (golpe de la música) |

**Lectura sin sonido:** «Tu miércoles: Entrega del informe, Estudio · tema 5, Cena con amigos… ¿Y el examen?» + el 16 marcado en coral con «Examen de inglés». Lo que no habías dicho y Renna sí tenía.

---

## ESCENA 5 · Recompensa · B18-B20 (10,42-11,55 s) · CLARO

| Tiempo | Qué pasa | Texto exacto | Entrada / salida | SFX |
|---|---|---|---|---|
| **B18 - 0,12** | La tarjeta del mes **cae hacia atrás** (scale 0,78, y +200, rotateX 14°, `blur` 14, opacidad 0,35) y se queda de fondo desenfocada; el punto coral sigue intuyéndose. «¿Y el examen?» sale hacia arriba (`blur` 14, 0,25 s). | — | 0,4 s, `power3.in`. | whoosh_grave 0,5 (pico en 10,30) |
| **B18** (10,42) | En el centro (y≈620-840), 2 líneas de 130 px, #0B0B0B. | `¿Has` / `acertado?` | Desde scale 1,25 y `blur` 24 → 1 / 0, 0,25 s. | — |
| **B18 + 0,15** (10,57 · golpe 10,58) | Debajo (y≈980-1160), 2 líneas de 72 px, #0B0B0B. A su izquierda, en la primera línea, el **icono de guardar** de Instagram (marcador, contorno negro, 56 px). | `Guárdalo para` / `el domingo que viene.` | Sube desde y+30 con `blur` 14 → 0, 0,25 s. | pop 0,4 |
| **B19** (11,02 · golpe 11,04) | **El marcador se rellena** de negro (de abajo arriba, 0,15 s) y hace un pop (scale 1 → 1,25 → 1, `back.out(3)`). | — | — | **pop_agudo 0,6** |
| B19 → B20 | Quietud. | — | — | — |

**Comprobación:** «¿Has acertado? Guárdalo para el domingo que viene.» entero y quieto de 10,82 a 11,55 (y legible desde 10,65).

---

## ESCENA 6 · Cierre de marca (claro, textos fijos de `modelo-pro`) · B20-fin (11,55-13,85 s)

> **Revisor · decisión sobre el cierre:** el de antes duraba ~2 s y «3 días gratis · para iPhone» solo se veía 0,6 s: es la frase que convierte y no se puede quedar en un parpadeo. Se adelanta medio beat largo (de B20,7 a B20) y se comprime la secuencia: el cierre dura **2,3 s** y la CTA completa queda **quieta 1,1 s**. No se alarga el vídeo (13,85, final de frase).

**Textos exactos (no se cambian):** `Renna.` · `Reordena tu vida.` · `Ya en el App Store` · `3 días gratis · para iPhone`.
**Estilo `modelo-pro`:**
- wordmark #0B0B0B de 200 px en y=780;
- lema de 64 px en y=1010;
- píldora negra con texto claro en y=1140;
- «3 días gratis · para iPhone» en #7A8090, y=1255.

| Tiempo | Qué pasa | SFX |
|---|---|---|
| **B20** (11,55) | Sale todo hacia arriba con `blur` 16 (0,25 s, `power2.in`, desfase de 0,03 s). La tarjeta del fondo se va del todo. **Se queda el marcador relleno**, que se encoge hasta ser un punto de 34 px y se tiñe de teal de marca #24B6A9. | **whoosh 0,8** (pico en B20) |
| **B20 + 0,15 → B21** | El punto vuela con `latigo` (0,35 s) hasta el sitio del punto de «Renna.» (cálculo con `getBoundingClientRect`, como en `modelo-pro`). Sin efecto propio: lo cubre el whoosh. | — |
| **B21** (12,04) | «Renna» entra letra a letra (stagger 0,04, `blur` 18 → 0, y+60) y el punto aterriza. | **brillo 0,6** (pico en el aterrizaje) |
| **B21,5** (12,32) | `Reordena tu vida.` (`blur` y subida, 0,35 s). | — |
| **B22** (12,60) | Píldora `Ya en el App Store` (scale 0,85 → 1, `back.out(2)`) y, 0,12 s después, `3 días gratis · para iPhone` con un fundido de 0,2 s. **Todo el cierre, completo y quieto, de 12,75 a 13,85.** | pop 0,55 |
| **B24** (13,64) | El punto teal late una vez (scale 1 → 1,15 → 1), cerca del golpe de 13,55. | — |
| **13,85** | Fin (`window.DUR = 13.85`), con la frase musical apagándose (pista 17,90). | — |

---

## Lista de efectos de sonido (`window.SFX`, tiempos del vídeo)

Adelantar cada .wav lo que tarda en llegar a su pico (whoosh +0,24, whoosh_corto +0,14, whoosh_grave +0,44, swoosh_entra +0,35, riser +1,48, check +0,10, brillo +0,19), como en 2026-12-12_2000. La columna «Pico» es cuándo tiene que oírse.

| Pico | Efecto | Vol. | Qué pasa |
|---|---|---|---|
| 0,06 (B0) | tick | 0,55 | el reloj arranca en 3 |
| 1,24 (B2) | tick | 0,55 | 3 → 2 |
| 2,36 (B4) | tick | 0,60 | 2 → 1 |
| 3,50 (B6) | riser (arranca en 2,02) | 0,25 | tensión hasta el 0 |
| 3,50 (B6) | **impacto** | 0,60 | el reloj revienta, «¿Nada?» |
| 4,10 (B7) | whoosh_corto | 0,45 | primer fragmento |
| 4,66 (B8) | whoosh_corto | 0,40 | tercer fragmento |
| 5,26 (B9) | glitch | 0,30 | la cabeza se agobia |
| 5,60 | whoosh_grave | 0,55 | todo se absorbe al centro |
| 5,84 (B10) | **tick** | 0,70 | en el silencio: «Domingo, 19:00.» |
| 5,90 | swoosh_entra | 0,30 | se abre la cortina de luz |
| 6,40 (B11) | toque | 0,40 | se ilumina el chip «Ritual 19:00» |
| 6,96 (B12) | pop | 0,40 | la semana se coloca (puntos) |
| 7,51 (B13) | **clic** | 0,80 | el dedo pulsa el 16 |
| 7,61 | whoosh | 0,70 | sube la hoja del día |
| 7,80 | pop | 0,45 | los 3 bloques del miércoles |
| 8,98 | whoosh_corto | 0,50 | baja la hoja, latigazo al 16 |
| 9,26 (B16) | **impacto** | 0,60 | «¿Y el examen?» |
| 10,30 | whoosh_grave | 0,50 | la tarjeta cae hacia atrás |
| 10,57 | pop | 0,40 | «Guárdalo para el domingo que viene.» |
| 11,02 (B19) | **pop_agudo** | 0,60 | el marcador se rellena |
| 11,55 (B20) | **whoosh** | 0,80 | sale todo, el punto vuela |
| 12,04 (B21) | **brillo** | 0,60 | el punto aterriza en «Renna.» |
| 12,60 (B22) | pop | 0,55 | píldora «Ya en el App Store» |

- Como mucho 2 efectos por segundo, salvo los pares del mismo instante (B6 y B13), que suenan como uno.
- Fuera respecto al primer guion: el whoosh de R (ahora es un enfoque, lo marca el golpe de la música), el check del chip (el Ritual no hace nada inventado), el clic de «Fechas clave», el swoosh_entra de 10,42 (se amontonaba con whoosh_grave y pop) y el swoosh_sale del vuelo del punto (lo cubre el whoosh).
- Sin efectos (aire): 8,0-8,9, 9,3-10,2, 11,1-11,5, 12,1-12,5 y 12,7-fin.
- **El tick del silencio (5,84) es el sonido clave del vídeo:** va solo, sin música debajo. Que la cortina sea **visualmente** un corte limpio (punto de luz → franja → luz) para que funcione igual sin sonido.

---

## Comprobaciones para edición y encargado

1. **Fotograma 0:** se leen enteros `RETO` · `Di qué tienes / el miércoles.` · `Sin mirar el móvil.` · reloj con `3`. Nada entra con fundido. Ninguna línea pasa de 860 px de ancho.
2. El reloj dura de B0 a B6 (3,44 s): el 2 y el 1 caen en B2 y B4, y el arco se vacía de forma continua.
3. El antes es oscuro y el después es claro. La cortina se abre **dentro del silencio de la música** (5,70-6,10) y la tarjeta del mes se enfoca con el golpe de vuelta (6,20).
4. **Fidelidad a la app:** vista mes calcada de `calendario_mes.jpg` (chips `Ritual 19:00` y `Horario`, segmento `Todo | Fechas clave` con «Todo» fijo, cuadrícula L-D); vista Día calcada de `dia_bloques.jpg` (tirador, subtítulo real «Toca un hueco para añadir · un bloque para verlo»). **No hay vista Semana, ni pantalla del Ritual, ni check en el chip, ni línea «Fechas clave · 1».**
5. El miércoles cuadra con los datos: 09:00-10:00 · 17:00-19:00 · 20:45. El punto coral del 16 asoma en B12 y es el mismo que estalla en el giro (B16).
6. **Coral solo en:** «miércoles», el arco del reloj, el punto del 16, el punto de la leyenda «Examen de inglés» y «¿Y el examen?». Los bloques y los puntos normales van en gris azulado. El punto de la marca, en teal.
7. **Tiempos de lectura mínimos:** los 3 bloques del miércoles ≈ 1 s (7,95-8,98); giro 0,75 s quieto + entrada (9,30-10,30); recompensa 0,7 s quieta (10,82-11,55); cierre completo 1,1 s quieto (12,75-13,85).
8. Ni contador 1/3, ni lista numerada, ni marcador «_/3» (son de las 14:00). Ni pantalla de bloqueo ni widget (ayer). Ni el segmento «Fechas clave» pulsado (11-12).
9. Todo el texto en y=250-1500 y x=60-940. Ojo: fragmentos del caos, leyenda del giro con el zoom (que no se salga por abajo ni por la derecha) y titulares (≥ y=280).
10. Final en 13,85 s, en el final de frase de la pista (17,90). Sin pantalla muda ni corte a mitad de golpe.
11. Datos inventados: sin nombres de personas ni sitios reales («Café Aurora» es el genérico del manual).
