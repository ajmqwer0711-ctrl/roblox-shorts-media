"""Music and sound effects of story 017, placed on the shots and words of plan.json.  Writes build/music.wav and build/fx.wav.
The idea: two bowls are two small notes (G, C).  They ring softly every New Year's Eve when the table is in the picture; nobody notices them until
"two bowls".  Her work tune is quick and plucked; in the morning the same tune comes back slow, in the flute."""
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


def swish(t, d=0.3, g=1.0):
    """A wet brush over a forehead."""
    u = T(d); x = rng.normal(size=len(u)); y = norm(smoothn(x, 7) - smoothn(x, 26)) * np.sin(np.pi * u / d) ** 1.4; F.add(0.3 * y, t, g); on("squeak", t + 0.3 * d, 0.16 * g, 0.5 * d)


def ting(t, g=1.0): M.add(mbox(91, 0.9, 0.07 * g), t); M.add(mbox(96, 0.9, 0.05 * g), t + 0.05)


def two(t, g=1.0):
    """Two bowls."""
    M.add(mbox(79, 1.5, 0.085 * g), t); M.add(mbox(84, 1.8, 0.085 * g), t + 0.17); on("clink", t, 0.3 * g); on("clink", t + 0.17, 0.3 * g)


def yawn(t, d, f=330, g=1.0):
    u = T(d); q = u / d; h = f * (1 + 0.45 * np.sin(np.pi * np.clip(q * 1.5, 0, 1)) - 0.45 * q); F.add(0.32 * voicebox(h, (420 + 480 * np.sin(np.pi * q), 1150), d, 0.75, 0.25) * np.sin(np.pi * q) ** 0.7, t, g)


def tick(t0, t1, step=0.5, g=0.7):
    t = t0
    while t < t1 - 0.05: on("tick", t, g); t += step


# her work tune (C major, five notes), its bass
TUNE = [(0, 72, .5), (.5, 76, .5), (1, 79, .5), (1.5, 76, .5), (2, 81, 1), (3, 79, 1), (4, 76, .5), (4.5, 74, .5), (5, 72, .5), (5.5, 74, .5), (6, 76, 1), (7, 67, 1)]
BASS = (48, 55, 45, 52, 41, 48, 43, 55)


def work(t0, t1, beat=0.34, v=0.13, up=0, drum=True, inst=zither, bass=BASS):
    n = 0
    while t0 + n * 8 * beat < t1: play(inst, TUNE, t0 + n * 8 * beat, beat, v, t1, up, **({"vib": 0} if inst is zither else {})); n += 1
    b = 0
    while t0 + b * beat < t1 - 0.05:
        q = t0 + b * beat; M.add(twang(bass[b % 8], beat * 1.1, 0.2), q)
        if drum: M.add(deong(0.3), q) if b % 2 == 0 else M.add(deok(0.16), q)
        b += 1


# ---- 1. what she does
swish(0.4, 0.34, 1.2); swish(1.1, 0.36, 1.2); ting(0.76); ting(1.46); play(mbox, [(0, 72, 1), (1, 76, 1), (2, 79, 1), (3, 76, 1), (4, 81, 1)], 0.05, 0.36, 0.08); chord((48, 55, 60), 0.0, 1.8, 0.03, a=0.05)
swish(S[1] + 0.24, 0.5, 1.2); ting(S[1] + 0.78, 1.2); play(mbox, [(0, 79, 1), (1, 76, 1), (2, 72, 1), (3, 67, 1)], S[1] + 0.05, 0.36, 0.08); chord((41, 48, 57), S[1], 1.7, 0.03, a=0.05); on("pop", w(1, 0) - 0.05, 0.8); M.add(deong(0.7), w(1, 0) - 0.05)
work(S[2] + 0.1, S[5], 0.33, 0.14); on("whoosh", S[3], 0.7, 0.5); on("wind", S[3], 0.35, S[6] - S[3]); [(swish(S[4] + 0.12 + 0.075 * k, 0.09, 0.3), M.add(mbox(72 + (0, 2, 4, 7, 9, 12, 14, 16, 19, 21, 24, 28)[k], 0.5, 0.06), S[4] + 0.12 + 0.075 * k)) for k in range(12)]
M.gate(S[5] - 0.02, S[5] + 0.04); ex = w(2, 6) + 0.1; on("flap", S[5], 0.7, 0.3); on("thump", ex, 1.3); M.add(deong(0.8), ex); chord((36, 43, 48, 55), ex, 0.7, 0.032, a=0.01, r=0.2)
for i, k in ((6, 0), (7, 1), (8, 2)): swish(S[i] + 0.06, 0.2, 0.7); M.add(deong(0.32), S[i] + 0.02); M.add(zither((60, 64, 67)[k], 0.7, 0.11, 0), S[i] + 0.02); M.add(twang((48, 45, 43)[k], 0.7, 0.2), S[i] + 0.02); ting(S[i] + 0.34)
y = fx("meow", 0.5) if "meow" in open(os.path.join(HERE, "..", "..", "folk.py")).read() else voicebox(620 + 200 * np.sin(np.pi * T(0.4) / 0.4), (900, 1800), 0.4, 0.6, 0.05) * np.sin(np.pi * T(0.4) / 0.4) * 0.3; F.add(y, S[8] + 0.42, 0.8)
[M.add(mbox(n, 0.7, 0.05), S[9] + 0.05 + 0.09 * i) for i, n in enumerate((91, 91, 91, 88, 91))]; on("munch", S[9] + 0.6, 0.9); on("munch", S[9] + 0.85, 0.9); on("wind", S[9], 0.5, S[11] - S[9]); play(zither, [(0, 60, 1), (1, 59, 1), (2, 57, 1.5)], S[10] + 0.02, 0.3, 0.16, vib=0); on("thump", w(4, 5) + 0.12, 0.5); on("bok", w(4, 5) + 0.14, 0.5)
# ---- 2. somebody is awake
on("creak", S[11], 0.5, 0.4); play(zither, [(0, 60, .5), (.5, 64, .5), (1, 67, .5), (1.5, 69, .5)], S[11] + 0.05, 0.36, 0.12, S[12], vib=0); on("steps", S[11] + 0.3, 0.2, 0.4)
sh = S[12] + 0.42; tick(S[12], S[14], 0.5, 0.8); two(S[12] + 0.06, 0.6); chord((44, 51, 57), sh, 0.8, 0.03, a=0.3, r=0.2); M.add(deong(0.7), sh); M.add(zither(56, 1.0, 0.2, 0.7, -0.05), sh); on("bok", w(6, 1) + 0.38, 0.8)
two(S[14] + 0.08, 0.6); play(zither, [(0, 55, 1), (1, 57, 1)], S[14] + 0.1, 0.45, 0.13, vib=0); chord((48, 55, 64), S[15], 2.8, 0.028, a=0.3); play(mbox, [(0, 72, 1), (1, 79, 1.5), (2.5, 76, 1), (4, 74, 1), (5, 76, 1), (6, 72, 2)], S[15] + 0.1, 0.4, 0.09); on("flap", w(7, 10) - 0.1, 0.7, 0.35)
tb = w(8, 2); [on("tick", S[17] + 0.35 + 0.09 * i, 0.35) for i in range(4)]; M.add(zither(56, 0.8, 0.18, 0.8, -0.06), tb); on("whoosh", S[17], 0.4, 0.3); chord((44, 50), S[17] + 0.3, 1.2, 0.03, a=0.3, r=0.1)
tick(S[18], S[20], 0.25, 0.9); two(S[18] + 0.05, 0.55); two(S[19] + 0.05, 0.55); [M.add(zither((57, 55)[k], 1.0, 0.13, 0.5), S[18 + k] + 0.12) for k in (0, 1)]; [M.add(twang((45, 43)[k], 1.0, 0.18), S[18 + k] + 0.12) for k in (0, 1)]
cr = w(9, 6); chord((45, 52, 60, 64), S[20] + 0.1, 1.8, 0.03, a=1.0, r=0.2); y = voicebox(np.interp(T(0.9), [0, .12, .16, .3, .34, .55, .9], [520, 640, 700, 720, 900, 980, 600]), (900, 1700), 0.9, 0.55, 0.12); F.add(0.22 * y * np.clip(T(0.9) * 30, 0, 1) * np.clip((0.9 - T(0.9)) * 6, 0, 1), cr - 0.35, 0.6); on("shing", cr, 0.4); M.add(deong(0.9), cr)
work(S[21], S[22] + 0.3, 0.2, 0.15, 5); on("steps", S[21], 1.0, S[23] - S[21] - 0.6); on("whoosh", S[21] + 0.3, 0.4, 0.8); dr = w(9, 13) - 0.02; M.gate(dr - 0.05, dr); on("thump", dr, 1.4); on("knock", dr, 0.8); M.add(deong(0.8), dr); [on("knock", dr + 0.2 + 0.16 * i, 0.18) for i in range(3)]
# ---- 3. every year
two(S[23] + 0.06, 0.6); work(S[23] + 0.1, S[24] - 0.05, 0.36, 0.13); tick(S[23], S[24], 0.5, 0.6); on("thump", S[23] + 0.4, 0.4); on("bok", S[23] + 0.62, 0.8)
for k, n, i in ((4, 72, 24), (5, 76, 25), (6, 79, 26)): on("boing", S[i] + 0.04, 0.22); on("pop", S[i] + 0.02, 0.6); M.add(zither(n, 0.8, 0.12, 0), S[i] + 0.02); M.add(mbox(n + 12, 0.8, 0.05), S[i] + 0.02); M.add(twang(n - 24, 0.8, 0.2), S[i] + 0.02); M.add(deong(0.4), S[i] + 0.02)
two(S[27] + 0.06, 0.6); chord((45, 52, 60), S[27] + 0.1, 1.4, 0.026, a=0.4)
work(S[28] + 0.05, S[30] - 0.05, 0.34, 0.1, 0, True, mbox); tn = w(12, 5); [(on("pop", tn + 0.07 * j, 0.8), M.add(mbox((84, 88, 91, 96)[j], 0.8, 0.07), tn + 0.07 * j)) for j in range(4)]; on("clink", S[29] + 0.1, 0.7); on("gulp", S[29] + 1.1, 0.6)
two(S[30] + 0.05, 0.8); chord((45, 52, 57, 60), S[30], 1.6, 0.034, a=0.4); play(mbox, [(0, 76, 1), (1, 72, 1), (2, 69, 2)], S[30] + 0.45, 0.42, 0.06)
a13, b13 = w(13, 8) - 0.55, w(13, 9) + 0.05; [(on("whoosh", q, 0.45, 0.35), on("bok", q + 0.36, 0.6)) for q in (a13, b13)]; play(zither, [(0, 45, 1), (1, 52, 1), (2, 57, 1), (3, 60, 1), (4, 57, 1), (5, 52, 1)], S[31], 0.4, 0.12, S[32], vib=0); chord((41, 53, 57), S[31], 2.3, 0.024, a=0.3)
chord((45, 52, 57, 60), S[32], 1.6, 0.03, a=0.4); play(mbox, [(0, 81, 1), (1, 79, 1), (2, 76, 1.5)], S[32] + 0.1, 0.5, 0.06); on("wind", S[33], 0.35, S[34] - S[33]); chord((41, 48, 57), S[33], 1.7, 0.036, a=0.4, r=0.4); M.add(flute(69, 0.7, 0.07), S[33] + 0.95); M.add(flute(67, 0.7, 0.06), S[33] + 1.4) if False else None
# ---- 4. eleven
work(S[34] + 0.05, w(16, 5) + 0.35, 0.36, 0.12, 0, False); on("bok", S[34] + 1.0, 0.7); on("boing", S[34] + 1.02, 0.35)
ty = w(16, 9) - 0.15; yawn(ty, 1.05, 240, 1.0); chord((43, 50, 55), S[35], 1.7, 0.026, a=0.4); on("rise", S[35] + 0.8, 0.3, S[36] - S[35] - 0.8)
chord((36, 44, 48, 51), S[36], 1.15, 0.05, a=0.03, r=0.15); M.add(deong(1.0), w(17, 0) - 0.02); on("shing", S[36] + 0.3, 0.6); play(zither, [(0, 60, .5), (.5, 63, .5), (1, 66, 1.5)], S[36] + 0.05, 0.26, 0.15, vib=0)
yawn(S[37] + 0.12, 0.95, 230, 1.1); yawn(S[38] + 0.1, 0.9, 420, 1.0); [M.add(twang(n, 0.9, 0.2), t) for n, t in ((45, S[37] + 0.05), (43, S[38] + 0.05), (41, S[39] + 0.05))]; on("bok", w(18, 7) + 0.4, 0.6)
LUL = [(0, 76, 1), (1, 79, 1), (2, 72, 2), (4, 74, 1), (5, 76, 1), (6, 67, 2)]
on("thump", S[40] + 0.5, 0.5); on("fire", S[40], 0.35, S[42] - S[40] + 1); play(mbox, LUL, S[40] + 0.3, 0.42, 0.085, S[42]); chord((48, 55, 60), S[40] + 0.3, 1.5, 0.03, a=0.5); chord((41, 53, 57), S[41] + 0.1, 1.5, 0.03, a=0.4); on("flap", S[41] - 0.1, 0.5, 0.4); on("steps", S[41] + 0.3, 0.18, 0.7)
wt = w(20, 0); M.gate(wt - 0.1, wt + 0.05); M.add(zither(56, 1.2, 0.16, 0.6, -0.05), wt); play(mbox, [(0, 76, 1), (1, 72, 1.3), (2.4, 67, 2)], wt + 0.35, 0.36, 0.07); yawn(wt + 0.55, 0.5, 380, 0.3)
u = T(0.75); F.add(0.05 * norm(smoothn(rng.normal(size=len(u)), 40)) * np.sin(np.pi * u / 0.75) ** 2, S[43] + 0.02, 1.6); M.add(mbox(60, 1.2, 0.05), S[43] + 0.2); on("bok", S[43] + 0.05, 0.0)
# ---- 5. a day: the work tune, slow
y = voicebox(np.interp(T(1.0), [0, .12, .16, .3, .34, .6, 1.0], [520, 640, 700, 720, 900, 980, 600]), (900, 1700), 1.0, 0.55, 0.12); F.add(0.18 * y * np.clip(T(1.0) * 30, 0, 1) * np.clip((1.0 - T(1.0)) * 6, 0, 1), S[44] - 0.12, 0.45); on("shimmer", S[44] + 0.1, 0.35, 0.8); chord((48, 55, 60, 64), S[44] + 0.05, 1.3, 0.04, a=0.6, r=0.3)
b = 0.44; g0 = S[45]; [chord(c, g0 + q, d, 0.036, a=0.12, r=0.4) for c, q, d in (((41, 48, 57, 60, 65), 0, 0.9), ((43, 50, 59, 62, 67), 0.9, 0.95))]; play(flute, [(0, 76, 1), (1, 79, 1), (2, 84, 2)], g0 + 0.03, 0.42, 0.11); play(mbox, [(i * .5, n, 1) for i, n in enumerate((72, 76, 79, 84, 88, 91, 96, 100))], g0 + 0.03, 0.3, 0.07); on("shimmer", g0, 0.5, 1.0); M.add(deong(0.9), g0); M.add(twang(41, 1.0, 0.26), g0); M.add(twang(43, 1.0, 0.24), g0 + 0.9)
mr = w(22, 4); work(S[46] + 0.05, mr - 0.05, 0.34, 0.1, 0, False); M.gate(mr - 0.06, mr); on("shing", mr + 0.05, 0.6); M.add(deong(1.0), mr); chord((44, 50, 53, 59), mr, 0.75, 0.05, a=0.01, r=0.1); on("boing", mr + 0.1, 0.5)
ne = w(23, 0); two(S[47] + 0.05, 0.5); on("flap", ne - 0.2, 0.6, 0.25); on("thump", ne + 0.35, 0.5); play(zither, [(0, 72, .5), (.5, 76, .5), (1, 79, 1)], ne + 0.1, 0.24, 0.15, vib=0); fl = w(24, 1) - 0.02; on("thump", fl, 1.0); on("flap", fl + 0.02, 0.9, 0.35); M.add(deong(0.9), fl); [M.add(zither(n, 0.4, 0.15, 0), w(24, k)) for k, n in ((0, 60), (2, 67), (3, 72))]; u = T(0.9); F.add(0.12 * norm(smoothn(rng.normal(size=len(u)), 9)) * np.exp(-u * 4), fl + 0.05)
work(S[49], S[50] - 0.05, 0.2, 0.15, 5); on("steps", S[49], 1.0, S[50] - S[49]); M.gate(S[50] - 0.04, S[50] + 0.06); on("wind", S[50], 0.45, S[51] - S[50]); chord((45, 52, 57, 60), S[50] + 0.1, 2.5, 0.036, a=0.5, r=0.4); fp = w(25, 7) - 0.1; on("flap", fp, 0.7, 0.3); on("knock", fp + 0.14, 0.5); play(mbox, [(0, 81, 1), (1, 79, 1), (2, 76, 2)], S[50] + 0.2, 0.5, 0.06)
bw = w(26, 0); u = T(0.5); F.add(0.16 * norm(smoothn(rng.normal(size=len(u)), 24)) * np.sin(np.pi * u / 0.5), bw - 0.45); on("clink", bw + 0.18, 0.9); chord((41, 53, 57, 60), S[51] + 0.15, 1.4, 0.034, a=0.3); chord((43, 50, 55, 59), S[52], 2.0, 0.034, a=0.3); play(flute, [(0, 76, 1), (1, 79, 1), (2, 72, 2), (4, 74, 1), (5, 76, 1), (6, 74, 1.5)], S[51] + 0.3, 0.46, 0.075)
b0, b1 = w(27, 0), w(27, 1); M.gate(S[53] - 0.05, S[53] + 0.05); M.add(mbox(79, 2.0, 0.17), b0 - 0.02); M.add(mbox(84, 2.4, 0.17), b1 + 0.18); on("clink", b0 - 0.02, 0.5); on("clink", b1 + 0.18, 0.5); chord((48, 55, 64), S[53] + 0.2, 1.2, 0.026, a=0.5)
for i, c in ((54, (45, 52, 60)), (55, (41, 53, 60)), (56, (43, 50, 59))): two(S[i] + 0.02, 1.1); chord(c, S[i], S[i + 1] - S[i], 0.04, a=0.05, r=0.2); on("whoosh", S[i] - 0.06, 0.3, 0.16)
hm = S[57] + 0.05; b = (END - 0.3 - hm) / 12.0; SLOW = [(0, 72, .5), (.5, 76, .5), (1, 79, 1), (2, 81, 1), (3, 79, 1), (4, 76, .5), (4.5, 74, .5), (5, 72, 1), (6, 76, 1), (7, 74, 1), (8, 76, .5), (8.5, 79, .5), (9, 81, .5), (9.5, 84, .5), (10, 84, 2)]
play(flute, SLOW, hm, b, 0.1); play(mbox, SLOW, hm, b, 0.07, 1e9, 12)
for i, c in enumerate(((48, 55, 60, 64), (41, 53, 57, 60), (45, 52, 57, 60), (43, 50, 55, 59), (41, 53, 57, 65), (48, 55, 60, 64))): chord(c, hm + 2 * i * b, 2 * b, 0.032, a=0.12, r=0.3); M.add(twang((48, 41, 45, 43, 41, 48)[i], 1.8 * b, 0.2), hm + 2 * i * b)
on("clink", S[57] + 0.7, 0.4); on("gulp", S[57] + 1.3, 0.4); tw = w(29, 3) + 0.12; on("pop", tw, 1.0); [M.add(mbox(n, 1.2, 0.08), tw + 0.06 * i) for i, n in enumerate((84, 88, 91))]
q59 = S[59]; on("pop", q59 + 0.05, 0.6); on("boing", q59 + 0.2, 0.4); y = voicebox(620 + 200 * np.sin(np.pi * T(0.4) / 0.4), (900, 1800), 0.4, 0.6, 0.05) * np.sin(np.pi * T(0.4) / 0.4) * 0.3; F.add(y, q59 + 1.0, 0.8); [M.add(deong(0.4), q59 + 0.05 + 2 * b * k) for k in range(2)]


def room(x, ms=(29, 37, 53, 71, 97), g=(0.22, 0.18, 0.14, 0.1, 0.07)):
    """A little air around the instruments."""
    y = x.copy()
    for m, a in zip(ms, g): n = int(m * SR / 1000); y[n:] += a * x[:-n]
    return y


def save(name, x):
    os.makedirs(os.path.join(HERE, "build"), exist_ok=True); o = wave.open(os.path.join(HERE, "build", name), "wb"); o.setnchannels(1); o.setsampwidth(2); o.setframerate(SR); o.writeframes((np.clip(x, -1, 1) * 32767).astype(np.int16).tobytes()); o.close()


m = room(M.out()); f = F.out(); print("music peak", round(float(np.abs(m).max()), 2), "fx peak", round(float(np.abs(f).max()), 2)); save("music.wav", 0.8 * norm(np.tanh(m * 1.1))); save("fx.wav", np.tanh(f * 0.8))
