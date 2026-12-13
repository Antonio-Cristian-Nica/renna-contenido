# Aprendizajes del equipo (lo que dicen los datos y la competencia)

Cada día, antes de idear: `python3 anim/herramientas.py informe`, mirar competencia, y apuntar aquí (fecha, máx. 10 líneas). Ver «Mejora continua» en GUIA_AGENTE.md.

## 2026-12-11 · punto de partida (Claude)
- Cuenta pequeña (≈125 seguidores): los reels nuevos animados tienen pocas vistas (5–93) pero buena retención (9–18 s vistos de media). El problema ahora es el ALCANCE: ganchos que paren el dedo de gente que no nos sigue.
- Mejor reel de la historia de la cuenta: «¿has aguantado hasta el choque?» (~9.700 vistas, 122 guardados, 48 compartidos): un RETO al espectador. Probar más retos e interacción («¿aguantas…?», «¿cuántas has acertado?», «para el vídeo cuando…»).
- También funcionaron preguntas concretas y cotidianas: «¿por qué la receta de tu abuela nunca te sale igual?» (1.655), «no llegas tarde por salir tarde…» (1.478, 20 s vistos).
- Lo que menos: frases de marca («tu día va a mil. renna no.», «interrumpimos la emisión»): ganchos sobre Renna en vez de sobre el espectador.
- Reel manual del backflip (11-12): saltos de gente en los segundos 1–4, cuando se nota el anuncio. El valor o la tensión tiene que llegar antes que la marca.

## 2026-12-12 · mejora continua (Claude, para las piezas del domingo 13)
- Datos: los animados nuevos retienen bien (integraciones 11-12 14:00: 85 % visto, 13,4 s) pero casi no llegan a nadie (14–99 vistas). Peor: POV cena de empresa (20 vistas, 35 %). Las del 12-12 aún sin datos.
- Competencia: la lista numerada es el gancho que más veces multiplica vistas en Reels (7,4 % de vídeos a 10× frente a 4,9 % base); «Esta app…» y POV, de lo peor (viral.app/en/blog/insights/tiktok-hooks-vs-instagram-hooks). Cuadra con nuestro POV flojo.
- Competencia: el quiz «adivina antes de la respuesta» (pregunta, pausa de ~3 s, respuesta al final) retiene hasta el último segundo (typito.com). Apps como Opal/Notability ganan con autocrítica reconocible y preguntas al espectador, no con la función.
- Momento: mediados de diciembre = vacaciones que rompen la rutina, exámenes de enero, culpa por descansar.
- MEJORA DEL DÍA: gancho de RETO al espectador con el texto entero y legible en el fotograma 0 (sin entrada) + respuesta/recompensa al final que obliga a ver hasta el último segundo e invita a comentar/guardar. 12–15 s.
- Piezas: 14:00 formato 5 «¿Cuántas de estas 3 sabías?» (lista numerada + marcador); 20:00 formato 3 «Di qué tienes el miércoles. Sin mirar.» (ritual del domingo).
- Pendiente: no hay captura propia del Ritual del domingo ni de Horario (solo chips en calendario_mes.jpg); conviene pedirlas al dueño.
- Mañana: mirar si el % visto y los comentarios suben con el reto frente al 12-12.

## 2026-12-13 · mejora continua (Claude; no hay huecos: FIN = 13-12, el dueño pidió parar tras el domingo hasta tener una idea nueva)
- Datos: los 2 reels manuales del dueño (12-12 14:40 «Sabes exactamente lo que tienes que hacer… y aun así lo dejas para luego», voz en off + escena 3D/2D + música: 1.898 vistas, 11,4 s vistos, 10 guardados, 5 compartidos, 124 likes; 11-12 12:29: 473) multiplican ×10–×40 a los animados del equipo (43–114 vistas).
- Peor: los del 12-12 del equipo, 14:00 «Tengo toda la tarde» (114 v, 2,3 s, 14 %) y 20:00 pantalla de bloqueo (109 v, 1,9 s, 11 %): la gente se va en los 2 primeros segundos → gancho flojo, no ritmo. Los del 9–11-12 retenían 7–9 s (≈50 %), pero el alcance no despega.
- Por qué gana el del dueño: tema de autocrítica universal (procrastinar) contado como historia/metáfora con voz humana, sin enseñar la app hasta el final. Los nuestros abren con lista de tareas/UI = «folleto».
- Herramienta: `informe` atribuía el reel manual de las 14:40 a la pieza de las 14:00 (inflaba el formato 2 a 1.006 vistas de media). Arreglado: solo empareja si se publicó en el minuto 0–14; lo demás sale como «manual (dueño)».
- Competencia: «demo to drama» (influencers-time.com): 0–3 s de tensión sin producto, escalada, pivote donde el producto resuelve, cierre. Las demos directas paran menos del 20 % del scroll; «una demo sin gancho es un folleto». Instagram recomienda voz en off o audio en tendencia (iphoneincanada.ca, 28-09-2026).
- MEJORA PROPUESTA para la próxima tanda (cuando el dueño reabra): estructura drama → pivote. 0–3 s: una situación o autocrítica del espectador, sin UI ni logo, con voz en off (anim/voz.py) + texto grande en el fotograma 0. La app solo entra en el pivote (≥ 60 % del vídeo).
- Mirar el lunes los datos del 13-12 (retos «¿Cuántas de estas 3 sabías?» y «Di qué tienes el miércoles»): si el % visto en los 3 primeros segundos supera al del 12-12, el reto en el fotograma 0 funciona.
