"""Find and fetch public-domain speech recordings from Wikimedia Commons, with licence data."""
import json, os, re, subprocess, urllib.parse, urllib.request
UA = {"User-Agent": "MettleMethodReels/1.0 (https://themettlemethod.vercel.app)"}
os.makedirs("out", exist_ok=True)
def api(**k):
    k.update(format="json", action="query")
    return json.load(urllib.request.urlopen(urllib.request.Request("https://commons.wikimedia.org/w/api.php?" + urllib.parse.urlencode(k), headers=UA), timeout=60))
rep = []
for line in open("assets-src/reel/speech.txt"):
    line = line.strip()
    if not line: continue
    name, q = line.split("|")
    r = api(generator="search", gsrsearch=q, gsrnamespace=6, gsrlimit=12, prop="imageinfo", iiprop="url|size|mime|extmetadata")
    for p in sorted((r.get("query") or {}).get("pages", {}).values(), key=lambda p: p["index"]):
        i = p["imageinfo"][0]; m = i.get("extmetadata", {})
        rep.append(dict(q=name, title=p["title"], url=i["url"], mime=i["mime"], size=i["size"], dur=i.get("duration"), lic=m.get("LicenseShortName", {}).get("value"), usage=re.sub("<[^>]+>", "", m.get("Credit", {}).get("value", ""))[:160]))
got = {}
for x in rep:
    if not re.match(r"(audio|video|application/ogg)", x["mime"]) or x["size"] > 700e6: continue
    if not re.search("public domain|pd|cc0", (x["lic"] or ""), re.I): continue
    if got.get(x["q"], 0) >= 3: continue
    f = f"out/{x['q']}_{got.get(x['q'],0)}"
    try:
        subprocess.run(["curl", "-sfL", "-A", UA["User-Agent"], "-o", f + ".src", x["url"]], check=True)
        v = subprocess.run(["ffprobe", "-v", "error", "-select_streams", "v", "-show_entries", "stream=width,height", "-of", "csv=p=0", f + ".src"], capture_output=True, text=True).stdout.strip()
        subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", f + ".src", "-vn", "-ac", "1", "-ar", "44100", "-b:a", "160k", f + ".mp3"], check=True)
        if v and "0,0" not in v:
            subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", f + ".src", "-an", "-vf", "scale=-2:'min(720,ih)'", "-c:v", "libx264", "-crf", "24", "-preset", "veryfast", f + ".mp4"], check=True)
        os.remove(f + ".src"); x["file"] = f; x["video"] = v; got[x["q"]] = got.get(x["q"], 0) + 1
    except Exception as e: x["err"] = str(e)[:200]
json.dump(rep, open("out/report.json", "w"), indent=1)
