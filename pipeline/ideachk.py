"""Is this story idea already out there?  Reads public YouTube search listings, Shorts only (no login, no downloads).
Usage: python3 ideachk.py "<query>" ["<query>" ...]      Prints title, views and age of the matching Shorts.
Write 5-10 queries per idea: the picture, the rule, the twist and the title in different words."""
import json, re, sys, urllib.parse, urllib.request
from concurrent.futures import ThreadPoolExecutor

SHORTS_ONLY = "EgIQCQ%3D%3D"


def search(q):
    url = "https://www.youtube.com/results?hl=en&gl=US&sp=" + SHORTS_ONLY + "&search_query=" + urllib.parse.quote(q)
    req = urllib.request.Request(url, headers={"Accept-Language": "en-US", "User-Agent": "Mozilla/5.0"})
    for _ in range(3):  # the page sometimes comes back empty
        try:
            h = urllib.request.urlopen(req, timeout=20).read().decode("utf8", "ignore")
            data = json.loads(re.search(r"var ytInitialData = (\{.*?\});</script>", h, re.S)[1])
        except Exception:
            continue
        out = []

        def walk(x):
            if isinstance(x, dict):
                if "shortsLockupViewModel" in x:
                    s = x["shortsLockupViewModel"]
                    out.append((s["entityId"][-11:], s.get("accessibilityText", "").replace(" - play Short", "")))
                else:
                    for v in x.values(): walk(v)
            elif isinstance(x, list):
                for v in x: walk(v)
        walk(data)
        if out:
            return out
    return []


if __name__ == "__main__":
    qs = sys.argv[1:]; seen = set()
    with ThreadPoolExecutor(5) as p:
        for q, r in zip(qs, p.map(search, qs)):
            print(f"## {q}  ({len(r)} found)")
            for i, t in r[:16]:
                if i not in seen:
                    seen.add(i); print("  ", i, t[:130])
