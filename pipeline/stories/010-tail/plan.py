"""Timeline of the story: when each voice line starts and where the picture cuts.  python3 plan.py  -> plan.json"""
import json, os, wave
import numpy as np
D = os.path.dirname(os.path.abspath(__file__)) + "/"
V = json.load(open(D + "voices.json")); FPS = 24
GAP = {0: .5, 1: .35, 2: .1, 3: .16, 4: .75, 5: .25, 6: .35, 7: .25, 8: .4, 9: .6, 10: 1.0, 11: .12, 12: .35, 13: .3, 14: .3, 15: 1.25, 16: .4, 17: .2, 18: .35, 19: .2,
       20: .25, 21: .7, 22: 1.5, 23: .25, 24: .35, 25: .35, 26: .35, 27: .35, 28: 1.7, 29: 1.9, 30: .5, 31: .25, 32: .4, 33: .45, 34: .75, 35: .5, 36: .45, 37: .5, 38: .55}
TAIL = 1.8
line = []; t = 0.0
for i, v in enumerate(V):
    t += GAP.get(i, .16); line.append(round(t, 3)); t += v["dur"]
END = t + TAIL
# a cut = (line, word, offset in seconds)
CUTS = [None, (0, 3, -.06), (1, 0, -.12), (2, 0, -.06), (3, 0, -.06), (4, 0, -.62), (5, 0, -.15), (6, 0, -.15), (7, 0, -.15), (8, 0, -.2), (9, 0, -.4), (10, 0, -.85), (10, 0, -.1),
        (11, 0, -.05), (11, 7, -.08), (11, 11, -.05), (12, 0, -.15), (13, 0, -.12), (13, 4, -.05), (13, 6, -.05), (13, 10, -.05), (14, 0, -.12), (15, 0, -1.1), (15, 0, -.12), (16, 0, -.2),
        (17, 0, -.1), (18, 0, -.2), (19, 0, -.12), (20, 0, -.12), (21, 0, -.25), (22, 0, -1.35), (22, 0, -.1), (23, 0, -.1), (23, 2, -.05), (23, 4, -.05), (24, 0, -.2), (25, 0, -.12), (25, 4, -.06),
        (26, 0, -.2), (27, 0, -.2), (28, 0, -1.4), (28, 0, -.1), (28, 7, -.1), (29, 0, -1.4), (29, 0, -.25), (29, 6, -.05), (30, 0, -.25), (31, 0, -.1), (31, 5, -.05), (32, 0, -.15), (32, 4, -.05),
        (33, 0, -.2), (34, 0, -.4), (34, 7, -.05), (35, 0, -.3), (35, 8, -.05), (35, 10, -.05), (36, 0, -.25), (36, 7, -.05), (37, 0, -.25), (38, 0, -.25)]
F = [0] + [round((line[l] + V[l]["words"][w][0] + o) * FPS) for l, w, o in CUTS[1:]] + [round(END * FPS)]
assert all(b - a >= 12 for a, b in zip(F, F[1:])), [(i, b - a) for i, (a, b) in enumerate(zip(F, F[1:])) if b - a < 12]
dur = [(b - a) / FPS for a, b in zip(F, F[1:])]
env = {}
for i, v in enumerate(V):
    w = wave.open(D + f"audio/v{i}.wav"); x = np.frombuffer(w.readframes(w.getnframes()), np.int16) / 32768; sr = w.getframerate(); e = env.setdefault(v["who"], [0.0] * (F[-1] + 2))
    for k in range(F[-1] + 1):
        a = int((k / FPS - line[i]) * sr); seg = x[max(0, a - sr // 60): max(0, a + sr // 40)] if -sr < a < len(x) else x[:0]
        if len(seg): e[k] = round(min(1.0, float(np.sqrt((seg ** 2).mean())) / 0.16), 2)
json.dump({"env": env, "starts": [a / FPS for a in F[:-1]], "dur": dur, "line": line, "len": [v["dur"] for v in V], "who": [v["who"] for v in V], "words": [v["words"] for v in V]}, open(D + "plan.json", "w"))
if __name__ == "__main__":
    print(len(dur), "shots", round(F[-1] / FPS, 1), "s, average", round(F[-1] / FPS / len(dur), 2)); print(" ".join(f"{i}:{d:.1f}" for i, d in enumerate(dur)))
