"""Music and sound effects of story 015, placed on the shots and words of plan.json.  Writes build/music.wav and build/fx.wav.
The idea: "Nine. Eight. Seven." are three notes (A, G, E).  The tiger comes closer on them low and slow; later the boy comes closer on the same three notes,
high and warm.  The last "...Nine." is the first note again, and the video starts over."""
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


def purr(d):
    """A very big cat: 24 soft pulses a second, louder while he breathes out."""
    t = T(d); x = rng.normal(size=len(t)); y = norm(smoothn(x, 60)) * 0.5 + 0.5 * np.sin(2 * np.pi * 74 * t); p = np.clip(np.sin(2 * np.pi * 24 * t), 0, 1) ** 1.5; b = 0.55 + 0.45 * np.sin(2 * np.pi * t / 1.5 - 1.2)
    return 0.5 * y * p * b * np.clip(t * 5, 0, 1) * np.clip((d - t) * 5, 0, 1)


def clang(g=1.0, f=1.0, d=0.9):
    """A brass pot is knocked."""
    t = T(d); return g * 0.2 * sum(a * np.sin(2 * np.pi * h * f * t) * np.exp(-t * q) for h, a, q in ((410, 1, 6), (1030, .8, 8), (1475, .6, 9), (2210, .45, 12), (3390, .3, 16)))


def rolls(t0, n=10):
    """The pot falls, bounces and comes to rest."""
    q = 0.0
    for i, (gap, g) in enumerate(((0.0, 1.0), (0.3, .7), (0.2, .5), (0.13, .4), (0.09, .3), (0.07, .24), (0.055, .2), (0.045, .16), (0.04, .12), (0.035, .1))[:n]): q += gap; F.add(clang(g, 1.0 + 0.03 * (i % 2), 0.7), t0 + q)


def slide(t, d, g=1.0):
    """A paper door runs in its groove."""
    u = T(d); x = rng.normal(size=len(u)); y = norm(smoothn(x, 12) - smoothn(x, 90)) * (0.7 + 0.3 * np.sin(2 * np.pi * 31 * u)) * np.sin(np.pi * np.clip(u / d, 0, 1)) ** 0.5; F.add(0.22 * y, t, g); on("knock", t + d, 0.45 * g)


def paws(t, g=1.0): on("thump", t, 0.8 * g); on("heavy", t, 0.5 * g, 0.4)


# the sneaking tune (A minor, five notes) and the same tune when the night is kind (C major, five notes)
SNEAK = [(0, 69, .5), (.5, 72, .5), (1, 74, 1), (2, 76, .5), (2.5, 74, .5), (3, 72, 1), (4, 69, .5), (4.5, 67, .5), (5, 64, 1), (6, 67, 1), (7, 69, 1)]
KIND = [(0, 72, .5), (.5, 74, .5), (1, 76, 1), (2, 79, .5), (2.5, 76, .5), (3, 74, 1), (4, 72, .5), (4.5, 69, .5), (5, 67, 1), (6, 69, 1), (7, 72, 1)]
LOW, OPEN = (45, 52, 45, 52, 41, 48, 43, 50), (48, 55, 45, 52, 41, 48, 43, 55)


def walk(t0, t1, beat=0.4, v=0.13, up=0, tune=SNEAK, bass=LOW, inst=zither, drum=True):
    n = 0
    while t0 + n * 8 * beat < t1: play(inst, tune, t0 + n * 8 * beat, beat, v, t1, up, **({"vib": 0} if inst is zither else {})); n += 1
    b = 0
    while t0 + b * beat < t1 - 0.05:
        q = t0 + b * beat; M.add(twang(bass[b % 8], beat * 1.1, 0.22), q)
        if drum: M.add(deong(0.32), q) if b % 2 == 0 else M.add(deok(0.17), q)
        b += 1


# ---- 1. a tiger behind her back
on("cricket", 0.0, 0.8, 1.0); on("growl", 0.1, 0.55, 1.0); walk(0.0, S[1] - 0.1, 0.36, 0.13, -12); chord((33, 45, 52), 0.0, 2.2, 0.03, a=0.05); paws(0.72, 0.7); paws(1.22, 0.8); on("growl", w(0, 5) - 0.12, 0.6, 0.9); M.add(deong(0.7), w(0, 5) - 0.02)
F.add(clang(0.35, 1.25), S[1] + 0.12); play(zither, [(0, 69, .5), (.5, 67, .5), (1, 64, 1)], S[1] + 0.08, 0.36, 0.16, vib=0); on("wind", S[1], 0.35, S[4] - S[1])
for i in range(5): on("scratch", S[2] + 0.04 + 0.12 * i, 0.4, 0.1)
play(zither, [(0, 64, .5), (.5, 67, .5), (1, 69, .5), (1.5, 72, .5)], S[2] + 0.05, 0.4, 0.15, vib=0); m8 = w(2, 9); on("flap", S[3], 0.7, 0.3); [on("scratch", S[3] + 0.06 + 0.12 * i, 0.4, 0.1) for i in range(4)]; on("munch", m8 + 0.02, 1.0); on("gulp", m8 + 0.32, 0.9); chord((44, 50, 56), m8 - 0.05, 0.5, 0.05, a=0.01, r=0.15); on("boing", m8 + 0.05, 0.4)
# ---- 2. spring, and his three rules
play(flute, KIND, S[4] + 0.02, 0.3, 0.14, S[5]); play(mbox, KIND, S[4] + 0.02, 0.3, 0.06, S[5], 12); chord((48, 55, 60, 64), S[4], 1.3, 0.036, a=0.08); on("creak", S[4] + 0.02, 0.35, 0.4)
walk(S[5], S[8] - 0.02, 0.36, 0.13, 0); on("flap", S[5] + 0.02, 0.9, 0.3); [on("knock", w(3, k) + 0.02, 0.7) for k in (8, 9, 10)]
q6, q7 = w(4, 3) - 0.13, S[7] + 0.31; on("whoosh", q6 - 0.12, 0.35, 0.16); on("bok", q6, 1.0); on("pop", q6 + 0.03, 0.8); on("whoosh", q7 - 0.16, 0.3, 0.16); on("pop", q7, 0.9); on("squeak", q7 + 0.03, 0.3, 0.16)
[on("scratch", S[8] + 0.05 + 0.16 * i, 0.75, 0.16) for i in range(9)]; play(twang, [(0, 45, 1), (1, 40, 1), (2, 45, 1), (3, 40, 1)], S[8] + 0.02, 0.42, 0.2, S[9])
play(mbox, [(0, 72, .5), (.5, 76, .5), (1, 79, 1)], S[9] + 0.05, 0.36, 0.1); chord((48, 55, 64), S[9], 0.9, 0.026, a=0.1)
sq = w(5, 9) - 0.1; chord((38, 44, 45), S[10] + 0.02, 1.8, 0.05, a=0.5, r=0.3); on("rise", S[10] + 0.1, 0.35, 1.2); [on("tick", S[10] + 0.1 + 0.3 * i, 0.6) for i in range(5)]; on("bok", sq + 0.3, 1.0); M.add(deong(0.8), sq + 0.02)
# ---- 3. dinner at his door
on("cricket", S[11], 0.7, S[13] - S[11]); play(zither, [(0, 57, 1), (1, 60, 1), (2, 64, 1), (3, 62, 1), (4, 57, 1)], S[11] + 0.05, 0.42, 0.13, S[12], vib=0); c11 = S[11] + 0.6; on("clink", c11, 0.9); on("knock", c11 + 0.02, 0.4); on("steps", c11 + 0.3, 0.35, 0.8)
slide(S[12] + 0.2, 0.3, 0.5); play(zither, [(0, 57, .5), (.5, 56, .5), (1, 55, .5), (1.5, 54, 1.5)], S[12] + 0.1, 0.4, 0.13, S[13], bend=-0.04); on("munch", S[12] + 0.95, 0.0)
walk(S[13], S[15] - 0.03, 0.3, 0.14, 3); on("clink", S[13] + 0.1, 0.7); on("cluck", S[13] + 0.35, 0.8); [on("munch", S[13] + 0.7 + 0.24 * i, 0.55) for i in range(2)]
for i, q in enumerate((0.0, 0.28, 0.58, 0.88)): on("bok", S[14] + 0.03 + q, 0.7 + 0.1 * i); on("clink", S[14] + 0.06 + q, 0.55); on("munch", S[14] + 0.14 + q, 0.5)
on("rise", S[14], 0.5, S[15] - S[14]); on("thump", S[15] + 0.12, 1.4); M.add(deong(0.6), S[15] + 0.12); chord((36, 43, 48), S[15] + 0.12, 0.66, 0.034, a=0.02, r=0.2); y = fx("cluck"); F.add(np.interp(np.arange(0, len(y), 0.62), np.arange(len(y)), y), S[15] + 0.2, 1.1)
# ---- 4. up the mountain
walk(S[16], S[18] - 0.02, 0.4, 0.12, 0, drum=True); on("cricket", S[16], 0.6, S[18] - S[16]); on("steps", S[16] + 0.1, 0.5, 1.5); F.add(clang(0.0), S[16]); on("clink", S[16] + 0.5, 0.35); on("steps", S[17], 0.5, 1.5); on("leaves", S[17] + 0.1, 0.7, 1.2); on("bok", S[17] + 0.75, 0.5)
on("wind", S[18], 0.55, S[23] - S[18]); pd = w(9, 3) - 0.02; on("clink", pd, 0.7); on("thump", pd, 0.4); M.add(zither(57, 1.4, 0.16, 0.3), pd)
for i in range(10): on("tick", S[19] + 0.05 + 0.142 * i, 0.85); M.add(zither((57, 55, 52, 50, 48, 50, 52, 50, 48, 45)[i], 0.4, 0.11, 0), S[19] + 0.05 + 0.142 * i)
on("flap", S[20] + 0.25, 0.8, 0.35); on("thump", S[20] + 0.4, 0.35); M.add(twang(45, 1.2, 0.2), S[20] + 0.4); on("cricket", S[20], 0.6, S[21] - S[20] + 1.0)
gl = w(10, 5) - 0.08; chord((33, 45), S[21], 2.4, 0.035, a=0.8); on("shimmer", gl, 0.4, 0.5); on("growl", gl + 0.1, 0.7, 0.75); chord((44, 51), gl, 0.8, 0.05, a=0.05, r=0.2); M.add(zither(56, 0.9, 0.18, 0.8, -0.06), gl)
paws(S[22] + 0.3, 1.5); M.add(deong(1.1), S[22] + 0.3); on("clink", S[22] + 0.34, 0.9); on("clink", S[22] + 0.49, 0.5); [on("knock", S[22] + 0.4 + 0.09 * i, 0.3) for i in range(4)]
he = w(11, 1); chord((33, 40, 45, 52, 57), S[23], 1.35, 0.065, a=0.02, r=0.3); M.add(deong(1.0), S[23]); on("growl", S[23] + 0.05, 1.0, 1.1); paws(S[23] + 0.42, 0.8); M.add(mbox(81, 1.2, 0.07), he + 0.35)
# ---- 5. every night, one step closer: A, G, E, low
b = (S[25] - S[24]) / 5
for i in range(5): M.add(twang((45, 52, 45, 52, 45)[i], 0.4, 0.2), S[24] + i * b); M.add(deong(0.3), S[24] + i * b); on("tick", S[24] + i * b, 0.6); on("whoosh", S[24] + i * b, 0.16, 0.2)
play(zither, [(0, 57, 1), (1, 60, 1), (2, 62, 1), (3, 60, 1), (4, 59, 1)], S[24], b, 0.12, S[25], vib=0); paws(w(12, 4) + 0.1, 0.6)
for k, n, i in ((5, 57, 25), (6, 55, 26), (7, 52, 27)):
    t = w(12, k); M.add(twang(n - 12, 0.7, 0.26), t); M.add(zither(n, 0.8, 0.17, 0.3), t); M.add(deong(0.5), t); paws(S[i] + 0.03, 0.55)
on("whoosh", S[27] + 0.02, 0.35, 0.2); on("flap", S[27] + 0.1, 0.5, 0.25); on("bok", S[26] + 0.35, 0.0)
play(mbox, [(0, 69, 1), (1, 67, 1), (2, 64, 1), (3, 67, .5), (3.5, 64, .5), (4, 60, 2)], S[28] + 0.05, 0.42, 0.085); on("cricket", S[28], 0.5, S[29] - S[28]); F.add(clang(0.5, 1.2), w(13, 5) + 0.02); F.add(clang(0.35, 1.5, 0.5), w(13, 8) + 0.05); on("bok", w(13, 8) + 0.35, 0.7)
for k, n, i in ((0, 57, 29), (1, 55, 30), (2, 52, 31)):
    t = w(14, k); M.add(twang(n - 12, 0.9, 0.22), t); chord((n - 12, n), t + 0.05, 0.8, 0.026, a=0.12, r=0.25); M.add(deong(0.42), t); paws(S[i] + 0.02, 0.5)
F.add(purr(0.9), S[31] - 0.05, 0.6)
# ---- 6. one whisker
F.add(purr(S[35] - S[32] + 0.15), S[32] + 0.05, 0.9); hd = w(15, 3) + 0.14; on("thump", hd, 0.6); on("flap", hd + 0.02, 0.4, 0.25); chord((45, 52, 60), S[32] + 0.1, 2.2, 0.028, a=0.5); play(mbox, [(0, 81, 1), (1, 79, 1), (2, 76, 2)], S[32] + 0.7, 0.46, 0.06)
sc = w(16, 5) - 0.05; chord((44, 50, 53), S[33], S[35] - S[33] + 0.25, 0.04, a=1.0, r=0.1); on("shing", sc, 0.75); on("snip", sc + 0.45, 0.6); on("rise", S[33] + 0.1, 0.45, S[35] - S[33] + 0.1); [M.add(deong(0.4 + 0.05 * i), S[33] + 0.05 + 0.36 * i) for i in range(6)]
F.add(clang(0.45, 1.6, 0.5), S[34] + 0.1); [on("squeak", S[34] + 0.16 + 0.1 * i, 0.22, 0.08) for i in range(3)]
sn = S[35] + 0.28; on("snip", sn, 1.3); M.gate(sn - 0.02, sn + 0.42); on("pop", sn + 0.14, 0.75); M.add(mbox(88, 1.0, 0.07), sn + 0.16)
chord((41, 53, 57, 60, 64), S[36] + 0.02, 1.5, 0.045, a=0.12, r=0.4); play(mbox, [(0, 72, .5), (.5, 76, .5), (1, 79, .5), (1.5, 84, 2)], S[36] + 0.05, 0.3, 0.1); on("shimmer", S[36] + 0.05, 0.4, 0.9); F.add(purr(1.3), S[36] + 0.05, 0.5)
# ---- 7. to the healer
b = 0.22; walk(S[37], S[38] - 0.02, b, 0.15, 5); on("steps", S[37], 0.9, 1.5); on("leaves", S[37], 0.6, 1.3); on("whoosh", S[37] + 0.1, 0.35, 0.6)
F.add(clang(0.7, 1.1), S[38] + 0.31); on("knock", S[38] + 0.31, 0.6); on("cricket", S[38], 0.6, S[39] - S[38]); play(zither, [(0, 57, 1), (1, 55, 1), (2, 57, 1)], S[38] + 0.3, 0.42, 0.11, S[39], vib=0)
on("fire", S[39], 0.7, S[42] - S[39]); on("creak", S[39] + 0.02, 0.4, 0.25); on("thump", S[39] + 0.02, 0.6); play(flute, [(0, 72, .5), (.5, 76, .5), (1, 79, 1), (2, 84, 1.5)], S[39] + 0.05, 0.17, 0.14); chord((48, 55, 60, 64), S[39] + 0.4, 1.7, 0.035, a=0.1)
play(zither, [(0, 60, .5), (.5, 64, .5), (1, 67, .5), (1.5, 72, .5), (2, 67, .5), (2.5, 64, .5)], S[40], 0.4, 0.09, S[41], vib=0); on("shimmer", w(19, 4) + 0.1, 0.3, 0.4)
lv = w(19, 12); chord((41, 53, 57, 60), S[41], lv - S[41] + 0.1, 0.03, a=0.2, r=0.2); chord((45, 52, 57, 60), lv, 1.2, 0.036, a=0.1, r=0.4); play(flute, [(0, 76, 1), (1, 72, 1), (2, 69, 2)], lv + 0.02, 0.36, 0.09)
M.gate(S[42] - 0.03, w(20, 1) - 0.05); on("bok", S[42] + 0.05, 0.6); play(mbox, KIND, S[43] + 0.02, 0.24, 0.1); play(zither, [(i * .5, n, .5) for i, n in enumerate((48, 55, 60, 55, 48, 55, 60, 55, 53, 57, 60, 57))], S[43] + 0.02, 0.24, 0.12, S[44], vib=0); F.add(purr(1.45), S[43] + 0.03, 1.0); on("clink", S[43] + 0.35, 0.6); [on("pop", S[43] + 0.3 + 0.3 * i, 0.4) for i in range(4)]
on("fire", S[44], 0.7, S[46] - S[44]); play(zither, [(0, 57, 1), (1, 60, 1), (2, 64, 1), (3, 62, 1), (4, 60, 1), (5, 59, 1)], S[44] + 0.05, 0.42, 0.1, S[45], vib=0)
# ---- 8. the same three rules
slow = 0.62; chord((45, 52, 57), S[45], 1.8, 0.03, a=0.3); play(mbox, [(0, 81, 1), (1, 79, 1), (2, 76, 1)], S[45] + 0.12, 0.55, 0.075); on("cricket", S[46], 0.4, S[49] - S[46]); chord((41, 53, 57), S[46], 1.25, 0.032, a=0.3); M.add(mbox(77, 1.6, 0.06), S[46] + 0.3)
chord((43, 50, 55), S[47], 1.25, 0.034, a=0.3); M.add(mbox(79, 1.6, 0.06), S[47] + 0.15); [on("scratch", w(22, k) + 0.02, 0.3, 0.12) for k in (6, 10)]
chord((44, 52, 56, 59), S[48], 2.4, 0.045, a=0.8, r=0.2); play(strings, [(0, 69, 1), (1, 67, 1), (2, 64, 1.6)], S[48] + 0.1, 0.62, 0.05, a=0.1); on("rise", S[48] + 0.3, 0.3, 2.1); on("clink", w(22, 15) + 0.06, 0.6)
M.gate(S[49] - 0.06, S[50] - 0.04); on("wind", S[49], 0.3, S[51] - S[49]); M.add(mbox(69, 2.4, 0.1), S[49] + 0.62)
im = w(24, 0); chord((45, 52, 57, 60, 64), im - 0.05, 2.1, 0.055, a=0.15, r=0.5); M.add(twang(45, 1.8, 0.3), im - 0.02); M.add(deong(0.9), im - 0.02); play(mbox, [(0, 81, 1), (1, 79, 1), (2, 76, 2)], im + 0.1, 0.4, 0.09); rolls(S[50] + 1.83, 6)
# ---- 9. for my son
bu = w(25, 0); on("whoosh", bu, 0.8, 0.4); on("fire", S[51], 1.3, S[52] - S[51]); M.add(deong(0.8), bu + 0.04); chord((40, 47, 52, 56), bu, 0.85, 0.05, a=0.02, r=0.2)
ms = w(25, 4); chord((41, 53, 57, 60), S[52], 1.55, 0.045, a=0.2, r=0.3); play(flute, [(0, 76, 1), (1, 77, 1), (2, 81, 2)], ms - 0.3, 0.36, 0.12); on("fire", S[52], 0.25, 1.4)
on("fire", S[53], 0.7, S[55] - S[53]); chord((48, 55, 60, 64), S[53], 1.65, 0.034, a=0.3); chord((45, 52, 57, 60), S[54], 1.4, 0.034, a=0.25); chord((43, 50, 55, 59), S[54] + 1.4, 1.35, 0.034, a=0.25); play(flute, [(0, 79, 1.5), (1.5, 76, .5), (2, 74, 1), (3, 72, 1.5), (4.5, 74, .5), (5, 76, 1), (6, 74, 2)], S[53] + 0.1, 0.55, 0.075, S[55] - 0.1); play(mbox, [(0, 72, .5), (.5, 76, .5), (1, 79, 1)], S[54] + 1.7, 0.3, 0.06)
# ---- 10. he opens his door
op = w(27, 3) - 0.1; on("cricket", S[55], 0.6, S[55 + 1] - S[55]); slide(op, 0.45, 1.0); chord((41, 53, 57, 60), op + 0.05, 1.5, 0.04, a=0.3, r=0.4); play(mbox, [(0, 72, .5), (.5, 74, .5), (1, 76, 1)], op + 0.3, 0.36, 0.09)
on("clink", S[56] + 0.12, 0.5); on("gulp", S[56] + 0.62, 0.8); on("munch", S[56] + 0.5, 0.7); np_ = w(28, 2); M.gate(S[56], S[56] + 0.5); on("sparkle", S[57] - 0.27, 0.5)
walk(S[57], S[58] - 0.02, 0.25, 0.15, 0, KIND, OPEN); [on("munch", S[57] + 0.08 + 0.2 * i, 0.6) for i in range(5)]; [on("clink", S[57] + 0.14 + 0.22 * i, 0.4) for i in range(4)]; on("gulp", w(28, 7) + 0.25, 1.0)
b = (S[60] - S[58]) / 8; walk(S[58], S[60] - 0.02, b, 0.13, 0, KIND, OPEN); on("flap", S[58] + 0.3, 0.6, 0.3); [on("tick", w(29, 3) + 0.05 + 0.1 * i, 0.5) for i in range(8)]; on("cluck", S[59] + 1.2, 0.5); on("cricket", S[58], 0.4, S[61] - S[58])
M.add(zither(60, 1.2, 0.14, 0.2), S[60] + 0.1); up_ = w(30, 2); on("thump", up_ + 0.16, 0.5); on("thump", up_ + 0.62, 0.5); M.add(zither(64, 1.0, 0.14, 0.2), up_ + 0.1); M.add(zither(67, 1.2, 0.14, 0.2), up_ + 0.6)
# the same three notes: A, G, E, high and warm
for k, n, c, d in ((4, 81, (41, 53, 57, 60), 0.75), (5, 79, (48, 55, 60, 64), 0.7), (6, 76, (45, 52, 57, 60), 1.2)):
    t = w(30, k); M.add(mbox(n, 2.0, 0.12), t); M.add(mbox(n - 12, 2.0, 0.05), t); M.add(flute(n, d, 0.05), t); chord(c, t, d + 0.1, 0.026, a=0.12, r=0.3); M.add(deong(0.25), t); on("steps", t + 0.03, 0.25, 0.3)
on("boing", S[63] + 0.1, 0.0); on("squeak", S[62] + 0.25, 0.0, 0.2)
# ---- 11. the hug: the whole tune
th = S[64] + 0.62; on("steps", S[64], 1.0, 0.62); on("rise", S[64], 0.3, 0.62); on("thump", th, 0.9); on("flap", th, 0.7, 0.3); M.add(deong(0.9), th); b = (S[66] - th) / 7.4
play(strings, [(q, n - 12, d) for q, n, d in KIND], th, b, 0.06, S[66] - 0.05, a=0.08); play(flute, KIND, th, b, 0.13, S[66] - 0.05); play(mbox, KIND, th, b, 0.07, S[66] - 0.05, 12)
for i, c in enumerate(((48, 55, 60, 64), (41, 53, 57, 60), (45, 52, 57, 60), (43, 50, 55, 59))): chord(c, th + 2 * i * b, 2 * b, 0.036, a=0.1, r=0.3); M.add(twang((48, 41, 45, 43)[i], 1.6 * b, 0.22), th + 2 * i * b)
M.gate(S[66] - 0.05, S[66] + 0.05); on("growl", S[66] + 0.02, 0.35, 0.5); F.add(purr(0.7), S[66] + 0.05, 0.8); on("clink", S[66] + 0.12, 0.7); y = fx("bok"); F.add(np.interp(np.arange(0, len(y), 0.62), np.arange(len(y)), y), S[66] + 0.42, 1.0); M.add(mbox(76, 0.6, 0.08), S[66] + 0.1)
ts = w(32, 0); on("whoosh", S[67], 0.5, 0.2); on("thump", S[67] + 0.18, 1.0); M.add(deong(0.5), ts + 0.02); chord((45, 51, 57), ts, 0.6, 0.02, a=0.01, r=0.15); F.add(clang(0.3, 1.8, 0.4), S[67] + 0.2)
# ---- 12. ... nine
on("cricket", S[68], 0.7, END - S[68]); play(zither, [(0, 48, 1), (1, 55, 1), (2, 60, 1), (3, 55, 1), (4, 45, 1), (5, 52, 1)], S[68] + 0.05, 0.3, 0.1, vib=0); n9 = w(33, 0); st = n9 - 0.42; paws(st, 1.1); F.add(purr(1.2), S[68] + 0.2, 0.5); on("clink", st + 0.03, 0.5)
M.add(mbox(81, 2.2, 0.12), n9); M.add(twang(45, 1.6, 0.26), n9); chord((41, 53, 57, 60), n9 - 0.05, END - n9, 0.036, a=0.15, r=0.5); on("bok", n9 + 0.95, 0.7)


def room(x, ms=(29, 37, 53, 71, 97), g=(0.22, 0.18, 0.14, 0.1, 0.07)):
    """A little air around the instruments."""
    y = x.copy()
    for m, a in zip(ms, g): n = int(m * SR / 1000); y[n:] += a * x[:-n]
    return y


def save(name, x):
    os.makedirs(os.path.join(HERE, "build"), exist_ok=True); o = wave.open(os.path.join(HERE, "build", name), "wb"); o.setnchannels(1); o.setsampwidth(2); o.setframerate(SR); o.writeframes((np.clip(x, -1, 1) * 32767).astype(np.int16).tobytes()); o.close()


m = room(M.out()); f = F.out(); print("music peak", round(float(np.abs(m).max()), 2), "fx peak", round(float(np.abs(f).max()), 2)); save("music.wav", 0.8 * norm(np.tanh(m * 1.1))); save("fx.wav", np.tanh(f * 0.8))
