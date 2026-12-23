"""Music and sound effects of story 013, placed on the shots and words of plan.json.  Writes build/music.wav and build/fx.wav.
The idea: Walt hums a small waltz while he knits.  The tune is never allowed to finish: it breaks off when the wool runs out, when the door slams and in the rain.
Only when the boy is in his arms do we hear its last note."""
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


def chord(ns, t0, d, v=0.03, **k):
    for n in ns: M.add(strings(n, d, v, **k), t0)


def on(kind, t, g=1.0, d=None): F.add(fx(kind) if d is None else fx(kind, d), t, g)


# if you're | lost, | wear | this ...  |  I'll | find | you
LULL = [(0, 67, 2), (2, 76, 1), (3, 74, 2), (5, 72, 1), (6, 69, 1), (7, 72, 1), (8, 76, 1), (9, 74, 3), (12, 67, 2), (14, 76, 1), (15, 77, 2), (17, 76, 1), (18, 74, 1), (19, 71, 1), (20, 74, 1), (21, 72, 3)]
HARM = ((48, 55, 64), (43, 53, 59), (45, 52, 60), (43, 55, 59), (48, 55, 64), (41, 53, 57), (43, 53, 59), (48, 55, 64))
MIN = [(b, {76: 75, 69: 68, 71: 71}.get(n, n), d) for b, n, d in LULL]  # the same tune in C minor


def waltz(t0, t1, beat, v=0.12, inst=zither, tune=LULL, up=0, bar0=0, pah=True, v2=None):
    """Melody plus oom-pah-pah, from bar bar0 of the tune until t1."""
    kw = {"vib": 0} if inst is zither else {}
    play(inst, [(b - 3 * bar0, n, d) for b, n, d in tune if b >= 3 * bar0], t0, beat, v, t1, up, **kw); i = 0
    while t0 + 3 * i * beat < t1 - 0.05:
        c = HARM[(bar0 + i) % 8]; q = t0 + 3 * i * beat; M.add(zither(c[0] - 12 + up, 2 * beat, (v2 or v) * 1.25, 0), q)
        if pah:
            for k in (1, 2):
                if q + k * beat < t1 - 0.05: [M.add(zither(n + up, 0.35, (v2 or v) * 0.42, 0), q + k * beat) for n in c[1:]]
        i += 1


def pads(t0, beat, bars, v=0.026, up=0, a=0.3, n=99):
    for i, b in enumerate(bars): chord([x + up for x in HARM[b]], t0 + 3 * i * beat, 3 * beat, v, a=a, r=0.45)


def knit(t0, t1, gap=0.12, g=0.5):
    k = 0
    while t0 + k * gap < t1: on("needle", t0 + k * gap, g * (1.0 if k % 2 else 0.7)); k += 1


def warm(i0, i1, g=0.6): on("fire", S[i0], g, S[i1] - S[i0])


# ---- 1. my daughter's scarf
on("rain", 0.0, 0.85, S[2]); play(mbox, LULL[:4], 0.05, 0.3, 0.1); chord((45, 52, 60), 0.0, 1.5, 0.028, a=0.2)
sn = w(1, 3) - 0.02; on("sneeze", sn - 0.24, 0.9); on("whimper", S[1] + 0.05, 0.3, 0.35); M.gate(S[1] - 0.02, S[2]); M.add(zither(60, 0.6, 0.18, 0), sn + 0.36); M.add(zither(48, 0.8, 0.2, 0), sn + 0.36)
# ---- 2. he knits, she wanders off
bt = (S[5] - S[2]) / 9; waltz(S[2], S[5], bt, 0.13); play(mbox, LULL, S[2], bt, 0.045, S[5], up=12); warm(2, 3); knit(S[2] + 0.05, S[3] - 0.05); on("quack", S[3] + 0.12, 0.6); on("quack", S[3] + 0.42, 0.5); on("quack", S[3] + 0.6, 0.45); on("quack", S[3] + 0.86, 0.5)
for k in range(5): on("munch", S[4] + 0.08 + 0.14 * k, 0.5)
on("splat", S[4], 0.3)
e = w(3, 2) + 0.06; waltz(S[5], e - 0.02, bt, 0.13, bar0=3); knit(S[5] + 0.03, e, 0.11); M.gate(e, e + 0.02); on("pop", e, 0.9); M.add(zither(64, 0.9, 0.2, 1.0, 0.12), e + 0.02); on("cricket", e + 0.2, 0.7, S[6] - e - 0.2); warm(5, 8)
b6 = (S[7] - S[6]) / 6; waltz(S[6], S[7] - 0.05, b6, 0.13, bar0=4); knit(S[6] + 0.03, w(3, 9) + 0.12, 0.085, 0.45)
for k, n in ((7, 79), (8, 83), (9, 88)): M.add(mbox(n, 1.2, 0.12), w(3, k) - 0.02)
on("boing", w(3, 9) + 0.2, 0.3)
# ---- 3. if you're ever lost, wear this
b7 = 0.42; play(mbox, LULL, S[7] + 0.02, b7, 0.09, S[9]); play(strings, [(b, n - 12, d) for b, n, d in LULL], S[7] + 0.02, b7, 0.03, S[9] - 0.1, a=0.14); pads(S[7], b7, (0, 1, 2), 0.022); on("whoosh", w(4, 7) - 0.1, 0.3, 0.25)
for k in range(5): M.add(block(76 + 3 * (k % 2), 0.07), S[8] + 0.06 + 0.14 * k)
on("pop", w(4, 10), 0.5); on("sparkle", w(4, 11) - 0.04, 0.3)
for k, x in enumerate((0.0, 0.17, 0.34, 0.5)): on("pop", S[9] + x, 0.6); M.add(zither((60, 64, 67, 72)[k], 0.5, 0.18, 0), S[9] + x)
# ---- 4. the fight
chord((36, 48, 51, 55), S[10], 1.7, 0.034, a=0.1, r=0.3); M.add(zither(36, 1.2, 0.3, 0), S[10]); a = w(5, 6) - 0.1; M.add(zither(48, 0.5, 0.22, 0), a); M.add(zither(51, 0.5, 0.22, 0), a + 0.1); on("whoosh", a + 0.36, 0.3, 0.2); on("thump", a + 0.42, 0.5); warm(10, 12)
chord((36, 47, 53, 56), S[11], 0.9, 0.04, a=0.04, r=0.1); M.add(deong(0.6), S[11] + 0.1); on("whoosh", S[11] + 0.02, 0.5, 0.2)
sl = w(6, 6) - 0.02; on("wind", S[12], 0.9, sl - S[12] + 0.05); on("steps", S[12], 0.3, 0.7); play(strings, MIN[:3], S[12], 0.36, 0.05, sl, up=-12, a=0.1); on("thump", sl, 1.1); on("knock", sl, 0.9); on("crash", sl, 0.25); on("knock", sl + 0.09, 0.5); M.gate(sl - 0.01, S[13] + 0.2)
on("creak", S[13] + 0.02, 0.7, 0.3); on("wind", S[13] + 0.1, 1.0, S[15] - S[13] - 0.1); on("heavy", S[13] + 0.3, 0.3, 0.4); play(mbox, MIN[:12], S[13] + 0.45, 0.46, 0.08, S[15] - 0.25); chord((36, 48, 55), S[14], 2.2, 0.026, a=0.6)
# ---- 5. looking for red
li = w(8, 2) - 0.02; on("whoosh", S[15] + 0.12, 0.45, 0.25); on("click", li, 0.8); on("rise", li - 0.2, 0.3, 0.25)
q = (S[17] - S[15]) / 8; [(M.add(deong(0.42), S[15] + 2 * i * q), M.add(deok(0.2), S[15] + (2 * i + 1) * q), M.add(twang((36, 36, 43, 36)[i], 0.6, 0.26), S[15] + 2 * i * q)) for i in range(4)]
b16 = (S[17] - S[16]) / 9; play(zither, MIN, S[16], b16, 0.15, S[17], vib=0); play(strings, [(b, n - 12, d) for b, n, d in MIN], S[16], b16, 0.036, S[17], a=0.06); on("heavy", S[16], 0.5, S[17] - S[16]); on("flap", S[16] + 0.05, 0.3, 0.3); on("whoosh", S[16] + (S[17] - S[16]) / 2, 0.2, 0.4); on("wind", S[17] - 0.45, 0.5, 0.45)
h = w(9, 2) + 0.05; on("tick", S[17] + 0.1, 0.5); M.add(zither(60, 0.5, 0.14, 0), S[17]); M.add(zither(63, 0.5, 0.14, 0), S[17] + 0.22); on("clink", h, 0.9); on("splat", h + 0.05, 0.8); on("whirr", h, 1.6, S[18] - h); M.add(zither(54, 0.8, 0.2, 1.0, -0.1), h)
on("heavy", S[18], 0.6, 0.4); on("squeak", S[18] + 0.42, 0.5, 0.2); M.add(block(84, 0.18), S[18] + 0.45); on("cricket", S[18] + 0.55, 0.8, 0.5)
tu = w(9, 8) - 0.16; [on("knock", S[19] + 0.08 + 0.285 * k, 0.35) for k in range(int((tu - S[19]) / 0.285))]; M.add(zither(60, 0.5, 0.14, 0), S[19]); M.add(zither(63, 0.5, 0.14, 0), S[19] + 0.3); M.add(zither(66, 0.5, 0.14, 0), S[19] + 0.6); on("whoosh", tu, 0.5, 0.2); chord((36, 42, 48, 54), tu + 0.12, 0.6, 0.05, a=0.02, r=0.2); on("thump", tu + 0.14, 0.8); on("growl", tu + 0.2, 0.5, 0.55)
# ---- 6. twelve years, then three white stripes
on("rain", S[20], 1.6, S[24] - S[20]); on("thunder", S[20] + 0.05, 0.5, 1.6); chord((36, 48, 51), S[20], 1.6, 0.03, a=0.25); [M.add(mbox(n, 1.8, 0.12), w(10, 6 + k) - 0.03) for k, n in enumerate((75, 79, 84))]; on("rise", w(10, 6) - 0.5, 0.45, 0.5); chord((44, 51, 56, 60), w(10, 6), 1.3, 0.034, a=0.1); on("whimper", w(10, 8) + 0.15, 0.4, 0.45)
on("whoosh", S[22] + 0.02, 0.4, 0.3); [M.add(deong(0.5 if k % 2 == 0 else 0.3), S[22] + (0.0, 0.2)[k % 2] + 0.7 * (k // 2)) for k in range(6)]; chord((36, 47, 53), S[22], 2.2, 0.03, a=0.2); on("steps", S[23] + 0.1, 0.22, 1.1); play(mbox, MIN[:4], S[23] + 0.35, 0.3, 0.055)
# ---- 7. so I took him home
on("rain", S[24], 1.2, S[26] - S[24]); on("whimper", S[24] + 0.1, 0.6, 0.55); [on("tick", w(12, 2) + 0.05 * k, 0.45) for k in range(8)]; chord((45, 52, 57), S[24], 1.1, 0.026, a=0.3); on("yip", S[25] + 0.8, 0.5)
b25 = 0.3; waltz(S[25], S[26], b25, 0.12); play(mbox, LULL, S[25], b25, 0.05, S[26], up=12); on("heavy", S[25], 0.35, S[26] - S[25])
M.gate(S[26] - 0.02, S[26]); on("click", S[26] + 0.03, 1.0); play(twang, [(0, 40, 2), (2, 41, 2), (4, 40, 2), (6, 41, 1.6)], S[26] + 0.03, 0.36, 0.26, S[28] - 0.1); [on("tick", S[26] + 0.35 + 0.5 * k, 0.7) for k in range(4)]; on("thump", w(13, 3), 0.35); on("whoosh", S[27] + 0.12, 0.2, 0.15); on("whoosh", S[27] + 0.74, 0.2, 0.15); on("whimper", S[27] + 0.85, 0.25, 0.3)
# ---- 8. posters
for i in range(14): x = S[28] + 0.03 + 0.045 * i; on("flap", x, 0.25, 0.12); M.add(zither((60, 62, 64, 67, 69, 72, 74, 76, 79, 81, 84, 86, 88, 91)[i], 0.4, 0.09, 0), x)
on("thump", S[28] + 0.72, 0.7); [on("knock", x, 0.5) for x in (w(14, 6) - 0.05, w(14, 7), w(14, 7) + 0.22)]
b29 = (S[31] - S[29]) / 10; waltz(S[29], S[31] - 0.62, b29, 0.12, up=5); on("pop", S[30] + 0.05, 0.4); on("yip", S[30] + 0.25, 0.5); on("sparkle", S[30] + 0.1, 0.35); on("yip", S[30] + 0.95, 0.4); [on("pop", S[30] + 0.15 + 0.21 * k, 0.22) for k in range(6)]; M.gate(S[31] - 0.64, S[31] - 0.5); M.add(zither(53, 1.0, 0.2, 1.0, -0.12), S[31] - 0.5)
on("thump", S[31] + 0.12, 0.45); on("thump", S[31] + 0.3, 0.95); on("creak", S[31] + 0.32, 0.4, 0.3)
b32 = 0.46; play(mbox, LULL[:9], S[32], b32, 0.085, S[34] - 0.1); play(flute, LULL[:9], S[32], b32, 0.05, S[34] - 0.1); pads(S[32], b32, (0, 1), 0.024)
for i in range(4): on("whoosh", S[32] + i * (S[33] - S[32]) / 4 - 0.06, 0.16, 0.2); on("pop", S[32] + i * (S[33] - S[32]) / 4, 0.25)
on("wind", S[33], 0.5, S[34] - S[33]); on("whoosh", S[33] + 0.72, 0.4, 0.55)
# ---- 9. and he ran
warm(34, 35, 0.8); on("snore", S[34] + 0.02, 0.4, 0.95); a34, b34 = w(17, 4), w(17, 5) - 0.04; [on("munch", a34 - 0.25 + 0.16 * k, 0.6) for k in range(5)]; M.gate(S[34], S[34] + 0.02); chord((55, 56), b34, 0.55, 0.035, a=0.02, r=0.1); on("pop", b34, 0.5)
on("crash", S[35] + 0.2, 0.32); on("thump", S[35] + 0.2, 0.9); on("bark", S[36] + 0.02, 0.6); on("bark", S[37] - 0.4, 0.6); on("wind", S[35], 0.65, S[41] - S[35])
bc = 0.19; i = 0
while S[35] + 0.2 + i * bc < S[37] - 0.03: x = S[35] + 0.2 + i * bc; M.add(deong(0.4), x) if i % 2 == 0 else M.add(deok(0.18), x); M.add(zither((48, 55, 51, 55, 47, 55, 50, 55)[i % 8], 0.4, 0.13, 0), x); i += 1
play(strings, MIN, S[35] + 0.2, bc, 0.05, S[37], a=0.05); on("heavy", S[36], 0.5, S[37] - S[36])
chord((48, 55, 58), S[37], 1.5, 0.026, a=0.3); play(mbox, MIN[:3], S[37] + 0.1, 0.42, 0.07); on("whimper", S[37] + 0.5, 0.35, 0.4); on("whoosh", S[38], 0.5, 0.25); on("growl", S[38] + 0.1, 0.35, 0.8); M.add(deong(0.6), S[38]); chord((36, 42, 48), S[38], 2.4, 0.032, a=0.1)
sw = w(20, 6) + 0.12; on("heavy", S[39], 0.45, 0.6); on("creak", sw - 0.02, 0.4, 0.25); chord((44, 51, 56, 60, 63), sw, 1.2, 0.03, a=0.12); M.add(mbox(84, 1.6, 0.06), sw + 0.08)
# ---- 10. soup
f41 = S[41]; [(on("thump", f41 + x + 0.13, 0.7), on("clink", f41 + x + 0.13, 0.8), M.add(zither(n, 0.7, 0.2, 0), f41 + x + 0.13)) for x, n in ((0.06, 55), (0.2, 60), (0.36, 67))]; warm(41, 46, 0.9); M.gate(S[41] - 0.02, S[41])
b42 = (w(21, 9) - S[42]) / 6; waltz(S[42], w(21, 9) - 0.05, max(0.2, b42), 0.11, bar0=4); on("leaves", w(21, 5) - 0.1, 0.35, 0.35); on("pop", w(21, 5) - 0.02, 0.5)
for x in (w(21, 9) - 0.02, w(21, 11) - 0.05): on("knock", x, 1.0); on("tick", x, 0.7); M.add(zither(60, 0.4, 0.18, 0), x)
sp = w(21, 12) - 0.02; [M.add(zither(n, 0.6, 0.16, 0), sp + 0.07 * k) for k, n in enumerate((64, 67, 72))]; on("whoosh", sp, 0.3, 0.2)
[on("munch", S[44] + 0.05 + 0.18 * k, 0.6) for k in range(2)]; lk = w(22, 2) - 0.02; play(mbox, [(0, 67, 2), (2, 76, 1), (3, 74, 3)], lk, 0.34, 0.085); chord((45, 52, 57, 60), lk + 0.1, 2.3, 0.02, a=0.8)
# ---- 11. silence
r0 = S[46] + 0.2; on("clink", r0 + 0.2, 1.1); on("splat", r0 + 0.2, 0.35); on("fire", S[46], 0.5, S[48] - S[46]); M.gate(S[46] - 0.1, S[46] + 0.02); M.add(deong(0.55), S[47] + 0.02); M.add(deong(0.35), S[47] + 0.2); M.add(deong(0.55), S[47] + 0.42); M.add(deong(0.35), S[47] + 0.6); M.add(mbox(79, 1.4, 0.06), S[47] + 0.02); M.add(mbox(79, 1.6, 0.06), S[47] + 0.42)
# ---- 12. he looked lost
warm(48, 51, 0.8); b48 = 0.56; play(zither, MIN[:12], S[48] + 0.05, b48, 0.1, S[51] - 0.4); pads(S[48], b48, (2, 5, 6), 0.022, a=0.6)
on("flick", S[51], 0.9); on("rain", S[51], 1.3, S[52] - S[51]); on("yip", S[51] + 0.5, 0.45); warm(52, 53, 0.7); chord((45, 52, 57, 60), S[51], 2.4, 0.024, a=0.5); M.add(mbox(72, 1.8, 0.07), S[51] + 0.1); M.add(mbox(76, 1.8, 0.07), S[52] + 0.5); M.add(mbox(79, 1.8, 0.07), S[52] + 1.1)
on("flick", S[53], 0.7); on("shimmer", S[53] + 0.05, 0.22, 0.8); b53 = 0.42; t = S[53] + 0.04; play(mbox, LULL, t, b53, 0.1, S[55] + 0.35); play(flute, LULL, t, b53, 0.07, S[55] - 0.2); play(strings, [(b, n - 12, d) for b, n, d in LULL], t, b53, 0.03, S[55], a=0.14); pads(t, b53, (0, 1, 2), 0.024)
on("whoosh", w(27, 4) - 0.1, 0.3, 0.25)
# ---- 13. sorry I'm late
warm(55, 64, 0.65); b55 = 0.6; play(mbox, [(b, n, d) for b, n, d in LULL if b < 9], S[55] + 0.5, b55, 0.065, S[57] - 0.2); pads(S[55], 0.75, (2, 5), 0.024, a=0.8); on("whimper", S[56] + 1.0, 0.18, 0.4)
chord((43, 53, 59), S[57], 2.9, 0.026, a=0.9, r=0.3); play(mbox, [(0, 74, 1), (1, 71, 1), (2, 74, 1)], w(31, 0) - 0.05, 0.42, 0.08); M.gate(S[59] - 0.16, S[59] + 0.18)
hug = S[59] + 0.2; bh = (S[61] - hug) / 9; H2 = [(0, 72, 3), (3, 79, 2), (5, 76, 1), (6, 77, 1), (7, 76, 1), (8, 74, 1)]
on("thump", hug, 0.5); on("yip", hug + 0.45, 0.4); chord((36, 48, 55, 60, 64, 67), hug, 3 * bh, 0.042, a=0.12); chord((41, 53, 57, 60, 65), hug + 3 * bh, 3 * bh, 0.036, a=0.2); chord((43, 50, 55, 59, 65), hug + 6 * bh, 3 * bh, 0.034, a=0.2)
play(strings, H2, hug, bh, 0.05, a=0.1); play(flute, H2, hug, bh, 0.1); play(mbox, H2, hug, bh, 0.06, up=12); on("creak", w(32, 4) - 0.02, 0.4, 0.2); on("pop", w(32, 4), 0.35)
# ---- 14. again
b61 = (S[62] - S[61]) / 6; waltz(S[61], S[62], b61, 0.14); play(flute, LULL, S[61], b61, 0.08, S[62]); pads(S[61], b61, (0, 1), 0.026); knit(S[61], S[62], 0.1, 0.4); on("yip", S[61] + 0.6, 0.35)
e = w(33, 2) + 0.06; waltz(S[62], e - 0.02, 0.28, 0.13, bar0=3); knit(S[62] + 0.03, e, 0.11); on("pop", e, 0.9); M.gate(e, e + 0.02); M.add(zither(64, 0.9, 0.2, 1.0, 0.12), e + 0.02); on("cricket", e + 0.18, 0.7, S[63] - e - 0.18)
knit(S[63] + 0.02, S[63] + 0.52, 0.075, 0.45); [M.add(mbox(n, 1.0, 0.11), S[63] + x) for x, n in ((0.12, 79), (0.28, 83), (0.44, 88))]; on("boing", S[63] + 0.68, 0.45); on("boing", S[63] + 0.97, 0.4); M.add(zither(55, 0.5, 0.2, 0), S[63] + 0.68); M.add(zither(60, 0.5, 0.2, 0), S[63] + 0.97); on("yip", S[63] + 1.08, 0.5)
t = S[64]; chord((48, 55, 60, 64), t, 1.0, 0.036, a=0.1, r=0.3); play(mbox, [(0, 74, 1), (1, 71, 1), (2, 72, 2)], t + 0.02, 0.24, 0.1); on("bark", t + 0.5, 0.4)


def room(x, ms=(29, 37, 53, 71, 97), g=(0.22, 0.18, 0.14, 0.1, 0.07)):
    """A little air around the instruments."""
    y = x.copy()
    for m, a in zip(ms, g): n = int(m * SR / 1000); y[n:] += a * x[:-n]
    return y


def save(name, x):
    os.makedirs(os.path.join(HERE, "build"), exist_ok=True); o = wave.open(os.path.join(HERE, "build", name), "wb"); o.setnchannels(1); o.setsampwidth(2); o.setframerate(SR); o.writeframes((np.clip(x, -1, 1) * 32767).astype(np.int16).tobytes()); o.close()


m = room(M.out()); f = F.out(); print("music peak", round(float(np.abs(m).max()), 2), "fx peak", round(float(np.abs(f).max()), 2)); save("music.wav", 0.8 * norm(np.tanh(m * 1.1))); save("fx.wav", np.tanh(f * 0.8))
