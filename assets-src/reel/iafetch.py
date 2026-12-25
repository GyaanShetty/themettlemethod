"""Fetch named public-domain items (archive.org ids or direct Commons urls) as mp3 + small mp4."""
import json, os, subprocess, urllib.parse, urllib.request
UA = "MettleMethodReels/1.0 (https://themettlemethod.vercel.app)"
os.makedirs("out", exist_ok=True); rep = []
def j(u): return json.load(urllib.request.urlopen(urllib.request.Request(u, headers={"User-Agent": UA}), timeout=90))
for l in open("assets-src/reel/iafetch.txt"):
    if not l.strip(): continue
    n, ref = l.strip().split("|")
    try:
        if ref.startswith("File:"):
            p = next(iter(j("https://commons.wikimedia.org/w/api.php?" + urllib.parse.urlencode(dict(format="json", action="query", titles=ref, prop="imageinfo", iiprop="url|extmetadata")))["query"]["pages"].values()))["imageinfo"][0]
            u, info = p["url"], dict(lic=p["extmetadata"].get("LicenseShortName", {}).get("value"))
        else:
            m = j(f"https://archive.org/metadata/{ref}"); fs = [f for f in m["files"] if f["name"].lower().endswith((".mp4", ".mp3", ".ogv", ".mpg", ".mpeg", ".wav", ".flac"))]
            v = sorted([f for f in fs if f["name"].lower().endswith((".mp4", ".ogv", ".mpg", ".mpeg"))], key=lambda f: (not f["name"].endswith(".mp4"), int(f.get("size", 0))))
            v = [f for f in v if int(f.get("size", 0)) < 1.2e9]; a = [f for f in fs if f not in v]
            f = (v or a)[0]; u = f"https://archive.org/download/{ref}/" + urllib.parse.quote(f["name"])
            md = m["metadata"]; info = dict(title=md.get("title"), lic=md.get("licenseurl"), rights=md.get("rights"), creator=md.get("creator"), files=[(x["name"], x.get("size"), x.get("length")) for x in fs][:14])
        subprocess.run(["curl", "-sfL", "-A", UA, "-o", f"out/{n}.src", u], check=True)
        subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", f"out/{n}.src", "-vn", "-ac", "1", "-ar", "44100", "-b:a", "160k", f"out/{n}.mp3"], check=True)
        d = subprocess.run(["ffprobe", "-v", "error", "-select_streams", "v", "-show_entries", "stream=width,height,codec_name", "-of", "csv=p=0", f"out/{n}.src"], capture_output=True, text=True).stdout.strip()
        if d and "png" not in d and "jpeg" not in d: subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", f"out/{n}.src", "-an", "-vf", "scale=-2:'min(720,ih)'", "-c:v", "libx264", "-crf", "24", "-preset", "veryfast", f"out/{n}.mp4"], check=True)
        os.remove(f"out/{n}.src"); rep.append(dict(n=n, url=u, video=d, **info))
    except Exception as e: rep.append(dict(n=n, ref=ref, err=str(e)[:200]))
json.dump(rep, open("out/report.json", "w"), indent=1)
