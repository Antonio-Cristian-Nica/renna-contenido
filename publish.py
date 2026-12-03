"""Publica en Instagram el reel que toca segun calendario.csv (hora de Madrid).
Publica cualquier fila cuya hora ya haya pasado (hoy) y que no este en publicados.txt.
Secrets: IG_TOKEN, IG_USER_ID. Env: REPO (owner/name), opcional SOLO=archivo.mp4 para pruebas."""
import csv, os, sys, time, json, urllib.parse, urllib.request
from datetime import datetime
from zoneinfo import ZoneInfo

TOKEN, USER = os.environ["IG_TOKEN"].strip(), os.environ["IG_USER_ID"].strip()
# token de "inicio de sesion con Instagram" empieza por IG -> graph.instagram.com; token de Facebook/usuario del sistema -> graph.facebook.com
HOST = "https://graph.instagram.com" if TOKEN.startswith("IG") else "https://graph.facebook.com"
API = HOST + "/v21.0"
REPO = os.environ["REPO"]
now = datetime.now(ZoneInfo("Europe/Madrid"))

def call(method, url, soft=False, **params):
    params["access_token"] = TOKEN
    data = urllib.parse.urlencode(params).encode()
    req = urllib.request.Request(url if method == "POST" else url + "?" + data.decode(), data=data if method == "POST" else None, method=method)
    try:
        with urllib.request.urlopen(req, timeout=60) as r: return json.load(r)
    except urllib.error.HTTPError as e:
        if soft: return {"error": e.read().decode()[:300]}
        sys.exit(f"ERROR {e.code}: {e.read().decode()[:500]}")

def publish(row):
    url = f"https://raw.githubusercontent.com/{REPO}/main/videos/{row['archivo']}"
    base = dict(media_type="REELS", video_url=url, caption=row["descripcion"], share_to_feed="false")
    # reel de prueba: se muestra solo a NO seguidores (MANUAL = nunca se pasa a seguidores automaticamente)
    c = call("POST", f"{API}/{USER}/media", soft=True, trial_params=json.dumps({"graduation_strategy": "MANUAL"}), **base)
    if "error" in c:
        print("trial reels no disponible, publico como reel normal:", c["error"])
        c = call("POST", f"{API}/{USER}/media", **base)
    cid = c["id"]
    for _ in range(60):
        s = call("GET", f"{API}/{cid}", fields="status_code,status")
        if s.get("status_code") == "FINISHED": break
        if s.get("status_code") == "ERROR": sys.exit(f"ERROR procesando video: {s}")
        time.sleep(10)
    if os.environ.get("PRUEBA") == "true":
        print("PRUEBA OK: token valido, video descargado y procesado por instagram (no se publica)", row["archivo"]); return
    p = call("POST", f"{API}/{USER}/media_publish", creation_id=cid)
    print("publicado", row["archivo"], p)
    with open("publicados.txt", "a") as f: f.write(row["archivo"] + "\n")

done = set(open("publicados.txt").read().split()) if os.path.exists("publicados.txt") else set()
rows = list(csv.DictReader(open("calendario.csv", encoding="utf-8-sig"), delimiter=";"))
only = os.environ.get("SOLO")
for r in rows:
    if only:
        if r["archivo"] == only: publish(r)
        continue
    when = datetime.strptime(f"{r['fecha']} {r['hora']}", "%Y-%m-%d %H:%M").replace(tzinfo=ZoneInfo("Europe/Madrid"))
    if r["archivo"] not in done and when <= now and when.date() == now.date():
        publish(r)

# renovar el token una vez por semana (los lunes de madrugada lo hace el cron de las 9)
if HOST.endswith("instagram.com") and now.weekday() == 0 and now.hour == 9:
    print("refresh:", call("GET", "https://graph.instagram.com/refresh_access_token", grant_type="ig_refresh_token").get("expires_in"))
