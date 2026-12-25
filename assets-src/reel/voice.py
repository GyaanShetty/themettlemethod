"""Render voice lines. Reads assets-src/reel/vo.json:
[{"id": "l1", "text": "..."}]
If FISH_API_KEY is set, uses Fish Audio (model s2.1-pro-free) with the voice in
FISH_VOICE_ID. Otherwise falls back to edge-tts (Christopher, slowed and lowered)."""
import asyncio
import json
import os
import urllib.request

os.makedirs("out", exist_ok=True)
LINES = json.load(open("assets-src/reel/vo.json"))
FISH_KEY = os.environ.get("FISH_API_KEY", "")
FISH_VOICE = os.environ.get("FISH_VOICE_ID") or "709aedcd107048718576f209d6f4ac8a"
FISH_MODEL = os.environ.get("FISH_MODEL", "s2.1-pro-free")


def fish(x):
    body = {"text": x["text"], "format": "mp3", "latency": "normal"}
    body.update(x.get("opts", {}))
    if FISH_VOICE:
        body["reference_id"] = FISH_VOICE
    req = urllib.request.Request(
        "https://api.fish.audio/v1/tts", data=json.dumps(body).encode(),
        headers={"Authorization": f"Bearer {FISH_KEY}", "Content-Type": "application/json", "model": FISH_MODEL})
    with urllib.request.urlopen(req, timeout=180) as r:
        open(f"out/{x['id']}.mp3", "wb").write(r.read())


async def edge(x):
    import edge_tts
    c = edge_tts.Communicate(x["text"], x.get("voice", "en-US-ChristopherNeural"),
                             rate=x.get("rate", "-12%"), pitch=x.get("pitch", "-6Hz"))
    await c.save(f"out/{x['id']}.mp3")


async def main():
    print("engine:", "fish" if FISH_KEY else "edge")
    for x in LINES:
        try:
            fish(x) if FISH_KEY else await edge(x)
            print("ok", x["id"])
        except Exception as e:
            print("FAIL", x["id"], e)


asyncio.run(main())
