# Ideas de PRODUCTO · hueco 2026-12-10 20:00 (Agente A)

Contexto:
- Hoy a las 20:00 salió "Demo en 4 pasos" con asistente de imprevistos + widget de bloqueo.
- Las 14:00 de mañana las propongo para **Comidas** (formato 8). Este hueco debe tener otro formato y otra función.
- Franja de noche: es cuando la gente "va a ponerse a estudiar/trabajar" y acaba en el móvil. Época de exámenes de enero.
- Versión **oscura** (#0A0A0A con brillo), para alternar con la clara de las 14:00 y con la de hoy.
- Ninguna lleva el asistente de imprevistos. El widget de bloqueo, como mucho, de pasada (no protagonista).

---

## IDEA 1 (MI APUESTA) · Enfoque: "Ibas a estudiar 10 minutos."
- **Gancho (0-1 s, texto exacto):** `Ibas a estudiar` / `10 minutos.` ("10 minutos." en morado #AC58E2). Línea 2 al beat siguiente: `Llevas 47 en el móvil.`
- **Función protagonista:** **Enfoque, el bloqueador de apps real**: interruptor "Modo automático" (apagado → encendido), perfil "Concentración", **Horario fijo** con días L-V en morado y "Desde 19:00 · Hasta 21:00", y "Apps fuera · 3 apps". El remate es lo que pasa al abrir una app bloqueada: una pantalla de enfoque con escudo morado: "Ahora toca: **Estudio · tema 4**".
- **Formato del catálogo:** 9 · Enfoque ("Las redes, fuera hasta las 21:00").
- **Por qué convierte:** es el dolor nº 1 del estudiante en diciembre y enero (procrastinar con el móvil).
  - La diferencia frente a un temporizador es real y vendible: **"El bloqueo es real: esas apps muestran una pantalla de enfoque aunque la app esté cerrada"** (texto de la propia app).
  - Además, va ligado a tu calendario: bloquea a la hora de tu bloque de estudio, sin acordarte.
  - Publicado a las 20:00, pilla al espectador justo en el momento del dolor.
- **Arco (sin etiquetas "01 · paso"):**
  1. Contador grande "47:12" que sube rápido, con iconos de apps genéricas (sin marcas: cuadrados redondeados de cristal oscuro) que caen como notificaciones con desenfoque de movimiento (estilo `notificaciones_cristal_oscuro.jpg`).
  2. Latigazo al móvil en Enfoque: el cursor pulsa el interruptor y se enciende en morado con un brillo.
  3. Los chips L M X J V se encienden uno por beat.
  4. "Apps fuera · 3": tres iconos genéricos entran en un candado (`icono("candado")`).
  5. Intento de abrir una app → se estrella contra la pantalla de enfoque con escudo: "Ahora toca: Estudio · tema 4 · hasta las 21:00".
  6. Titular "Las redes, **fuera.**" → cierre de marca.
- **Referencia visual:** `notificaciones_cristal_oscuro.jpg` (oscuro, cristal, notificaciones que se apilan) + `netflix_movil_oscuro.jpg` (móvil oscuro con brillo de marca). El morado es el acento real de la sección Enfoque en la app: paleta contenida, un solo color.
- **Viabilidad con el kit:** alta y sin 3D.
  - Sirven tal cual: `.iphone`, `.interruptor` (animar knob y fondo), `.segmento` (Concentración | Desconexión), `.dia-chip` (días L-D), `.card`, `.btn` ("Elegir apps del iPhone"), `icono("escudo")`, `icono("candado")`, `tabs("enfoque")` y `.noti-ios` para el caos inicial.
  - Hay que hacer: la pantalla de enfoque de app bloqueada (fondo negro, escudo morado grande, 2 líneas de texto; sencilla) y los iconos de apps genéricas sin logos de marca (degradados apagados con un glifo simple).
- **Datos inventados:** "Estudio · tema 4", horas 19:00-21:00, sin nombres de redes reales.

## IDEA 2 · Antes / después: "El mismo martes."
- **Gancho:** `Mismo día.` / `Otra vida.` ("Otra vida." en teal)
- **Función:** **Vista día por bloques** + **calendarios conectados** ("Se guarda solo"): el día lleno de huecos y solapes pasa a ordenarse en bloques de color con candado en lo fijo (como `dia_bloques.jpg`: Trabajo 🔒, Comida, Estudio…).
- **Formato:** 3 · Antes / después (cortina que barre de izquierda a derecha).
- **Por qué convierte:** comparación instantánea sin sonido. Diciembre = día con cena de empresa a las 21:30 + estudio + compras.
- **Referencia:** `relay_producto_tarjetas.jpg` + `netflix_movil_oscuro.jpg`.
- **Viabilidad:** alta (`.vista`, `.bloque`, `.horas`). Riesgo: si el "después" parece una reordenación, se confunde con el asistente de hoy. Hay que vender "todo en un sitio" y no "reordenar".

## IDEA 3 · POV navegación: "POV: cena de empresa a las 21:30."
- **Gancho:** `POV:` / `cena de empresa a las 21:30` → isla dinámica "21:12".
- **Función:** **Navegación paso a paso** (tarjeta "670 m · Gira a la derecha", "8 min · Llegas 21:28") sobre **mapa inventado** (`renna.ui.mapa(semilla,…)` con ruta teal dibujándose) + isla dinámica.
- **Formato:** 4 · POV / situación.
- **Por qué convierte:** muy de la época y muy visual (mapa oscuro con ruta teal que se dibuja = motion bonito).
- **Referencia:** `amazon_movil_mapa_caja.jpg` (móvil + mapa) en versión oscura.
- **Viabilidad:** alta (el mapa está en el kit, la ruta con id `ruta` se anima con `stroke-dashoffset`). **Pega:** el aviso "sal en…" y la isla salieron hoy como remate. Solo serviría si la navegación es claramente la protagonista y se evita el widget verde. La dejo para otro día.

## IDEA 4 · La pantalla de bloqueo cuenta la historia: "Tu jueves, sin abrir la app."
- **Gancho:** `Sin abrir` / `la app.`
- **Función:** solo pantalla de bloqueo: widget en vivo negro "Libre · Quedan 28:03" → verde "Ahora · Estudio · Hecho / No pude" → isla con la hora → notificación "Cena · 21:30 · Compra lista".
- **Formato:** 6.
- **Por qué convierte:** muy limpio y premium. Pero **repite el widget de bloqueo de hoy** en función protagonista, así que lo descarto para mañana y lo dejo para dentro de 3-4 días.

---
**Recomendación para las 20:00:** Idea 1 (Enfoque, formato 9, fondo oscuro, acento morado #AC58E2). Estrena función, encaja con la hora y la época, y es distinta en formato, función y paleta tanto de la de hoy como de la de las 14:00 (Comidas, clara, amarillo). Plan B: Idea 2 (antes/después con vista día), pero vigilando que no parezca el asistente.
