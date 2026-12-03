"""Renderiza reels nuevos y los añade a calendario.csv.

uso:  python3 toolkit/generar.py nuevos.json
nuevos.json = lista de objetos:
  {"fecha": "2026-12-11", "hora": "09:00", "texto": "frase (| = salto de linea)",
   "descripcion": "texto del post (sin CTA ni hashtags, se añaden solos)",
   "foto": "opcional, nombre en toolkit/fotos", "musica": "opcional, nombre en toolkit/musica",
   "pantallas": "opcional, ej. hoy,imprevisto,comidas"}
Si falta foto/musica/pantallas se elige automaticamente la menos usada (rotacion).
"""
import csv, json, os, subprocess, sys, collections, random

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
TK = os.path.join(ROOT, "toolkit")
CAL = os.path.join(ROOT, "calendario.csv")
CTA = "\n\nrenna · el todo en 1 de la productividad. ya en el app store — 3 días gratis. enlace en la bio 🔗\n\n"
TAGS = "#productividad #organizacion #planificacion #estudiantes #habitos #apps #iphone #renna"
HOOK_S = "6.3"  # segundos que se ve la frase antes de las pantallas (pedido del dueño: +2,5 s para leer bien)
PANTALLAS = ["hoy,imprevisto,comidas", "hoy,dia,enfoque", "rutina,hoy,enfoque", "imprevisto,hoy,dia",
             "enfoque,hoy,rutina", "comidas,cocina,hoy", "dia,hoy,rutina", "hoy,comidas,rutina"]

def load():
    if not os.path.exists(CAL): return []
    return list(csv.DictReader(open(CAL, encoding="utf-8-sig"), delimiter=";"))

def least_used(options, used):
    c = collections.Counter(used); m = min(c.get(o, 0) for o in options)
    return random.choice([o for o in options if c.get(o, 0) == m])

def main(path):
    rows = load(); new = json.load(open(path, encoding="utf-8"))
    fotos = sorted(os.listdir(os.path.join(TK, "fotos"))); musica = sorted(os.listdir(os.path.join(TK, "musica")))
    used_f = [r.get("foto", "") for r in rows]; used_m = [r.get("musica", "") for r in rows]; used_p = [r.get("pantallas", "") for r in rows]
    textos = {r["texto del video"].lower() for r in rows}
    out = []
    for n in new:
        archivo = f"{n['fecha']}_{n['hora'].replace(':', '')}.mp4"
        if any(r["archivo"] == archivo for r in rows): print("ya existe, salto", archivo); continue
        plano = n["texto"].replace("|", " ")
        if plano.lower() in textos: sys.exit(f"texto repetido: {plano}")
        foto = n.get("foto") or least_used(fotos, used_f); used_f.append(foto)
        mus = n.get("musica") or least_used(musica, used_m); used_m.append(mus)
        pan = n.get("pantallas") or least_used(PANTALLAS, used_p); used_p.append(pan)
        dst = os.path.join(ROOT, "videos", archivo); os.makedirs(os.path.dirname(dst), exist_ok=True)
        r = subprocess.run([sys.executable, os.path.join(TK, "ugc_caption.py"), os.path.join(TK, "fotos", foto), n["texto"],
                            os.path.join(TK, "musica", mus), "0", dst, pan, HOOK_S], capture_output=True, text=True)
        if r.returncode or not os.path.exists(dst): sys.exit(f"fallo render {archivo}: {r.stderr[-800:]}")
        mb = os.path.getsize(dst) / 1e6
        if mb > 95: sys.exit(f"{archivo} pesa {mb:.0f} MB (>95)")
        row = {"fecha": n["fecha"], "hora": n["hora"], "archivo": archivo, "texto del video": plano,
               "descripcion": n["descripcion"].strip() + CTA + TAGS, "foto": foto, "musica": mus, "pantallas": pan}
        rows.append(row); textos.add(plano.lower()); out.append(archivo); print("ok", archivo, foto, mus, f"{mb:.1f}MB", flush=True)
    rows.sort(key=lambda r: (r["fecha"], r["hora"]))
    cols = ["fecha", "hora", "archivo", "texto del video", "descripcion", "foto", "musica", "pantallas"]
    with open(CAL, "w", newline="", encoding="utf-8-sig") as f:
        w = csv.DictWriter(f, fieldnames=cols, delimiter=";", extrasaction="ignore"); w.writeheader()
        for r in rows: w.writerow({c: r.get(c, "") for c in cols})
    print("renderizados:", len(out))

if __name__ == "__main__":
    main(sys.argv[1])
