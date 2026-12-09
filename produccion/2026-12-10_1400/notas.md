## 2026-12-09 · revisor

Pieza: «¿Qué ceno hoy?» · formato 8 (Comidas y cocina) · langease.mp3 desde 16,51 s.

### Comprobaciones
- **Beats:** el array `BEATS` coincide con `musica.json` (langease, beat 32 = 16,51; todos los valores = beat − 16,51). Golpes fuertes, bien restados.
- **Mapa de la música: MAL.** Medido con RMS (0,25 s y 0,05 s): el corte de respiración está en rel. **10,74-11,30** (no en 11,74-12,4), la vuelta es el golpe **11,40**, y la pista es silencio digital desde **15,3** (no hay cola hasta 16,2). Con el guion original, la "respiración" caía sobre música llena y el vídeo acababa con 0,7 s de silencio.
- **Formato/función:** no repite función (imprevistos hoy, Enfoque mañana 20:00) ni música. **Pero** la escena 3 (tarjetas en abanico) y la estructura .sub + móvil + abanico calcaban la demo en 4 pasos de hoy 20:00 y modelo-pro.
- **Zona segura:** bien en general. Fallo: en el push-in de la escena 5 (scale 1.35, y −260) la parte alta del móvil sube a y≈140 y se come el titular de top 300 (negro sobre negro).
- **Datos:** inventados. Dos restos cercanos a la captura: "Omnívora · 30 min" (meta de `comidas_menu_ia`) y "Echa: Aceite de oliva" (de `modo_cocina`).
- **Mensaje único, duración y cierre:** bien. Los textos del cierre son idénticos a modelo-pro.
- **Kit:** todo es viable sin 3D. Falta un icono de llama en `renna-ui.js` (hay que hacer un SVG inline).

### Puntuación inicial
| Criterio | Nota |
|---|---|
| Gancho del primer segundo | 4 |
| Claridad sin sonido | 4 |
| Conexión real con función de Renna | 5 |
| Potencial de descarga | 4 |
| Originalidad | **3** (abanico + estructura de demo en 4 pasos repetidos) |
| Encaje con referencias | 4 |
| Viabilidad técnica | **3** (mapa musical erróneo, DUR con silencio, solape en el push-in) |

### Cambios hechos por el revisor en guion.md
1. **Música:** reescrito el mapa (silencio real 10,74-11,30, vuelta 11,40, fin 15,3). `DUR = 15.3`.
2. **Escena 3:** el abanico pasa a ser un **carrusel horizontal**, una cena por beat (b7, b8, b9, b10 y b10+0,25), con latigazo del carril, vecinas desenfocadas (profundidad de campo) y puntos de progreso. Sale del formato demo y suma ritmo.
3. **Escena 5:** el titular sale en b18 − 0,1, antes del push-in. Llama en SVG inline. "Echa: Cebolla · 1 ud".
4. **Escena 2:** meta "Mediterránea · 25 min · 2 personas".
5. **Escenas 6-8, rehechas sobre la música real:**
   - "La cena," en b20 y "resuelta." en el golpe 10,52; quietud total en el silencio de la pista.
   - En la vuelta (11,40) el marcador se convierte en punto, que viaja y se vuelve teal.
   - "Renna" en el golpe 11,80, lema en b24, píldora en b25, "3 días gratis" en b26 y latido del punto en 13,68. Fin en 15,3 con la cola.

### Puntuación final
| Criterio | Nota |
|---|---|
| Gancho del primer segundo | 4 |
| Claridad sin sonido | 4 |
| Conexión real con función de Renna | 5 |
| Potencial de descarga | 4 |
| Originalidad | 4 |
| Encaje con referencias | 4 |
| Viabilidad técnica | 5 |

**Veredicto:** guion-ok.

**Para edición:**
- Vigilar que "¿Qué" se vea nítida a 0,15 s.
- Vigilar que el clímax esté totalmente quieto durante el silencio.
- No alargar más allá de 15,3.

## 2026-12-09 · animación

**Hecho** (`escena.html`, plantilla y contrato de modelo-pro: `window.TL`, `window.DUR = 15.3`, `window.listo`, CustomEase suave/latigo, `B(n)` con el array `BEATS` del guion):
- Fondo #F3F5FA con manchas crema/lavanda/azul (blur 120) que respiran todo el vídeo; zoom lento del fondo en el gancho; la crema sube a #F9E3A0 en el clímax y vuelve en 11,40.
- Marcador amarillo como firma: elementos `.mk` (34 % de la altura, pegados a la línea base, detrás del texto, barrido scaleX en B(n)+0,15) bajo «hoy?», «la semana.», «hecha.», «paso a paso.» y «resuelta.». Nunca texto amarillo sobre claro.
- Gancho «¿Qué / ceno / hoy?» palabra a palabra (176 px, blur/escala), temblor de rotación ±3° en «hoy?», recomposición en titular de 150 px en b3 y latigazo a la izquierda.
- Móvil oscuro del kit: pantalla Comidas (segmentos, tarjeta «Menú con IA» con chispa, botón que se pulsa con dedo + onda amarilla) y pantalla Modo cocina (barra de 5 pasos, paso escrito palabra a palabra, chips «Fuego medio» con llama SVG inline y «8 min», «Echa: Cebolla · 1 ud», consejo con bombilla SVG, temporizador con anillo SVG, ▶→❚❚, flip 08:00→07:59→07:58→07:57, push-in al temporizador).
- Carrusel de 5 cenas (una por beat, latigazo con blur del carril, vecinas a 0,82/0,55/blur 6, chip de día que salta, puntos de progreso con píldora amarilla) que se recoge en pila y se funde en la lista de la compra (contador 0→24, checks amarillos con tachado en b12-b14; filas 4-5 sin marcar).
- Clímax «La cena, / resuelta.» quieto durante el silencio 10,74-11,30; en 11,40 el marcador se recoge en un punto que viaja en arco y se vuelve teal hasta el punto de «Renna.»; cierre idéntico a modelo-pro (11,80 / b24 / b25 / b26, latido 13,68).
- Revisado con `pelicula` (hojas /tmp/peli_2026-12-10_1400_1..4.jpg) y fotogramas sueltos a tamaño completo (1,75 · 3,25 · 6,75 · 9,75 · 11,47 · 11,62): texto legible, dentro de x60-940 / y250-1500, nada antes de tiempo (chips y palabras del paso con `gsap.set` inicial).

**Dudas para montaje / acabado**
- El paso del carrusel a «Vie» (b10+0,25) deja solo ~0,1 s a «Salmón al horno» antes de que empiece la pila (B11−0,2); se lee durante la pila, pero montaje puede adelantar el último paso o retrasar la recogida.
- Hueco vacío en la pantalla del menú bajo la tarjeta y entre el consejo y el temporizador en modo cocina (fiel a la app, pero se podría subir el temporizador).
- El anillo del temporizador solo baja un 6 % (como pide el guion): casi imperceptible; valorar exagerarlo.
- La salida del móvil en la escena 5 (B20−0,25) termina a 10,13, rozando la entrada de «La cena,» en B20.
