"""Fetch Mixkit stock clips for reel B-roll. Only clips under the Free licence; Restricted ones are non-commercial and are skipped."""
import json, os, re, time, urllib.request, urllib.error
H = {"User-Agent": "Mozilla/5.0 MettleReelBot"}
os.makedirs("out", exist_ok=True); lic = {}; rep = []
USED = set(open("assets-src/reel/mixkit-used.txt").read().split())  # never repeat a clip across reels
def get(u, raw=False, wait=1.6):
    for k in range(4):
        try:
            b = urllib.request.urlopen(urllib.request.Request(u, headers=H), timeout=90).read(); time.sleep(wait); return b if raw else b.decode("utf-8", "ignore")
        except urllib.error.HTTPError as e:
            if e.code != 429: return None
            time.sleep(int(e.headers.get("Retry-After") or 45) + 5)
        except Exception as e: print(u, e); time.sleep(6)
def ld(h):
    for b in re.findall(r"<script[^>]*ld\+json[^>]*>(.*?)</script>", h or "", re.S):
        def walk(o):
            if isinstance(o, dict):
                if o.get("@type") == "VideoObject":
                    m = re.search(r"/videos/(\d+)/", json.dumps(o).replace("\\/", "/"))
                    if m: lic[m.group(1)] = (o.get("copyrightNotice") or "", o.get("name"))
                for v in o.values(): walk(v)
            elif isinstance(o, list):
                for v in o: walk(v)
        try: walk(json.loads(b))
        except Exception: pass
PER = int(os.environ.get("PER", 4))
for q in open("assets-src/reel/mixkit.txt").read().split():
    n = 0
    for pg in ("", "?page=2"):
        h = get(f"https://mixkit.co/free-stock-video/{q}/{pg}")
        if not h: break
        ld(h); slug = {}
        for s, i in re.findall(r"/free-stock-video/([a-z0-9-]+?)-(\d+)/", h): slug.setdefault(i, s)
        asked = 0
        for i, s in slug.items():
            if n >= PER: break
            if i in USED: continue
            if i not in lic:
                if asked >= 6: break
                asked += 1; ld(get(f"https://mixkit.co/free-stock-video/{s}-{i}/"))
            t = lic.get(i, ("", ""))[0]
            if not t or "estricted" in t: continue
            b = get(f"https://assets.mixkit.co/videos/{i}/{i}-720.mp4", True, .2) or get(f"https://assets.mixkit.co/videos/{i}/{i}-360.mp4", True, .2)
            if not b: continue
            open(f"out/{q}-f_{n}.mp4", "wb").write(b); USED.add(i); rep.append(dict(file=f"{q}-f_{n}.mp4", id=i, query=q, title=lic[i][1], licence=t)); n += 1
        if n >= PER: break
    print(q, n, flush=True)
json.dump(rep, open("out/credits.json", "w"), indent=1)
