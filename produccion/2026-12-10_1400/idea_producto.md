# Ideas de PRODUCTO · hueco 2026-12-10 14:00 (Agente A)

Contexto que he mirado antes de proponer:
- Lo publicado: hoy 20:00 = "Demo en 4 pasos" con asistente de imprevistos + widget de bloqueo (modelo-pro). Los del 8 y el 9 por la mañana eran frases sobre foto (formato jubilado). **Comidas, Enfoque, Integraciones, Calendario/Fechas clave y Modo cocina no han salido nunca.**
- No existe `estadisticas.json`, así que no hay datos de retención que manden.
- Hueco de las 14:00 = hora de comer. La función que conecta con ese momento es **Comidas** (menú con IA → compra → modo cocina).
- Para que mañana no se parezca a la de hoy: nada de titular con etiqueta "01 · paso" ni la estructura de 4 tiempos, y el asistente de imprevistos no puede salir.
- Para no chocar con la de las 20:00: dejo **Enfoque** para las 20:00 (ver su archivo). Aquí van Comidas, Integraciones y Calendario.

---

## IDEA 1 (MI APUESTA) · "¿Qué ceno hoy?" → resuelto en 3 toques
- **Gancho (0-1 s, texto exacto):** `¿Qué ceno` / `hoy?` (dos palabras gigantes al beat; "hoy?" en amarillo #F7C531)
- **Función protagonista:** Comidas → **Menú con IA** ("Proponer mi semana") → **lista de la compra automática** (contador "Compra · 0" que sube a "Compra · 24") → **Modo cocina** con paso grande y temporizador.
- **Formato del catálogo:** 8 · Comidas y cocina.
- **Por qué convierte:** "qué ceno" es la pregunta diaria que más pereza da. Es un dolor universal (estudiantes con tuppers, gente que trabaja), y a la hora de comer se identifica en el acto. Además enseña que Renna no es "otro calendario": también te quita la cena y la compra. Es un argumento muy fuerte para el "todo en 1" y el precio.
- **Arco (sin 4 pasos con etiqueta):** pregunta gigante → la pregunta se convierte en la tarjeta "Menú con IA" → pulsa "Proponer mi semana" → 7 tarjetas de día (L-D) en abanico con platos inventados ("Lun · Crema de calabaza", "Mar · Pasta al pesto"…) → se apilan y se convierten en la lista "Compra · 24" con checks que caen al beat → corte seco a Modo cocina: "Paso 3 de 5", chip "Fuego medio" y temporizador circular amarillo que corre → titular final "La cena, **resuelta.**" → cierre de marca.
- **Referencia visual:** `langease_tipografia_cinetica.jpg` (palabras sueltas, barra/contador que se llena, tarjetas en abanico) + `relay_producto_tarjetas.jpg` (tarjetas de interfaz sobre fondo claro). Fondo claro de modelo-pro con acento **amarillo #F7C531** (en la app, el icono del menú IA y el modo cocina son naranja/ámbar: encaja).
- **Viabilidad con el kit:** alta y sin 3D.
  - Sirven tal cual: `.iphone`, `.segmento` ("Receta de hoy | Compra · N" y "Comida · 14:00 | Cena · 21:30"), `.card`, `.btn`, `.check`, `.fila-lista`, `icono("chispa")`, `icono("cubiertos")` y `tabs("comidas")`.
  - Hay que hacer a mano: el anillo del temporizador (SVG circle con `stroke-dashoffset`), la barra segmentada de pasos (5 rectángulos) y el chip "Fuego medio" (pill coral translúcido, como en `modo_cocina.jpg`). Son 20 líneas de CSS.
  - El contador "Compra · 0 → 24" se hace con `TextPlugin` o un objeto contador, igual que "4 cambios" en modelo-pro.
- **Datos inventados:** platos genéricos (crema de calabaza, pasta al pesto, lubina NO porque sale en la captura → usar "salmón al horno"), cantidades genéricas.

## IDEA 2 · Integraciones con examen de enero: "Tus 4 calendarios. 1 sitio."
- **Gancho:** `4 apps.` → `1 sitio.` ("1 sitio." en teal)
- **Función:** "Se guarda solo": conectar Apple, Google, Microsoft y **Moodle** (entregas pendientes del aula virtual), que caen en la vista de mes con "Fechas clave".
- **Formato:** 7 · Integraciones ("Lo que ya tienes, dentro.").
- **Por qué convierte:** en diciembre los estudiantes tienen entregas de Moodle y exámenes de enero repartidos entre el aula virtual, Google del trabajo y la agenda personal. "Solo lectura: nunca cambia nada" quita el miedo a conectar. Es una barrera de entrada muy clara que la app resuelve.
- **Arco:** cuatro "islas" de calendario flotando y desordenadas (desenfocadas) → los logos entran uno por beat en el icono de Renna → la vista mes de diciembre se llena de puntos de colores → pestaña "Fechas clave" → tarjeta "Entrega · Estadística · 14 ene" con etiqueta → "Lo que ya tienes, **dentro.**" → cierre.
- **Referencia:** `dropbox_3d_cristal.jpg` (iconos entrando a un centro, tipografía gigante) en versión plana 2D con sombras suaves.
- **Viabilidad:** media-alta.
  - Los logos están en `anim/logos/`.
  - OJO: el de Outlook pide atribución, así que hay que usar un icono propio de calendario azul (o confirmarlo con el dueño). Logos tal cual, sin recolorear y en tamaño moderado.
  - La vista mes hay que maquetarla (grid de 7×5, sencillo). Lo demás es `.segmento` y `.card`.

## IDEA 3 · Tipografía cinética + 1 pantalla: "Diciembre no perdona."
- **Gancho:** `Diciembre` / `no perdona.` ("no perdona." en coral #E5484D)
- **Función:** Calendario mes + **Fechas clave** + **Ritual 19:00** (el botón "Ritual" de la captura: repasar la semana a una hora fija).
- **Formato:** 2 · Tipografía cinética pura + 1 pantalla.
- **Por qué convierte:** nombra la saturación de la época (cena de empresa, amigo invisible, compras, exámenes) con palabras gigantes al beat. Todo el mundo se reconoce. En el clímax aparece la vista de mes ordenada con las fechas clave.
- **Arco:** palabras una por beat ("Cena de empresa." "Amigo invisible." "Regalos." "Exámenes.") que se van acumulando y desenfocando atrás → se colapsan en el móvil con la vista mes y la pestaña "Fechas clave" (4 filas con check) → "Todo, **en su sitio.**" → cierre.
- **Referencia:** `langease_tipografia_cinetica.jpg` y `NIVEL_MINIMO_modelo_pro_1.jpg` (palabras con desenfoque y escala).
- **Viabilidad:** alta (casi todo es texto, más una pantalla), pero tiene menos producto que la Idea 1. La guardaría como plan B si la de Comidas no pasa la revisión.

## IDEA 4 · "3 cosas que Renna hace y no sabías"
- **Gancho:** `1/3` gigante + `Te dice qué cenar.`
- **Función:** tres funciones secundarias: **Menú con IA** (1/3), **Modo cocina con temporizador** (2/3) y **Moodle → entregas en tu calendario** (3/3).
- **Formato:** 5 · "3 cosas…".
- **Por qué convierte:** el formato lista retiene hasta el 3/3. Además, abre la percepción de la app más allá de "agenda".
- **Referencia:** `relay_producto_tarjetas.jpg` (una tarjeta de interfaz por paso, con número).
- **Viabilidad:** alta. Riesgo: con 15 s, tres funciones quedan apretadas y el "mensaje único" se diluye. Solo la usaría si se recorta a una pantalla por punto.

---
**Recomendación para las 14:00:** Idea 1 (Comidas, formato 8, fondo claro, acento amarillo). Es la única que encaja con la hora y estrena función. Plan B: Idea 2 (Integraciones, con Moodle y exámenes).
