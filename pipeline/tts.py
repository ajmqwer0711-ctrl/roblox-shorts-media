"""Narration with free Microsoft Edge TTS + word timings.  Usage: python3 tts.py <story_dir>"""
import asyncio, json, os, sys
import edge_tts

story = sys.argv[1]
cfg = json.load(open(os.path.join(story, "config.json")))
lines = json.load(open(os.path.join(story, "lines.json")))
os.makedirs(os.path.join(story, "audio"), exist_ok=True)


async def main():
    out = []
    for i, line in enumerate(lines):
        kw = dict(rate=cfg.get("rate", "+0%"), pitch=cfg.get("pitch", "+0Hz"), boundary="WordBoundary")
        if os.environ.get("HTTPS_PROXY"):
            kw["proxy"] = os.environ["HTTPS_PROXY"]
        c = edge_tts.Communicate(line, cfg["voice"], **kw)
        words, audio = [], b""
        async for ch in c.stream():
            if ch["type"] == "audio":
                audio += ch["data"]
            elif ch["type"] == "WordBoundary":
                words.append((ch["offset"] / 1e7, (ch["offset"] + ch["duration"]) / 1e7, ch["text"]))
        open(os.path.join(story, f"audio/l{i}.mp3"), "wb").write(audio)
        out.append(words)
        end = words[-1][1] if words else 0
        print(f"line {i}: {end:.2f}s  (shot needs >= {end + cfg['lead'][i] + 0.3:.2f}s, has {cfg['dur'][i]})  {line}")
    json.dump(out, open(os.path.join(story, "words.json"), "w"))


asyncio.run(main())
