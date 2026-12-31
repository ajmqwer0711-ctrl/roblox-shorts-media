"""Music and sound effects of story 019, placed on the shots and words of plan.json.  Writes build/music.wav and build/fx.wav.
The idea: the goose walks to Walt's own waltz (the one he hums in 013), turned into a silly march for bassoon: whoever wears his sock carries his tune.
When Walt says "I'll find you" the waltz stops one note too early.  We only hear that last note when the boy is in his mother's arms."""
import json, os, sys, wave
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.join(HERE, "..", ".."))
from folk import *  # noqa: F401,F403

P = json.load(open(os.path.join(HERE, "plan.json"))); S = P["starts"] + [P["starts"][-1] + P["dur"][-1]]; END = S[-1]
w = lambda l, k=0: P["line"][l] + P["words"][l][k][0]
M, F = Track(END), Track(END)


def play(inst, notes, t0, beat, v, t1=1e9, up=0, **k):
    for b, n, d in notes:
        if t0 + b * beat < t1 - 0.02 and t0 + b * beat > -0.01: M.add(inst(n + up, max(0.12, d * beat), v, **k), t0 + b * beat)
def chord(ns, t0, d, v=0.04, **k): [M.add(strings(n, d, v, **k), t0) for n in ns]
def on(kind, t, g=1.0, d=None): F.add(fx(kind) if d is None else fx(kind, d), t, g)
def drum(t, g=0.6): M.add(deong(g), t)
def pizz(n, v=0.3, d=0.42): return zither(n, d, v, 0.0) * np.exp(-T(d) * 3.2)
def reed(n, d=0.22, v=0.1, n0=None):
    """Cheeky bassoon."""
    t = T(d); f = hz(n) if n0 is None else hz(n) + (hz(n0) - hz(n)) * np.exp(-t * 20); ph = osc(f * (1 + 0.006 * np.sin(2 * np.pi * 5.5 * t)), d); x = sum(np.sin(ph * k) * a for k, a in ((1, 0.7), (2, 0.55), (3, 0.8), (4, 0.35), (5, 0.4), (7, 0.2))); return v * x * np.clip(t / 0.014, 0, 1) * np.clip((d - t) / 0.05, 0, 1)
def honk(d=0.36, f0=300, g=0.75):
    """A goose, very sure of itself."""
    t = T(d); u = t / d; f = f0 * (0.8 + 0.46 * np.sin(np.pi * u ** 0.5) - 0.1 * u); x = voicebox(f, (1020 + 160 * np.sin(np.pi * u), 2050), d, 0.22, 0.12); return g * np.tanh(2.4 * x) * np.clip(t * 80, 0, 1) * np.clip((d - t) * 20, 0, 1) * (0.78 + 0.22 * np.sin(2 * np.pi * 43 * t))
def coo(t0, g=0.3):
    for a, d in ((0.0, 0.16), (0.2, 0.3)): t = T(d); u = t / d; F.add(g * np.sin(osc(410 + 70 * np.sin(np.pi * u) + 12 * np.sin(2 * np.pi * 24 * t), d)) * np.sin(np.pi * u) ** 0.7, t0 + a)
def sniff(t, g=0.4): u = T(0.09); x = rng.standard_normal(len(u)); F.add(g * norm(x - smoothn(x, 5)) * np.sin(np.pi * u / 0.09) ** 1.5, t)
def yelp(t, g=0.35): d = 0.16; u = T(d); F.add(g * voicebox(430 + 420 * u / d, (820, 1500), d, 0.5, 0.1) * np.sin(np.pi * u / d) ** 0.5, t)
def heart(t, g=1.0): u = T(0.2); x = np.sin(2 * np.pi * (66 * u - 70 * u * u)) * np.exp(-u * 21); F.add(g * x, t); F.add(0.7 * g * x, t + 0.14)
def crunchy(t, g=0.22): u = T(0.13); x = rng.standard_normal(len(u)); F.add(g * norm(smoothn(x, 5) - smoothn(x, 40)) * np.exp(-((u - 0.05) / 0.035) ** 2), t)  # a step in the snow


LULL = [(0, 67, 2), (2, 76, 1), (3, 74, 2), (5, 72, 1), (6, 69, 1), (7, 72, 1), (8, 76, 1), (9, 74, 3), (12, 67, 2), (14, 76, 1), (15, 77, 2), (17, 76, 1), (18, 74, 1), (19, 71, 1), (20, 74, 1), (21, 72, 3)]  # Walt's waltz
HARM = ((48, 55, 64), (43, 53, 59), (45, 52, 60), (43, 55, 59), (48, 55, 64), (41, 53, 57), (43, 53, 59), (48, 55, 64))
MIN = [(b, {76: 75, 69: 68}.get(n, n), d) for b, n, d in LULL]
MARCH = [(-1, 67, .4), (-.5, 67, .4), (0, 76, .8), (1, 74, .4), (1.5, 74, .4), (2, 72, .8), (3, 69, .4), (3.5, 72, .4), (4, 76, .4), (4.5, 72, .4), (5, 74, 1.3), (7, 67, .4), (7.5, 67, .4), (8, 76, .8), (9, 77, .4), (9.5, 77, .4), (10, 76, .8), (11, 74, .4), (11.5, 71, .4), (12, 74, .4), (12.5, 71, .4), (13, 72, 1.3)]  # the same tune for a goose
BASS = (48, 55, 48, 55, 45, 52, 43, 50, 48, 55, 41, 48, 43, 50, 48, 43)


def march(t0, t1, beat=0.27, v=0.085, up=-12, dr=True, inst=reed, minor=False):
    for b, n, d in MARCH:
        q = t0 + b * beat
        if -0.01 < q < t1 - 0.03: M.add(inst({76: 75, 69: 68}.get(n, n) + up if minor else n + up, max(0.09, d * beat), v), q)
    b = 0
    while t0 + b * beat < t1 - 0.05:
        q = t0 + b * beat; M.add(pizz(BASS[b % 16], 0.3), q)
        if dr: M.add(block(81 if b % 2 else 74, 0.07), q + beat / 2)
        b += 1


def waltz(t0, t1, beat, v=0.12, inst=mbox, tune=LULL, up=0, bar0=0, pah=True):
    play(inst, [(b - 3 * bar0, n, d) for b, n, d in tune if b >= 3 * bar0], t0, beat, v, t1, up); i = 0
    while t0 + 3 * i * beat < t1 - 0.05:
        c = HARM[(bar0 + i) % 8]; q = t0 + 3 * i * beat; M.add(zither(c[0] - 12 + up, 2 * beat, v * 1.5, 0), q)
        if pah:
            for k in (1, 2):
                if q + k * beat < t1 - 0.05: [M.add(zither(n + up, 0.35, v * 0.5, 0), q + k * beat) for n in c[1:]]
        i += 1


# ---- 1. the goose at the door
on("wind", 0.0, 0.25, S[3]); on("creak", 0.0, 0.35, 0.3); march(0.0, 2.86, 0.272); hk = S[1] + 1.48; M.gate(hk - 0.05, S[3] - 0.05); F.add(honk(0.27, 330, 0.8), hk); M.add(pizz(43, 0.34, 0.6), S[2] + 0.12); M.add(pizz(48, 0.3, 0.6), S[2] + 0.4)
ro = w(2, 6); [on("needle", S[3] + 0.03 + 0.1 * i, 0.55 if i % 2 else 0.4) for i in range(int((ro - S[3]) / 0.1))]; play(mbox, [(0, 67, 1), (1, 76, 1), (2, 74, 1)], S[3] + 0.03, 0.235, 0.12); on("fire", S[3], 0.45, S[4] - S[3]); on("pop", ro, 0.9); M.add(zither(64, 0.9, 0.2, 1.0, 0.12), ro + 0.03); on("cricket", ro + 0.22, 0.7, S[4] - ro - 0.24)
coo(S[4] + 0.0, 0.28); march(S[4] + 0.02, S[6] - 0.04, 0.27, 0.075, -10); on("meow", S[5] + 0.0, 0.32); on("wind", S[4], 0.22, S[6] - S[4])
on("creak", S[6], 0.25, 0.2); [on("thump", S[6] + 0.37 * (i + 1), 0.45) for i in range(3)]; [M.add(pizz(n, 0.3), S[6] + 0.02) for n in (48, 55, 64)]; my = w(4, 1); [M.add(pizz(n, 0.3), my) for n in (43, 53, 59)]; F.add(honk(0.2, 340, 0.55), S[7] - 0.22)
# ---- 2. every lost thing: three pictures, three notes, no answer
on("wind", S[7], 0.4, S[10] - S[7])
for i, c in ((7, (57, 64, 72)), (8, (55, 62, 71)), (9, (53, 60, 69))): on("pop", S[i] + 0.02, 0.4); [M.add(zither(n, 1.2, 0.13, 0.3), S[i] + 0.03 + 0.07 * k) for k, n in enumerate(c)]; M.add(mbox(c[-1] + 12, 1.2, 0.07), S[i] + 0.24); M.add(twang(c[0] - 12, 0.9, 0.16), S[i] + 0.03)
# ---- 3. the string
kt = w(6, 2) + 0.12; on("squeak", kt - 0.22, 0.25, 0.2); on("pop", kt, 0.8); M.add(mbox(84, 1.0, 0.08), kt + 0.03); [M.add(pizz(n, 0.24), S[10] + 0.05 + 0.2 * i) for i, n in enumerate((45, 52, 57, 52, 45, 53, 57, 53))]; on("fire", S[10], 0.4, S[13] - S[10])
[on("tick", S[11] + 0.02 + 0.33 * i, 0.9 if i % 2 else 0.7) for i in range(7)]; on("snore", S[11] + 0.1, 0.42, 1.1); M.add(pizz(45, 0.26, 0.7), S[11] + 0.05); M.add(pizz(44, 0.26, 0.7), S[11] + 0.7)
[M.add(mbox(n, 1.4, 0.13), S[12] + 0.1 + 0.27 * i) for i, n in enumerate((72, 72, 72))]
mv = w(7, 5) - 0.02; M.gate(mv - 0.06, mv); on("whoosh", mv - 0.05, 0.6, 0.25); M.add(twang(40, 1.1, 0.42), mv); on("boing", mv + 0.02, 0.4); drum(mv, 0.8); [M.add(strings(n, 0.5, 0.03, a=0.35, r=0.05), mv + 0.12) for n in (57, 63, 69)]
on("wind", S[14], 0.45, S[16] - S[14]); march(S[14] + 0.03, S[15] - 0.02, 0.265, 0.12, 0, False, lambda n, d, v: mbox(n, 0.9, v), minor=True); [crunchy(S[14] + 0.05 + 0.27 * i, 0.3) for i in range(6)]
hg = w(8, 10) + 0.32; march(S[15] + 0.03, hg - 0.08, 0.265, 0.09, -12); [crunchy(S[15] + 0.05 + 0.27 * i, 0.26) for i in range(4)]; M.gate(hg - 0.05, hg + 0.02); F.add(honk(0.44, 290, 1.0), hg); yelp(hg + 0.08, 0.3); on("thump", hg + 0.3, 0.45); M.add(reed(43, 0.3, 0.1, 45), hg + 0.6)
# ---- 4. it was our dog
on("click", S[16] + 0.11, 0.9); on("shing", S[16] + 0.12, 0.25); M.add(twang(45, 0.9, 0.26), S[16] + 0.14); [M.add(pizz(n, 0.2), S[16] + 0.2) for n in (57, 60, 63)]; on("yip", w(9, 3) + 0.42, 0.42)
play(mbox, [(0, 67, 2), (2, 76, 1), (3, 74, 2), (5, 72, 1)], S[17] + 0.03, 0.19, 0.12); [on("squeak", S[17] + 0.25 + 0.36 * i, 0.12, 0.14) for i in range(3)]; chord((48, 55, 64), S[17], 1.4, 0.026, a=0.2); on("wind", S[16], 0.3, S[19] - S[16])
on("sparkle", S[18] + 0.03, 0.3); gh = S[18] + 0.55; M.gate(gh - 0.05, gh); on("pop", gh + 0.02, 0.7); M.add(reed(43, 0.42, 0.13, 46), gh + 0.1); [on("flap", S[18] + 0.1 + 0.2 * i, 0.3, 0.12) for i in range(6)]
# ---- 5. "I'll find you": the waltz follows his words and stops one note too early
on("wind", S[19], 0.22, S[22] - S[19]); u = w(11, 0); chord((45, 52, 60), S[19] + 0.05, w(11, 6) - S[19] - 0.1, 0.028, a=0.5, r=0.3)
for a, b, n in ((w(11, 6), w(11, 7) + 0.2, 67), (w(11, 8), w(11, 9), 76), (w(11, 9), w(11, 9) + 0.3, 74), (w(11, 9) + 0.28, w(11, 10), 72), (w(11, 10), w(11, 10) + 0.14, 69), (w(11, 10) + 0.13, w(11, 11), 72), (w(11, 11), w(11, 12), 76), (w(11, 12), w(11, 12) + 0.25, 74), (w(11, 13), w(11, 13) + 0.22, 77), (w(11, 13) + 0.21, w(11, 14), 76), (w(11, 14), w(11, 14) + 0.45, 71)): M.add(flute(n, max(0.12, b - a), 0.07), a); M.add(mbox(n, 1.6, 0.1), a)
for a, b, c in ((w(11, 6), w(11, 9), HARM[0]), (w(11, 9), w(11, 10), HARM[1]), (w(11, 10), w(11, 12), HARM[2]), (w(11, 12), w(11, 14), HARM[5]), (w(11, 14), S[22], HARM[6])): chord(c, a, b - a, 0.03, a=0.12, r=0.25); M.add(zither(c[0] - 12, 1.2, 0.17, 0), a)
M.gate(S[22] - 0.1, S[22] + 0.05); ht = w(12, 1) + 0.02; [M.add(pizz(n, 0.3), ht + 0.045 * i) for i, n in enumerate((60, 64, 67, 72, 76, 79))]; on("whoosh", ht - 0.02, 0.3, 0.3); on("wind", S[22], 0.2, S[24] - S[22])
on("pop", S[23] + 0.35, 0.45); on("pop", w(12, 6), 0.55); M.add(mbox(79, 1.0, 0.09), S[23] + 0.36); M.add(mbox(84, 1.2, 0.09), w(12, 6) + 0.01); [on("flap", w(12, 6) + 0.12 + 0.17 * i, 0.25, 0.11) for i in range(4)]
chord((41, 48, 56), S[24], S[25] - S[24], 0.036, a=0.4, r=0.1); play(mbox, [(0, 67, 2), (2, 75, 2)], w(13, 0), 0.3, 0.13); on("wind", S[24], 0.35, S[26] - S[24])
sniff(S[25] + 0.02); sniff(S[25] + 0.13); M.gate(S[25] + 0.16, S[25] + 0.2); on("rise", S[25] + 0.2, 0.5, S[26] - S[25] - 0.2); drum(S[25] + 0.22, 0.7); M.add(mbox(79, 0.9, 0.12), S[25] + 0.23)
# ---- 6. and ran
pu = w(14, 7) - 0.02; q, i = S[26] + 0.02, 0
while q < pu - 0.08: M.add(pizz((45, 45, 48, 45, 51, 45, 52, 53, 54, 55)[min(9, i)], 0.3), q); M.add(deok(0.2 + 0.03 * i), q); q += 0.155; i += 1
[on("squeak", S[26] + 0.1 + 0.37 * k, 0.3, 0.22) for k in range(4)]; M.gate(pu - 0.03, pu + 0.01); on("pop", pu, 1.2); on("boing", pu + 0.03, 0.5); on("thump", pu + 0.3, 1.0); drum(pu + 0.3, 0.8); M.add(reed(48, 0.24, 0.1, 55), pu + 0.12)
rn, br = w(14, 9) - 0.03, S[29]


def gallop(t0, t1, g=1.0):
    q = t0
    while q < t1 - 0.12: drum(q, 0.5 * g); M.add(deok(0.26 * g), q + 0.105); M.add(deok(0.3 * g), q + 0.21); q += 0.42


gallop(rn - 0.42, S[30] - 0.1, 1.0); [on("heavy", q, 0.5, 0.4) for q in (S[27] + 0.05, S[27] + 0.5, S[27] + 0.9)]; on("whoosh", S[27] + 1.02, 0.8, 0.5); chord((45, 52, 57, 60), rn - 0.42, S[28] - rn + 0.42, 0.04, a=0.1, r=0.1)
play(zither, [(0, 69, 1), (1, 72, 1), (2, 76, 1), (3, 81, 1)], rn, 0.21, 0.17, S[28], vib=0); chord((43, 50, 55, 62), S[28], S[29] - S[28], 0.04, a=0.05, r=0.05); play(zither, [(0, 79, 1), (1, 83, 1)], S[28] + 0.03, 0.21, 0.17, vib=0); on("whoosh", S[28] + 0.05, 0.5, 0.45)
b29 = 0.29; on("wind", S[29], 0.35, S[30] - S[29]); play(flute, LULL, S[29], b29, 0.11, S[30] - 0.05, up=5); play(mbox, LULL, S[29], b29, 0.08, S[30] - 0.05, up=17)
for i, c in enumerate(HARM[:4]):
    a = S[29] + 3 * i * b29
    if a < S[30] - 0.1: chord([x + 5 for x in c] + [c[0] - 7], a, min(3 * b29, S[30] - a), 0.042, a=0.1, r=0.12); M.add(twang(c[0] - 7, 0.8, 0.25), a)
F.add(honk(0.2, 330, 0.16), S[29] + 1.75); [on("creak", S[29] + 0.3 + 0.7 * i, 0.12, 0.2) for i in range(3)]
# ---- 7. somebody was asleep
M.gate(S[30] - 0.02, S[30] + 0.05); on("wind", S[30], 0.5, S[32] - S[30]); play(mbox, [(0, 72, 2), (2, 67, 2), (4, 76, 3)], S[30] + 0.12, 0.3, 0.09); chord((41, 48, 57), S[31] - 0.2, 1.7, 0.03, a=0.7, r=0.2); M.add(mbox(84, 1.6, 0.1), S[31] + 0.25); on("whimper", S[31] + 0.85, 0.2, 0.35)
b32 = 0.4; on("wind", S[32] - 0.1, 1.25, S[35] - S[32] + 0.2); play(mbox, MIN, S[32] + 0.05, b32, 0.13, S[35] - 0.5); play(flute, MIN, S[32] + 0.05, b32, 0.045, S[34])
for i, c in enumerate(((36, 48, 55, 63), (43, 50, 59), (44, 51, 60), (43, 50, 59, 65), (36, 48, 55, 63))):
    a = S[32] + 0.05 + 3 * i * b32
    if a < S[35] - 0.8: chord(c, a, min(3 * b32, S[35] - 0.4 - a), 0.034, a=0.3, r=0.3)
on("flap", w(17, 6) + 0.05, 0.45, 0.35); [(crunchy(S[33] + 0.04 + 0.13 * i, 0.4), on("thump", S[33] + 0.04 + 0.26 * i, 0.22) if i < 7 else None) for i in range(14)]; on("rise", S[34] + 0.3, 0.55, S[35] - S[34] - 0.4)
M.gate(S[35] - 0.3, S[35], 0.3); F.gate(S[35] - 0.06, S[35] + 0.01, 0.3); heart(S[35] + 0.06, 0.9); heart(w(19, 0) + 0.5, 1.0)
# ---- 8. the last note
ey = S[36] + 0.24; heart(S[36] + 0.02, 0.8); on("shimmer", ey, 0.55, 0.5); M.add(mbox(71, 1.0, 0.12), ey + 0.04); chord((43, 53, 59, 62), ey, S[37] - ey + 0.28, 0.034, a=0.3, r=0.08); on("steps", S[36] + 0.45, 0.5, 0.5)
hu = S[37] + 0.29; M.gate(hu - 0.04, hu); on("thump", hu, 0.6); chord((36, 48, 55, 60, 64, 72), hu, S[38] + 0.5 - hu, 0.055, a=0.03, r=0.5); [M.add(mbox(n, 2.4, 0.14), hu + 0.05 * i) for i, n in enumerate((72, 76, 79, 84, 88))]; M.add(flute(84, 1.0, 0.1), hu); M.add(zither(36, 1.6, 0.3, 0), hu); drum(hu, 0.7); on("sparkle", hu + 0.1, 0.4); [on("bark", hu + a, 0.32) for a in (0.28, 0.62, 0.95)]; F.add(honk(0.3, 340, 0.4), hu + 0.02)
on("wind", S[37], 0.2, S[43] - S[37]); waltz(S[38] + 0.1, S[41] - 0.3, 0.3, 0.1, mbox, LULL, 0, 4); chord((48, 55, 64), S[38] + 0.1, 0.9, 0.024, a=0.3); chord((41, 53, 57), S[38] + 1.0, 0.9, 0.024, a=0.2); chord((43, 53, 59), S[38] + 1.9, 0.9, 0.024, a=0.2); chord((48, 55, 64), S[38] + 2.8, 1.6, 0.026, a=0.2, r=0.5)
M.add(pizz(67, 0.24), w(22, 1) + 0.42); M.add(pizz(72, 0.24), w(22, 1) + 0.56); M.gate(S[41] - 0.02, S[41] + 0.03); M.add(pizz(48, 0.26, 0.7), S[41] + 0.05); M.add(pizz(55, 0.26, 0.7), S[41] + 0.4)
sk = w(23, 4); M.add(pizz(43, 0.32, 0.7), sk); [M.add(mbox(n, 0.5, 0.1), S[42] + 0.45 + 0.07 * i) for i, n in enumerate((84, 86, 88, 91, 93))]; on("squeak", S[42] + 0.42, 0.15, 0.3); on("whoosh", S[42] + 0.52, 0.25, 0.25); lk = S[42] + 1.07; on("pop", lk, 0.7); M.add(reed(43, 0.34, 0.13, 46), lk + 0.06)
# ---- 9. four bowls, and
on("fire", S[43], 0.6, END - S[43]); chord((48, 55, 60, 64), S[43], w(24, 6) - S[43] + 0.2, 0.034, a=0.25, r=0.1); [(M.add(mbox(n, 2.0, 0.15), S[43] + 0.12 + 0.3 * i), M.add(mbox(n - 12, 2.0, 0.07), S[43] + 0.12 + 0.3 * i)) for i, n in enumerate((67, 72, 76, 79))]; on("clink", S[43] + 0.12, 0.25)
K1, K2 = S[44] + 0.42, S[44] + 0.64; M.gate(K1 - 0.04, K1 + 0.4); [on("knock", k, 1.3) for k in (K1, K2)]; [M.add(reed(55, 0.1, 0.085), END - 0.272 + a) for a in (0.0, 0.136)]


def room(x, ms=(29, 37, 53, 71, 97), g=(0.22, 0.18, 0.14, 0.1, 0.07)):
    """A little air around the instruments."""
    y = x.copy()
    for m, a in zip(ms, g): n = int(m * SR / 1000); y[n:] += a * x[:-n]
    return y


def save(name, x):
    os.makedirs(os.path.join(HERE, "build"), exist_ok=True); o = wave.open(os.path.join(HERE, "build", name), "wb"); o.setnchannels(1); o.setsampwidth(2); o.setframerate(SR); o.writeframes((np.clip(x, -1, 1) * 32767).astype(np.int16).tobytes()); o.close()


m = room(M.out()); f = F.out(); print("music peak", round(float(np.abs(m).max()), 2), "fx peak", round(float(np.abs(f).max()), 2)); save("music.wav", 0.8 * norm(np.tanh(m * 1.1))); save("fx.wav", np.tanh(f * 0.8))
