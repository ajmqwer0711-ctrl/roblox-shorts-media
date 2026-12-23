"""Music and sound effects of story 012, placed on the shots and words of plan.json.  Writes build/music.wav and build/fx.wav.
The idea: the two notes of the door chime (E, C) are the first two notes of the goblin's walking tune.  We hear the tune all through the story, in funny, sad and slow
versions, before the boy finds the doorbell and presses it."""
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


# ding, dong, | who is there at | nine ... o'- clock | again
TUNE = [(0, 76, 1), (1, 72, 1), (2, 74, .5), (2.5, 76, .5), (3, 79, 1), (4, 81, 1.5), (5.5, 79, .5), (6, 76, .5), (6.5, 74, .5), (7, 72, 1)]
SAD = [(0, 72, 1), (1, 69, 1), (2, 71, .5), (2.5, 72, .5), (3, 76, 1), (4, 77, 1.5), (5.5, 76, .5), (6, 72, .5), (6.5, 71, .5), (7, 69, 1.6)]
BASS = (48, 43, 48, 43, 41, 48, 43, 48)


def coin(t, n, g=1.0): F.add(mbox(n, 0.9, 0.2), t, g); on("clink", t, 0.75 * g)
def coins(ts, g=1.0): [coin(t, n, g) for t, n in zip(ts, (84, 88, 91))]


def walk(t0, t1, beat=0.4, v=0.13, up=0, tune=TUNE, inst=zither, bass=BASS, i0=0, drum=True):
    """The goblin's lumbering walk: plucked tune over a low guitar."""
    n = 0
    while t0 + n * 8 * beat < t1: play(inst, tune, t0 + n * 8 * beat, beat, v, t1, up, **({"vib": 0} if inst is zither else {})); n += 1
    b = 0
    while t0 + b * beat < t1 - 0.05:
        q = t0 + b * beat; M.add(twang(bass[b % 8] + up, beat * 1.1, 0.24), q)
        if drum: M.add(deong(0.3), q) if b % 2 == 0 else M.add(deok(0.16), q)
        b += 1


# ---- 1. the deal: it starts with the first coin
coins([0.29, 0.79, w(0, 4) + 0.19], 0.9); walk(0.0, S[1] - 0.05, 0.415, 0.12)
on("whoosh", S[1] + 0.2, 0.35, 0.35); on("cricket", S[1] + 0.35, 0.7, 0.8); M.add(zither(52, 1.0, 0.16, 1.0, -0.06), S[1] + 0.05); M.add(zither(51, 1.0, 0.16, 1.0, -0.06), S[1] + 0.62)
b = 0.5 * (S[4] - S[3]); walk(S[2], S[6] - 0.02, b, 0.14)
for i in (2, 3, 4, 5): M.add(deong(0.45), S[i]); coin(S[i] + 0.03, 84 + (i - 2) * 2, 0.45)
on("rain", S[2], 1.1, S[3] - S[2]); on("wind", S[3] - 0.1, 0.5, S[4] - S[3] + 0.2); on("shimmer", S[4], 0.35, 0.5); on("sparkle", S[5] + 0.05, 0.6)
chord((48, 55, 60, 64), S[6] + 0.05, 1.7, 0.03, a=0.3, r=0.5); coins([w(3, 3) + 0.55, w(3, 3) + 0.62, w(3, 3) + 0.7], 0.35)
# ---- 2. huge, and very forgetful
hit = w(4, 4) + 0.12; walk(S[7], S[8] + 0.02, 0.42, 0.12, -5, drum=False); on("creak", S[7] + 0.35, 0.4, 0.8); on("crash", hit, 0.75); on("thump", hit, 0.9); on("knock", hit + 0.28, 0.5); on("knock", hit + 0.42, 0.4); on("clink", hit + 0.5, 0.5); M.gate(hit + 0.02, S[8])
tn = w(4, 7); on("heavy", S[8], 0.6, tn - S[8] + 0.12); on("squeak", tn + 0.02, 0.4, 0.22); on("whoosh", tn + 0.05, 0.4, 0.3); on("heavy", tn + 0.32, 0.55, S[9] - tn - 0.35); play(zither, [(0, 60, .5), (.5, 59, .5), (1, 58, .5), (1.5, 57, 1)], S[8] + 0.04, 0.36, 0.13, vib=0)
bb = (S[11] - S[9]) / 4; walk(S[9], S[11] - 0.02, bb, 0.13, i0=0); coins([S[9] + 0.2, S[9] + 0.3, S[9] + 0.4], 0.8); on("creak", S[10] + 0.12, 0.35, 0.45); on("thump", S[10] + 0.6, 0.8); on("knock", S[10] + 0.6, 0.6)
tw = w(5, 9); play(mbox, [(0, 79, 1), (1, 76, 1), (2, 72, 2)], S[11] + 0.03, 0.3, 0.07); on("scratch", tw - 0.1, 0.9, 0.16); chord((47, 48, 54, 59, 60), tw, 0.6, 0.05, a=0.02, r=0.2); on("cluck", tw + 0.02, 0.9); on("thump", tw, 0.5)
play(zither, [(i * .5, n, .5) for i, n in enumerate((64, 67, 63, 67, 62, 67, 61, 65))], S[12] + 0.02, 0.26, 0.12, S[13], vib=0); on("leaves", S[12] + 0.05, 0.45, 0.9)
for k in range(4): on("tick", S[13] + 0.1 + 0.32 * k, 0.8)
on("click", w(6, 3), 1.0); [(on("knock", w(6, 4) + 0.34 + 0.24 * k, 1.1), on("thump", w(6, 4) + 0.34 + 0.24 * k, 0.35)) for k in range(3)]
for k in range(13): on("scratch", S[14] + 0.02 + 0.17 * k, 0.16, 0.1)
play(twang, [(0, 48, 1), (1, 43, 1), (2, 48, 1), (3, 43, 1), (4, 41, 1), (5, 43, 1)], S[14] + 0.02, 0.38, 0.17, S[15]); coins([w(7, 2) + 0.16, w(7, 2) + 0.25, w(7, 2) + 0.34], 0.8)
# ---- 3. but I wanted a bike
play(mbox, SAD, S[15] + 0.06, 0.44, 0.075, S[18] - 0.05); play(twang, [(0, 45, 2), (2, 40, 2), (4, 41, 2), (6, 40, 2)], S[15] + 0.06, 0.44, 0.15, S[18] - 0.1); chord((45, 52), S[15], 3.2, 0.02, a=0.6)
coins([S[16] + 0.42, S[16] + 0.47, S[16] + 0.52], 0.35); q = w(8, 14); on("clink", q, 1.2); coin(q, 91, 0.9); on("ring", q + 0.12, 0.35)
on("whoosh", S[18], 0.25, 0.25); on("flap", S[18] + 0.3, 0.45, 0.3); on("flap", S[18] + 0.62, 0.4, 0.3); on("flap", S[18] + 0.94, 0.35, 0.3); M.add(zither(57, 1.2, 0.2, 1.0, -0.08), w(9, 5) - 0.02); M.add(zither(52, 1.4, 0.2, 1.0, -0.1), w(9, 5) + 0.4)
# ---- 4. everything he owns
on("boing", S[19] + 0.05, 0.5); on("bok", S[19] + 0.55, 0.7); on("bok", S[19] + 1.0, 0.6); on("cluck", w(10, 4) + 0.36, 1.0); chord((43, 50, 55), S[19] + 0.3, 1.7, 0.022, a=0.4)
bt = (S[23] - S[20]) / 8; walk(S[20], S[23] + 0.02, bt, 0.15, 2); on("thump", S[20] + 0.02, 0.7); on("sparkle", S[20] + 0.2, 0.4); on("whoosh", S[21], 0.4, 0.3); on("thump", S[21] + 0.34, 1.0); on("bok", S[21] + 0.45, 0.6); on("whoosh", S[22], 0.4, 0.3); on("thump", S[22] + 0.34, 1.1); on("cluck", S[22] + 0.42, 0.5)
k = w(11, 13) - 0.1; walk(S[23], k - 0.06, bt, 0.15, 2); M.gate(k - 0.05, k + 0.02); on("creak", k - 0.05, 0.6, 0.3); on("thump", k + 0.24, 1.3); on("crash", k + 0.24, 0.35); on("knock", k + 0.26, 0.8)
on("cricket", S[24] + 0.05, 0.9, S[25] - S[24]); on("bok", S[24] + 1.12, 0.6); on("wind", S[25], 0.9, S[26] - S[25]); play(flute, [(0, 67, 2.2), (2.4, 63, 2.2)], S[25] + 0.1, 0.35, 0.05); on("tick", S[25] + 0.62, 0.8)
play(mbox, TUNE, S[26] + 0.03, 0.34, 0.075, w(14, 9) - 0.1); play(zither, [(i, n, 1) for i, n in enumerate((48, 55, 52, 55, 53, 57, 55, 59))], S[26] + 0.03, 0.34, 0.09, w(14, 9) - 0.1, vib=0); on("bok", w(14, 9) + 0.02, 0.9); on("boing", w(14, 9) + 0.08, 0.35); play(zither, [(0, 60, .5), (1, 48, 1)], w(14, 11), 0.36, 0.17, vib=0)
# ---- 5. his club
play(strings, [(q_, n - 12, d) for q_, n, d in SAD], S[28] + 0.05, 0.55, 0.036, S[31] - 0.1, a=0.12); play(flute, SAD, S[28] + 0.05, 0.55, 0.06, S[31] - 0.1); chord((45, 52), S[28], 2.2, 0.026, a=0.4); chord((41, 53, 57), S[28] + 2.25, 2.0, 0.026, a=0.4)
on("thump", S[28] + 0.3, 0.6); [on("creak", S[29] + 0.3 + 0.55 * i, 0.4, 0.4) for i in range(3)]; on("pop", w(15, 11) + 0.13, 0.8); on("thump", w(15, 11) + 0.28, 0.5); on("heavy", S[30], 0.35, 0.9); on("wind", S[30], 0.4, S[31] - S[30])
# ---- 6. nine, ten, eleven
for i in (31, 33, 34): [on("tick", S[i] + 0.12 + 0.5 * k, 0.9) for k in range(int((S[i + 1] - S[i]) / 0.5))]
play(zither, [(0, 60, 1), (1, 64, 1)], S[31] + 0.05, 0.3, 0.09, vib=0); on("click", w(16, 3), 1.0); on("wind", S[32], 0.35, S[33] - S[32]); [on("tick", S[32] + 0.12 + 0.5 * k, 0.7) for k in range(2)]
on("toll", w(17) - 0.1, 0.9); on("toll", w(18) - 0.1, 0.9); chord((45, 48), S[33], 1.0, 0.026, a=0.3); chord((44, 48), S[34], 1.3, 0.03, a=0.3)
on("whoosh", S[35] + 0.1, 0.35, 0.4); on("creak", S[35] + 0.25, 0.4, 0.3)
def climb(t0, t1, beat):
    i = 0
    while t0 + i * beat < t1: M.add(zither((45, 52, 57, 52)[i % 4], 0.6, 0.12, 0), t0 + i * beat); M.add(deong(0.26 if i % 2 == 0 else 0.13), t0 + i * beat); i += 1
climb(S[35] + 0.02, S[37] - 0.05, 0.25); play(flute, SAD, S[36] + 0.02, 0.27, 0.12, S[37]); play(strings, [(q_, n - 12, d) for q_, n, d in SAD], S[36] + 0.02, 0.27, 0.05, S[37], a=0.08); chord((45, 57, 60, 64), S[36], 1.6, 0.036, a=0.25)
on("wind", S[37], 0.8, S[41] - S[37]); on("creak", S[37] + 0.35, 0.5, 0.5); on("creak", S[37] + 1.0, 0.4, 0.4); on("bok", S[37] + 0.9, 0.4)
M.add(zither(57, 1.6, 0.2, 1.0, -0.04), w(20, 3)); M.add(zither(53, 1.6, 0.2, 1.0, -0.04), w(20, 5)); M.add(zither(52, 1.8, 0.2, 1.0, -0.04), w(20, 7)); on("bok", S[40] + 0.1, 0.3)
M.add(mbox(76, 2.4, 0.09), w(21, 2)); M.add(mbox(72, 2.6, 0.09), w(21, 2) + 0.42); on("creak", S[41] + 0.15, 0.25, 0.6); on("tick", w(22, 4), 0.6); on("wind", S[41], 0.3, S[43] - S[41])
chord((41, 53, 57, 60), S[42] + 0.02, 1.5, 0.036, a=0.35); M.add(mbox(72, 2.0, 0.08), w(23, 1) + 0.35); M.add(mbox(69, 2.2, 0.08), w(23, 1) + 0.77)
ring = w(24, 2) + 0.02; on("click", ring - 0.02, 0.5); F.add(fx("dingdong"), ring, 1.25); M.gate(S[43] - 0.04, S[43] + 0.02)
# ---- 7. for me?
on("squeak", S[44] + 0.3, 0.3, 0.16); on("pop", S[44] + 0.34, 0.5); chord((55, 60, 64), S[44] + 0.3, 1.2, 0.022, a=0.5); M.add(mbox(76, 1.8, 0.05), S[44] + 0.9)
slow = 0.62; play(mbox, SAD, S[45] + 0.1, slow, 0.05, S[48] + 0.8); chord((53, 57, 60), S[45], 1.7, 0.024, a=0.5); chord((45, 52, 57), S[46], 2.4, 0.028, a=0.5); chord((41, 53, 57), S[47], 2.0, 0.028, a=0.5); chord((43, 50, 55, 59), S[48], 1.9, 0.028, a=0.5)
on("wind", S[45], 0.16, S[49] - S[45])
# ---- 8. without a reason: the whole tune
big = S[50] + 1.0; play(mbox, TUNE[:3], S[49] + 0.15, 0.5, 0.075); bt = (S[53] - big) / 14.0; TW = TUNE + [(8, 76, 1), (9, 72, 1), (10, 74, .5), (10.5, 76, .5), (11, 79, 1), (12, 84, 1), (13, 83, 1)]
play(strings, [(q_, n - 12, d) for q_, n, d in TW], big, bt, 0.05, a=0.12); play(flute, TW, big, bt, 0.1); play(mbox, TW, big, bt, 0.06, up=12)
for i, c in enumerate(((48, 55, 60, 64), (45, 52, 57, 60), (41, 53, 57, 60), (43, 50, 55, 59), (48, 55, 60, 64), (45, 52, 57, 60), (43, 50, 55, 62))): chord(c, big + 2 * i * bt, 2 * bt, 0.03, a=0.2, r=0.4)
on("thump", S[50] + 1.05, 0.5); b0 = 0
while S[51] + b0 * bt < S[53] - 0.05: M.add(deong(0.42), S[51] + b0 * bt); M.add(deok(0.18), S[51] + (b0 + 0.5) * bt); M.add(twang(BASS[b0 % 8], bt, 0.2), S[51] + b0 * bt); b0 += 1
on("heavy", S[51], 0.5, S[52] - S[51]); on("steps", S[52], 0.5, S[53] - S[52]); on("bok", S[52] + 0.12, 0.6); on("cluck", w(30, 6) + 0.05, 0.8)
walk(S[53], S[55] - 0.02, (S[55] - S[53]) / 8, 0.16, 5); on("ring", S[53] + 0.05, 0.8); on("ring", S[54] + 0.45, 0.6); on("cluck", S[54] + 1.0, 0.4); on("whoosh", S[53], 0.2, 1.2); on("whoosh", S[54], 0.25, 1.4); play(flute, [(q_, n + 5, d) for q_, n, d in TUNE], S[53], (S[55] - S[53]) / 8, 0.09, S[55])
play(zither, [(0, 60, 1), (1, 55, 1), (2, 57, 1), (3, 52, 1), (4, 53, 1), (5, 55, 1)], S[55] + 0.05, 0.36, 0.13, S[56], vib=0); t1 = w(32, 3); coins([t1 + 0.17, t1 + 0.39, t1 + 0.61], 0.9)
# ---- 9. nine o'clock, his door
F.add(fx("dingdong"), S[56] + 0.12, 1.1); on("whoosh", S[56] + 0.22, 0.4, 0.25); on("thump", S[56] + 0.54, 1.0); on("bok", S[56] + 0.4, 0.7); on("creak", S[57] + 0.02, 0.45, 0.4)
play(mbox, TUNE[2:], S[57] + 0.05 - 2 * 0.42, 0.42, 0.09); chord((41, 53, 57, 60), S[57] + 0.05, 1.1, 0.03, a=0.3); chord((43, 50, 55, 59), S[57] + 1.15, 1.0, 0.032, a=0.2); t = S[58]; chord((48, 55, 60, 64, 67), t, 1.3, 0.042, a=0.1, r=0.4); M.add(twang(48, 1.4, 0.26), t); on("shing", t + 0.3, 0.25); coins([t + 0.5, t + 0.56, t + 0.63], 0.35)


def room(x, ms=(29, 37, 53, 71, 97), g=(0.22, 0.18, 0.14, 0.1, 0.07)):
    """A little air around the instruments."""
    y = x.copy()
    for m, a in zip(ms, g): n = int(m * SR / 1000); y[n:] += a * x[:-n]
    return y


def save(name, x):
    os.makedirs(os.path.join(HERE, "build"), exist_ok=True); o = wave.open(os.path.join(HERE, "build", name), "wb"); o.setnchannels(1); o.setsampwidth(2); o.setframerate(SR); o.writeframes((np.clip(x, -1, 1) * 32767).astype(np.int16).tobytes()); o.close()


m = room(M.out()); f = F.out(); print("music peak", round(float(np.abs(m).max()), 2), "fx peak", round(float(np.abs(f).max()), 2)); save("music.wav", 0.8 * norm(np.tanh(m * 1.1))); save("fx.wav", np.tanh(f * 0.8))
