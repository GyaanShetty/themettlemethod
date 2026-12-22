"""Render voice lines with edge-tts. Reads assets-src/reel/vo.json:
[{"id": "l1", "voice": "en-GB-RyanNeural", "rate": "-20%", "pitch": "-6Hz", "text": "..."}]"""
import asyncio
import json
import os

import edge_tts

os.makedirs("out", exist_ok=True)


async def main():
    for x in json.load(open("assets-src/reel/vo.json")):
        try:
            c = edge_tts.Communicate(x["text"], x["voice"], rate=x.get("rate", "+0%"), pitch=x.get("pitch", "+0Hz"))
            await c.save(f"out/{x['id']}.mp3")
            print("ok", x["id"])
        except Exception as e:
            print("FAIL", x["id"], e)


asyncio.run(main())
