# Ideas de PRODUCTO · hueco 2026-12-11 14:00 (Agente A)

Contexto:
- Ayer y antes de ayer: 12-09 20:00 Demo 4 pasos (asistente de imprevistos + widget), 12-10 14:00 Comidas (langease, claro, amarillo), 12-10 20:00 Enfoque (money_trees, oscuro, morado).
- Ninguna de estas ideas usa el asistente, Comidas ni Enfoque. Propongo para las 20:00 una pieza **navideña de navegación (formato 4, oscura)**, así que aquí van **formatos 7 / 5 / 3 / 2, en versión clara** y sin navegación ni mapa.
- Viernes a mediodía: gente en el descanso de clase o del trabajo, que mira el móvil con prisa. Quedan 1-2 semanas de entregas y exámenes antes de las fiestas.
- Música: ni apple_music_concept, ni langease, ni money_trees (salieron en los tres últimos). Propongo `dropbox.mp3` (123 bpm, golpes claros) o `gta_how_long_2.mp3`.
- Dato de la memoria: en el formato antiguo, los reels con más retención y guardados eran los de **tensión o choque** ("¿has aguantado hasta el choque?": 9.684 vistas y 122 guardados) y los de **dato que pica** (pomodoro: 40 guardados). En el formato nuevo todavía no hay datos (como mucho, 19-60 vistas). La idea 1 aprovecha ese "choque".

---

## IDEA 1 (MI APUESTA) · Integraciones: "Lo que ya tienes, dentro."
- **Gancho (0-1 s):** tres tarjetas pequeñas de **tres calendarios distintos** entran desde tres lados con latigazo y desenfoque y **chocan** en el centro (golpe fuerte + `impacto`):
  - "Clase · Estadística" (punto azul);
  - "Turno · 16:00" (punto rojo apagado);
  - "Entrega · Proyecto final" (punto morado, el de Moodle).

  Texto encima, en 2 líneas: `Tres calendarios.` / `Ninguno te avisa.` (con "avisa." en coral #E5484D).
- **Función protagonista:** **Conexiones de calendario ("Se guarda solo")**: Calendario de Apple, Google, Microsoft y **Moodle ("tus entregas pendientes")**. Todo entra en la vista Hoy/día de Renna. La app solo lee: "Solo lo leo: nunca cambio nada" es un argumento de confianza muy vendible.
- **Formato del catálogo:** 7 · Integraciones.
- **Arco:**
  1. Choque del gancho.
  2. Las tarjetas se deshacen en partículas suaves y aparecen los logos de `anim/logos/` sobre baldosas de cristal claro (sin recolorear). Outlook va con un icono de calendario azul propio, por la licencia del SVG.
  3. Los logos vuelan uno por beat hacia un iPhone con la pantalla "Tu calendario" (titular real: "Google, Outlook, iCloud o Moodle: lo que ya tienes, dentro."). Cursor que pulsa "Conectar con Google" y "Conectar Moodle" → check + `check`.
  4. Latigazo a la vista día: las tres tarjetas del principio, **ya ordenadas** en bloques, cada una con su punto de color. La entrega lleva la etiqueta "Nuevo" amarilla: "Entrega · Proyecto final · vie 18 · 23:59".
  5. Titular final: `Lo que ya tienes,` / `dentro.` ("dentro." en teal) → cierre de marca.
- **Por qué convierte:**
  - Contesta a la objeción nº 1 antes de descargar una app de agenda: "¿Tengo que pasar todo a mano?". La respuesta es que no: se conecta y se guarda solo.
  - Moodle es un diferencial real para estudiantes en plena época de entregas.
  - El choque del gancho imita el reel antiguo con más guardados.
- **Referencia visual:**
  - `dropbox_3d_cristal.jpg`: iconos sobre cristal con profundidad de campo, aunque en **2D con sombras y blur**, sin 3D.
  - `relay_producto_tarjetas.jpg`: tarjetas de interfaz sobre fondo claro.
  - Fondo claro #F3F5FA con manchas teal y azul, como `modelo-pro`. Acento teal y un único coral en "avisa.".
- **Riesgos técnicos:**
  - Los logos son de terceros: tamaño moderado, nunca como si fueran de Renna (ver `anim/logos/LEEME.md`).
  - El de Outlook hay que sustituirlo por un icono propio.
  - El kit no trae la pantalla "Tu calendario": hay que montarla con `.card` y `.btn`. Es sencilla y está en `tu_calendario.jpg` / `conectar_moodle.jpg`.
  - Las "partículas" deben ser sobrias (puntos borrosos), nada de confeti chillón.
  - Datos inventados: asignaturas, turnos y fechas.

## IDEA 2 · "3 cosas que Renna hace y no sabías" (versión estudiante en diciembre)
- **Gancho:** contador gigante `1/3` que entra con blur + `Tu Moodle,` / `dentro.`
- **Función:** tres funciones poco conocidas, con un contador grande (1/3, 2/3, 3/3) al golpe fuerte:
  - **Moodle** con entregas pendientes;
  - **Fechas clave** en la vista mes (segmento "Todo | Fechas clave", que deja solo exámenes y entregas);
  - **Ritual 19:00** (el chip del calendario: planificar la semana el domingo).
- **Formato:** 5 · "3 cosas que no sabías".
- **Por qué convierte:** formato guardable ("me lo guardo para luego"); los guardados son la métrica que mejor empuja. Enseña profundidad de producto.
- **Referencia:** `langease_tipografia_cinetica.jpg` (números enormes, aire, lavanda) + interfaz oscura sobre fondo claro como en `modelo-pro`.
- **Riesgos:**
  - Tres funciones en 15 s pueden diluir el "único mensaje". Cada bloque tiene que durar unos 4 s, muy limpio.
  - No hay captura de la pantalla del Ritual: solo se puede enseñar el chip y su efecto (la semana rellenándose), sin inventar pantallas.

## IDEA 3 · Antes / después: "Diciembre en tu cabeza / Diciembre en Renna"
- **Gancho:** pantalla partida con cortina. Izquierda: notas sueltas que tiemblan ("¿entrega el 15 o el 18?", "regalo Marta", "cena viernes?"). Derecha: la vista mes limpia.
- **Función:** **vista mes + "Fechas clave"**. Al pulsar el segmento, el mes se vacía y solo quedan puntos en las fechas que importan (entregas, exámenes, cenas), con fichas que saltan.
- **Formato:** 3 · Antes / después.
- **Por qué convierte:** sin sonido se entiende en 1 segundo, y diciembre es el mes con más fechas que se cruzan.
- **Referencia:** `relay_producto_tarjetas.jpg` + `calendario_mes.jpg` (estética, con datos inventados).
- **Riesgos:**
  - El "antes" con notas puede parecer cutre si no se cuida: mejor tarjetitas de cristal desenfocadas que post-its de colores, para no caer en colores caramelo.
  - Choca temáticamente con la navideña de las 20:00. Si va aquí, el tono tiene que ser "exámenes y entregas", no "Navidad".

## IDEA 4 · Tipografía cinética + 1 pantalla: "¿Era el 15? ¿O el 18?"
- **Gancho:** `¿Era el 15?` (entra gigante con blur) → `¿O el 18?` (latigazo) → `¿O era ayer?` (en coral, con golpe y `glitch` sutil).
- **Función:** **Moodle conectado**: en el clímax aparece una sola pantalla con la tarjeta "Entrega · Proyecto final · vie 18 dic · 23:59", que entra sola con la etiqueta "Nuevo".
- **Formato:** 2 · Tipografía cinética + 1 pantalla.
- **Por qué convierte:** es un miedo concreto (olvidarse de una entrega) con el que se identifica cualquier estudiante. Es corta y rápida, ideal para un viernes a mediodía.
- **Referencia:** `langease_tipografia_cinetica.jpg` + cierre `modelo-pro`.
- **Riesgos:** el 70 % es texto. Si el ritmo no está perfectamente cosido a `dropbox.mp3`, cae en el formato "monótono" jubilado. Necesita muchísimo trabajo de cinética.

---
**Recomendación para las 14:00:** **Idea 1 (Integraciones, formato 7, clara, acento teal, `dropbox.mp3`)**.
- Estrena formato y función.
- No toca nada de lo publicado en los últimos dos días ni lo que propongo a las 20:00 (navegación navideña, oscura).
- Resuelve la objeción que más frena la descarga.

**Plan B:** Idea 4, si el guionista quiere algo más corto y tipográfico; usa la misma función (Moodle), pero con menos riesgo de logos.
