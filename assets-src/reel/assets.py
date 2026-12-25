"""Fetch free music (Mixkit Stock Music Free License) and public-domain photos (Wikimedia Commons); list archive.org films."""
import json, os, re, urllib.parse, urllib.request, html as H
UA = {"User-Agent": "MettleMethodReels/1.0 (https://themettlemethod.vercel.app)"}
MZ = {"User-Agent": "Mozilla/5.0 MettleReelBot"}
os.makedirs("out/music", exist_ok=True); os.makedirs("out/img", exist_ok=True)
def get(u, h=UA): return urllib.request.urlopen(urllib.request.Request(u, headers=h), timeout=90).read()
rep = dict(music=[], img=[], films=[]); seen = set()
for l in open("assets-src/reel/assets.txt"):
    if "|" not in l: continue
    k, q = l.strip().split("|", 1)
    try:
        if k == "music":
            p = get(f"https://mixkit.co/free-stock-music/{q}/", MZ).decode("utf-8", "ignore")
            if not rep["music"]: open("out/music/page.html", "w").write(p)
            for i in list(dict.fromkeys(re.findall(r"assets\.mixkit\.co/music/(?:preview/)?(?:mixkit-[a-z0-9-]+-)?(\d+)", p)))[:7]:
                if i in seen: continue
                seen.add(i)
                try: open(f"out/music/{i}.mp3", "wb").write(get(f"https://assets.mixkit.co/music/{i}/{i}.mp3", MZ))
                except Exception as e: print("dl", i, e); continue
                a = p.find(f"/music/{i}/"); a = a if a > 0 else p.find(i)
                rep["music"].append(dict(id=i, tag=q, ctx=re.sub(r"\s+", " ", H.unescape(re.sub(r"<[^>]+>", " ", p[max(0, a - 2500):a + 1500])))[-900:]))
        elif k == "img":
            u = "https://commons.wikimedia.org/w/api.php?" + urllib.parse.urlencode(dict(format="json", action="query", generator="search", gsrsearch=q + " filetype:bitmap", gsrnamespace=6, gsrlimit=14, prop="imageinfo", iiprop="url|extmetadata|size", iiurlwidth=1600))
            n = 0
            for p in sorted(json.loads(get(u)).get("query", {}).get("pages", {}).values(), key=lambda x: x["index"]):
                x = p["imageinfo"][0]; m = x["extmetadata"]; lic = m.get("LicenseShortName", {}).get("value", "")
                if not re.search(r"public domain|cc0|pd", lic, re.I) or n >= 6: continue
                f = f"{re.sub('[^a-z0-9]+', '-', q.lower())}_{n}.jpg"
                try: open("out/img/" + f, "wb").write(get(x.get("thumburl") or x["url"]))
                except Exception as e: print(e); continue
                n += 1; rep["img"].append(dict(file=f, title=p["title"], lic=lic, w=x["width"], h=x["height"], credit=re.sub("<[^>]+>", "", m.get("Artist", {}).get("value", ""))[:80], desc=re.sub("<[^>]+>", "", m.get("ImageDescription", {}).get("value", ""))[:160]))
        elif k == "film":
            u = "https://archive.org/advancedsearch.php?" + urllib.parse.urlencode(dict(q=f"({q}) AND mediatype:movies", rows=10, output="json", sort="downloads desc")) + "".join("&fl[]=" + c for c in ("identifier", "title", "creator", "licenseurl", "collection"))
            for d in json.loads(get(u))["response"]["docs"]: rep["films"].append(dict(q=q, id=d["identifier"], t=str(d.get("title"))[:90], c=str(d.get("creator"))[:40], l=d.get("licenseurl"), col=str(d.get("collection"))[:60]))
    except Exception as e: print("fail", k, q, e)
json.dump(rep, open("out/assets.json", "w"), indent=1, ensure_ascii=False)
