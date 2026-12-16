# Biblioteca de motion — cómo hacer «cine» y no *AI slop*

Esta carpeta es la caja de herramientas de animación del equipo. Léela entera antes de idear una pieza «pro».
La pieza de referencia es **`cine-86400/`** (abre `escena.html` y `score.py`): cada técnica de aquí está usada allí.

---

## 1. Principios (lo que separa cine de plantilla)

1. **Una idea, una metáfora visual.** «86.400» no habla de la app hasta el final: habla del tiempo con un solo objeto (un grano de arena). Si el vídeo se puede describir como «textos que aparecen sobre un fondo», no es cine.
2. **Planos, no diapositivas.** Piensa en cámara: plano macro → plano general → contrapicado → picado → órbita. Cada corte cambia el tamaño de plano o el ángulo. La cámara siempre se mueve un poco (dolly, órbita, «cámara en mano» de 1 cm).
3. **Profundidad.** Primer término desenfocado, sujeto nítido, fondo con niebla. En 3D: profundidad de campo (bokeh) + `FogExp2`. En 2D: capas con distinta escala, desenfoque y velocidad (parallax).
4. **Curvas con peso.** Nunca `linear` salvo contadores. Entradas: `outExpo` / `outQuart`. Movimientos de cámara: `inOutCubic`. Salidas: `inQuad`, rápidas. Lo que entra tarda más que lo que sale.
5. **Ritmo = contraste.** Lento → rápido → **silencio** → explosión. El momento más fuerte de «86.400» es el negro de 3 s sin música antes del drop.
6. **Luz y color con intención.** Paleta reducida (aquí: ámbar cálido contra sombras teal). Colores HDR (>1) solo en lo que debe brillar; si todo brilla, nada brilla. Bloom con umbral alto.
7. **Textura de película.** Grano animado, viñeta, aberración cromática suave en los bordes, bandas *letterbox* que se abren en el momento clave.
8. **Tipografía como en un tráiler.** Serif cursiva (Instrument Serif) para frases, mono (Geist Mono) para datos, sans pesada (Geist 800) solo para la marca. Letra a letra con desenfoque → nitidez.
9. **El sonido es la mitad.** Diseño de sonido sincronizado al fotograma: tic-tac, impactos en los cortes, aspiraciones (*swells*) que acaban de golpe en el drop, *braam*, cola de reverb. Mira `score.py`.
10. **Marca al final y ganada.** El logo sale de la propia metáfora (los granos forman los anillos de Renna), no pegado encima.

---

## 2. Contrato con el render (obligatorio para cualquier librería)

`anim/render.js` captura fotograma a fotograma. La escena **no puede depender del reloj**: todo tiene que ser función del tiempo.

```js
window.DUR = 30;                                   // segundos
window.renderAt = (t) => { /* deja el fotograma exacto del segundo t */ };
window.TL = { pause() {}, seek(t) {}, duration() { return DUR; } };   // si no usas GSAP
window.listo = true;                               // cuando hayan cargado modelos, texturas y fuentes
```

- Nada de `Math.random()`: usa un generador con semilla (`rng(seed)` en `cine-86400/escena.html` o `renna.rng`).
- Cada librería tiene que poder **buscar un instante** (`seek`). Abajo, cómo se hace en cada una.
- Para revisar: `node anim/render.js escena.html --fotos carpeta --tiempos 1,5,9` y montar una hoja de contacto con ffmpeg (`tile=6x2`).

---

## 3. Librerías instaladas (en `anim/vendor/`)

| Librería | Archivo | Para qué la usamos | Cómo se busca un instante |
|---|---|---|---|
| **GSAP** | `vendor/gsap.min.js` + plugins | La de siempre: líneas de tiempo, SVG (DrawSVG, MorphSVG), SplitText | `TL.seek(t)` (la usa render.js) |
| **anime.js 5** | `vendor/anime/anime.esm.min.js` | Tipografía letra a letra (`splitText`), `stagger` con rejillas, *spring*, morph SVG, `createDrawable` | `engine.useDefaultMainLoop = false;` + `createTimeline({autoplay:false})` + `tl.seek(t*1000, true)` |
| **three.js** | `vendor/three/` | 3D: partículas, cámara, luces, posprocesado (bloom, gradación) | Calcular todo en `renderAt(t)` y llamar `composer.render()` |
| **Lume** | `vendor/extra/lume.esm.min.js` | 3D con etiquetas HTML (`<lume-scene>`, `<lume-box>`): UI de la app flotando en 3D con CSS real | Poner `position`/`rotation` de cada nodo en `renderAt(t)` |
| **Konva** | `vendor/extra/konva.min.js` | 2D en canvas con muchos objetos (miles de formas, filtros de desenfoque, imágenes) | Fijar propiedades en `renderAt(t)` + `layer.draw()` |
| **two.js** | `vendor/extra/two.min.js` | Ilustración vectorial animada (formas, curvas que se deforman, estilo *motion graphics*) | `two.update()` tras fijar propiedades en `renderAt(t)` |
| **Lottie** | `vendor/extra/lottie.min.js` | Animaciones de After Effects exportadas a JSON (iconos, transiciones) | `anim.goToAndStop(t*1000, false)` (revisar la licencia de cada JSON) |
| **Motion** | `vendor/extra/motion.js` | Animaciones de UI estilo Framer (muelles realistas) | `animate(...)` devuelve control: `.time = t` |
| **Tween.js** | `vendor/extra/tween.umd.js` | Interpolación simple con muchas curvas | `tween.update(t*1000)` con tiempo manual |
| **Shifty** | `vendor/extra/shifty.js` | Interpolación de valores (números, colores, cadenas) | `interpolate(from, to, progreso, curva)` — no tiene reloj, ideal |
| **Ola** | `vendor/extra/ola.min.js` | Valores que se suavizan solos (seguir un objetivo) | Evitar en render: depende del reloj real |
| **gifenc** | `vendor/extra/gifenc.esm.js` | Exportar GIFs (stickers, avances para X/WhatsApp) | — |

Esqueleto mínimo con anime.js (texto cinematográfico):

```html
<script type="module">
import { createTimeline, splitText, stagger, engine } from "../../vendor/anime/anime.esm.min.js";
engine.useDefaultMainLoop = false;                         // el render manda, no el reloj
const tl = createTimeline({ autoplay: false, defaults: { ease: "outExpo" } });
const s = splitText("#frase", { chars: true }); s.chars.forEach((c) => (c.style.opacity = 0));
tl.add(s.chars, { opacity: [0, 1], filter: ["blur(14px)", "blur(0px)"], y: [26, 0], duration: 1100, delay: stagger(32) }, 1000);
window.DUR = 6; window.TL = { pause() {}, seek() {}, duration: () => 6 };
window.renderAt = (t) => tl.seek(t * 1000, true);
</script>
```

---

## 4. Entornos aparte (cuando la pieza lo pida)

- **Manim** (instalado con pip; ejemplo en `manim/ejemplo.py`): explicaciones visuales con gráficas, ejes, ecuaciones y transformaciones al estilo 3Blue1Brown. Render vertical:
  `manim -qh --resolution 1080,1920 --fps 30 anim/biblioteca/manim/ejemplo.py Foco`. Sin LaTeX: usar `Text`, no `MathTex`. Para usar nuestras fuentes, copia `anim/fuentes/*` a `~/.fonts/`. El mp4 resultante se puede usar como plano dentro de otra pieza.
- **Remotion** (React → vídeo): `npx create-video@latest`. Útil para plantillas repetibles con datos (subtítulos animados de clips, rankings). Licencia gratuita solo para particulares y empresas pequeñas: revisarla antes de usarlo a escala.
- **Motion Canvas** (`npm init @motion-canvas@latest`): animación por código con editor de tiempos; muy bueno para explicativos sincronizados con una voz.

---

## 5. Receta «cine» paso a paso (lo que se hizo en `cine-86400`)

1. **Guion de planos** con tiempos fijos (`const T = {...}`) compartidos entre la escena y la banda sonora.
2. **Partículas con bokeh**: shader de puntos que calcula el círculo de confusión según la distancia al foco; enfocadas = punto caliente, desenfocadas = disco con borde. La cámara de cada plano define `foco` y `apertura`.
3. **Haz volumétrico**: cono abierto con material aditivo que se desvanece con el ángulo de visión.
4. **Posprocesado**: `RenderPass → UnrealBloomPass → OutputPass → ShaderPass` de gradación (sombras teal, luces cálidas, aberración cromática, contraste).
5. **Capas 2D encima**: texto (anime.js), contador, etiquetas pegadas a objetos 3D (`vector.project(camera)`), viñeta, grano (4 texturas de ruido alternas), bandas *letterbox*.
6. **Banda sonora sintetizada** (`score.py`): dron, tic-tac que se acelera, siseo granular, impactos, latidos en el silencio, aspiración, *braam* en el drop, acordes + arpegio, colapso y acorde final con reverb de sala. Se pasa a render con `--musica banda.wav`.
7. **Revisión**: hoja de contacto de 12 fotogramas, mirar a tamaño real los que tengan brillo (el bloom con emisivos muy altos dibuja halos cuadrados: acotar el brillo en el shader).
