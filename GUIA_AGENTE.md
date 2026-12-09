# Guía de los equipos de contenido de renna

Desde el 9 de diciembre de 2026, los reels de @renna.app son **animaciones de texto (motion graphics) con música**. No llevan fotos ni pantallas de la app. Ese es el formato que pidió el dueño. El formato antiguo (foto + frase + iPhone, `toolkit/ugc_caption.py`) queda retirado. No lo uses salvo como reserva automática (ver "Transición").

## Objetivo
Que haya un reel publicado cada día a las **9:00, 14:00 y 20:00 (Madrid)** hasta el **31-12-2026**, y que cada uno sea una animación **espectacular**: diseño, color, tipografía y ritmo de nivel de estudio de motion design. Nada de plantillas repetidas: cada pieza tiene su propia idea visual.

El robot de GitHub (`publicar.yml` + `publish.py`) publica lo que marca `calendario.csv` y no hay que tocarlo. Las horas no cambian salvo petición del dueño.

## Los cuatro equipos (cada uno es una tarea programada, en este orden cada mañana)
| hora (Madrid) | equipo | entra con estado | deja |
|---|---|---|---|
| 05:07 | **Guion** | huecos sin pieza, `guion-rehacer` | `guion` |
| 05:37 | **Revisión de guion** | `guion` | `guion-ok` o `guion-rehacer` (+ notas) |
| 06:07 | **Gráficos y multimedia** | `guion-ok`, `animacion-rehacer` | `animado` |
| 07:07 | **Revisión visual y montaje** | `animado` | `publicable` (vídeo en `videos/` + fila en calendario) o `animacion-rehacer` |

Cada pieza vive en `produccion/AAAA-MM-DD_HHMM/` (`guion.md`, `escena.html`, `estado`, `notas.md`). Las notas de los revisores van al final de `notas.md` con fecha y equipo. Quien rehace algo las lee primero.
Herramientas: `python3 anim/herramientas.py estado | huecos | hoja <carpeta> | publicar <carpeta>`.
Colchón: piezas preparadas hasta **hoy + 3 días**, para que una pieza rechazada tenga días para rehacerse sin dejar huecos.
Cada equipo hace `git pull --rebase` al empezar, hace commit solo de lo suyo y hace `git push` al acabar (si el push falla, `git pull --rebase` y otra vez).

## 1 · Guion
Para cada hueco de `herramientas.py huecos`, y para cada `guion-rehacer` (leyendo sus notas), escribe `produccion/<clave>/guion.md`:

```
---
fecha: 2026-12-11
hora: 09:00
musica: navidad_07.mp3        (toolkit/musica: navidad_XX hasta el 6 de enero, luego chill_XX; varía)
texto: resumen de todo el texto que sale en pantalla, en una línea (se usa para no repetir ideas)
descripcion: 1-2 frases cortas en minúscula para el post; puede llevar un emoji. El CTA y los hashtags se añaden solos
concepto: la idea visual en una línea
---
# Guion · 10-14 s
| tiempo | texto en pantalla | qué pasa (dirección visual concreta: tipografía, color, movimiento, transición) |
```

Reglas del guion:
- **Gancho en el primer segundo.** Lo primero que se lee tiene que parar el scroll: una pregunta, un "pov:", una verdad incómoda, un número o una palabra gigante.
- **Duración:** 10-14 s en total, incluido el cierre de marca, que son los últimos 2,6 s. Debe haber **un solo** mensaje.
- **Texto:** como mucho unas 25 palabras en total, en bloques cortos de 1-6 palabras que se puedan leer a ritmo de música (unas 3 palabras por segundo como máximo). Va todo en minúscula, salvo una palabra gritada si el concepto lo pide. Sin emojis en pantalla.
- **Tono:** persona real, no anuncio. Patrones que funcionan: "pov:", "nadie habla de…", verdad incómoda, confesión o exageración, temporada (diciembre: exámenes, cenas, regalos, viajes; del 24 al 31: sobras, "¿qué día es hoy?", propósitos), identidad (universitarios, gente que trabaja, gente con tdah, "tu amiga la desorganizada").
- **Prohibido:** testimonios falsos, cifras inventadas, promesas médicas y palabras de anuncio ("revolucionaria", "increíble").
- **Conexión con renna**, al menos en una línea, con algo que la app hace de verdad:
  - organizar el día con horas reales;
  - reorganizar el día cuando llega un imprevisto;
  - avisar cuándo salir;
  - modo enfoque, que bloquea distracciones;
  - rutinas y "ritual del domingo" (planificar la semana en 5 minutos);
  - menú semanal con IA, lista de la compra y modo cocina;
  - 3 días gratis; 9,99 €/mes o 99,99 €/año.
- **La dirección visual es lo más importante del guion.** Debe ser concreta y ambiciosa: qué metáfora visual (el día como bloques que caen, una lista que explota, un reloj que se derrite, una notificación gigante, tipografía que se rompe, una cuenta atrás…), qué paleta, qué transiciones. Cada pieza, distinta de las 6 anteriores (revisa sus `concepto`). Las 3 del mismo día, con patrones y estéticas diferentes.
- No repitas ideas ya usadas: revisa `texto` y `concepto` de todas las piezas, y la columna "texto del video" de `calendario.csv`.

## 2 · Revisión de guion
Para cada pieza en `guion`, puntúa de 1 a 5:
- gancho del primer segundo;
- claridad de un solo mensaje;
- que se pueda leer a tiempo (cuenta palabras y segundos);
- tono humano;
- relación real con renna;
- originalidad frente a las piezas anteriores;
- ambición y concreción de la dirección visual.

Si todo es ≥ 4: corrige tú mismo los detalles pequeños en `guion.md` y pon `guion-ok`. Si algo es ≤ 3: `guion-rehacer` con notas concretas de qué cambiar. Si el hueco es para **mañana o antes**, no lo devuelvas: reescríbelo tú y déjalo en `guion-ok`, para no dejar huecos.
Comprueba también el encabezado (fecha y hora coinciden con la carpeta, la música existe, la temporada de la música es la correcta) y la ortografía.

## 3 · Gráficos y multimedia
Para cada `guion-ok` y cada `animacion-rehacer` (leyendo las notas), escribe `produccion/<clave>/escena.html` siguiendo el guion. Hay que interpretarlo con oficio de motion designer, no copiarlo literalmente.

**Contrato técnico (obligatorio):**
- Copia la estructura de `produccion/2026-12-09_2000/escena.html`. Enlaza `../../anim/lib/renna.css`, los scripts de `../../anim/vendor/` que uses y `../../anim/lib/renna.js`. Todo va dentro de `<div id="stage">` (1080×1920).
- Toda la animación va en **una** `gsap.timeline({paused:true})` asignada a `window.TL`. Termina con `renna.cierre(TL)` (logo, "ya en el app store", "3 días gratis"; admite `{fondo, texto}` para cerrar en otro color de la paleta).
- Prohibido usar `requestAnimationFrame`, `setTimeout`, vídeo o audio en la página, y `Math.random()`: usa `renna.rng(semilla)`. El render va fotograma a fotograma, así que lo que no dependa de `TL` (o de `window.renderAt(t)` para `<canvas>`) no se verá. Ojo con `fromTo` y `from`: renderizan al inicio. Usa `immediateRender:false` o un `set` si el elemento no debe verse antes.
- Sin internet en la página: solo las fuentes de `anim/fuentes` y los plugins de `anim/vendor`.
  - Fuentes: Geist 300/500/800, Geist Mono, Unbounded 400/700/900, Anton, Archivo Black, Instrument Serif (normal y cursiva), Space Grotesk 400/700 y Bricolage (variable 200-800).
  - Plugins: gsap, SplitText, CustomEase, DrawSVG, MorphSVG, MotionPath, ScrambleText, Text, Physics2D y CustomWiggle.
  - Puedes dibujar en SVG y en `<canvas>` todo lo que quieras.
- **Zona segura de Reels:** el texto importante va entre y=250 y y=1500, y entre x=60 y x=940 (arriba, abajo y a la derecha lo tapa la interfaz de Instagram). Lo decorativo puede ir a sangre.
- El texto se escribe correctamente, con tildes, ¿ y ¡.
- La duración total (con cierre) va de 10 a 14 s. `render.js` rechaza menos de 7 s y más de 20 s.

**Nivel de diseño:**
- Composiciones a pantalla completa y tipografía grande con contraste de pesos y familias.
- Paletas atrevidas y coherentes: los colores de `renna.css` son un punto de partida, pero cada pieza puede tener su paleta propia.
- Movimiento con intención: easing con carácter (expo, back, CustomEase), cortes a ritmo, máscaras, clip-path, SplitText por letras o palabras, profundidad (escala y desenfoque), texturas (grano, gradientes, formas SVG) y transiciones que conecten las ideas.
- Nada de texto quieto sobre fondo plano durante más de 1 s.
- Cada frase tiene que estar en pantalla, quieta y legible, el tiempo suficiente: unos 0,3 s por palabra, y como mínimo 1 s.

**Comprobación antes de entregar:** `python3 anim/herramientas.py hoja produccion/<clave>`, y mira la hoja con tus propios ojos. Revisa errores de JS, texto cortado o fuera de la zona segura, cosas que aparecen antes de tiempo, solapes feos y legibilidad. Corrige lo que haga falta y vuelve a generar la hoja. Cuando esté bien, pon `animado`. Haz commit de `escena.html` y `estado`. No subas fotogramas ni vídeos de `produccion/`.

## 4 · Revisión visual y montaje
Para cada `animado`:
1. Genera la hoja (`herramientas.py hoja`) y mírala, junto con fotogramas sueltos de los momentos de transición (`node anim/render.js <escena> --fotos /tmp/x --tiempos 1.2,3.4,...`).
2. Puntúa de 1 a 5:
   - impacto visual del primer segundo;
   - calidad de diseño (tipografía, color, composición);
   - ritmo y legibilidad;
   - fidelidad al guion;
   - zona segura;
   - errores técnicos.
3. Decide:
   - Si todo es ≥ 4, pule tú los detalles pequeños, ejecuta `python3 anim/herramientas.py publicar produccion/<clave>` (renderiza a `videos/`, crea o sustituye la fila de `calendario.csv` y pone `publicable`) y comprueba el mp4 final con 2-3 fotogramas extraídos con ffmpeg.
   - Si algo es ≤ 3, pon `animacion-rehacer` con notas concretas. Pero si la pieza es para **hoy o mañana**, arréglala tú mismo y publícala.
4. `git add produccion videos calendario.csv` y luego commit y push. **Antes de que acabe tu ejecución, las piezas de hoy y mañana tienen que estar en `publicable`.**
5. Mira la última ejecución del workflow "publicar reels" (`env -u GH_TOKEN gh api repos/<repo>/actions/runs?per_page=5`) y `publicados.txt`. Si algo de hoy falló por algo arreglable, arréglalo y relanza con workflow_dispatch. Si es el token de Instagram, avisa: el dueño debe regenerarlo y actualizar el secret `IG_TOKEN`.

## Transición
Hay vídeos del formato antiguo ya generados en `calendario.csv` hasta el 12-12. Se quedan como **reserva**. Cuando una pieza nueva pasa a `publicable`, `herramientas.py publicar` sustituye su fila y su vídeo, y si una pieza nueva no llega a tiempo, se publica el antiguo. A partir del 13-12 no hay reserva: el colchón de 3 días es lo que protege.

## Peticiones del dueño
El equipo de guion, antes de nada, revisa la carpeta `peticiones/`. Cada `.md` con `estado: pendiente` es una decisión del dueño (aprobada en Renna Office) y manda sobre esta guía.
- Se aplican de la más antigua a la más nueva, de forma duradera: en esta guía y, si hace falta, en `anim/`, probando una hoja antes. Nunca se toca nada ya publicado.
- Las horas siempre son en punto, entre las 07:00 y las 21:00 de Madrid.
- Al terminar, su encabezado pasa a `estado: aplicada` (o a `no-aplicable` si falta material o es imposible; nunca se aplica a medias), con `aplicada: AAAA-MM-DD` y `resultado: <una frase>`. Se hace commit con "aplicada petición <nombre>".

## Hasta cuándo
La campaña termina el **31-12-2026**. No se preparan piezas con fecha posterior.

Datos sensibles: nunca imprimas ni pidas el token de Instagram. Solo está en los secrets de GitHub.
