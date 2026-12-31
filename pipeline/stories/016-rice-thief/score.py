"""Music and sound effects of story 016, placed on the shots and words of plan.json.  Writes build/music.wav and build/fx.wav.
The idea: a sneaking tune in A minor on plucked strings (the thief).  When the moon comes out the same tune turns to C major and slow, in the flute; the last shot has the
sneaking tune again, now in major: the same crime, for love.  One low bell note = one shadow; five notes = five shadows."""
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
def chord(ns, t0, d, v=0.045, **k): [M.add(strings(n, d, v, **k), t0) for n in ns]
def on(kind, t, g=1.0, d=None): F.add(fx(kind) if d is None else fx(kind, d), t, g)
def drum(t, g=0.6): M.add(deong(g), t)
def ten(t, g=1.0): on("pop", t, 0.8 * g); [M.add(mbox(n, 1.0, 0.075 * g), t + 0.05 * i) for i, n in enumerate((79, 84, 88))]; drum(t, 0.5 * g)
def tap(t0, t1, step, g=0.3, n=88):
    t = t0
    while t < t1 - 0.03: M.add(block(n, 0.14 * g / 0.3), t); t += step
def baby(t, d, g=0.3): u = T(d); f = 520 + 130 * np.sin(np.pi * u / d) + 22 * np.sin(2 * np.pi * 8 * u); F.add(g * voicebox(f, (980, 2300), d, 0.5, 0.06) * np.sin(np.pi * u / d) ** 0.4 * (0.75 + 0.25 * np.sin(2 * np.pi * 5.5 * u)), t)
def wail(t, d, f0, g=0.2): u = T(d); f = f0 * (1 + 0.16 * np.sin(np.pi * u / d) + 0.03 * np.sin(2 * np.pi * 6.5 * u)); F.add(g * voicebox(f, (760, 1250), d, 0.6, 0.12) * np.sin(np.pi * u / d) ** 0.4 * (0.72 + 0.28 * np.sin(2 * np.pi * 3.2 * u)), t)


# the sneaking tune: A minor, eight beats, and its major twin
SNEAK = [(0, 69, .5), (.5, 72, .5), (1, 71, .5), (1.5, 69, .5), (2, 64, 1), (3.5, 64, .5), (4, 67, .5), (4.5, 69, .5), (5, 67, .5), (5.5, 64, .5), (6, 62, .5), (6.5, 64, .5), (7, 57, 1)]
WARM = [(0, 72, .5), (.5, 76, .5), (1, 74, .5), (1.5, 72, .5), (2, 67, 1), (3.5, 67, .5), (4, 69, .5), (4.5, 72, .5), (5, 69, .5), (5.5, 67, .5), (6, 64, .5), (6.5, 67, .5), (7, 60, 1)]
BM, BW_ = (45, 52, 45, 52, 43, 50, 40, 47), (48, 55, 45, 52, 41, 48, 43, 48)


def sneak(t0, t1, beat=0.32, v=0.15, tune=SNEAK, bass=BM, dr=True, up=0, inst=zither):
    n = 0
    while t0 + n * 8 * beat < t1: play(inst, tune, t0 + n * 8 * beat, beat, v, t1, up, **({"vib": 0} if inst is zither else {})); n += 1
    b = 0
    while t0 + b * beat < t1 - 0.05:
        q = t0 + b * beat; M.add(twang(bass[b % 8], beat * 0.8, 0.19), q)
        if dr: M.add(block(76 if b % 2 else 81, 0.09), q + beat / 2); b % 4 == 0 and drum(q, 0.28)
        b += 1


# ---- 1. the thief
on("wind", 0, 0.45, S[1] + 0.4); on("thump", 0.42, 0.8); on("splat", 0.43, 0.25); drum(0.42, 0.7); on("creak", 0.95, 0.3, 0.35); on("creak", 1.6, 0.3, 0.35); sneak(0.45, S[3] - 0.1, 0.3, 0.17)
on("knock", S[1] + 0.28, 0.9); on("knock", S[1] + 0.5, 0.35); tp = w(1, 6) - 0.05; on("thump", tp, 0.9); [on("flap", tp + 0.2 + 0.285 * i, 0.55, 0.14) for i in range(3)]
# ---- 2. the worst part: a second thief.  The tune stops, only tiptoes; one hit when he turns round
M.gate(S[3] - 0.06, S[3]); [M.add(twang(n, 0.4, 0.2), S[3] + 0.05 + 0.24 * i) for i, n in enumerate((45, 46, 45, 46))]; [M.add(block(88 if i % 2 else 84, 0.12), S[3] + 0.17 + 0.24 * i) for i in range(4)]; on("creak", S[3] + 0.3, 0.3, 0.3)
M.gate(S[4] - 0.03, S[4] + 0.01); drum(S[4] + 0.02, 0.9); chord((45, 52, 57, 60), S[4] + 0.02, 0.8, 0.045, a=0.01, r=0.2); gr = w(2, 4); on("boing", gr, 0.45); play(zither, [(0, 69, .5), (.5, 72, .5), (1, 76, 1)], gr + 0.05, 0.2, 0.15, S[5], vib=0)
sneak(S[5] + 0.03, S[6] - 0.05, 0.29, 0.15, WARM, BW_); on("sparkle", S[5] + 0.1, 0.25)
baby(S[6] + 0.02, 0.8); [M.add(twang(n, 0.5, 0.2), S[6] + 0.08 + 0.4 * i) for i, n in enumerate((45, 43))]; M.gate(S[7] - 0.03, S[7] + 0.03); on("squeak", w(3, 9), 0.5, 0.25); on("bok", w(3, 9) + 0.25, 0.5); on("wind", S[7], 0.4, S[11] - S[7])
[on("tick", S[8] + 0.08 + 0.07 * i, 0.55) for i in range(17)]; play(zither, [(0, 60, .5), (.5, 64, .5), (1, 67, 1)], S[8] + 0.1, 0.3, 0.13, vib=0)
on("steps", S[9] + 0.05, 0.35, 0.45); on("fall", S[9] + 0.48, 0.55, 0.34); on("thump", S[9] + 0.82, 1.0); drum(S[9] + 0.82, 0.6); chord((45, 52, 60), S[10], 1.25, 0.032, a=0.2); play(mbox, [(0, 76, 1), (1, 72, 1), (2, 69, 1.6)], S[10] + 0.08, 0.34, 0.07, S[11]); on("flap", w(5, 7), 0.5, 0.3)
# ---- 3. breaking in
sneak(S[11] + 0.05, w(6, 7) + 0.1, 0.3, 0.16); on("squeak", w(6, 4), 0.25, 0.3); bd = w(6, 7) + 0.2; M.gate(bd - 0.12, bd); on("crash", bd, 1.1); on("creak", bd - 0.3, 0.7, 0.25); drum(bd, 1.0); on("bok", bd + 0.62, 0.6)
sneak(S[13] + 0.05, S[15] - 0.1, 0.24, 0.15); on("thump", w(7, 3), 0.7); on("steps", S[14], 1.1, S[15] - S[14]); on("whoosh", S[14], 0.4, 0.5)
def count(i0, tn, step=0.155, n=10):
    [M.add(mbox(60 + (0, 2, 4, 5, 7, 9, 11, 12, 14, 16)[i], 0.4, 0.085), i0 + step * i) for i in range(n)]
nn = w(8, 3); [on("flap", S[15] + 0.06 + 0.17 * i, 0.4, 0.12) for i in range(3)]; on("pop", nn, 0.7); M.add(twang(43, 0.8, 0.2), nn); [M.add(mbox(n, 1.0, 0.08), nn + 0.05 * i) for i, n in enumerate((74, 71))]; on("cluck", S[16] + 0.06, 0.4); count(S[16] + 0.05, 0, (w(8, 9) - 0.35 - S[16]) / 10); ten(w(8, 9)); M.gate(S[17] - 0.02, S[17] + 0.03); M.add(zither(56, 1.0, 0.2, 0.7, -0.05), S[17] + 0.05); M.add(twang(44, 1.0, 0.2), S[17] + 0.05); on("bok", w(9, 0) + 0.4, 0.5)
sneak(S[18] + 0.02, S[19], 0.24, 0.15); on("thump", S[18] + 0.3, 0.7); on("thump", S[18] + 0.62, 0.7); count(S[19] + 0.1, 0, 0.1); t10 = w(10, 8); on("tick", t10 - 0.6, 0.6); on("tick", t10 - 0.3, 0.6); ten(t10, 1.0); M.add(twang(39, 1.0, 0.25), t10 + 0.35)
play(zither, [(0, 64, .5), (.5, 65, .5), (1, 64, .5), (1.5, 65, .5), (2, 64, .5), (2.5, 65, .5)], S[20] + 0.05, 0.36, 0.13, S[21], vib=0); tb = w(11, 8) - 0.05; play(mbox, [(0, 72, .5), (.5, 76, .5), (1, 79, .5), (1.5, 76, .5), (2, 81, .5), (2.5, 79, 1.5)], S[21] + 0.05, 0.3, 0.1); on("pop", tb, 1.0); on("boing", tb + 0.05, 0.45); baby(tb + 0.35, 0.3, 0.13)
# ---- 4. footprints
on("wind", S[22], 0.5, S[25] - S[22]); [M.add(twang(45 - i % 3, 0.5, 0.16), S[22] + 0.12 + 0.24 * i) for i in range(6)]; chord((45, 51, 57), S[23], 1.9, 0.034, a=0.4); on("creak", S[23] + 0.05, 0.6, 0.4); [M.add(deok(0.18), S[23] + 0.6 + 0.12 * i) for i in range(8)]
tt = w(12, 14); on("rise", tt - 0.6, 0.4, 0.55); on("shing", tt, 0.6); drum(tt, 0.9); chord((44, 50, 56), tt, 0.9, 0.04, a=0.02, r=0.2); on("squeak", tt + 0.35, 0.4, 0.2)
chord((36, 44, 48), S[25], 1.1, 0.045, a=0.05, r=0.1); M.add(deong(0.9), w(13, 4)); on("thump", S[26] + 0.12, 0.7); M.add(zither(57, 0.6, 0.2, 0), S[26] + 0.12); [M.add(mbox(n, 1.6, 0.13), S[27] + 0.12) for n in (91, 96, 103)]; on("clink", S[27] + 0.12, 0.8)
play(mbox, [(0, 60, .5), (.5, 64, .5), (1, 67, .5), (1.5, 72, 1.5)], S[28] + 0.05, 0.2, 0.12); [M.add(deok(0.3), S[28] + 0.05 + 0.1 * i) for i in range(6)]; on("quack", w(13, 13) + 0.33, 0.9); fl = w(13, 13) + 0.62; on("fall", fl - 0.05, 0.4, 0.25); on("thump", fl + 0.2, 0.7); on("snore", fl + 0.3, 0.6, 0.75)
# ---- 5. no moon
on("wind", S[29], 0.8, S[37] - S[29]); sneak(S[29] + 0.05, S[31] - 0.05, 0.36, 0.12, dr=False); [on("creak", S[30] + 0.2 + 0.5 * i, 0.4, 0.3) for i in range(3)]
q = S[31] + 0.35
while q < S[34] - 0.1: on("heavy", q, 1.2, 0.3); on("thump", q, 0.55); q += 0.5
chord((33, 40, 45, 51), S[32] - 0.3, S[34] - S[32] + 0.3, 0.05, a=1.0, r=0.05); on("growl", S[33], 0.35, 1.0); th = w(16, 2); M.gate(S[34] - 0.02, S[34] + 0.04); on("shing", S[34] - 0.05, 0.35); te = P["line"][17] - 0.12; chord((44, 50, 53, 59), te, S[37] - te, 0.05, a=0.02, r=0.1); drum(te, 1.0)
q = S[35]
while q < S[37] + 0.15: M.add(deong(0.6), q); M.add(deok(0.4), q + 0.1); q += 0.2
on("steps", S[35], 1.2, S[36] - S[35]); on("heavy", S[36], 1.2, 0.85); on("rise", S[36] - 0.2, 0.6, 1.0); tc = S[37] + 0.2; M.gate(tc - 0.03, tc + 0.02); on("crash", tc, 1.5); on("thump", tc, 1.3); drum(tc, 1.2); on("leaves", tc + 0.3, 0.5, 1.6)
# ---- 6. the moon
mo = S[38] + 0.35; chord((41, 48, 53, 57), mo, 2.6, 0.034, a=1.0, r=0.6); on("shimmer", mo + 0.2, 0.5, 1.2); play(mbox, [(0, 72, 1), (1, 76, 1), (2, 79, 1), (3, 84, 2)], mo + 0.1, 0.36, 0.09); on("wind", S[38], 0.35, S[49] - S[38])
g0 = w(19, 2); M.add(zither(57, 1.4, 0.18, 0.5), g0); chord((45, 52, 57, 60), S[39] + 0.2, 1.7, 0.032, a=0.3); [(on("thump", q, 0.6), M.add(twang(n, 0.6, 0.2), q), M.add(mbox(n + 24, 0.8, 0.07), q)) for q, n in ((w(19, 3), 45), (w(19, 4), 48), (w(19, 6), 52))]
chord((43, 50, 55, 59), S[41], 1.6, 0.036, a=0.3); play(flute, [(0, 67, 1), (1, 71, 1), (2, 74, 1.5)], S[41] + 0.1, 0.36, 0.08); by = w(20, 3); M.gate(by - 0.1, by); drum(by, 0.6); M.add(mbox(76, 1.5, 0.09), by + 0.45)
# ---- 7. one shadow
on("wind", S[43], 0.3, S[46] - S[43]); chord((41, 48, 57), S[43], 1.9, 0.034, a=0.6, r=0.5); L1 = S[44] + 0.05; b = 0.62; play(flute, [(0, 72, 1), (1, 76, 1), (2, 74, 1), (3, 72, 1.8)], L1, b, 0.085); chord((45, 52, 60), L1, 2.6, 0.034, a=0.5, r=0.4)
s1 = S[45]; chord((41, 53, 60), s1, 2.6, 0.036, a=0.4, r=0.6); M.add(mbox(60, 3.0, 0.17), w(22, 11) - 0.02); M.add(mbox(48, 3.0, 0.12), w(22, 11) - 0.02); on("clink", s1 + 0.35, 0.45); chord((43, 50, 55, 59), S[46], 1.0, 0.032, a=0.3)
cry = S[47]; wail(cry + 0.02, 0.62, 330, 0.17); wail(cry + 0.72, 0.6, 350, 0.17); wail(cry + 0.1, 0.72, 190, 0.17); wail(cry + 0.86, 0.5, 200, 0.15); play(zither, [(0, 60, 1), (1, 64, 1), (2, 67, 1), (3, 72, 1)], cry, 0.36, 0.13, S[48], vib=0); chord((48, 55, 64), cry, 1.5, 0.03, a=0.1)
[on("bok", S[48] + 0.12 + 0.18 * i, 0.12) for i in range(5)]; [M.add(mbox(96, 0.3, 0.05), S[48] + 0.15 + 0.3 * i) for i in range(3)]; tq = w(23, 10); on("quack", tq + 0.02, 1.0); on("quack", tq + 0.28, 0.8); M.gate(tq - 0.05, tq + 0.1)
# ---- 8. the deal
sneak(S[49] + 0.02, S[51] + 0.55, 0.3, 0.13, WARM, BW_); on("thump", w(24, 4), 0.5); on("flap", w(24, 4), 0.5, 0.2); ten(w(24, 5), 0.6); ten(w(24, 7), 0.6); lk = w(24, 10) + 0.15; M.gate(lk - 0.02, lk + 0.05); M.add(zither(56, 0.7, 0.18, 0.7, -0.05), lk + 0.05); on("bok", lk + 0.12, 0.6)
d0 = S[52]; chord((48, 55, 60, 64), d0 + 0.05, 2.3, 0.036, a=0.2, r=0.5); [M.add(mbox(n, 2.0, 0.11), d0 + 0.12 + 0.2 * i) for i, n in enumerate((60, 64, 67, 72, 79))]; [on("clink", d0 + 0.2 + 0.37 * i, 0.4) for i in range(5)]; on("quack", d0 + 1.45, 0.28)
# ---- 9. warm
count(S[53] + 0.02, 0, (w(25, 4) - 0.1 - S[53]) / 10); ten(w(25, 4)); play(zither, [(0, 72, .5), (.5, 76, .5), (1, 79, .5), (1.5, 84, 1)], w(25, 5) - 0.05, 0.2, 0.13, vib=0); nt = w(26, 3) - 0.45; M.gate(S[55] - 0.02, S[55] + 0.1); M.add(mbox(76, 2.0, 0.08), nt); chord((41, 48, 57, 60), nt + 0.1, S[57] - nt, 0.036, a=0.8, r=0.5); on("flap", nt, 0.4, 0.3)
c1 = S[56]; play(flute, [(0, 72, 1), (1, 76, 1), (2, 74, 1), (3, 79, 2)], c1 + 0.15, 0.48, 0.095); on("flap", c1 + 0.15, 0.45, 0.4); chord((43, 50, 59, 62), c1 + 1.0, 1.1, 0.03, a=0.3)
on("wind", S[57], 0.5, END - S[57]); [on("tick", S[57] + 0.05 + 0.08 * i, 0.4) for i in range(15)]; [on("munch", S[57] + 0.2 + 0.39 * i, 0.5) for i in range(3)]; play(mbox, [(0, 72, 1), (1, 67, 1), (2, 64, 1), (3, 60, 1)], S[57] + 0.05, 0.3, 0.07)
z = S[58]; tl = w(28, 3) - 0.05; on("pop", z + 0.12, 0.5); on("whoosh", tl - 0.4, 0.4, 0.35); on("thump", tl, 0.8); drum(tl, 0.6); on("creak", tl + 0.6, 0.3, 0.3); on("creak", tl + 1.3, 0.3, 0.3); sneak(z + 0.05, END - 0.55, 0.3, 0.16, WARM, BW_); chord((48, 55, 60), tl, END - tl, 0.028, a=0.5); [M.add(mbox(n, 1.2, 0.08), END - 0.75 + 0.07 * i) for i, n in enumerate((84, 88, 91))]


def room(x, ms=(29, 37, 53, 71, 97), g=(0.22, 0.18, 0.14, 0.1, 0.07)):
    """A little air around the instruments."""
    y = x.copy()
    for m, a in zip(ms, g): n = int(m * SR / 1000); y[n:] += a * x[:-n]
    return y


def save(name, x):
    os.makedirs(os.path.join(HERE, "build"), exist_ok=True); o = wave.open(os.path.join(HERE, "build", name), "wb"); o.setnchannels(1); o.setsampwidth(2); o.setframerate(SR); o.writeframes((np.clip(x, -1, 1) * 32767).astype(np.int16).tobytes()); o.close()


m = room(M.out()); f = F.out(); print("music peak", round(float(np.abs(m).max()), 2), "fx peak", round(float(np.abs(f).max()), 2)); save("music.wav", 0.8 * norm(np.tanh(m * 1.1))); save("fx.wav", np.tanh(f * 0.8))
