"""Herramientas del flujo de animación de renna.

  python3 anim/herramientas.py estado                    # tabla de todas las piezas de produccion/ y su estado
  python3 anim/herramientas.py huecos [dias=2]           # huecos 14:00/20:00 sin pieza (desde dentro de 1 h hasta hoy+dias)
  python3 anim/herramientas.py hoja <carpeta>            # renderiza 12 fotogramas y una hoja de contactos (para revisar)
  python3 anim/herramientas.py pelicula <carpeta>        # "ver el vídeo": un fotograma cada 0,25 s en hojas de 4x4 (para el encargado)
  python3 anim/herramientas.py publicar <carpeta>        # render final (60 fps, con música) a videos/ y fila en calendario.csv -> publicable
                                                         #  (si existe el archivo aprobacion_manual: NO entra al calendario, queda para-aprobar)
  python3 anim/herramientas.py aprobar <carpeta>         # (lo usa el dueño / Claude) mete en el calendario una pieza para-aprobar

Cada pieza vive en produccion/AAAA-MM-DD_HHMM/ con:
  guion.md     encabezado (fecha, hora, musica, texto, descripcion) + guion por tiempos
  escena.html  la animación (GSAP), la hace el equipo de gráficos
  estado       una palabra: idea | guion | guion-ok | guion-rehacer | animado | animacion-rehacer | para-aprobar | publicable | descartado
  notas.md     comentarios de los revisores (se añaden al final, con fecha y quién)
"""
import csv, os, re, subprocess, sys, datetime, zoneinfo, shutil, glob

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
PROD = os.path.join(ROOT, "produccion"); CAL = os.path.join(ROOT, "calendario.csv")
HORAS = ["14:00", "20:00"]; FIN = datetime.date(2027, 12, 31)
CTA = "\n\nRenna · Reordena tu vida. Ya en el App Store — 3 días gratis. Enlace en la bio 🔗\n\n"
TAGS = "#productividad #organizacion #planificacion #habitos #apps #iphone #renna #motiondesign"
COLS = ["fecha", "hora", "archivo", "texto del video", "descripcion", "foto", "musica", "pantallas"]
MAD = zoneinfo.ZoneInfo("Europe/Madrid")

def ahora(): return datetime.datetime.now(MAD)
def leer_estado(c):
    p = os.path.join(c, "estado"); return open(p).read().strip() if os.path.exists(p) else "?"
def poner_estado(c, e): open(os.path.join(c, "estado"), "w").write(e + "\n")
def publicados():
    p = os.path.join(ROOT, "publicados.txt"); return set(open(p).read().split()) if os.path.exists(p) else set()

def encabezado(c):
    """lee el bloque --- clave: valor --- de guion.md (valores de una línea; descripcion puede usar \\n)"""
    t = open(os.path.join(c, "guion.md"), encoding="utf-8").read()
    m = re.match(r"---\n(.*?)\n---", t, re.S)
    if not m: sys.exit(f"{c}/guion.md no tiene encabezado --- ... ---")
    d = {}
    for l in m.group(1).splitlines():
        if ":" in l: k, v = l.split(":", 1); d[k.strip()] = v.strip().strip('"')
    for k in ("fecha", "hora", "musica", "texto", "descripcion"):
        if not d.get(k): sys.exit(f"{c}/guion.md: falta '{k}' en el encabezado")
    return d

def piezas(): return sorted(p for p in glob.glob(os.path.join(PROD, "20*_*")) if os.path.isdir(p))

def cmd_estado():
    for c in piezas(): print(os.path.basename(c), leer_estado(c))

def cmd_huecos(dias=2):
    n = ahora(); hechos = {os.path.basename(c) for c in piezas() if leer_estado(c) != "descartado"}
    for i in range(0, int(dias) + 1):
        d = n.date() + datetime.timedelta(days=i)
        if d > FIN: break
        for h in HORAS:
            cuando = datetime.datetime.combine(d, datetime.time(int(h[:2]))).replace(tzinfo=MAD)
            if cuando <= n + datetime.timedelta(hours=1): continue
            k = f"{d}_{h.replace(':', '')}"
            if k not in hechos: print(k)

def render(c, salida, extra=()):
    r = subprocess.run(["node", os.path.join(ROOT, "anim", "render.js"), os.path.join(c, "escena.html")] + ([salida] if salida else []) + list(extra),
                       capture_output=True, text=True, timeout=900)
    print(r.stdout.strip());
    if r.returncode: sys.exit("fallo render:\n" + r.stderr[-1500:])

def cmd_hoja(c):
    c = os.path.abspath(c); tmp = os.path.join("/tmp", "hoja_" + os.path.basename(c)); shutil.rmtree(tmp, ignore_errors=True)
    render(c, None, ["--fotos", tmp])
    out = tmp + ".jpg"
    subprocess.run(["ffmpeg", "-loglevel", "error", "-y", "-pattern_type", "glob", "-i", os.path.join(tmp, "t*.jpg"),
                    "-vf", "scale=360:-1,tile=6x2", out], check=True)
    print("hoja de contactos:", out, "· fotogramas sueltos en", tmp)

def cmd_pelicula(c):
    """un fotograma cada 0,25 s en hojas de 4x4 (cada hoja = 4 s, de izquierda a derecha y de arriba abajo): así se "ve" el vídeo entero"""
    c = os.path.abspath(c); tmp = os.path.join("/tmp", "peli_" + os.path.basename(c)); shutil.rmtree(tmp, ignore_errors=True)
    render(c, None, ["--fotos", tmp, "--cada", "0.25"])
    fs = sorted(glob.glob(os.path.join(tmp, "t*.jpg"))); hojas = []
    for k in range(0, len(fs), 16):
        out = f"{tmp}_{k // 16 + 1}.jpg"; lista = f"{tmp}_l{k}.txt"
        open(lista, "w").write("".join(f"file '{f}'\n" for f in fs[k:k + 16]))
        subprocess.run(["ffmpeg", "-loglevel", "error", "-y", "-f", "concat", "-safe", "0", "-i", lista,
                        "-vf", "scale=270:-1,tile=4x4", "-frames:v", "1", out], check=True)
        hojas.append(out)
    print("hojas (cada una = 4 s):", " ".join(hojas), "· fotogramas sueltos en", tmp)

def cmd_publicar(c):
    c = os.path.abspath(c); h = encabezado(c); clave = os.path.basename(c)
    archivo = f"{h['fecha']}_{h['hora'].replace(':', '')}.mp4"
    if clave != archivo[:-4]: sys.exit(f"la carpeta {clave} no cuadra con fecha/hora del guion ({archivo})")
    if archivo in publicados(): sys.exit(f"{archivo} ya está publicado: no se toca")
    if datetime.date.fromisoformat(h["fecha"]) > FIN: sys.exit("fecha posterior al fin de campaña")
    musica = os.path.join(ROOT, "anim", "musica", h["musica"])
    if not os.path.exists(musica): musica = os.path.join(ROOT, "toolkit", "musica", h["musica"])
    if not os.path.exists(musica): sys.exit(f"no existe la música {h['musica']}")
    dst = os.path.join(ROOT, "videos", archivo)
    render(c, dst, ["--musica", musica, "--inicio", h.get("inicio_musica", "0"), "--fps", "60"])
    if os.path.getsize(dst) > 95e6: sys.exit("el vídeo pesa más de 95 MB")
    if os.path.exists(os.path.join(ROOT, "aprobacion_manual")):
        poner_estado(c, "para-aprobar"); print("para-aprobar (aprobación manual activa):", archivo, f"{os.path.getsize(dst) / 1e6:.1f} MB"); return
    meter_en_calendario(c, h, archivo)

def cmd_aprobar(c):
    c = os.path.abspath(c); h = encabezado(c); archivo = f"{h['fecha']}_{h['hora'].replace(':', '')}.mp4"
    if not os.path.exists(os.path.join(ROOT, "videos", archivo)): sys.exit("falta el vídeo; ejecuta antes publicar")
    meter_en_calendario(c, h, archivo)

def meter_en_calendario(c, h, archivo):
    dst = os.path.join(ROOT, "videos", archivo)
    rows = list(csv.DictReader(open(CAL, encoding="utf-8-sig"), delimiter=";")) if os.path.exists(CAL) else []
    otros = [r for r in rows if r["archivo"] != archivo]          # sustituye la fila vieja (formato antiguo) si la había
    texto = h["texto"]
    if any(r["texto del video"].strip().lower() == texto.lower() for r in otros): sys.exit("texto repetido en el calendario")
    otros.append({"fecha": h["fecha"], "hora": h["hora"], "archivo": archivo, "texto del video": texto,
                  "descripcion": h["descripcion"].replace("\\n", "\n").strip() + CTA + TAGS,
                  "foto": "", "musica": h["musica"], "pantallas": "animacion"})
    otros.sort(key=lambda r: (r["fecha"], r["hora"]))
    with open(CAL, "w", newline="", encoding="utf-8-sig") as f:
        w = csv.DictWriter(f, fieldnames=COLS, delimiter=";", extrasaction="ignore"); w.writeheader()
        for r in otros: w.writerow({k: r.get(k, "") for k in COLS})
    poner_estado(c, "publicable")
    print("publicable:", archivo, f"{os.path.getsize(dst) / 1e6:.1f} MB")

if __name__ == "__main__":
    if len(sys.argv) < 2: sys.exit(__doc__)
    {"estado": cmd_estado, "huecos": cmd_huecos, "hoja": cmd_hoja, "pelicula": cmd_pelicula, "publicar": cmd_publicar, "aprobar": cmd_aprobar}[sys.argv[1]](*sys.argv[2:])
