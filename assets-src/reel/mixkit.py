"""Fetch free Mixkit stock clips (Mixkit Free License) for reel B-roll."""
import json, os, re, urllib.request
UA = {"User-Agent": "Mozilla/5.0 MettleReelBot"}
os.makedirs("out", exist_ok=True)
def get(u):
    return urllib.request.urlopen(urllib.request.Request(u, headers=UA), timeout=90).read()
rep = []
USED = set(open("assets-src/reel/mixkit-used.txt").read().split())  # never repeat a clip across reels
for q in open("assets-src/reel/mixkit.txt").read().split("\n"):
    q = q.strip()
    if not q:
        continue
    try:
        html = get(f"https://mixkit.co/free-stock-video/{q}/").decode("utf-8", "ignore")
    except Exception as e:
        print("search fail", q, e); continue
    ids = [i for i in dict.fromkeys(re.findall(r"assets\.mixkit\.co/videos/(\d+)/", html)) if i not in USED][:4]; USED.update(ids)
    titles = re.findall(r'class="item-grid-card__title"[^>]*>([^<]+)<', html)
    for n, i in enumerate(ids):
        for res in ("720", "360"):
            u = f"https://assets.mixkit.co/videos/{i}/{i}-{res}.mp4"
            try:
                open(f"out/{q}_{n}.mp4", "wb").write(get(u)); break
            except Exception as e:
                print("dl fail", u, e)
        rep.append(dict(file=f"{q}_{n}.mp4", id=i, query=q, title=""))
json.dump(rep, open("out/credits.json", "w"), indent=1)
print(json.dumps(rep, indent=1))
