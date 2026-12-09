"""Publica en Instagram el reel que toca segun calendario.csv (hora de Madrid), A LA HORA EN PUNTO.
Se lanza ~25 min antes de cada hora (14:00, 20:00): prepara el vídeo en Instagram, espera y publica justo a la hora.
Si algo de hoy ya debía haber salido y no salió, lo publica en el momento.
Secrets: IG_TOKEN, IG_USER_ID. Env: REPO (owner/name), opcional SOLO=archivo.mp4 para pruebas."""
import csv, os, sys, time, json, subprocess, urllib.parse, urllib.request
from datetime import datetime, timedelta
from zoneinfo import ZoneInfo

TOKEN, USER = os.environ["IG_TOKEN"].strip(), os.environ["IG_USER_ID"].strip()
# token de "inicio de sesion con Instagram" empieza por IG -> graph.instagram.com; token de Facebook/usuario del sistema -> graph.facebook.com
HOST = "https://graph.instagram.com" if TOKEN.startswith("IG") else "https://graph.facebook.com"
API = HOST + "/v21.0"
REPO = os.environ["REPO"]
MAD = ZoneInfo("Europe/Madrid")
now = datetime.now(MAD)

def call(method, url, soft=False, **params):
    params["access_token"] = TOKEN
    data = urllib.parse.urlencode(params).encode()
    req = urllib.request.Request(url if method == "POST" else url + "?" + data.decode(), data=data if method == "POST" else None, method=method)
    try:
        with urllib.request.urlopen(req, timeout=60) as r: return json.load(r)
    except urllib.error.HTTPError as e:
        if soft: return {"error": e.read().decode()[:300]}
        sys.exit(f"ERROR {e.code}: {e.read().decode()[:500]}")

def preparar(row):
    """sube el vídeo a Instagram como contenedor y espera a que lo procese (aún NO se publica)"""
    url = f"https://raw.githubusercontent.com/{REPO}/main/videos/{row['archivo']}"
    base = dict(media_type="REELS", video_url=url, caption=row["descripcion"], share_to_feed="false")
    # reel de prueba: se muestra solo a NO seguidores (MANUAL = nunca se pasa a seguidores automaticamente)
    c = call("POST", f"{API}/{USER}/media", soft=True, trial_params=json.dumps({"graduation_strategy": "MANUAL"}), **base)
    if "error" in c:
        print("trial reels no disponible, preparo como reel normal")
        c = call("POST", f"{API}/{USER}/media", **base)
    cid = c["id"]
    for _ in range(90):
        s = call("GET", f"{API}/{cid}", fields="status_code,status")
        if s.get("status_code") == "FINISHED": break
        if s.get("status_code") == "ERROR": sys.exit(f"ERROR procesando video: {s}")
        time.sleep(10)
    print("preparado", row["archivo"], datetime.now(MAD).strftime("%H:%M:%S"), flush=True)
    return cid

def ya_publicado(archivo):
    subprocess.run(["git", "pull", "-q", "--rebase"], capture_output=True)   # por si otra ejecución lo publicó mientras tanto
    return os.path.exists("publicados.txt") and archivo in open("publicados.txt").read().split()

def publicar(row, cid):
    if ya_publicado(row["archivo"]): print("ya estaba publicado:", row["archivo"]); return
    p = call("POST", f"{API}/{USER}/media_publish", creation_id=cid)
    print("publicado", row["archivo"], datetime.now(MAD).strftime("%H:%M:%S"), p, flush=True)
    with open("publicados.txt", "a") as f: f.write(row["archivo"] + "\n")

rows = list(csv.DictReader(open("calendario.csv", encoding="utf-8-sig"), delimiter=";"))
only = os.environ.get("SOLO")
if only:
    for r in rows:
        if r["archivo"] == only:
            cid = preparar(r)
            if os.environ.get("PRUEBA") == "true": print("PRUEBA OK: token válido y vídeo procesado por Instagram (no se publica)", only)
            else: publicar(r, cid)
    sys.exit(0)

done = set(open("publicados.txt").read().split()) if os.path.exists("publicados.txt") else set()
def cuando(r): return datetime.strptime(f"{r['fecha']} {r['hora']}", "%Y-%m-%d %H:%M").replace(tzinfo=MAD)
pend = [r for r in rows if r["archivo"] not in done and cuando(r).date() == now.date()]
# 1) lo que ya tocaba y no salió: se publica ya
for r in [r for r in pend if cuando(r) <= now]:
    publicar(r, preparar(r))
# 2) lo que toca en los próximos 70 min: se prepara antes y se publica EXACTAMENTE a la hora en punto
for r in sorted([r for r in pend if now < cuando(r) <= now + timedelta(minutes=70)], key=cuando):
    cid = preparar(r)
    espera = (cuando(r) - datetime.now(MAD)).total_seconds()
    print(f"esperando {espera:.0f} s hasta las {r['hora']}", flush=True)
    if espera > 0: time.sleep(espera)
    publicar(r, cid)

# renovar el token una vez por semana (los lunes, en la publicación de las 14:00)
if HOST.endswith("instagram.com") and now.weekday() == 0 and now.hour == 13:
    print("refresh:", call("GET", "https://graph.instagram.com/refresh_access_token", grant_type="ig_refresh_token").get("expires_in"))
