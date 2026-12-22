"""Fetch free-licensed stock clips from Wikimedia Commons for reels."""
import json
import os
import urllib.parse
import urllib.request

UA = {"User-Agent": "MettleReelBot/1.0 (https://themettlemethod.vercel.app)"}
os.makedirs("out", exist_ok=True)


def get(u):
    return urllib.request.urlopen(urllib.request.Request(u, headers=UA), timeout=90)


rep = []
for q in open("assets-src/reel/stock.txt").read().split("\n"):
    q = q.strip()
    if not q:
        continue
    u = "https://commons.wikimedia.org/w/api.php?" + urllib.parse.urlencode(dict(
        action="query", generator="search", gsrsearch="filetype:video " + q, gsrnamespace=6,
        gsrlimit=12, prop="videoinfo", viprop="url|size|extmetadata|derivatives", format="json"))
    pages = json.load(get(u)).get("query", {}).get("pages", {}).values()
    n = 0
    for p in pages:
        v = p["videoinfo"][0]
        m = v.get("extmetadata", {})
        if v.get("height", 0) < 480 or v.get("duration", 0) < 4:
            continue
        d = [x for x in v.get("derivatives", []) if "720p" in x.get("src", "") or "480p" in x.get("src", "")]
        src = d[-1]["src"] if d else v["url"]
        fn = f"out/{q.replace(' ', '_')}_{n}.{src.rsplit('.', 1)[-1]}"
        try:
            open(fn, "wb").write(get(src).read())
        except Exception as e:
            print("fail", e)
            continue
        rep.append(dict(file=fn, title=p["title"], license=m.get("LicenseShortName", {}).get("value"),
                        artist=m.get("Artist", {}).get("value", "")[:200], dur=v.get("duration")))
        n += 1
        if n >= 3:
            break
json.dump(rep, open("out/credits.json", "w"), indent=1)
print(json.dumps(rep, indent=1))
