"""Mixkit licence per clip: listing pages first, then the clip's own page. One slow request at a time."""
import json, re, time, urllib.request, urllib.error
H = {"User-Agent": "Mozilla/5.0 MettleReelBot"}
L = [l.strip().split("|") for l in open("assets-src/reel/lic.txt") if l.strip()]
want = {i: n for n, i, _ in L}; out = {}; slug = {}; log = []
def get(u):
    for k in range(4):
        try:
            h = urllib.request.urlopen(urllib.request.Request(u, headers=H), timeout=60).read().decode("utf-8", "ignore"); time.sleep(2); return h
        except urllib.error.HTTPError as e:
            log.append([u, e.code])
            if e.code != 429: return ""
            time.sleep(int(e.headers.get("Retry-After") or 45) + 5)
        except Exception as e: log.append([u, str(e)]); time.sleep(8)
    return ""
def ld(h, only=None):
    for b in re.findall(r"<script[^>]*ld\+json[^>]*>(.*?)</script>", h, re.S):
        def walk(o):
            if isinstance(o, dict):
                if o.get("@type") == "VideoObject":
                    m = re.search(r"/videos/(\d+)/", json.dumps(o).replace("\\/", "/"))
                    if m: out.setdefault(m.group(1), [o.get("name"), o.get("copyrightNotice"), "list" if not only else "page"])
                for v in o.values(): walk(v)
            elif isinstance(o, list):
                for v in o: walk(v)
        try: walk(json.loads(b))
        except Exception as e: log.append(["ld", str(e)])
for q in sorted({q for _, _, q in L}):
    h = get(f"https://mixkit.co/free-stock-video/{q}/"); ld(h)
    for s, i in re.findall(r"/free-stock-video/([a-z0-9-]+?)-(\d+)/", h): slug[i] = s
one = ""
for i in want:
    if i in out or i not in slug: continue
    h = get(f"https://mixkit.co/free-stock-video/{slug[i]}-{i}/"); one = one or h; ld(h, 1)
    if i not in out:
        t = re.sub(r"\s+", " ", re.sub(r"<[^>]+>", " ", h)); m = re.search(r"(Free|Restricted) License", t); out[i] = [slug[i], m and m.group(0), "text"]
json.dump(dict(found=out, missing=[n for i, n in want.items() if i not in out], log=log[:60]), open("lic.json", "w"), indent=1)
open("sample.html", "w").write(one)
