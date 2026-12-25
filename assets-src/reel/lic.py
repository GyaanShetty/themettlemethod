"""Read each clip's Mixkit licence from the listing pages, one slow request at a time."""
import json, re, time, urllib.request, urllib.error
H = {"User-Agent": "Mozilla/5.0 MettleReelBot"}
L = [l.strip().split("|") for l in open("assets-src/reel/lic.txt") if l.strip()]
want = {i: n for n, i, _ in L}; out = {}; sample = None; log = []
time.sleep(60)
for q in sorted({q for _, _, q in L}):
    if not {i for _, i, k in L if k == q} - set(out): continue
    for k in range(4):
        try:
            h = urllib.request.urlopen(urllib.request.Request(f"https://mixkit.co/free-stock-video/{q}/", headers=H), timeout=60).read().decode("utf-8", "ignore"); break
        except urllib.error.HTTPError as e:
            h = ""; log.append([q, e.code])
            if e.code != 429: break
            time.sleep(int(e.headers.get("Retry-After") or 45) + 5)
        except Exception as e: h = ""; log.append([q, str(e)]); time.sleep(10)
    for b in re.findall(r"<script[^>]*ld\+json[^>]*>(.*?)</script>", h, re.S):
        def walk(o):
            if isinstance(o, dict):
                if o.get("@type") == "VideoObject":
                    m = re.search(r"/videos/(\d+)/", json.dumps(o).replace("\\/", "/"))
                    if m and m.group(1) in want: out[m.group(1)] = [o.get("name"), o.get("license"), o.get("copyrightNotice")]
                for v in o.values(): walk(v)
            elif isinstance(o, list):
                for v in o: walk(v)
        try: walk(json.loads(b))
        except Exception as e: log.append([q, "ld " + str(e)])
    if h and not sample: sample = h[:400000]
    time.sleep(4)
json.dump(dict(found={want[i]: v for i, v in out.items()}, missing=[n for i, n in want.items() if i not in out], log=log), open("lic.json", "w"), indent=1)
open("sample.html", "w").write(sample or "")
