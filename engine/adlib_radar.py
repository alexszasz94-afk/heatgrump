"""Umple Radar Ads cu reclame reale din Meta Ad Library.

  python3 engine/adlib_radar.py apify [--per 40] [--max-usd 4]   # toată lumea, ~0,75 $ / 1.000 reclame
  python3 engine/adlib_radar.py meta                              # API oficial, gratuit, reclame difuzate în UE
API-ul oficial cere META_ADLIB_TOKEN (cont confirmat la facebook.com/ID + aplicație Meta for Developers).
Scrie câte un fișier per produs în output/research/2026-12-30-radar-ads/auto/<id>.json: {"ads":[{id,page,start,n}]}
"""
import argparse, datetime, json, os, pathlib, time, urllib.parse, urllib.request
ROOT = pathlib.Path(__file__).resolve().parent.parent / "output/research/2026-12-30-radar-ads"
ACTOR = "curious_coder~facebook-ads-library-scraper"

def lib_url(kw):
    return ("https://www.facebook.com/ads/library/?active_status=active&ad_type=all&country=ALL&media_type=video"
            "&search_type=keyword_unordered&sort_data[direction]=desc&sort_data[mode]=total_impressions&q=" + urllib.parse.quote(kw))

def call(url, body=None):
    r = urllib.request.Request(url, json.dumps(body).encode() if body else None, {"Content-Type": "application/json"})
    return json.load(urllib.request.urlopen(r, timeout=120))

def day(v):
    if isinstance(v, (int, float)): return datetime.datetime.fromtimestamp(v, datetime.timezone.utc).strftime("%Y-%m-%d")
    return str(v or "")[:10]

def save(pid, ads, folder="auto"):                            # "brut" = tot ce a ieșit la căutare; "auto" = doar reclamele verificate
    (ROOT / folder).mkdir(exist_ok=True)
    (ROOT / folder / f"{pid}.json").write_text(json.dumps({"ads": ads}, ensure_ascii=False))

def text(a):
    s = a.get("snapshot") or {}; b = s.get("body"); b = b.get("text") if isinstance(b, dict) else b
    c = (s.get("cards") or [{}])[0]
    return {"title": s.get("title") or c.get("title") or "", "body": (b or c.get("body") or "")[:400],
            "link": (s.get("link_url") or c.get("link_url") or "").split("?")[0]}

def apify(items, per, max_usd):
    tok = os.environ["APIFY_TOKEN"]; api = "https://api.apify.com/v2"
    for i in range(0, len(items), 10):                       # loturi mici, ca să se oprească la buget
        spent = call(f"{api}/users/me/limits?token={tok}")["data"]["current"]["monthlyUsageUsd"]
        if spent >= max_usd: print(f"Oprit la buget: {spent:.2f} $"); return
        for p in items[i:i + 10]:
            if (ROOT / "brut" / f"{p['id']}.json").exists(): continue
            run = call(f"{api}/acts/{ACTOR}/runs?token={tok}&maxTotalChargeUsd=0.1",
                       {"urls": [{"url": lib_url(p["kw"])}], "count": per, "limitPerSource": per})["data"]
            while run["status"] in ("READY", "RUNNING"):
                time.sleep(5); run = call(f"{api}/actor-runs/{run['id']}?token={tok}")["data"]
            rows = call(f"{api}/datasets/{run['defaultDatasetId']}/items?token={tok}&clean=1")
            ads = [{"id": str(a.get("ad_archive_id") or a.get("adArchiveID")), "page": a.get("page_name") or a.get("pageName") or "",
                    "start": day(a.get("start_date") or a.get("startDate")), "n": a.get("collation_count") or a.get("collationCount") or 1, **text(a)}
                   for a in rows if a.get("ad_archive_id") or a.get("adArchiveID")]
            save(p["id"], ads, "brut"); print(p["id"], p["kw"], run["status"], len(ads), flush=True)

def meta(items):
    tok = os.environ["META_ADLIB_TOKEN"]; ver = os.environ.get("META_API_VERSION", "v25.0")
    for p in items:
        q = {"access_token": tok, "search_terms": p["kw"], "ad_type": "ALL", "ad_active_status": "ACTIVE", "media_type": "VIDEO", "limit": 100,
             "ad_reached_countries": json.dumps(["DE", "FR", "IT", "ES", "NL"]), "fields": "id,page_name,ad_delivery_start_time,eu_total_reach"}
        rows = call(f"https://graph.facebook.com/{ver}/ads_archive?" + urllib.parse.urlencode(q))["data"]
        rows.sort(key=lambda a: -(a.get("eu_total_reach") or 0))
        save(p["id"], [{"id": a["id"], "page": a.get("page_name", ""), "start": day(a.get("ad_delivery_start_time")), "n": 1,
                        "reach": a.get("eu_total_reach")} for a in rows]); print(p["id"], len(rows)); time.sleep(1)

if __name__ == "__main__":
    a = argparse.ArgumentParser(); a.add_argument("sursa", choices=["apify", "meta"]); a.add_argument("--per", type=int, default=40)
    a.add_argument("--max-usd", type=float, default=4); a = a.parse_args()
    it = sorted(json.loads((ROOT / "produse.json").read_text()), key=lambda p: -(p["fit"] + p["wow"]))
    apify(it, a.per, a.max_usd) if a.sursa == "apify" else meta(it)
