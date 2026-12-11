# Manual del equipo de vídeos de Renna

Renna es una app de iOS de productividad ("Reordena tu vida.", "el todo en 1 de la productividad"). Su cuenta de Instagram es @renna.app.
El objetivo es que gente real **pruebe la app y pague la suscripción** (9,99 €/mes o 99,99 €/año, con 3 días gratis).

## Lo que hay que conseguir
- **Dos reels al día** (decisión del dueño del 11-12, tarde):
  - **14:00 → reel animado con música**, como hasta ahora (formatos del catálogo, sin voz).
  - **20:00 → episodio de la serie «Quedan X días para 2027»** con **Punto** y voz (ver la sección «La serie de las 20:00»). Del 12 al 31 de diciembre.
  Las piezas en estado `reserva` (carpetas que empiezan por `reserva_`) se pueden usar si un día falla la producción.
- Se trabaja **un día por delante**: cada mañana el equipo deja listos los dos vídeos de MAÑANA.
  - Si falta algo de HOY, eso va primero.
  - Si no hay forma de terminarlo a tiempo, se deja hueco y se avisa. Nunca se publica algo flojo.
- Calidad de **estudio de motion design**, al nivel de las referencias.

## Regla de oro: nivel profesional o nada
El dueño lo ha dejado claro: *"profesionalismo por favor"*. Un vídeo que parezca hecho por un aficionado hace más daño que no publicar.

**Referencias.** Míralas antes de empezar; están en `anim/referencias/`, en hojas de fotogramas.
- `langease_tipografia_cinetica.jpg`
  - Palabras sueltas enormes que entran con desenfoque, con la clave en color.
  - Mucho aire, fondo claro con degradado lavanda.
  - Túnel de pantallas, barra que llega a 100/100, check con confeti, tarjetas en abanico, cursor que pulsa.
- `dropbox_3d_cristal.jpg`
  - Tipografía gigante palabra a palabra sobre degradado azul y malva.
  - Iconos de cristal, profundidad de campo, móvil 3D realista.
- `relay_producto_tarjetas.jpg`, `amazon_movil_mapa_caja.jpg`
  - La interfaz recreada, en 3D suave sobre fondo claro.
  - Titular de 2 líneas con una palabra en color y una etiqueta "01 · paso".
- `netflix_movil_oscuro.jpg`, `notificaciones_cristal_oscuro.jpg`: las mismas ideas en versión oscura, con brillo de marca.
- **NIVEL MÍNIMO** (vídeo aprobado por el dueño): `NIVEL_MINIMO_modelo_pro_*.jpg` y `produccion/modelo-pro/escena.html`.
  - Todo lo que se publique tiene que estar a esta altura o por encima.
- `produccion/modelo/escena.html`: otro ejemplo válido, en versión oscura, para ver cómo se monta la interfaz.

**Lo que el dueño ha rechazado.** No lo repitas nunca.
- **3D de juguete** (`produccion/NO-modelo-3d-de-juguete`): bloques de colores caramelo, figuras básicas (cajas, toros) y materiales de plástico. Le pareció "poco profesional".
  - El 3D solo vale si es de cristal o materiales limpios, con luz suave y aspecto de producto real.
  - Si no llega a ese nivel, **mejor sin 3D**.
- **Vídeos "monótonos y aburridos"**: una frase fija sobre una foto con música. Ese formato está jubilado.
- **Frases que suenan a IA o a anuncio** ("revoluciona tu productividad", "increíble").
- **Colores saturados por todas partes.** La paleta tiene que estar contenida.

**Los rasgos que hacen que un vídeo parezca profesional:**
1. **Ritmo cosido a la música.** Cada corte, palabra o etiqueta cae en un beat. Los tiempos de cada canción están en `anim/musica/musica.json`: `beats`, `golpes_fuertes` y `energia_por_segundo`.
2. **Tipografía cinética.**
   - Palabras sueltas muy grandes (140-200 px), entrando con desenfoque y escala.
   - Una palabra clave en color.
   - Titulares de 2 líneas como mucho.
3. **Paleta contenida.**
   - Fondo claro (#F3F5FA con manchas teal, lavanda y azul muy difuminadas) u oscuro (#0A0A0A con un brillo).
   - Un color de acento por vídeo: teal #12A594 o #24B6A9, coral #E5484D, amarillo #F7C531 o morado #AC58E2.
4. **Desenfoque de movimiento** en todo lo que se mueve rápido: latigazos con `filter: blur()` y ease rápido. Profundidad de campo: lo de atrás, desenfocado.
5. **La interfaz real de Renna como protagonista**, con una cámara que se mueve, se acerca y gira suave. Un cursor que pulsa, texto que se escribe, checks, contadores, etiquetas que saltan.
6. **Aire.** Pocas cosas en pantalla a la vez, y transiciones con intención (una cosa se convierte en la siguiente).
7. **Un único mensaje por vídeo**, entendible sin sonido.
8. **Gancho en el primer segundo.** Duración de 12 a 18 s. Cierre siempre con la marca.
9. **Efectos de sonido en todo lo importante** (petición del dueño). Cada latigazo lleva su whoosh; cada clic, su clic; cada etiqueta, su pop; cada check, su campanita; lo que se escribe, su tecleo; la notificación, su ding; el logo, su brillo.
   - Suenan exactamente en el mismo instante que la animación.
   - Sin saturar: 1 o 2 efectos por segundo como mucho, y a menor volumen que la música salvo en los golpes clave.
   - Referencia: `window.SFX` en `produccion/modelo-pro/escena.html`.

## El equipo y el flujo (una sesión diaria; cada papel es un agente)
La sesión de la mañana hace de jefa de equipo. Lanza a cada agente con su papel (herramienta Agent) y les pasa este manual. Cada pieza vive en `produccion/AAAA-MM-DD_HHMM/` con estos archivos: `idea.md`, `guion.md`, `escena.html`, `estado`, `notas.md`.

**1 · Ideación (2 agentes, en paralelo)**

- **Agente A, producto.**
  - Estudia la app: `anim/app_capturas/*.jpg` y su `LEEME.md`.
  - Busca qué función resuelve un dolor real y concreto de la gente: imprevistos, llegar tarde, cuándo salir, el móvil que distrae, qué cenar, la compra, conectar Google/Outlook/Apple/Moodle, el widget en vivo, la isla dinámica, el ritual del domingo, el modo cocina…
- **Agente B, público y tendencias.**
  - Busca en internet qué formatos y ganchos funcionan ahora en reels de productividad, de apps y en motion design de SaaS.
  - Busca también qué preocupa a estudiantes y trabajadores en esta época del año.
- **Entre los dos** proponen 4 ideas por hueco en `idea.md`. Cada idea lleva: gancho, función, formato del catálogo, por qué convierte y referencia visual.
- **Antes de proponer, leen la memoria:**
  - `calendario.csv` y todas las `produccion/*/guion.md` (qué funciones y formatos ya salieron);
  - `estadisticas.json` (qué reels retuvieron más: `ig_reels_avg_watch_time`, `views`, `saved` y `shares`). Si existe, manda: se hace más de lo que funciona.
  - `estadisticas_formato_antiguo.json`: la referencia del formato viejo (ya borrado de Instagram). El formato nuevo tiene que superarla.

**2 · Guion (1 agente)**
- Elige la mejor idea y escribe `guion.md`: escena por escena, con tiempos en beats de la canción elegida.
- Detalla qué se ve, qué texto exacto aparece, cómo entra y sale cada cosa, y qué hace la cámara.
- No es un guion de voz.
- Encabezado obligatorio (lo lee `anim/herramientas.py`):
```
---
fecha: 2026-12-10
hora: 14:00
formato: <uno del catálogo>
funcion: <función protagonista>
musica: <archivo de anim/musica>
inicio_musica: 0
texto: <las frases principales del vídeo, en una línea>
descripcion: <texto del post: 1-3 frases humanas, sin hashtags (se añaden solos)>
---
```

**3 · Revisor (1 agente)**
- Juzga idea y guion con exigencia de director creativo. Puntúa de 1 a 5:
  - gancho del primer segundo;
  - claridad del mensaje sin sonido;
  - conexión real con una función de Renna;
  - potencial de que alguien la descargue;
  - originalidad frente a lo ya publicado;
  - encaje con las referencias;
  - viabilidad técnica con nuestras herramientas.
- Si algo saca ≤ 3: vuelve a ideación o a guion con notas concretas en `notas.md`. Si todo saca ≥ 4: estado `guion-ok`.

**4 · Edición (3 agentes que trabajan sobre la misma `escena.html`)**
- **Animación y diseño:**
  - monta la escena con el kit (`anim/lib/renna-ui.css` y `.js`);
  - recrea las pantallas, la tipografía cinética, los fondos y el 3D (solo si es de calidad).
- **Montaje y ritmo:**
  - cuadra cada evento con los beats (`B(n)` como en `modelo-pro`);
  - ajusta las transiciones, los latigazos y el desenfoque de movimiento;
  - controla duración (12-18 s), zona segura y que no aparezca nada antes de tiempo.
- **Música, sonido y acabado:**
  - elige la pista y el punto de entrada (`inicio_musica`);
  - diseña los efectos de sonido (`window.SFX`), cosidos a cada movimiento;
  - pule textos, ortografía, tamaños y contraste;
  - comprueba que los datos son inventados;
  - pule el cierre de marca.
- Para comprobar, usan `python3 anim/herramientas.py pelicula produccion/<clave>`. Saca hojas con un fotograma cada 0,25 s: se miran con los propios ojos, una a una. Después ponen estado `animado`.

**5 · Encargado (1 agente)**
- Mira la película del vídeo (`pelicula`) como un **espectador que no conoce Renna y está haciendo scroll**.
- Se hace estas preguntas:
  - ¿Me para el primer segundo?
  - ¿Entiendo qué pasa sin sonido?
  - ¿Hay algún momento en que me aburro o me pierdo?
  - ¿Algo se ve cutre, cortado, ilegible, solapado o fuera de ritmo?
  - ¿Suena bien? ¿Hay efectos donde tiene que haberlos y ninguno de más? (Abre el mp4 de prueba o revisa `window.SFX` contra la película.)
  - ¿Me dan ganas de probar la app?
  - ¿Es tan bueno como las referencias?
- Si algo falla, devuelve notas concretas a edición (`animacion-rehacer` + `notas.md`) y vuelve a mirar. **Repite hasta que esté convencido.** No se aprueba por cansancio.
- Cuando lo esté, revisa 3-4 fotogramas del mp4 final.

**6 · Publicador (1 agente)**
- Ejecuta `python3 anim/herramientas.py publicar produccion/<clave>`: render final a 60 fps con música en `videos/` y una fila en `calendario.csv`.
- Hace commit y push.
- Si existe el archivo `aprobacion_manual` en la raíz, la pieza queda en `para-aprobar`. Entonces avisa en el resumen de que el dueño tiene que verla.
- La subida a Instagram la hace sola la acción de GitHub "publicar reels", más una tarea de respaldo a las 14:07 y a las 20:07. El publicador revisa las ejecuciones recientes y `publicados.txt`, y si algo falló lo relanza.

## La serie de las 20:00: «Quedan X días para 2027» (protagonista: Punto)

**Qué es:** 20 episodios, uno cada día a las 20:00 del 12 al 31 de diciembre. Punto (el punto teal del logo «Renna.», con brazos y piernas) intenta arreglar su vida antes de 2027. En cada episodio hace una pregunta, la refuerza con humor (una situación que todos reconocemos) y da UN truco concreto con valor. Renna sale solo a veces, en una frase, nunca precio ni «descárgala». Gag recurrente: lleva desde marzo sin llamar al dentista.

**El modelo que hay que igualar o superar:** `produccion/2026-12-12_2000/escena.html` (episodio 1, aprobado por el dueño). Ritmo, densidad de chistes visuales, subtítulos, efectos y lipsync: igual o mejor. Ver el vídeo entero (herramientas `pelicula`) antes de empezar.

**Lo que ya está hecho (no se toca):** los guiones y las voces. Cada carpeta `produccion/AAAA-MM-DD_2000/` de la serie trae:
- `guion.md`: encabezado + el texto exacto de la voz + notas visuales (ideas, no obligación).
- `voz.mp3` y `voz.json` (cuando el dueño manda los audios; hasta entonces el estado es `esperando-voz`, y con voz pasa a `voz-lista`).
- Todos los guiones juntos: `produccion/serie/guiones.md`.

**Cómo se hace un episodio (equipo de edición):**
1. Copia la escena del episodio 1 como punto de partida y **cambia todo el contenido**: mantén el sistema (Punto, subtítulos, SEG, lipsync, efectos) y reinventa las escenas para el guion del día. Nada de reutilizar la lista del episodio 1.
2. Saca las frases y sus tiempos con `python3 anim/voz.py produccion/<carpeta>/voz.mp3 produccion/<carpeta>` (imprime cada frase detectada con inicio y fin) y rellena `SEG` (inicio, fin, subtítulo). Si el número de frases detectadas no cuadra con el texto, une o parte frases hasta que cada subtítulo caiga con su voz.
3. La voz va en `window.SFX` como `{ t: 0, s: "voz", v: 1 }` (el render la busca en `voz.mp3` de la carpeta). La música baja sola cuando hay voz.
4. Punto (`anim/lib/personaje.js`): 10 poses (neutral, señala, encoge, facepalm, pulgar, celebra, presenta, cruzado, jarras, piensa), 8 caras (normal, seco, sorpresa, feliz, triste, enfadado, sospecha, panico), `mirar`, `salto`, `aplastar`, `parpadeos`, `respira`. La boca se mueve sola con `P.frame(t, amp(t))` en `renderAt`. Cambia de pose/cara en cada frase: nunca quieto más de 2 s.
5. Humor = memes HECHOS CON PUNTO y con nuestros recursos, nunca imágenes ajenas: zoom dramático + `boom`, congelado sepia + `rasguño` + texto blanco con borde negro, `trombon_triste`, `boing` al saltar, `obturador`, contadores absurdos, pegatinas rojas, objetos que se caen. Mínimo 3 momentos de meme por episodio.
6. Duración: la de la voz + 1,5 s. Sin cortes de la voz. Subtítulos siempre visibles (y 1408). Zona segura y 250–1500.
7. Publicar: `python3 anim/herramientas.py publicar produccion/<carpeta>` (lee la música del guion: `chill_1_largo.mp3`; navidad en Nochebuena y Navidad).

**El encargado** revisa como espectador nuevo: ¿me río al menos dos veces?, ¿entiendo el truco?, ¿la boca va con la voz?, ¿los subtítulos van a tiempo?, ¿se parece demasiado a otro episodio? Si algo falla, vuelve a edición.

## Catálogo de formatos (rotarlos: no repetir el mismo dos veces seguidas, ni la misma función protagonista en dos días seguidos)
1. **Demo en 4 pasos**: titular con etiqueta "01 · …" e interfaz que se mueve (como `modelo` y `modelo-pro`).
2. **Tipografía cinética pura + 1 pantalla**: 70 % palabras gigantes al beat; la app aparece en el clímax.
3. **Antes / después**: el mismo día sin Renna (caos) y con Renna (orden). Pantalla partida o cortina.
4. **POV / situación**: "POV: son las 16:41 y tienes que salir en 4 minutos" → widget en vivo, isla dinámica, navegación (mapa inventado).
5. **"3 cosas que Renna hace y no sabías"**: contador grande 1/3, 2/3, 3/3.
6. **La pantalla de bloqueo cuenta la historia**: solo widget en vivo, notificaciones e isla dinámica a lo largo de un día.
7. **Integraciones**: los logos de `anim/logos/` (Apple, Google, Outlook, Moodle) entrando en Renna. "Lo que ya tienes, dentro."
8. **Comidas y cocina**: menú con IA, lista de la compra, modo cocina paso a paso con temporizador.
9. **Enfoque**: el móvil que distrae → modo automático → "Las redes, fuera hasta las 20:00".
10. **Producto 3D premium** (solo si sale a nivel Dropbox): iPhone con materiales realistas, cristal y profundidad de campo.

## Herramientas técnicas
- **Contrato de una escena:**
  - toda la animación va en `window.TL` (un `gsap.timeline` en pausa);
  - en 3D, `window.renderAt(t)` dibuja el instante `t`;
  - si se cargan cosas asíncronas, `window.listo = false` al empezar y `true` al terminar;
  - nada de requestAnimationFrame, setTimeout ni Math.random sin semilla (usar `renna.rng(semilla)`);
  - **ojo con `fromTo` y `immediateRender`**: un `fromTo` posterior aplica su "from" desde el principio; usa `immediateRender: false`.
- **Render:** `node anim/render.js produccion/<clave>/escena.html salida.mp4 --musica anim/musica/x.mp3 --fps 60`. Sirve el repo en local, así que Three.js y los módulos funcionan.
- **Kit de interfaz:** `anim/lib/renna-ui.css` y `renna-ui.js`. Incluye:
  - móvil, tarjetas, botones, segmentos e interruptores;
  - pestañas, hoja del asistente, checks y etiquetas;
  - vista día, pantalla de bloqueo, widget en vivo, isla dinámica;
  - notificación de iOS e iconos;
  - **mapas inventados** con `renna.ui.mapa(semilla, ancho, alto)`.

  Fuentes: Inter e Inter Display (como la app). Marca nueva: "Renna." con punto teal y "Reordena tu vida."
- **3D:** Three.js en `anim/vendor/three` (importmap como en `produccion/NO-modelo-3d-de-juguete`, que sirve solo para ver la técnica).
  - Para que parezca premium: MeshPhysicalMaterial con transmission o clearcoat (cristal), RoomEnvironment, luz suave, colores apagados, desenfoque de fondo y cámara lenta.
- **Música:** `anim/musica/` y `musica.json`. La tabla da duración, bpm, beats, golpes y ambiente; las pistas largas ya están cortadas. Para añadir pistas nuevas: `python3 anim/musica/analizar.py`.
  - **Tres familias** (indicadas en "ambiente"):
    - **producto** (Apple Music concept, Dropbox, LangEase, Money Trees, GTA): la principal.
    - **navidad** (navidad_1..4): úsala de vez en cuando, en piezas con **temática navideña**, y solo hasta el 6 de enero. Ideas: cenas, regalos, vacaciones, propósitos, "sobrevivir a diciembre"…
    - **chill** (chill_1..4): para piezas calmadas (ritual del domingo, enfoque, cocinar, la noche).
  - Rota las pistas: no uses la misma en dos vídeos seguidos. Más o menos 1 de cada 4 vídeos de navidad o chill.
  - Cuadra el final del vídeo con un final de frase musical.
- **Efectos de sonido:** `anim/sfx/*.wav` (los genera `anim/sfx/generar_sfx.py`).
  - Lista: whoosh, whoosh_corto, whoosh_grave, swoosh_entra, swoosh_sale, clic, toque, pop, pop_agudo, check, ding, notificacion, tecla, tecleo, impacto, riser, brillo, tick y glitch.
  - Se declaran en la escena: `window.SFX = [{ t: segundos, s: "whoosh", v: 0.8 }, ...]`.
  - `render.js` los mezcla con la música y baja la música un poco cuando suenan.
  - Puedes generar efectos nuevos añadiéndolos a `generar_sfx.py`.
- **Zona segura de Reels:**
  - el texto importante va entre y=250 e y=1500, y entre x=60 y x=940;
  - abajo y a la derecha tapa la interfaz de Instagram.
- **Cierre:** el de `modelo-pro` ("Renna." + "Reordena tu vida." + "Ya en el App Store" + "3 días gratis · para iPhone"). Se puede variar la animación, no los textos.

## Privacidad (obligatorio)
- De las capturas del dueño se copia **solo la estética**. Todos los datos son inventados: nombres, citas, horas, sitios, direcciones, calles, ciudades. Usa cosas como "Reunión con el cliente", "Café Aurora", "Calle de las Flores" o "Gimnasio".
- Los **mapas se inventan siempre**. Ninguna calle, barrio, comercio ni ciudad real.
- Nunca se imprime, pide ni guarda el token de Instagram. Vive solo en los secrets de GitHub.

## Peticiones del dueño
Si en `peticiones/` hay un `.md` con `estado: pendiente`, se aplica antes que nada, de forma duradera. Después se marca `estado: aplicada` con la fecha.
