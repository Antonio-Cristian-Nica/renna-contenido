
## 2026-12-09 · revisor

Comprobado: beats de `money_trees` contra musica.json (B0-B20 reales; el 17,62 del final no está en el json, es B20 + 1 beat, pero la energía cae a 0,02 en el segundo 17, así que el corte es un final de frase válido); golpes 6,36 / 8,87 / 10,10 / 10,96 / 11,77 bien usados. Duración 17,62 s. Zona segura correcta (titulares 300-550, cierre 820-1280). Cierre con los 4 textos exactos de modelo-pro. Datos inventados (Rizo, Charla, Pikko, Vista+, «Piso 3º», «Estudio · tema 4»); las horas 10:00-12:00 de `enfoque.jpg` no se usan. Formato 9 y función Enfoque son nuevos: no repiten ni la demo en 4 pasos de hoy (imprevistos + widget) ni Comidas de mañana 14:00. Paleta (oscura y morada) contraria a la de las 14:00 (clara y amarilla), y la pista también rota. Todo viable con el kit (`movil`, `.interruptor`, `.dia-chip`, `.noti-ios`, `icono("escudo"/"candado")`, `tabs("enfoque")`), sin 3D.

### Primera puntuación

| criterio | nota |
|---|---|
| Gancho del primer segundo | 4 |
| Claridad sin sonido | 4 |
| Conexión real con función de Renna | 5 |
| Potencial de descarga | **3** |
| Originalidad frente a lo publicado | 5 |
| Encaje con referencias | 4 |
| Viabilidad técnica | 4 |

**Por qué el 3 (y el fallo de coherencia):**
- El clímax pasaba a las 20:51 del mismo jueves: el bloqueo «hasta las 21:00» protegía 9 minutos, justo después de haber perdido la tarde.
- El remate no demostraba la promesa («ya no pierdes la tarde»), solo que la app bloquea.
- Además, el horario de 19:00 a 21:00 recién activado a las 20:48 no cuadraba con una pantalla que dice «Ahora toca: Estudio».

### Cambios hechos en guion.md
1. **Escena 6 al día siguiente.** Barra de estado «19:02» y ceja nueva «Viernes, 19:02» (y≈260; «19:02» en blanco). Es la misma hora del gancho: ayer se perdió la tarde y hoy, a esa hora, Rizo no abre. Ahora horario, ceja, pantalla de enfoque y titular cuadran, y el bloqueo cubre la tarde entera.
2. **Titular clímax movido al golpe real 12,82** (antes, B15 = 12,61, que no es golpe). Baja a y=330-550 para dejar sitio a la ceja.
3. **Escena 2, legibilidad.** El móvil pasa a escala 1,12 y en el lienzo las notificaciones tienen título ≥ 26 px y cuerpo ≥ 24 px. Como mucho 4 notificaciones nítidas a la vez y ningún texto por debajo de y=1500.
4. **Escena 3:** barra de estado «20:48» (sigue siendo el mismo jueves).
5. **Privacidad:** glifos de Rizo y Pikko en blanco sobre grafito, sin rojo ni anillo de historias que recuerde a marcas reales.
6. **Línea `texto:` del encabezado** actualizada con «Hasta que lo automatizas.» y «Viernes, 19:02.».

### Puntuación final

| criterio | nota |
|---|---|
| Gancho del primer segundo | 4 |
| Claridad sin sonido | 4 |
| Conexión real con función de Renna | 5 |
| Potencial de descarga | 4 |
| Originalidad frente a lo publicado | 5 |
| Encaje con referencias | 4 |
| Viabilidad técnica | 4 |

Todo ≥ 4 → **guion-ok**.

**Avisos para edición:**
- La Escena 6 es la más cargada (pantalla de inicio → zoom → choque → ceja → titular, en 2,7 s). Que no aparezcan dos cosas nuevas en el mismo instante.
- El knob del interruptor tiene que ser un `<span>` real.
- Ojo con el `immediateRender: false` en los `fromTo` de la pila de notificaciones.

## 2026-12-09 · animación

Montada `escena.html` siguiendo el guion beat a beat (BT/B(n) de money_trees, DUR 17,62 s), sin 3D, con el contrato de siempre (window.TL en pausa, window.DUR, window.listo). Nada de rAF/setTimeout/Math.random; todos los fromTo posteriores con immediateRender:false.
- **Gancho:** «Iba a mirar» / «una cosa.» (morado) con escala+blur; reloj «Eran las 19:02» que rueda a pasos con blur hasta «Son las 20:47» con sacudón; el reloj gigante vuela y se convierte en el reloj de la pantalla de bloqueo (destino medido con getBoundingClientRect a B4).
- **Caos:** pantalla de bloqueo negra con brillo morado, 5 notificaciones de cristal oscuro (Rizo, Charla, Pikko, Rizo, Vista+) con glifos propios en blanco sobre grafito; pila que empuja, profundidad de campo en las de abajo (máx. 3 nítidas + 1 desenfocada), píldora «+37». Título 24 px y cuerpo 22 px dentro del móvil (≈27/25 px en lienzo).
- **Interruptor:** latigazo lateral a Enfoque recreado de enfoque.jpg en oscuro; knob como `<span>` real que se desliza en B7,5 con pulso de brillo del escudo, «Apagado → Encendido» y texto nuevo.
- **Horario:** scroll a «Horario fijo», cámara a 1,25; chips L-V al medio beat con destello; Desde/Hasta ruedan a 19:00/21:00 en B11.
- **Apps bajo llave:** 3 iconos de 170 px salen del móvil, se aspiran y aparece un candado propio (anilla animable) que se cierra en B13 con onda; «Apps fuera · 3 apps».
- **Clímax:** «Viernes, 19:02», pantalla de inicio inventada (3 apps con candado mini), cursor pulsa Rizo, zoom tipo iOS y choque contra la pantalla de enfoque («Ahora toca: / Estudio · tema 4 / Hasta las 21:00 / Volver»); titular al golpe 12,82 palabra a palabra; empuje de cámara.
- **Cierre:** el escudo vuela al punto del wordmark y se vuelve teal; textos exactos de modelo-pro en oscuro (wordmark claro, píldora clara), brillo teal leve detrás; pulso del punto en B20.

Desviaciones conscientes:
- No hay Inter Display 300 en `anim/fuentes`: el reloj fino usa **Geist 300** (ya está en renna.css).
- Los titulares se ajustan solos para no pasar de 880 px («De lunes a viernes,» baja de 104 px a ~96 px).
- En la escena 4 el móvil queda a escala 1,25 (no 1,14) y más abajo, para que chips y horas se lean y la tarjeta quede en y≈840-1200.
- El candado mini va en las 3 apps bloqueadas (no solo en Rizo), para que cuadre con «Tus 3 apps».
- En la escena 5, el móvil de fondo se queda al 20 % y con blur de 10 px, para que el candado y su texto no se peguen a la interfaz.
- Se añadió una franja que tapa el contenido bajo la barra de estado al hacer scroll.

Dudas para montaje y encargado:
- Entre 14,0 y 14,1 el escudo-proxy arranca despacio (ease `latigo`). Si se nota parado, se puede adelantar 0,1 s.
- El cursor es un círculo semitransparente con borde y sombra: sobre el knob blanco se distingue, pero es discreto.

## 2026-12-09 · montaje

Respuesta a las notas de la jefa (película revisada hoja a hoja y fotogramas sueltos en 6,30 / 6,40 / 11,45 / 11,80 / 14,00-14,20):
- **Cámara que acerca lo que importa.** Nuevo ayudante `cam()`/`camT()` que encuadra un punto de la pantalla a una escala dada (en los planos con titular, el borde superior del móvil se queda fijo en y≈600, bajo el texto, así nunca se pisan).
  - Notificaciones (B4-B6): móvil a ×1,5 → ×1,64, centrado en la pila; títulos ≈ 36 px y cuerpo ≈ 34 px en lienzo. Golpe de cámara (#cam ×1,014) en cada notificación que cae.
  - Enfoque: latigazo a plano medio (×1,3) en B6; en B7 la cámara entra en la tarjeta del interruptor (×1,95 → ×2,03). «Modo automático», «Apagado/Encendido» y «Las redes campan a sus anchas.» se leen sin esfuerzo.
  - Horario: en B8 scroll + cámara a los chips (×1,9) que va siguiendo de L a V hasta B10,5; en B11-0,3 latigazo con desenfoque a Desde/Hasta (×2,12) para que el rodillo 19:00/21:00 caiga en B11 a pantalla grande.
  - Clímax: inicio a ×1,38; con el zoom de iOS la cámara se mete a ×1,55 → ×1,63 en la pantalla de enfoque. El bloque escudo/«Ahora toca»/«Estudio · tema 4»/«Hasta las 21:00» sube 110 px dentro de la pantalla para quedar en y≈800-1250 (zona segura).
- **«Hasta que / lo automatizas.»**: ya no hay beats parados: B6 latigazo, B6,5 titular, B6,5-B7 deriva lateral, B7 empuje a la tarjeta + llega el cursor, clic en el golpe 6,36 (knob + onda + empujón de cámara ×1,035 + brillo), deriva suave hasta B8.
- **Cursor**: círculo de toque blanco de 54 px con anillo oscuro y halo morado; al pulsar se hunde (0,78) y suelta una onda morada (`.curO`) que se abre ×2,8. Igual en el toque a Rizo (B14).
- **Vuelo escudo → punto**: arranca seco (ease `disparo` 0.3,0.75,0.2,1, 0,3 s) desde B17-0,3 y aterriza justo en B17 con las letras, con pulso ×1,45 del punto al aterrizar. El titular «Las redes, fuera hasta las 21:00.» se queda hasta que el escudo despega (≈1,2 s legible entero); palabras con stagger 0,045. Golpe de cámara al entrar el titular en 12,82.
- Salida de «Tus 3 apps» más corta (0,22 s) para que no se pise con el móvil que vuelve.
- Duración 17,62 s sin cambios; todos los eventos siguen en beats/golpes de money_trees.

## 2026-12-09 · música y acabado

- **Pista:** `money_trees.mp3`, `inicio_musica: 0` (confirmado). Medido con ffmpeg (volumedetect, tramos de 0,5 s): cuerpo entre −10 y −17 dB hasta 16 s; 16,5 s −19,8; 17,0 s −32; 17,3 s −47; 17,6 s silencio. El corte en 17,62 cae justo donde la frase musical se apaga sola: final limpio, sin fundido añadido. Render de prueba (`/tmp/prueba_2000.mp4`, 30 fps con música): vídeo 17,63 s, audio 17,62 s, niveles iguales que la pista.
- **Textos:** ortografía revisada en guion y escena (tildes, comillas «», «3º», «días», «Cámara», «Música»); sin frases de anuncio ni de IA. Encabezado: `texto` no coincide con ninguna fila de `calendario.csv`; `descripcion` humana, 2 frases, sin hashtags.
- **Horas coherentes:** gancho 19:02 → 20:47 en la pantalla de bloqueo «Jueves, 10 de diciembre» (el 10/12/2026 es jueves, el 11 viernes); Enfoque a las 20:48; horario L-V 19:00-21:00 (los rodillos pasan por 12:00/16:30 y 14:00/18:30 solo como animación); clímax «Viernes, 19:02» con barra de estado 19:02; pantalla de enfoque «Hasta las 21:00» y titular «hasta las 21:00.». Todo cuadra.
- **Datos inventados:** apps Rizo, Charla, Pikko, Vista+ con glifos propios blancos sobre grafito (sin rojo, sin anillo de historias, sin logos); «Piso 3º», «Estudio · tema 4», horas y fecha inventadas; nada sale de las capturas (las 10:00-12:00 de `enfoque.jpg` no aparecen). (La app de vídeos se llamaba «Lumo»; la jefa la renombró a «Rizo» el 2026-12-09 por coincidir con un producto real.)
- **Cierre:** textos exactos de modelo-pro («Renna.» con punto teal #24B6A9, «Reordena tu vida.», «Ya en el App Store», «3 días gratis · para iPhone»), misma maquetación invertida a oscuro. Subtexto subido de #8A8A8A a #9A9A9A para que aguante la compresión de Instagram sobre el brillo.
- **Pantalla de enfoque:** el botón «Volver» queda fuera de encuadre porque la cámara va en primer plano y el móvil se corta por abajo del lienzo; se lee como plano cerrado, no como error. Ningún texto cortado.
- **Arreglo de acabado:** durante el zoom tipo iOS (≈11,8-12,2 s) el icono que se abría era una losa gris plana (#2F2F33) que parecía una pantalla vacía. Ahora el icono se funde a negro mientras se abre (`backgroundColor` → #050505, 0,26 s), así enlaza con la pantalla de enfoque sin un plano gris.
- Película revisada hoja a hoja y fotogramas a tamaño completo (12,00 / 13,25 / 17,50 y 12,1 del mp4). Estado: animado.

## 2026-12-09 · encargado

Cambio obligatorio de la jefa: la app inventada «Lumo» coincidía con un producto real → renombrada a **«Rizo»** (mismo número de letras, layout intacto) en escena.html, guion.md, idea*.md y estas notas.

Primera pasada (película entera hoja a hoja + fotogramas a tamaño completo) → **animacion-rehacer**, dos notas:
1. **Horario (≈9,3-9,7 s):** los rodillos encajaban en 19:00/21:00 a las 9,51/9,56 y el móvil se desenfocaba en B11,5 (9,70): el dato clave del plano se veía nítido ~0,15 s. Un espectador nunca lo lee en la interfaz.
2. **Clímax (≈11,9-12,4 s):** el zoom tipo iOS dejaba una losa oscura sobre medio inicio con los demás iconos quietos y luego ~0,3-0,4 s de pantalla negra vacía antes de que apareciera la pantalla de enfoque. Parecía un fallo de carga justo en el momento clave.

Correcciones hechas (sin rAF/setTimeout/Math.random; fromTo con immediateRender:false):
1. Salida del móvil y de «De lunes a viernes» movida a B11,75−0,06 (9,84 s) y más seca (0,32 s, power2.in), para terminar justo antes del golpe de B12 (10,10). Al encajar los rodillos (B11+0,26) los campos Desde/Hasta dan un pulso de brillo morado y el texto pasa a blanco. Ahora 19:00 / 21:00 se leen nítidos ~0,35 s y con acento.
2. En el toque a Rizo (B14) los iconos del inicio y el dock se agrandan ×1,22, se desenfocan y se van (0,18 s, como iOS); la pantalla de enfoque entra por opacidad en B14+0,18 dentro del zoom, y escudo y textos en B14+0,2/+0,26. El choque (escala + sacudida) sigue en B14,5, ya con «Ahora toca: Estudio · tema 4» visible. Sin planos negros.

Segunda pasada: película completa revisada de nuevo + fotogramas sueltos (9,4-10,4 y 11,85-12,45 cada ~0,07 s).

**encargado: aprobado.** Gancho fuerte («Iba a mirar / una cosa.» + reloj que salta de 19:02 a 20:47): para el scroll y se entiende sin sonido. Historia clara de problema → interruptor → horario → candado → al día siguiente Rizo no abre. Paleta oscura contenida con un solo acento morado, desenfoques de movimiento, cámara viva y cortes en beats de money_trees; a la altura de modelo-pro en versión oscura. Puntos débiles que quedan (menores): la pantalla de enfoque del clímax queda algo vacía en su mitad inferior durante ~1,7 s; la escena «Tus 3 apps» tiene el móvil de fondo muy apagado y los iconos son pequeños glifos neutros; el primer fotograma (0-0,2 s) es fondo vacío antes de «Iba a mirar».
- Comprobado también en mp4 de prueba (30 fps, con música, 17,63 s): fotogramas 0,7 / 5,8 / 12,2 / 17,0 s correctos.

2026-12-09 · sonido: efectos añadidos (`window.SFX`, 31 efectos cosidos a B()): whoosh_corto en «Iba a mirar» / «una cosa.» / reloj; tick al correr 19:02→20:26 y impacto en 20:47; whoosh de entrada del móvil; 5 notificaciones bajas (0,42→0,30); whoosh en el latigazo a Enfoque, a los chips y a Desde/Hasta; clic en el interruptor; pop en cada chip L…V; tecla+tick al fijar 19:00/21:00; swoosh_entra de las 3 apps; clic+impacto al cerrarse el candado; toque en Rizo y glitch al chocar con la pantalla de enfoque; swoosh_sale+brillo cuando el escudo se hace el punto; pop en «Ya en el App Store». Render final 60 fps con música+efectos: 17,62 s, AAC, max_volume -0,6 dB (mean -16,0 dB), sin saturar. Animación sin tocar.
