"""Music and sound effects of story 011, placed on the shots and words of plan.json.  Writes build/music.wav and build/fx.wav.
The idea: the duel tune she whistles against the fan is the same tune, slow and in major, when we find out what she does at night."""
import json, os, sys, wave
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.join(HERE, "..", ".."))
from folk import *  # noqa: F401,F403

P = json.load(open(os.path.join(HERE, "plan.json"))); S = P["starts"] + [P["starts"][-1] + P["dur"][-1]]; END = S[-1]
w = lambda l, k=0: P["line"][l] + P["words"][l][k][0]
M, F = Track(END), Track(END)


def play(inst, notes, t0, beat, v, t1=1e9, up=0, **k):
    for b, n, d in notes:
        if t0 + b * beat < t1 - 0.02: M.add(inst(n + up, max(0.2, d * beat), v, **k), t0 + b * beat)


def chord(ns, t0, d, v=0.045, **k):
    for n in ns: M.add(strings(n, d, v, **k), t0)


def on(kind, t, g=1.0, d=None): F.add(fx(kind) if d is None else fx(kind, d), t, g)


DUEL = [(0, 71, .5), (.5, 76, 1.25), (1.75, 78, .25), (2, 79, .75), (2.75, 78, .25), (3, 76, .5), (3.5, 74, .5), (4, 71, 2.4)]
LOVE = [(0, 74, .5), (.5, 79, 1.4), (1.75, 81, .3), (2, 83, .9), (2.75, 81, .3), (3, 79, .6), (3.5, 76, .6), (4, 74, 2), (6, 76, .5), (6.5, 79, .5), (7, 81, 1), (8, 79, 2.6)]


def duel(t0, t1, beat=0.46):
    """Wind, a low guitar and somebody whistling."""
    play(whistle, DUEL, t0, beat, 0.12, t1)
    for i, n in enumerate((40, 47, 40, 45, 40, 47)):
        if t0 + i * beat * 1.5 < t1 - 0.1: M.add(twang(n, 1.5, 0.27), t0 + i * beat * 1.5)
    on("wind", t0, 0.45, max(1.2, t1 - t0))


# ---- 1. one enemy
duel(0.0, S[3] - 0.12); M.add(deong(0.5), S[1]); chord((40, 41), S[1], 0.8, 0.045, a=0.05, r=0.2); on("whirr", S[2], 1.0, S[3] - S[2]); on("creak", S[2] + 0.1, 0.35, 0.5); on("shing", S[2] + 0.6, 0.5)
# ---- 2. every grandma knows
for i in range(4): M.add(deong(0.45), S[3] + 0.5 * i); M.add(deok(0.22), S[3] + 0.5 * i + 0.25); M.add(zither((40, 43, 45, 47)[i], 0.6, 0.2, 0), S[3] + 0.5 * i)
play(mbox, [(i * .5, n, 1.5) for i, n in enumerate((79, 83, 86, 83, 88, 86, 83))], S[4] + 0.05, 0.56, 0.055, S[5] - 0.1); on("whirr", S[4], 0.8, S[5] - S[4]); chord((43, 50), S[4], 1.7, 0.02, a=0.3)
on("crash", S[5] - 0.02, 0.8); chord((38, 39, 45), S[5], 0.7, 0.07, a=0.02, r=0.2); on("cricket", S[6] + 0.02, 0.9, 0.75); on("thump", w(5, 0) - 0.09, 0.45); on("thump", w(5, 1) - 0.09, 0.6); chord((36, 37, 43), w(5, 1) + 0.38, 0.6, 0.06, a=0.05, r=0.25)


# ---- 3. the war of the fan
def war(t0, t1, beat=0.17, i=0, v=0.2):
    ln = (64, 67, 69, 71, 69, 67, 64, 62, 64, 71, 74, 76, 74, 71, 69, 67); t = t0
    while t < t1 - 0.03:
        M.add(zither(ln[i % 16], 0.4, v * 0.72, 0), t)
        if i % 4 == 0: M.add(deong(0.4), t); M.add(twang((40, 40, 45, 43)[i // 4 % 4], 0.7, v * 1.15), t)
        if i % 4 == 2: M.add(deok(0.2), t); M.add(block(84, 0.06), t)
        t += beat; i += 1


war(S[8], S[10] + 0.3); on("click", w(6, 4) - 0.03, 0.9); on("whirr", w(6, 4), 0.9, S[9] - w(6, 4)); on("creak", S[9] + 0.02, 0.6, 0.35); chord((40, 41, 47), S[9] + 0.3, 0.8, 0.04, a=0.03, r=0.2)
on("whirr", S[10], 0.7, 0.38); on("click", S[10] + 0.38, 1.3); on("winddown", S[10] + 0.38, 1.0, 0.5); war(S[11], S[13], i=4); on("rip", S[11] + 0.02, 0.7); on("rip", S[11] + 0.3, 0.6)
on("shing", S[12] + 0.18, 0.7)
for q in (0.62, 1.04, 1.46): on("snip", S[12] + q - 0.08, 1.0)
war(S[13], w(9, 3) - 0.08, i=8, v=0.17); on("whirr", S[13], 0.55, S[14] - S[13]); on("whoosh", S[14] - 0.12, 0.7, 0.3); on("thump", w(9, 3) - 0.09, 0.45)
war(S[15], S[16] + 0.55, i=0); on("bark", S[15] + 0.12, 0.7); on("bark", S[15] + 0.42, 0.7); on("boing", S[16] + 0.08, 0.5); M.add(whistle(79, 0.25, 0.08, 72), S[16] + 0.62); M.add(whistle(83, 0.35, 0.08, 76), S[16] + 0.92); on("click", S[17] - 0.22, 1.2); on("winddown", S[17] - 0.2, 0.7, 0.5)
# ---- 4. hot
on("cicada", S[17], 0.8, S[19] - S[17]); chord((45, 52, 57, 61), S[17], 0.8, 0.035, a=0.1, r=0.2); on("splat", S[18] - 0.04, 0.9); on("fall", S[17] + 0.35, 0.3, 0.42); M.add(zither(52, 1.2, 0.2, 1.0, -0.05), S[18] + 0.1); M.add(zither(48, 1.2, 0.2, 1.0, -0.08), S[18] + 0.62)
# ---- 5. the weird part
play(zither, [(0, 64, .5), (1, 67, .5), (1.5, 71, .5), (2.5, 69, .5), (3, 67, .5), (4, 64, .5), (4.5, 62, .5), (5.5, 59, 1.2)], S[19] + 0.05, 0.42, 0.13, S[21], vib=0); on("whoosh", S[20] + 0.25, 0.25, 0.4); M.add(mbox(83, 1.6, 0.05), w(12, 5)); M.add(mbox(88, 1.8, 0.05), w(12, 9))
on("snore", S[21] + 0.05, 0.55, 1.0); on("thump", S[21] + 1.12, 0.6); on("clink", S[21] + 1.14, 0.5); play(zither, [(0, 64, .5), (1, 67, .5), (2, 66, .5), (3, 62, 1)], S[22], 0.42, 0.11, vib=0); on("pop", S[22] + 0.74, 0.6); on("cricket", S[23] + 0.55, 0.9, 0.7)
# ---- 6. staying awake
on("whirr", S[24], 0.45, S[25] - S[24]); on("cricket", S[24], 0.5, S[25] - S[24])
for k in range(5): on("tick", S[24] + 0.1 + 0.5 * k, 0.6)
on("pop", w(15, 5) - 0.02, 0.35); on("beep", S[25] + 0.16, 0.9); on("beep", S[25] + 0.32, 0.9); chord((40, 47), S[25], 2.6, 0.025, a=0.4); on("creak", S[26] - 0.02, 0.5, 0.4)
for k in range(5): M.add(block(80 + 3 * (k % 2), 0.12), S[26] + 0.05 + 0.175 * k)
on("whirr", S[27], 0.5, 0.4); on("click", S[27] + 0.4, 1.2); on("winddown", S[27] + 0.4, 0.8, 1.6)
# ---- 7. and then, she didn't leave
bt = 0.62; t = S[29] + 0.05; play(mbox, LOVE, t, bt, 0.075); chord((43, 50, 59), t, 2.4, 0.024, a=0.8); chord((40, 52, 55), t + 4 * bt, 2.2, 0.026, a=0.7); on("shing", S[30] + 0.36, 0.3); on("whoosh", S[30] + 0.3, 0.35, 0.25)
t = S[32] + 0.35; play(zither, LOVE, t, bt, 0.11, S[36] - 0.1); play(strings, [(q, n - 12, d) for q, n, d in LOVE], t, bt, 0.03, S[36] - 0.2, a=0.15); chord((43, 55, 59, 62), t, 2.4, 0.03, a=0.6); chord((40, 52, 55, 59), t + 4 * bt, 1.8, 0.03, a=0.5); chord((36, 48, 55, 64), t + 6.4 * bt, 1.2, 0.03, a=0.4)
for i in (33, 34, 35): on("beep", S[i] + 0.03, 0.35)
t = S[36] + 0.02; b2 = (S[39] - S[36]) / 8.4; play(mbox, LOVE, t, b2, 0.07, up=2); play(flute, LOVE, t, b2, 0.075, up=2); chord((45, 57, 61, 64), t, b2 * 2, 0.036, a=0.3); chord((42, 54, 57, 61), t + 2 * b2, b2 * 2, 0.036, a=0.3); chord((38, 50, 57, 62, 66), t + 4 * b2, b2 * 2, 0.04, a=0.3); chord((40, 52, 59, 64), t + 6 * b2, b2 * 1.6, 0.04, a=0.25, r=0.4)
for i in (36, 37, 38): on("sparkle", S[i] + 0.02, 0.22)


def flaps(i0, i1, off=0.0, g=0.5):
    """A stroke of the paper fan each time it passes the middle."""
    k = math_ceil((S[i0] + off) / 0.604)
    while k * 0.604 < S[i1] - 0.15: on("flap", k * 0.604, g, 0.42); k += 1


math_ceil = lambda x: int(np.ceil(x)); flaps(31, 39, 0.15)
# ---- 8. science
play(zither, [(0, 55, .5), (1, 62, .5), (1.5, 59, .5), (2, 64, .5), (3, 62, .5), (3.5, 59, .5), (4, 55, .5), (5, 57, .5), (6, 59, .5)], S[39] + 0.1, 0.42, 0.13, S[40], vib=0); on("whoosh", w(21, 3) - 0.3, 0.45, 0.3); on("pop", w(21, 7), 0.4)
for q in (0.35, 0.95, 1.5): on("clink", S[40] + q, 0.4)
on("clink", S[41] + 0.12, 0.7); on("cricket", S[42], 0.7, 0.35); on("tick", S[42] + 0.05, 0.8)
chord((43, 55, 59, 62, 67, 71), w(24) + 0.36, 0.75, 0.06, a=0.02, r=0.25); on("gliss", w(24) + 0.1, 0.45, 0.26); on("sparkle", w(24) + 0.5, 0.7); M.add(deong(0.5), w(24) + 0.36); M.add(deong(0.4), w(24) + 0.73); M.add(deok(0.3), w(24) + 0.92)
# ---- 9. just in case
on("whirr", S[44], 0.45, S[46] - S[44]); on("snore", S[44] + 0.1, 0.35, 1.5); chord((40, 47), S[44], 2.0, 0.02, a=0.6); on("creak", S[45] + 0.55, 0.35, 0.5); on("shing", S[45] + 1.0, 0.5); chord((40, 41, 47), S[45] + 0.6, 1.3, 0.035, a=0.5, r=0.2)
duel(S[46], S[48] + 0.3, 0.4); on("whirr", S[46], 0.55, S[48] - S[46]); M.add(deong(0.5), S[47]); on("whirr", S[48], 0.6, 0.42); on("click", S[48] + 0.42, 1.3); on("winddown", S[48] + 0.42, 0.9, 1.7); chord((43, 50, 59), S[48] + 1.1, 1.2, 0.022, a=0.8)
t = S[49] + 0.02; b3 = 0.44; play(mbox, LOVE, t, b3, 0.1); play(strings, [(q, n - 12, d) for q, n, d in LOVE[:8]], t, b3, 0.028, a=0.15); chord((43, 55, 59, 62), t, 2 * b3 * 2, 0.034, a=0.3); chord((36, 48, 55, 64), t + 4 * b3, 2 * b3, 0.036, a=0.3); chord((38, 50, 57, 62), t + 6 * b3, 2 * b3, 0.036, a=0.2, r=0.4); chord((31, 43, 55, 59, 62, 67), t + 8 * b3 - 0.44, 1.6, 0.05, a=0.12, r=0.9)
flaps(49, 51, 0.1, 0.5); on("sparkle", S[50] + 0.34, 0.5); M.gate(S[10] + 0.34, S[11]); M.gate(w(9, 3) - 0.06, S[15]); M.gate(S[5] + 0.72, S[5] + 1.7); M.gate(S[48] + 0.4, S[48] + 1.05)


def room(x, ms=(29, 37, 53, 71, 97), g=(0.22, 0.18, 0.14, 0.1, 0.07)):
    """A little air around the instruments."""
    y = x.copy()
    for m, a in zip(ms, g): n = int(m * SR / 1000); y[n:] += a * x[:-n]
    return y


def save(name, x):
    os.makedirs(os.path.join(HERE, "build"), exist_ok=True); o = wave.open(os.path.join(HERE, "build", name), "wb"); o.setnchannels(1); o.setsampwidth(2); o.setframerate(SR); o.writeframes((np.clip(x, -1, 1) * 32767).astype(np.int16).tobytes()); o.close()


m = room(M.out()); f = F.out(); print("music peak", round(float(np.abs(m).max()), 2), "fx peak", round(float(np.abs(f).max()), 2)); save("music.wav", 0.8 * norm(np.tanh(m * 1.1))); save("fx.wav", np.tanh(f * 0.8))
