"""Descarga las estadísticas de los últimos reels de @renna.app a estadisticas.json (lo ejecuta el workflow 'estadisticas').
Necesita que el token tenga el permiso instagram_business_manage_insights; si no, guarda el error y sigue."""
import json, os, urllib.parse, urllib.request, datetime
TOKEN, USER = os.environ["IG_TOKEN"].strip(), os.environ["IG_USER_ID"].strip()
HOST = "https://graph.instagram.com" if TOKEN.startswith("IG") else "https://graph.facebook.com"
def get(path, **p):
    p["access_token"] = TOKEN
    try:
        with urllib.request.urlopen(f"{HOST}/v21.0/{path}?{urllib.parse.urlencode(p)}", timeout=60) as r: return json.load(r)
    except urllib.error.HTTPError as e: return {"error": e.read().decode()[:300]}
out = {"actualizado": datetime.datetime.utcnow().isoformat() + "Z", "reels": []}
m = get(f"{USER}/media", fields="id,caption,timestamp,media_product_type,permalink,like_count,comments_count", limit=40)
if "error" in m: out["error"] = m["error"]
for x in m.get("data", []):
    x["caption"] = (x.get("caption") or "")[:140]
    ins = get(f"{x['id']}/insights", metric="views,reach,saved,shares,total_interactions,ig_reels_avg_watch_time,ig_reels_video_view_total_time")
    if "error" in ins: x["insights_error"] = ins["error"][:160]
    else: x["insights"] = {d["name"]: (d.get("values") or [{}])[0].get("value") for d in ins.get("data", [])}
    out["reels"].append(x)
acc = get(f"{USER}", fields="followers_count,media_count")
out["cuenta"] = acc
json.dump(out, open("estadisticas.json", "w"), ensure_ascii=False, indent=1)
print("reels:", len(out["reels"]), "error:" , out.get("error", "")[:120])
