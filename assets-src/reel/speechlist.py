"""List candidate public-domain recordings on Wikimedia Commons and archive.org (no downloads)."""
import json, os, re, urllib.parse, urllib.request
UA = {"User-Agent": "MettleMethodReels/1.0 (https://themettlemethod.vercel.app)"}
os.makedirs("out", exist_ok=True)
def get(u): return json.load(urllib.request.urlopen(urllib.request.Request(u, headers=UA), timeout=60))
rep = []
for q in [l.strip() for l in open("assets-src/reel/speechlist.txt") if l.strip()]:
    try:
        for ft in ("video", "audio"):
            r = get("https://commons.wikimedia.org/w/api.php?" + urllib.parse.urlencode(dict(format="json", action="query", generator="search", gsrsearch=f"{q} filetype:{ft}", gsrnamespace=6, gsrlimit=6, prop="imageinfo", iiprop="url|size|mime|extmetadata")))
            for p in (r.get("query") or {}).get("pages", {}).values():
                i = p["imageinfo"][0]; m = i.get("extmetadata", {})
                rep.append(dict(src="commons", q=q, title=p["title"][5:], url=i["url"], mb=round(i["size"]/1e6, 1), dur=round(i.get("duration") or 0), lic=m.get("LicenseShortName", {}).get("value"), credit=re.sub("<[^>]+>", "", m.get("Credit", {}).get("value", ""))[:120]))
    except Exception as e: rep.append(dict(src="commons", q=q, title="ERR " + str(e)[:80]))
    try:
        r = get("https://archive.org/advancedsearch.php?" + urllib.parse.urlencode({"q": f"({q}) AND mediatype:(movies OR audio)", "fl[]": "identifier,title,licenseurl,collection,downloads", "rows": 4, "sort[]": "downloads desc", "output": "json"}))
        for d in r["response"]["docs"]: rep.append(dict(src="ia", q=q, title=d.get("title"), id=d["identifier"], lic=d.get("licenseurl"), credit=str(d.get("collection"))[:120]))
    except Exception as e: rep.append(dict(src="ia", q=q, title="ERR " + str(e)[:80]))
json.dump(rep, open("out/list.json", "w"), indent=1)
