# Guía del agente de contenido de renna

Esta guía es para el agente que se ejecuta cada día y produce los reels de @renna.app.

## Objetivo único
Que siempre haya un reel publicado a las **9:00, 14:00 y 20:00 (hora de Madrid)**, todos los días.

El robot de GitHub (`.github/workflows/publicar.yml` + `publish.py`) publica lo que marca `calendario.csv`. Tu trabajo es que el calendario tenga siempre vídeos listos al menos **4 días por delante**: hoy más 3 días, es decir, 12 vídeos de colchón.

## El formato (no cambiarlo)
Lo hace `toolkit/ugc_caption.py`. Dura unos 11 s (la frase se ve 6,3 s para que dé tiempo a leerla; no lo acortes) y tiene tres partes:

1. Una foto real (de `toolkit/fotos/`) con una frase estática, estilo caption de TikTok: blanca, con borde negro fino, un poco por debajo del centro.
2. Las pantallas reales de renna dentro de un iPhone, en cortes rápidos.
3. El cierre: logo de renna, "ya en el app store" y "3 días gratis · para iphone".

Encima va música de fondo, sin voz.

Nada de 3D ni de formatos nuevos: eso lo decide el dueño cuando esté disponible. Repetir fotos y música está bien; **repetir frases, no**. `generar.py` rechaza textos que ya estén en el calendario.

## Cómo escribir las frases
Son "takes" que suenan a persona real, no a anuncio ni a IA. Van en minúscula y tienen entre 6 y 18 palabras. Usa "|" solo si cada parte cabe en una línea (unos 28 caracteres). Si no, no pongas "|": el texto se reparte solo.

**Patrones que funcionan:**
- **pov:** "pov: sales 5 minutos tarde y se te descuadra el día entero".
- **"nadie habla de…":** "nadie habla de lo agotador que es tener que acordarte de todo".
- **Verdad incómoda:** "no eres vago.|es que nadie te enseñó a planificar un día real".
- **Confesión o exageración:** "le daría un beso a quien me enseñó esta app en diciembre".
- **Calendario o temporada:**
  - diciembre (exámenes, cenas de empresa, regalos, viajes);
  - del 24 al 31 (sobras, "¿qué día es hoy?", propósitos);
  - enero (propósitos, vuelta a la rutina, cuesta de enero);
  - febrero en adelante (exámenes, rutina, gimnasio, estrés del trabajo).
- **Identidad:** estudiantes de universidad, gente que trabaja, gente con tdah, "tu amiga la desorganizada".

**Qué evitar:**
- Testimonios falsos ("mi psicóloga me dijo", "mi jefe me dijo").
- Cifras inventadas, promesas médicas y palabras de anuncio ("revolucionaria", "increíble").
- Emojis dentro de la frase del vídeo.

**Qué hace renna**, para que la frase encaje con lo que sale en pantalla:
- Organiza tu día con horas reales.
- Cuando llega un imprevisto, reorganiza el resto del día.
- Te avisa cuándo salir para llegar a tiempo.
- Modo enfoque: bloquea distracciones.
- Rutinas y "ritual del domingo": planificar la semana en 5 minutos.
- Menú semanal con IA, lista de la compra y modo cocina.
- Todo en una sola suscripción: 9,99 €/mes o 99,99 €/año, con 3 días gratis.

**Pantallas disponibles** (`toolkit/pantallas`): hoy, imprevisto, enfoque, comidas, dia, rutina, cocina. Elige las que cuadren con la frase:
- comidas o cocina para frases de cenar;
- imprevisto para frases de retrasos;
- enfoque para frases de concentración.

**Fotos** (`toolkit/fotos`): elige una que encaje con la frase. Los prefijos son navidad_, estudio_, trabajo_ y casa_. A partir del 7 de enero, deja de usar las fotos navidad_.

**Música** (`toolkit/musica`): usa navidad_XX hasta el 6 de enero; después, solo chill_XX. Si no indicas nada, `generar.py` rota la música automáticamente.

**Descripción del post:** 1 o 2 frases cortas en minúscula que amplíen la idea; puede llevar un emoji. El CTA y los hashtags se añaden solos.

## Peticiones del dueño
Antes de nada, en cada ejecución se revisa la carpeta `peticiones/`. Cada `.md` con `estado: pendiente` es una decisión del dueño (aprobada en Renna Office) y manda sobre esta guía, incluida la regla de no cambiar el formato.
Se aplican de la más antigua a la más nueva, de forma duradera (esta guía y, si hace falta, el toolkit, probando un vídeo antes), sin tocar nada ya publicado. Horas siempre en punto entre 07:00 y 21:00 de Madrid.
Al terminar, su encabezado pasa a `estado: aplicada` (o `no-aplicable` si falta material o es imposible; nunca a medias), con `aplicada: AAAA-MM-DD` y `resultado: <una frase>`, y se hace commit "aplicada petición <nombre>".

## Hasta cuándo
La campaña termina el **31 de diciembre de 2026**. No generes vídeos con fecha posterior al 31-12-2026.

## Pasos de cada ejecución
1. `git pull`. Lee `calendario.csv` y `publicados.txt`.
2. Calcula qué huecos (fecha y hora: 09:00, 14:00, 20:00) faltan desde hoy hasta dentro de 3 días. Cuéntalos en hora de Madrid.
   - Si falta algún hueco de hoy cuya hora ya pasó, no lo rellenes con fecha pasada; céntrate en los próximos.
   - Si queda alguno de hoy por llegar, es urgente: hazlo primero.
3. Escribe un `nuevos.json` con una frase NUEVA por hueco. Compruébalo contra la columna "texto del video" para no repetir ideas parecidas, y varía el patrón entre las 3 del mismo día.
4. Ejecuta `python3 toolkit/generar.py nuevos.json`. Tarda unos 60 s por vídeo.
5. Revisa un frame de al menos un vídeo nuevo: `ffmpeg -ss 2 -i videos/X.mp4 -frames:v 1 x.jpg`. Comprueba que la frase se lea bien y no tape nada raro.
6. `git add videos calendario.csv && git commit && git push`. No subas `nuevos.json`.
7. Mira la última ejecución del workflow "publicar reels" con `gh api` (REST, con `env -u GH_TOKEN`).
   - Si hay errores (token caducado, vídeo rechazado), intenta arreglarlo.
   - Si es el token, avisa al dueño en el resumen final: debe regenerarlo en developers.facebook.com y actualizar el secret `IG_TOKEN`.

Datos sensibles: nunca imprimas ni pidas el token. Está solo en los secrets de GitHub.
