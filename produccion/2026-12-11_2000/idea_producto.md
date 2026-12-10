# Ideas de PRODUCTO · hueco 2026-12-11 20:00 (Agente A)

Contexto:
- Viernes noche de diciembre: cenas de empresa, quedadas con amigos y compras de regalos. Es **la pieza navideña** del día (música `navidad_*`, permitida hasta el 6 de enero).
- Últimos vídeos:
  - 12-09 20:00 imprevistos + widget "Sal en", cuyo remate fue el widget verde "Café Aurora";
  - 12-10 14:00 Comidas;
  - 12-10 20:00 Enfoque (oscuro, morado).
- Para las 14:00 propongo **Integraciones (formato 7, clara, `dropbox.mp3`)**. Así que aquí: **ni integraciones, ni Moodle, ni vista mes**. Versión **oscura** #0A0A0A con brillo, para alternar con la clara de las 14:00.
- Memoria: en el formato antiguo, el reel de "**no llegas tarde por salir tarde…**" tuvo el mejor tiempo medio de visionado (20,1 s) y 13 guardados. El de "llegar tarde ya no es una opción" también estuvo por encima de la media. Llegar tarde funciona: lo usa la idea 1.
- Música: `navidad_2.mp3` o `navidad_3.mp3` (117,5 bpm). Ninguna se ha usado en el formato nuevo.

---

## IDEA 1 (MI APUESTA) · POV navegación: "POV: cena de empresa a las 21:30."
- **Gancho (0-1 s):** reloj enorme `21:12` en Inter Display. Encima, al beat: `POV:` / `la cena es a las 21:30` ("21:30" en teal). Al siguiente beat, el reloj **salta a 21:13** con tick, y debajo, pequeño: `y sigues en el sofá.`
- **Función protagonista:** la **navegación paso a paso de Renna** sobre **mapa inventado** (`renna.ui.mapa(semilla,…)`, ruta teal `#ruta` que se dibuja con `stroke-dashoffset`, bandera `#destino`), junto con la **isla dinámica** (punto teal + hora de llegada, como `isla_dinamica.jpg`). Piezas:
  - tarjeta superior: flecha teal en cuadrado + "350 m · Gira a la derecha en Calle del Olmo";
  - tarjeta inferior: "9 min · Llegas 21:27 · 2,1 km";
  - destino inventado: "Restaurante La Pérgola".

  **No** sale el widget verde "Sal en" del 12-09: aquí el héroe es el trayecto.
- **Formato del catálogo:** 4 · POV / situación.
- **Arco (unos 15 s):**
  1. Gancho del reloj.
  2. El 1 de "21:13" se convierte en la isla dinámica, que se estira (morph) con el punto teal y "21:27" → latigazo hacia dentro del móvil.
  3. Pantalla Hoy oscura con "Empezar trayecto". El cursor pulsa → `clic`.
  4. La cámara entra en el mapa, que se inclina suave en perspectiva 2,5D (CSS `rotateX`, no 3D). La ruta teal se dibuja al beat y las tarjetas de giro cambian 2-3 veces con latigazo ("350 m" → "120 m" → "Gira a la izquierda").
  5. Contador "9 min → 0 min" + bandera. Etiqueta que salta: `Llegas 21:27` y check.
  6. Titular: `Llegas.` / `Y te sobran 3 minutos.` ("3 minutos." en teal) → cierre de marca.
- **Por qué convierte:**
  - Dolor universal y de temporada: llegar tarde a la cena de empresa o de amigos.
  - El mapa oscuro con la ruta teal que se dibuja es el plano más "motion design de estudio" que podemos hacer con el kit.
  - Se entiende sin sonido: hora, ruta, llegas.
  - Lo respalda el mejor dato de retención de la cuenta ("no llegas tarde por salir tarde").
- **Referencia visual:**
  - `amazon_movil_mapa_caja.jpg`: móvil + mapa con ruta, en versión oscura.
  - `netflix_movil_oscuro.jpg`: brillo de marca sobre negro.
  - `notificaciones_cristal_oscuro.jpg`: tarjetas de giro de cristal oscuro.
  - Acento único: teal #24B6A9. Toque navideño solo en la música y en 3-4 luces bokeh cálidas muy desenfocadas al fondo (nada de árboles, gorros ni emojis).
- **Riesgos técnicos:**
  - El mapa tiene que ser 100 % inventado: semilla nueva y nombres ficticios (Calle del Olmo, Plaza de la Luz). Nada de "Café Aurora", que ya salió.
  - La inclinación 2,5D del mapa SVG con `rotateX` puede pixelar: renderizar el SVG grande (2×) y escalar.
  - La ruta debe tener longitud calculable (`getTotalLength`).
  - El morph reloj → isla hay que cuidarlo; si no queda limpio, un corte al beat con whoosh.
  - Vigilar que no se lea como "otra vez el aviso de salir" del 12-09: sin widget de bloqueo verde.

## IDEA 2 · La pantalla de bloqueo cuenta la historia: "Tu viernes de cena, sin abrir la app."
- **Gancho:** `Sin abrir` / `la app.` sobre una pantalla de bloqueo oscura que se enciende.
- **Función:** solo lo que vive fuera de la app:
  - widget en vivo negro "Libre · Quedan 41:20";
  - notificación prioritaria "Recoge el regalo · antes de las 20:30";
  - isla dinámica con punto teal y "21:27";
  - widget "Ahora · Cena de empresa · Hecho".
  - El reloj de la pantalla corre de 18:00 a 21:30 entre plano y plano.
- **Formato:** 6 · La pantalla de bloqueo cuenta la historia.
- **Por qué convierte:** muy premium y muy de iOS; enseña que Renna trabaja sin que la abras.
- **Referencia:** `notificaciones_cristal_oscuro.jpg` + `NIVEL_MINIMO_modelo_pro_3.jpg` (pantalla de bloqueo).
- **Riesgos:** el widget de bloqueo fue el remate del 12-09 (hace 2 días). No incumple la regla de "dos días seguidos", pero se parece. Mejor dejarla para el lunes o el martes.

## IDEA 3 · Tipografía cinética + 1 pantalla: "Sobrevivir a diciembre."
- **Gancho:** `3 cenas.` / `2 exámenes.` / `14 regalos.` (una línea por golpe fuerte) → `0 tardes libres.` (en coral, con `impacto`).
- **Función:** la **vista día por bloques con lo fijo con candado**: en el clímax, una sola pantalla con el viernes encajado ("Estudio · tema 4", "Comprar regalo", "Cena con amigos 🔒") y una franja "Libre · 1 h 10".
- **Formato:** 2 · Tipografía cinética + 1 pantalla.
- **Por qué convierte:** humor reconocible de diciembre, que se comparte ("esto soy yo") y se lee sin sonido.
- **Referencia:** `langease_tipografia_cinetica.jpg`, en versión oscura.
- **Riesgos:**
  - Ya salió en el cajón de ideas del 12-10 (B2) y no se eligió.
  - Si no se cose al detalle con la música, se vuelve "monótono".
  - La vista día puede recordar al asistente del 12-09.

## IDEA 4 · Antes / después nocturno: "Mismo viernes. Otra noche."
- **Gancho:** cortina vertical que barre la pantalla. Izquierda: "21:34 · Llegas tarde" con la isla dinámica en coral. Derecha: "21:27 · Llegas" en teal.
- **Función:** **navegación + hora de salida calculada** (la misma familia que la idea 1, contada como comparación).
- **Formato:** 3 · Antes / después.
- **Por qué convierte:** contraste inmediato; el coral contra el teal se lee al instante.
- **Referencia:** `netflix_movil_oscuro.jpg`.
- **Riesgos:**
  - Dos estados de mapa a la vez en 1080 px de ancho: mucho detalle pequeño.
  - Menos espacio para el plano bonito de la ruta.
  - Es la idea 1 contada peor; solo sirve como plan B.

---
**Recomendación para las 20:00:** **Idea 1 (POV navegación, formato 4, oscura, acento teal, `navidad_2.mp3`)**.
- Estrena la navegación como protagonista.
- Es la pieza navideña del día sin caer en lo cursi.
- No comparte formato, función ni paleta con la de las 14:00 (Integraciones, clara) ni con los tres últimos vídeos.
- Tiene detrás el mejor dato de retención de la cuenta.

**Plan B:** Idea 2 (pantalla de bloqueo), si el revisor ve demasiado cerca el 12-09; en ese caso, mejor moverla a la semana que viene.
