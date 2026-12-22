"""Timeline for narrated stories.  A story's plan.py calls make(folder, gaps, cuts, tail) and gets plan.json:
gaps {line: silence before it}, cuts [None, (line, word, offset in seconds), ..., or ("end", seconds before the end)], tail = seconds after the last word."""
import json, wave
import numpy as np
FPS = 24


def make(D, gaps, cuts, tail, default_gap=0.16, min_frames=10):
    V = json.load(open(D + "voices.json")); line = []; t = 0.0
    for i, v in enumerate(V): t += gaps.get(i, default_gap); line.append(round(t, 3)); t += v["dur"]
    end = t + tail; T = lambda c: end - c[1] if c[0] == "end" else line[c[0]] + V[c[0]]["words"][c[1]][0] + c[2]
    F = [0] + [round(T(c) * FPS) for c in cuts[1:]] + [round(end * FPS)]; bad = [(i, b - a) for i, (a, b) in enumerate(zip(F, F[1:])) if b - a < min_frames]
    assert not bad, f"shots too short (shot, frames): {bad}"
    env = {}
    for i, v in enumerate(V):  # loudness per frame drives the mouths
        w = wave.open(D + f"audio/v{i}.wav"); x = np.frombuffer(w.readframes(w.getnframes()), np.int16) / 32768; sr = w.getframerate(); e = env.setdefault(v["who"], [0.0] * (F[-1] + 2))
        for k in range(F[-1] + 1):
            a = int((k / FPS - line[i]) * sr); seg = x[max(0, a - sr // 60): max(0, a + sr // 40)] if -sr < a < len(x) else x[:0]
            if len(seg): e[k] = round(min(1.0, float(np.sqrt((seg ** 2).mean())) / 0.16), 2)
    dur = [(b - a) / FPS for a, b in zip(F, F[1:])]
    json.dump({"env": env, "starts": [a / FPS for a in F[:-1]], "dur": dur, "line": line, "len": [v["dur"] for v in V], "who": [v["who"] for v in V], "words": [v["words"] for v in V]}, open(D + "plan.json", "w"))
    print(len(dur), "shots", round(F[-1] / FPS, 1), "s, average", round(F[-1] / FPS / len(dur), 2)); print(" ".join(f"{i}:{d:.1f}" for i, d in enumerate(dur)))
