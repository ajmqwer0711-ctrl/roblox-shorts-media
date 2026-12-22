"""Music and sound effects of story 010, placed on the shots and words of plan.json.  Writes build/music.wav and build/fx.wav."""
import json, os, sys, wave
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.join(HERE, "..", ".."))
from folk import *  # noqa: F401,F403

P = json.load(open(os.path.join(HERE, "plan.json"))); S = P["starts"] + [P["starts"][-1] + P["dur"][-1]]; END = S[-1]
w = lambda l, k=0: P["line"][l] + P["words"][l][k][0]
M, F = Track(END), Track(END)


def play(inst, notes, t0, beat, v, t1=1e9, **k):
    for b, n, d in notes:
        if t0 + b * beat < t1 - 0.02: M.add(inst(n, max(0.2, d * beat), v, **k), t0 + b * beat)


def chord(ns, t0, d, v=0.045, **k):
    for n in ns: M.add(strings(n, d, v, **k), t0)


# ---- 1. someone at the door: sneaky plucks in D minor pentatonic, stops on the jokes
def sneaky(t0, t1, beat=0.5, v=0.2, part=0):
    pat = [[(0, 50, 1), (1, 62, .5), (1.5, 65, .5), (2, 57, 1), (3, 67, .5), (3.5, 65, .5)], [(0, 50, 1), (1, 60, .5), (1.5, 62, .5), (2, 57, 1), (3, 65, 1)], [(0, 48, 1), (1, 64, .5), (1.5, 67, .5), (2, 55, 1), (3, 69, .5), (3.5, 67, .5)], [(0, 50, 1), (1, 65, .5), (1.5, 62, .5), (2, 57, .5), (2.5, 60, .5), (3, 62, 1)]]
    i = part; t = t0
    while t < t1 - 0.05:
        play(zither, pat[i % 4], t, beat, v, t1, vib=0)
        for b in (0.5, 1.5, 2.5, 3.5):
            if t + b * beat < t1 - 0.05: M.add(block(86 if b != 2.5 else 91, 0.07), t + b * beat)
        t += 4 * beat; i += 1


chord((38, 45), 0.0, S[4] - 0.2, 0.05, a=0.05); sneaky(S[2], w(3, 2) - 0.05); sneaky(S[5], S[9], part=2); sneaky(S[10], S[11] - 0.05, part=1)
for q in (0.07, 0.25): F.add(fx("knock"), q, 0.9)
for q in (0.13, 0.42): F.add(fx("knock"), S[1] + q, 0.45)
F.add(fx("creak", 0.6), S[2] - 0.15, 0.35); F.add(fx("whoosh", 0.3), S[3] - 0.05, 0.3); F.add(fx("pop"), w(3, 2), 0.9); F.add(fx("boing"), w(3, 2) + 0.04, 0.35); F.add(fx("pop"), w(3, 5), 1.0); F.add(fx("boing"), w(3, 5) + 0.04, 0.45)
F.add(fx("cough"), S[6] + 1.08, 0.7); F.add(fx("rip"), S[7] + 0.0, 0.9); F.add(fx("shing"), w(7, 2) + 0.2, 0.8); F.add(fx("squeak", 0.25), S[9] + 0.1, 0.25); F.add(fx("whoosh", 0.28), S[10] + 0.18, 0.6); F.add(fx("squeak", 0.24), S[11] + 0.04, 0.4); F.add(fx("cricket", 0.62), S[11] + 0.1, 1.0)

# ---- 2. the mountain: flute over a rocking zither, G major pentatonic
play(flute, [(0, 74, 1), (1, 79, 1.5), (2.5, 76, .5), (3, 74, 1), (4, 71, .5), (4.5, 74, .5), (5, 69, 1.1)], S[12] + 0.05, 0.62, 0.1); play(zither, [(b * .5, n, 1.2) for b, n in enumerate((43, 55, 59, 62, 43, 55, 59, 64, 40, 52, 59, 64, 45))], S[12], 0.62, 0.13, S[15], vib=0); chord((43, 50, 59), S[12], 3.2, 0.03); F.add(fx("wind", S[15] - S[12] + 0.3), S[12], 0.35)
# ---- 3. the tiger: heavy drum and low strings
F.add(fx("whoosh", 0.3), S[15] + 0.05, 0.8); F.add(fx("thump"), S[15] + 0.3, 1.0); F.add(fx("roar", 0.85), S[15] + 0.32, 0.55); M.add(deong(0.7), S[15] + 0.3); chord((38, 44), S[15] + 0.3, 1.0, 0.06, a=0.03, r=0.3)
t = S[16]; i = 0
while t < S[21] - 0.05:
    b = 0.28; M.add(deong(0.42), t)
    for q in (3, 4): M.add(deok(0.2), t + q * b / 1.0) if t + q * b < S[21] else None
    play(zither, [(0, 38, 1.5), (1, 50, .5), (2, 53, .5), (3, 55, .5), (4, 56, .5), (5, 55, .5)], t, b, 0.2, S[21], vib=0); t += 6 * b; i += 1
F.add(fx("gulp"), S[17] + 0.37, 1.0)
for k in range(9): F.add(fx("pop"), S[18] + 0.03 + 0.06 * k, 0.32)
for k in range(9): F.add(fx("munch"), S[19] + 0.12 + 0.12 * k, 0.9)
F.add(fx("whoosh", 0.25), S[19] - 0.05, 0.5); F.add(fx("sparkle"), S[20] + 0.05, 0.55); chord((37, 38), S[21], S[22] - S[21], 0.055, a=0.3, r=0.2); F.add(fx("growl", 1.2), S[21] + 0.25, 0.7)
# ---- 4. run
F.add(fx("rise", S[23] - S[22]), S[22], 1.0); [M.add(deok(0.10 + 0.022 * k), S[22] + 0.2 + 0.075 * k) for k in range(10)]; [F.add(fx("shing"), S[22] + 0.2 + 0.05 * k, 0.4) for k in range(3)]; F.add(fx("crash"), S[23], 1.0); F.add(fx("roar", 0.8), S[23] + 0.02, 0.6)


def chase(t0, t1, v=0.2, beat=0.17, base=50, i=0):
    ln = (62, 65, 67, 69, 67, 65, 62, 60, 62, 67, 69, 72, 69, 67, 65, 62); t = t0
    while t < t1 - 0.03:
        M.add(zither(ln[i % 16], 0.5, v * 0.8, 0), t)
        if i % 4 == 0: M.add(deong(0.42), t); M.add(zither(base - 12 + (0, 0, 5, 3)[i // 4 % 4], 0.7, v, 0), t)
        if i % 4 in (2, 3): M.add(deok(0.17), t)
        t += beat; i += 1


chase(S[23] + 0.1, w(16, 7) - 0.1); F.add(fx("steps", 2.1), S[24], 0.6); F.add(fx("heavy", 2.0), S[24], 0.5); M.add(flute(81, 1.5, 0.05), w(16, 7) + 0.1); F.add(fx("wind", 2.4), S[24] + 1.5, 0.7)
# ---- 5. the tree
play(zither, [(i, n, 1) for i, n in enumerate((55, 57, 59, 62, 64, 67, 69, 71, 74, 76, 79, 81))], S[25], (S[26] - S[25]) / 12.5, 0.2, vib=0); F.add(fx("scratch", 1.5), S[25], 0.35); sneaky(S[26], S[28] - 0.05, 0.42, part=0); F.add(fx("squeak", 0.12), S[26] + 0.05, 0.2)
for k in range(4): F.add(fx("squeak", 0.42), S[28] + 0.03 + 0.5 * k, 0.55); F.add(fx("thump"), S[28] + 0.46 + 0.5 * k, 0.4); M.add(deok(0.3), S[28] + 0.5 * k)
for k in range(11): F.add(fx("tick"), S[28] + 0.02 + k * (P["dur"][28] - 0.25) / 11, 0.5)
play(zither, [(0, 67, .5), (.5, 71, .5), (1, 74, .5), (1.5, 71, .5), (2, 76, .5), (2.5, 74, .5)], S[29], 0.4, 0.17, w(21, 3), vib=0)
chord((37, 38), S[30], 1.2, 0.05, a=0.25, r=0.15)
for k in range(4): F.add(fx("shing"), S[30] + 0.31 + 0.09 * k, 0.75)
F.add(fx("growl", 0.7), S[30] + 0.62, 0.7); sneaky(S[31], S[32] - 0.35, 0.5, 0.18, part=1); [F.add(fx("scratch", 0.3), S[31] + 0.3 + 0.48 * k, 0.3) for k in range(5)]
chase(S[32], S[34] - 0.05, 0.22, 0.13); F.add(fx("scratch", 0.55), S[32], 0.9); F.add(fx("roar", 0.5), S[32], 0.35); F.add(fx("leaves", 0.8), S[33], 1.0)
# ---- 6. nothing above
F.add(fx("wind", S[38] - S[34] - 2.6), S[34], 0.9); F.add(fx("creak", 0.9), S[34] + 0.4, 0.3); chord((40, 47, 55), S[34] + 0.2, S[37] - S[34] - 0.6, 0.032, a=0.9); play(zither, [(0, 64, 2), (1.4, 62, 2), (2.8, 59, 2), (4.0, 57, 2)], S[35], 0.72, 0.13)
# ---- the lullaby (main theme): lantern light, first on a music box
THEME = [(0, 71, 1), (1, 74, 1), (2, 79, 1.5), (3.5, 76, .5), (4, 74, 1.5), (5.5, 71, .5), (6, 69, 1), (7, 67, 1.4)]
def theme(inst, t0, beat, v, up=0, a=0, b=99, **k): play(inst, [(q - a, n + up, d) for q, n, d in THEME if a <= q < b], t0, beat, v, **k)


theme(mbox, S[37] + 0.05, 0.62, 0.1, 12); theme(zither, S[37] + 0.05, 0.62, 0.05, 0); chord((43, 50, 59, 62), S[37], 2.6, 0.026)
# ---- 7. the lantern goes up
chord((40, 47, 55, 59), S[38] - 0.1, 1.2, 0.04, a=0.4); chord((36, 48, 55, 64), S[38] + 1.1, 1.4, 0.05, a=0.4); chord((38, 50, 57, 62, 66), S[39] + 0.4, 1.5, 0.055, a=0.5); play(flute, [(0, 67, .9), (1, 71, .9), (2, 74, 1.9), (4, 76, 1), (5, 78, 1.6)], S[38] + 0.1, 0.62, 0.09); play(mbox, [(i * .5, n, 2) for i, n in enumerate((79, 83, 86, 91, 88, 91, 95, 98))], S[38] + 1.1, 0.6, 0.05); F.add(fx("sparkle"), S[39] + 0.47, 0.8)
F.add(fx("gliss", -0.45), S[40] + 0.05, 0.7); F.add(fx("shimmer", 1.0), S[40] + 0.1, 0.8); chord((43, 55, 59, 62, 67), S[40] + 0.1, 1.0, 0.06, a=0.1); M.add(deong(0.4), S[40] + 0.42)
# ---- 8. his was used
sneaky(S[41], S[42] - 0.05, 0.4, part=0); play(zither, [(0, 50, .8), (1, 53, .8), (2, 55, .8), (3, 56, .8)], S[42], 0.36, 0.2, vib=0); F.add(fx("creak", 1.45), S[42], 0.8); [F.add(fx("tick"), S[42] + 0.47 + 0.13 * k, 1.0) for k in range(7)]
F.add(fx("snap"), S[43] + 0.08, 1.2); M.add(zither(38, 0.6, 0.3, 0, -0.06), S[43] + 0.1); F.add(fx("fall", 0.55), S[43] + 0.62, 0.8); F.add(fx("thump"), S[44], 1.25); F.add(fx("crash"), S[44], 0.35); play(zither, [(0, 62, .5), (.5, 65, .5), (1, 67, .5), (2, 65, .5), (2.5, 62, 1)], S[44] + 0.6, 0.36, 0.18, vib=0); F.add(fx("meow"), S[45] + 0.62, 0.8); play(zither, [(0, 67, .5), (.5, 71, .5), (1, 74, 1)], S[45] + 0.5, 0.3, 0.15, vib=0)
# ---- 9. two lights
chord((40, 52, 59, 64), S[46], 1.7, 0.04, a=0.4); chord((36, 48, 55, 64), S[46] + 1.75, 1.9, 0.045, a=0.4); [F.add(fx("sparkle"), w(30, q), 0.75) for q in (5, 9)]; play(zither, [(0, 64, 1), (1, 67, 1), (2, 71, 2), (3.2, 72, 1), (4.2, 76, 2)], S[46] + 0.1, 0.6, 0.12)
chord((43, 55, 62, 67, 71), S[47], 0.95, 0.055, a=0.12, r=0.35); F.add(fx("shimmer", 0.5), S[47], 0.5); chord((40, 52), S[48] + 0.05, S[50] - S[48], 0.036, a=0.4); F.add(fx("wind", 2.7), S[48], 0.5); play(zither, [(0, 64, 2), (1.6, 62, 2), (3.1, 59, 2)], S[48] + 0.2, 0.85, 0.11)
theme(mbox, S[50] + 0.1, 0.62, 0.075, 0, 0, 3); chord((36, 52, 55, 64), S[50], 1.8, 0.04, a=0.5); chord((38, 50, 57, 62, 66), S[51] - 0.05, 1.5, 0.055, a=0.45, r=0.25); F.add(fx("whoosh", 0.55), S[51] + 0.2, 0.35); F.add(fx("sparkle"), S[51] + 0.72, 0.9); F.add(fx("rise", 1.0), S[52] - 1.0, 0.6)
# ---- 10. the first sunrise
b = 0.5; chord((31, 43, 55, 59, 62, 67), S[52], 2 * b * 2, 0.06, a=0.08); chord((40, 52, 59, 64, 67), S[52] + 4 * b, 2 * b * 2, 0.055, a=0.1); theme(flute, S[52] + 0.02, b, 0.13); theme(strings, S[52] + 0.02, b, 0.035, 0); theme(mbox, S[52] + 0.02, b, 0.06, 12)
for k in range(int((S[54] - S[52]) / (b / 2))): M.add(zither((55, 59, 62, 67, 71, 67, 62, 59)[k % 8] - (3 if k >= 8 and k % 8 in (0,) else 0), 0.9, 0.12, 0), S[52] + k * b / 2)
for k in range(8): M.add(deong(0.5 if k % 2 == 0 else 0.3), S[52] + k * b); M.add(deok(0.16), S[52] + (k + .5) * b)
F.add(fx("gliss", 0.5), S[52] - 0.1, 0.6); F.add(fx("shimmer", 1.4), S[52], 0.5)
# ---- 11. the night has a light now
bt = 0.72; theme(mbox, S[54] + 0.1, bt, 0.12, 12); chord((43, 50, 59, 62), S[54], 2.8, 0.03, a=0.6); chord((40, 47, 55, 59), S[54] + 4 * bt, 2.8, 0.03, a=0.6); play(zither, [(i, n, 2) for i, n in enumerate((55, 59, 62, 59, 52, 55, 59, 55))], S[54] + 0.1, bt, 0.055); F.add(fx("sparkle"), w(35, 4), 0.5)
# ---- 12. once in a while: build and resolve on the hug
x0 = S[58]; x1 = S[60]; h = (x1 - x0) / 2; chord((36, 48, 55, 64, 67), x0, h, 0.045, a=0.35, r=0.4); chord((38, 50, 57, 62, 66, 69), x0 + h, h, 0.055, a=0.3, r=0.3); play(flute, [(0, 71, .9), (1, 74, .9), (2, 76, .9), (3, 78, 1.0)], x0 + 0.05, h / 2, 0.11); play(zither, [(i, n, 2) for i, n in enumerate((48, 55, 60, 64, 67, 64, 60, 55, 50, 57, 62, 66, 69, 66, 69, 74))], x0, h / 8, 0.09, vib=0); F.add(fx("rise", 1.2), x1 - 1.2, 0.5); M.add(deong(0.45), S[59]); F.add(fx("wind", 1.6), S[59], 0.3)
chord((31, 43, 55, 59, 62, 67, 71), x1, 2.4, 0.055, a=0.12, r=1.0); M.add(flute(79, 1.6, 0.1), x1 + 0.02); play(mbox, [(0, 91, 2), (1, 86, 2), (2, 83, 2), (3, 79, 2), (4.4, 91, 2.5), (5, 95, 2.5)], x1 + 0.05, 0.42, 0.08); F.add(fx("shimmer", 1.6), x1, 0.45); M.add(zither(43, 2.2, 0.2, 0.4), x1); M.add(deong(0.4), x1)
M.gate(w(3, 2) - 0.03, S[5]); M.gate(S[9] + 0.02, S[10]); M.gate(S[11], S[12]); M.gate(S[43] + 0.35, S[44])


def room(x, ms=(29, 37, 53, 71, 97), g=(0.22, 0.18, 0.14, 0.1, 0.07)):
    """A little air around the instruments."""
    y = x.copy()
    for m, a in zip(ms, g): n = int(m * SR / 1000); y[n:] += a * x[:-n]
    return y


def save(name, x):
    os.makedirs(os.path.join(HERE, "build"), exist_ok=True); o = wave.open(os.path.join(HERE, "build", name), "wb"); o.setnchannels(1); o.setsampwidth(2); o.setframerate(SR); o.writeframes((np.clip(x, -1, 1) * 32767).astype(np.int16).tobytes()); o.close()


m = room(M.out()); f = F.out(); print("music peak", round(float(np.abs(m).max()), 2), "fx peak", round(float(np.abs(f).max()), 2)); save("music.wav", 0.8 * norm(np.tanh(m * 1.1))); save("fx.wav", np.tanh(f * 0.8))
