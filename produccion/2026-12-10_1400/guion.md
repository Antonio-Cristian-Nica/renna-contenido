---
fecha: 2026-12-10
hora: 14:00
formato: 8 · Comidas y cocina (gancho cinético → menú con IA → semana en carrusel → compra con checks → modo cocina → clímax → marca)
funcion: Comidas: menú con IA + lista de la compra + modo cocina con temporizador
musica: langease.mp3
inicio_musica: 16.51
texto: ¿Qué ceno hoy? Renna te propone la semana, te prepara la lista de la compra y te guía en la cocina. La cena, resuelta.
descripcion: La pregunta de todos los días, contestada antes de que te entre el hambre. Renna te propone las cenas de la semana según tus gustos, te prepara la lista de la compra y te guía paso a paso en la cocina, con temporizador.
---

# Guion · 2026-12-10 14:00 · «¿Qué ceno hoy?»

**Mensaje único (sin sonido):** *"¿Qué ceno hoy?" → Renna te lo resuelve entero: menú, compra y receta.*
**Duración:** `window.DUR = 15.3` s (revisor: la pista se queda en silencio a partir de ~15,3 s rel.).
**Lienzo:** 1080×1920.

## Música y reloj

### La pista
- `langease.mp3` con `inicio_musica: 16.51`. Es el beat 32 de la pista, el inicio de una frase de 8 beats, y desde ahí se usa hasta el final.
- **Medido de nuevo por el revisor (RMS cada 0,25 s y cada 0,05 s sobre `langease.mp3`).** El mapa anterior estaba desplazado 1 s y daba una cola que no existe:
  - **Corte de respiración real:** de 27,25 a 27,80 s absolutos = **rel. 10,74 → 11,30** (cae a -28/-36 dB). Coincide con el bajón de `energia_por_segundo[27] = 0,23`.
  - **Vuelta:** rel. 11,34-11,40, con el golpe fuerte **11,40**; después golpe 11,80.
  - **Final de frase:** golpes 13,19 · 13,68 · 14,19, último beat 14,58. La pista se apaga de 14,5 a 15,2 s rel. (-20 → -47 dB) y **desde 15,3 rel. es silencio digital**. Por eso `DUR = 15.3`: con 16,0 había 0,7 s de silencio con la marca quieta.
- El corte (10,74-11,30) cae justo cuando aterriza `resuelta.`: el clímax se queda quieto en el silencio y la marca entra con la vuelta (11,40). Ver escenas 6-7.

### Beats reales relativos (beat de la pista − 16,51)
Usar este array, no una fórmula lineal, porque la pista tiene pequeñas variaciones:

```js
const BEATS = [0.00,0.51,1.02,1.53,2.04,2.55,3.04,3.55,4.06,4.57,5.04,5.57,6.08,6.59,7.10,7.62,8.13,8.64,9.15,9.64,10.12,10.66,11.19,11.70,12.19,12.70,13.19,13.68,14.19,14.58];
const B = (n) => { const i = Math.floor(n), f = n - i; return BEATS[i] + f * ((BEATS[i+1] ?? BEATS[i] + 0.5) - BEATS[i]); };
```

**Golpes fuertes (rel.):** 0.51 (b1) · 10.12 (b20) · 10.52 · 11.40 · 11.80 · 13.19 (b26) · 13.68 (b27) · 14.19 (b28).

> Montaje: comprobar con `pelicula` que el silencio cae entre 10,74 y 11,30 con `La cena, / resuelta.` quieto en pantalla, y que el vídeo termina en 15,3 con la cola de la pista (no alargar: después solo hay silencio).

## Estética (decisión de la jefa)
**Fondo**
- #F3F5FA con 3 manchas difuminadas (`filter: blur(120px)`) que respiran todo el vídeo, como en modelo-pro.
- Colores de las manchas: #FBEFC8 (crema amarilla muy pálida), #D8D2FF (lavanda) y #BCD3FF (azul).
- Nada de manchas amarillas saturadas.

**Acento único: amarillo #F7C531, con contención.**
- **Nunca texto amarillo sobre fondo claro.** No se lee y parece barato.
- La palabra clave va en **negro #0B0B0B con un subrayado de rotulador amarillo**:
  - un `::after` / span #F7C531 de 34 % de la altura del texto, pegado a la línea base, detrás del texto;
  - entra barriendo de izquierda a derecha (`scaleX 0→1`, `transform-origin: 0 50%`, 0,3 s, ease "suave") justo en el beat.
  - Es el "marcador" del vídeo, su firma visual.
- Dentro del móvil (interfaz oscura, como la app) el amarillo sí puede ir en texto e iconos: chispa del Menú con IA, chips de día, checks, anillo del temporizador, barra de pasos.
- Ningún otro color de acento. El teal solo aparece en el punto de "Renna." del cierre.

**Tipografía**
- Inter Display 600.
- Palabras sueltas del gancho y del clímax: 170-190 px, `letter-spacing:-6px`.
- Titulares de escena: 84 px en 2 líneas como mucho (clase `.sub` de modelo-pro), con la segunda línea con marcador.

**Interfaz**
- Móvil oscuro del kit (`U.movil`) sobre fondo claro, con la sombra de modelo-pro.
- Tarjetas oscuras #151515 como las `.tarjeta` de modelo-pro.
- 3D: **ninguno**. Solo rotaciones suaves de cámara (`perspective: 2400px`, rotationY ±10°).

**Movimiento**
- Todo entra con desenfoque y escala ("suave" = `0.22,1,0.36,1`).
- Los cambios de escena son latigazos con blur 20-30 px ("latigo" = `0.7,0,0.2,1`).

**Datos (todos inventados)**
- Platos genéricos, cantidades redondas, sin marcas ni tiendas reales.
- Nada de la lubina ni de ningún plato o dato de las capturas.

**Zona segura**
- El texto importante va entre y=250 e y=1500, y entre x=60 y x=940.
- Los titulares van centrados en el ancho útil (x de 60 a 940, centro en 500): usar `left:60px; width:880px` en lugar de `left:0; right:0`.
- El móvil puede pasar de y=1500 por abajo, pero lo que hay que **leer** dentro de él queda por encima de y=1500 (escalar o subir el móvil cuando haga falta).

---

## Escena 1 · Gancho · b0 → b4 (0,00 → 2,04 s)
**Se ve:** solo el fondo claro y una palabra gigante cada vez, centrada en y≈860 (centro óptico, zona x 60-940).

**Texto exacto, una palabra por beat:**

| beat | s | palabra |
|---|---|---|
| b0 | 0,00 | `¿Qué` |
| b1 | 0,51 (golpe) | `ceno` |
| b2 | 1,02 | `hoy?` |

**Entrada y salida**
- Cada palabra entra con `opacity 0→1`, `scale 1.25→1` y `blur 24→0` en 0,30 s.
- Sale al beat siguiente − 0,12 s con `scale 0.85` y `blur 16` (técnica de `#w1..#w3` de modelo-pro).
- **b0 cuidado:** la primera palabra debe verse nítida a 0,15 s. Su entrada empieza en 0,00 con una duración de 0,22 s, más corta.
- **b2 `hoy?`:**
  - entra más grande (scale 1.4→1, blur 30);
  - en b2 + 0,15 el marcador amarillo barre bajo "hoy?";
  - temblor de duda: `rotation ±3°`, 3 vaivenes rápidos (no un shake horizontal como el de "imprevisto", que ya salió).

**b3 (1,53) · recomposición en titular**
- "¿Qué ceno" vuelve desenfocada desde arriba y se coloca en la línea 1. "hoy?" sube a la línea 2.
- El titular completo `¿Qué ceno` / `hoy?` queda en 150 px, en y≈700-1020, con el marcador bajo "hoy?".
- La frase completa se lee 0,5 s y se entiende sin sonido.

**Cámara:** zoom lento de todo el `#fondo` (scale 1→1,04) durante toda la escena.

**Salida:** en b4 − 0,10 latigazo del titular hacia la izquierda (`x −1400`, blur 30, 0,42 s, "latigo").

## Escena 2 · Menú con IA · b4 → b7 (2,04 → 3,55 s)
**Se ve:** el móvil entra con latigazo desde la derecha (`x 1300→0`, `rotationY −35→−10`, `rotationZ 6→0`, blur 26→0, `scale 1.15→0.98`, 0,6 s, `immediateRender:false`) en b4 − 0,10. Posición: `left 270`, `top 560`.

**Pantalla del móvil (oscura, estética de `comidas_menu_ia`, datos nuevos)**
- Cabecera pequeña gris `Comidas y compra` y título `Comidas` (44 px, 700).
- `.segmento`: `Receta de hoy` (on) | `Compra · 0`.
- `.segmento`: `Comida · 14:30` | `Cena · 21:00` (on).
- `.card` con:
  - `U.icono("chispa", "#F7C531", 34)`;
  - título `Menú con IA`;
  - línea gris `Mediterránea · 25 min · 2 personas`;
  - texto `Te propongo las cenas de la semana según tus gustos y tu día.`;
  - `.btn` `Proponer mi semana`.
- `U.tabs("comidas")` abajo.

**Titular (b5 = 2,55):** `.sub` en top 300: `Renna te propone` / `la semana.`, con el marcador bajo "la semana." en b5 + 0,15. Entra con `y 40→0` y `blur 16→0`.

**Acción**
- b5 → b6: un cursor/dedo (círculo blanco translúcido de 70 px con borde) entra desde abajo a la derecha hacia el botón.
- **b6 (3,04):** pulsación. El botón hace `scale 0.93` yoyo y se pone #F7C531 con texto #0B0B0B. Onda circular amarilla que se expande y desaparece (0,4 s).
- b6 → b7: el móvil se acerca (`scale 0.98→1.08`, `rotationY −10→6`), con movimiento suave de cámara.

**Salida (b7 − 0,15):** el móvil se aleja y se desenfoca (`scale 0.7`, `y +120`, `rotationX 18`, `opacity 0`, blur 18, 0,5 s, "power3.in"). De su centro salen las tarjetas de la escena 3. El titular `Renna te propone / la semana.` **se queda** (no sale) y une las escenas 2 y 3.

## Escena 3 · La semana en carrusel · b7 → b11 (3,55 → 5,57 s)
> Cambio del revisor: el abanico de tarjetas ya salió hoy a las 20:00 y en modelo-pro. Aquí la semana **pasa por delante de la cámara** como un carrusel horizontal, una cena por beat, con profundidad de campo. Sin 3D.

**Se ve:** una fila de 5 tarjetas oscuras (#151515, 560×300 px, radio 36, sombra de modelo-pro) en `#carril`, a y=760. Paso entre tarjetas: 600 px. La tarjeta activa queda centrada (x 220-780); las vecinas asoman por los lados a `scale 0.82`, `opacity 0.55` y `blur(6px)` (profundidad de campo). Lo que hay que leer está siempre en la tarjeta centrada, dentro de x 60-940.

**Contenido exacto de cada tarjeta:** chip de día arriba a la izquierda (fondo #F7C531, texto #0B0B0B, 600 24 px), icono `cubiertos` gris de 30 px arriba a la derecha, plato (600 44 px blanco, 2 líneas como mucho) y meta (gris 24 px).

| # | Chip | Plato | Meta |
|---|---|---|---|
| 1 | `Lun` | `Crema de calabaza` | `25 min · 2 raciones` |
| 2 | `Mar` | `Pasta al pesto` | `15 min · 2 raciones` |
| 3 | `Mié` | `Pollo al curri con arroz` | `30 min · 2 raciones` |
| 4 | `Jue` | `Tortilla de patata` | `20 min · 2 raciones` |
| 5 | `Vie` | `Salmón al horno` | `25 min · 2 raciones` |

**Ritmo (una cena por beat)**
- **b7 − 0,15:** el móvil se desenfoca hacia atrás (salida de la escena 2) y de su centro nace la tarjeta `Lun` (`scale 0.5→1`, blur 20→0, 0,4 s, "suave"), con `Mar` ya asomando a la derecha.
- **b8, b9, b10:** latigazo del `#carril` hacia la izquierda, 600 px cada vez (0,28 s, "latigo", con `blur 10px` durante el movimiento y vuelta a 0). La nueva tarjeta centrada pasa a `scale 1`, `opacity 1`, `blur 0`; la que sale baja a `scale 0.82`, `opacity 0.55`, `blur 6`.
- **b10 + 0,25:** último paso, a `Vie` (medio beat: acelera el ritmo antes de la transición).
- En cada llegada, el chip de día salta (`scale 0→1`, "back.out(3)") y la tarjeta hace un pulso (`scale 1.04` yoyo, 0,12 s).
- Debajo del carril, a y=1120, una fila de 5 puntos (12 px, gris #C9CCD6) marca el progreso: el punto activo se alarga a píldora amarilla de 36 px en cada beat.

**Cámara:** deriva lenta de todo el grupo (`rotationZ −1.5°→0`, `scale 1→1.03`) durante la escena.

**Salida y transición con intención (b11 − 0,2):**
- Las 5 tarjetas se recogen hacia el centro (todas a x 220, y 760, rot 0, `scale 0.95`, apiladas con 8 px de desfase) en 0,35 s, "latigo".
- Se funden en la tarjeta-lista de la escena 4 (crossfade con blur): **la semana se convierte en la compra**.
- El titular sale con `y −30` y blur 14 en b11 − 0,2.

## Escena 4 · La compra se hace sola · b11 → b15 (5,57 → 7,62 s)
**Se ve:** una sola tarjeta grande oscura (`.card` ampliada, 760 px de ancho, x 160, y 560, radio 40) con la lista de la compra.

**Titular (b11):** `.sub` en top 300: `Y la compra,` / `hecha.`, con el marcador bajo "hecha." en b11 + 0,15.

**Contenido exacto de la tarjeta**
- Cabecera:
  - `Compra` (600 40 px);
  - a la derecha, el contador `0` → `24` en amarillo #F7C531 (700 40 px, tabular-nums);
  - debajo, en gris 22 px: `Para 5 cenas · 2 personas`.
- 5 filas (`.fila-lista` adaptada; nombre 30 px blanco a la izquierda, cantidad 26 px gris a la derecha; check vacío de 34 px con borde #555 a la izquierda):

| # | Producto | Cantidad |
|---|---|---|
| 1 | `Calabaza` | `1 ud` |
| 2 | `Pasta corta` | `500 g` |
| 3 | `Pechuga de pollo` | `600 g` |
| 4 | `Huevos` | `6 ud` |
| 5 | `Lomos de salmón` | `2 ud` |

**Ritmo**
- **b11:** la tarjeta aparece con la fusión de la escena 3. Las filas entran con stagger de 0,06 s (`x −24`, `opacity`).
- **b11 → b12:** el contador sube de 0 a 24 en 0,45 s ("power2.out", con `onUpdate` redondeando).
- Checks uno por beat: **b12** (6,08) fila 1, **b13** (6,59) fila 2, **b14** (7,10) fila 3.
  - El círculo se rellena de #F7C531 con ✓ negro (`scale 0→1`, "back.out(3)").
  - El texto de la fila baja a gris #7A7A7A, con un tachado que se dibuja de izquierda a derecha (`scaleX 0→1`, 0,2 s).
- Las filas 4 y 5 se quedan sin marcar: es una lista real, no "todo hecho".

**Cámara:** la tarjeta hace un push-in lento (`scale 1→1.06`) y una rotación suave (`rotationY −4°→3°`) durante la escena.

**Salida (b15 − 0,15):** latigazo de la tarjeta hacia arriba (`y −1200`, blur 26, 0,4 s, "latigo"). El titular sale con blur.

## Escena 5 · Modo cocina · b15 → b20 (7,62 → 10,12 s)
**Se ve:** el móvil vuelve desde abajo con latigazo (`y 1300→0`, `rotationX 30→6`, `rotationY −8`, blur 24→0, 0,6 s, `immediateRender:false`) en b15 − 0,15. Lleva la pantalla de modo cocina (estética de `modo_cocina.jpg`, datos nuevos).

**Pantalla del móvil**
- Arriba, gris 20 px: `✕  Modo cocina · Crema de calabaza`.
- Barra de pasos: **5** segmentos (no 6 como la captura), con 2 en #F7C531 y 3 en #2A2A2A.
- `Paso 3 de 5` (gris 20 px).
- Paso grande (blanco, 700 44 px, 3 líneas como mucho): `Dora la calabaza con la cebolla`.
- Dos chips:
  - `Fuego medio` en coral translúcido (fondo rgba(229,72,77,.15), texto #FF8A8D). El kit no tiene icono de llama: dibujar un SVG inline de 22 px (llama de un trazo, mismo grosor que `reloj`). Es el único coral y va dentro de la interfaz;
  - `8 min` en ámbar translúcido (fondo rgba(247,197,49,.15), texto #F7C531, icono reloj).
- Tarjeta `Echa`: `Cebolla` … `1 ud` (no el aceite de la captura).
- Temporizador abajo:
  - anillo SVG de 64 px (pista #2A2A2A, trazo #F7C531, `stroke-dasharray` con `stroke-dashoffset` animado);
  - `08:00` (700 52 px, tabular-nums);
  - `Paso 3 · en marcha` (gris 20 px);
  - botón redondo blanco con ▶/❚❚.
- Botones `Atrás` (oscuro) y `Siguiente paso` (blanco).

**Titular (b16 = 8,13):** `.sub` en top 300: `Y te guía` / `paso a paso.`, con el marcador bajo "paso a paso." en b16 + 0,15.

**Ritmo**
- **b16:** el texto del paso grande se escribe palabra a palabra (SplitText words, `opacity` + `y 12`, stagger 0,05).
- **b17 (8,64):** saltan los chips (`scale 0→1`, "back.out(3)", stagger 0,08).
- **b18 (9,15):**
  - el 3.er segmento de la barra se rellena de amarillo (`scaleX 0→1`);
  - el botón ▶ pasa a ❚❚;
  - el anillo empieza a correr;
  - **en b18 − 0,1 el titular `Y te guía / paso a paso.` sale con `y −30` y blur 14** (ya se ha leído 1 s): con el push-in la parte de arriba del móvil sube hasta y≈140 y taparía el titular (texto negro sobre móvil negro);
  - la **cámara hace push-in** hacia el temporizador: móvil `scale 1→1.35`, `y −260`, `rotationY 6→0`, 1,0 s, "power2.inOut". El temporizador queda en y≈1250-1400 (zona segura).
- **b19 (9,64):** el reloj cambia `08:00` → `07:59`. En b19 + 0,25 pasa a `07:58`, con cambio de dígitos tipo flip (`y −10`, `opacity`).
  - El anillo baja de forma continua de b18 a b20 (dashoffset 0 → 6 %).

**Salida (b20 − 0,15):** el móvil sale por abajo con blur (`y +900`, blur 20, 0,45 s, "power3.in"). (El titular ya salió en b18.)

## Escena 6 · Clímax en el silencio · b20 → golpe 11,40 (10,12 → 11,40 s)
> Rehecha por el revisor sobre el mapa real de la música: el silencio de la pista (10,74-11,30) es el momento en que la respuesta se queda sola en pantalla.

**Se ve:** solo el fondo y dos palabras gigantes (180 px), como el gancho: la pregunta del principio, contestada.

**Texto exacto**
- **b20 (10,12, golpe):** `La cena,` entra (`scale 1.3→1`, blur 26→0, 0,3 s) en la línea 1, y≈760.
- **Golpe 10,52:** `resuelta.` entra en la línea 2, y≈950 (`scale 1.3→1`, blur 26→0, 0,25 s).
  - **10,67:** el marcador amarillo barre bajo "resuelta." (0,3 s) y hace un pequeño "asentado" (`scaleY 1.15→1`).
- **10,74 → 11,30 (silencio de la pista):** quietud total. Solo un zoom muy lento (`scale 1→1.02`) y las manchas respirando. Es la pausa dramática: se lee sin prisa.

**Fondo:** en b20 la mancha crema #FBEFC8 sube a #F9E3A0 (0,5 s) y vuelve en 11,40. Es el único "destello" de color del vídeo.

**Salida (golpe 11,40, la vuelta de la música):**
- "La cena," y "resuelta." salen con blur y `y −40` (stagger por palabra 0,05; empieza en 11,40 − 0,08).
- **El marcador amarillo no se va:** se encoge hacia su extremo derecho (`scaleX 1→0`, `transform-origin: 100% 50%`) y se convierte en un **punto** de 34 px (#F7C531) en la posición final de "resuelta.", en 11,40 → 11,55.

## Escena 7 · El punto se hace marca · 11,40 → golpe 11,80
- **11,45 → 11,80:** el punto viaja con arco suave ("latigo", 0,35 s) hasta la posición del punto del wordmark "Renna." (técnica `dotX/dotY` de modelo-pro). En el trayecto **cambia de #F7C531 a teal #24B6A9**: el amarillo de la cena se convierte en el punto de la marca.

## Escena 8 · Cierre de marca · golpe 11,80 → 15,30
Los textos son **idénticos** a los de modelo-pro, con la misma posición y estilo (`#marca` top 780, `#lema` 1010, `#pill` 1140, `#gratis` 1255).
- **Golpe 11,80:** `Renna` letra a letra (SplitText chars, `y 60`, blur 18, stagger 0,05). El punto teal acaba de llegar a su sitio.
- **b24 (12,19):** `Reordena tu vida.`
- **b25 (12,70):** píldora negra `Ya en el App Store` (`scale 0.85→1`, "back.out(2)").
- **b26 (13,19, golpe):** `3 días gratis · para iPhone`.
- **Golpe 13,68:** el punto teal late una vez (`scale 1.15` yoyo, 0,16 s). Nada más.
- De 13,7 a 15,3: quietud, solo las manchas respiran mientras la pista se apaga (14,5-15,2).

`window.DUR = 15.3`, con `TL.to({}, {duration:0.5}, 14.8)` para fijar la duración de la línea de tiempo.

---

## Checklist para edición
- **Nada antes de tiempo.** Ojo con `fromTo` + `immediateRender:false` en todo lo que reaparece: el móvil en las escenas 2 y 5, las tarjetas del carrusel y el punto.
- **Música:** no hay corte en 11,74-12,4 ni cola hasta 16,2 (eso era un error del mapa). Silencio real: 10,74-11,30. Fin: 15,3.
- **Tiempos:** cada entrada de texto y cada check caen en un `B(n)`.
- **Ritmo:** ninguna escena pasa de 5 beats sin un evento.
- **Legibilidad:**
  - ningún texto sobre fondo claro en amarillo;
  - la palabra clave en negro con el marcador #F7C531 detrás;
  - textos de 22 px o más dentro del móvil para lo que hay que leer (el móvil se ve a escala ~1).
- **Datos:** nada de la captura (ni lubina, ni "Ensalada de lentejas", ni 37/11, ni 15:48).
- **Música:** sin `apple_music_concept`.
- **Peso de la interfaz:** el móvil y las tarjetas tienen que verse como en modelo-pro, con sombra suave azulada y nada de plástico ni colores caramelo.
