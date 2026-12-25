"""Check the Mixkit licence shown on each clip's own page."""
import json, re, urllib.request
from concurrent.futures import ThreadPoolExecutor
H = {"User-Agent": "Mozilla/5.0 MettleReelBot"}
def get(u): return urllib.request.urlopen(urllib.request.Request(u, headers=H), timeout=60).read().decode("utf-8", "ignore")
L = [l.strip().split("|") for l in open("assets-src/reel/lic.txt") if l.strip()]
slug = {}
def page(q):
    try: return get(f"https://mixkit.co/free-stock-video/{q}/")
    except Exception as e: return ""
for h in ThreadPoolExecutor(6).map(page, sorted({q for _, _, q in L if q})):
    for s, i in re.findall(r"/free-stock-video/([a-z0-9-]+?)-(\d+)/", h): slug[i] = s
def one(x):
    n, i, q = x
    for u in ([f"https://mixkit.co/free-stock-video/{slug[i]}-{i}/"] if i in slug else []) + [f"https://mixkit.co/free-stock-video/{i}/", f"https://mixkit.co/free-stock-video/clip-{i}/"]:
        try: h = get(u)
        except Exception as e: err = str(e); continue
        t = re.sub(r"<[^>]+>", " ", h); m = re.search(r"Stock Video (Free|Restricted) License", t); k = re.findall(r"license/#([A-Za-z]+)", h)
        return dict(n=n, id=i, url=u, lic=m.group(1) if m else None, anchors=sorted(set(k)), restricted=len(re.findall("estricted", h)))
    return dict(n=n, id=i, err=err)
json.dump(list(ThreadPoolExecutor(6).map(one, L)), open("lic.json", "w"), indent=1)
