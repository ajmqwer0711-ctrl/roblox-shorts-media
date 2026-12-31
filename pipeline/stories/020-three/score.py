"""Music and sound effects of story 020, all made here.  Writes build/music.wav and build/fx.wav.
Idea: the number has a sound, three notes going down and a blow.  For Mom it is drums, low brass and thunder; every smaller mother gets the same three notes, smaller: bassoon, plucked string, music box.
Between the numbers runs one panicking line of sixteenths in A minor (cleaning), a tone higher when the whole street joins in."""
import json, os, sys, wave
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.join(HERE, "..", ".."))
from folk import *  # noqa: F401,F403

P = json.load(open(os.path.join(HERE, "plan.json"))); S = P["starts"] + [P["starts"][-1] + P["dur"][-1]]; END = S[-1]; M, F = Track(END), Track(END); L = P["line"]
w = lambda l, k=0: L[l] + P["words"][l][k][0]
def on(kind, t, g=1.0, d=None): F.add(fx(kind) if d is None else fx(kind, d), t, g)
def nz(n): return rng.standard_normal(n)


# ---------------- instruments ----------------
def pizz(n, v=0.3, d=0.42): return zither(n, d, v, 0.0) * np.exp(-T(d) * 3.2)
def reed(n, d=0.22, v=0.1, n0=None):
    t = T(d); f = hz(n) if n0 is None else hz(n) + (hz(n0) - hz(n)) * np.exp(-t * 20); ph = osc(f * (1 + 0.006 * np.sin(2 * np.pi * 5.5 * t)), d); x = sum(np.sin(ph * k) * a for k, a in ((1, 0.7), (2, 0.55), (3, 0.8), (4, 0.35), (5, 0.4), (7, 0.2))); return v * x * np.clip(t / 0.014, 0, 1) * np.clip((d - t) / 0.05, 0, 1)
def brass(n, d=0.4, v=0.1, n1=None):
    """n1: slides to that note (the news reader goes under his desk)."""
    t = T(d); x = np.zeros_like(t); e = np.clip(t / 0.02, 0, 1) * np.clip((d - t) / 0.06, 0, 1); br = 0.45 + 0.55 * np.exp(-t * 4); g = 0 if n1 is None else (n1 - n) * np.clip(t / d, 0, 1) ** 1.3
    for det in (-0.06, 0.06):
        ph = osc(hz(n + det + g) * (1 + 0.004 * np.sin(2 * np.pi * 5.8 * t) - 0.02 * np.exp(-t * 45)), d)
        for k in range(1, 12): x += np.sin(ph * k + det * 9) / k ** 0.9 * br ** (k * 0.32)
    return v * x * e
def scream(d=0.44, f0=520, g=0.5): t = T(d); f = f0 * (1 + 0.24 * np.clip(t / 0.08, 0, 1) - 0.1 * (t / d) ** 3 + 0.035 * np.sin(2 * np.pi * 11 * t)); return g * voicebox(f, (930, 1450), d, 0.42, 0.16) * np.clip(t * 60, 0, 1) * np.clip((d - t) * 12, 0, 1)
def slowno(d=1.35, g=0.55):
    """NOOOO, four times too slow."""
    t = T(d); u = t / d; f = 118 * (1 + 0.16 * np.sin(np.pi * u ** 0.7) - 0.22 * u ** 2) + 3 * np.sin(2 * np.pi * 4.2 * t); return g * voicebox(f, (430 + 90 * np.sin(np.pi * u), 860), d, 0.4, 0.12) * np.clip(t * 9, 0, 1) * np.clip((d - t) * 6, 0, 1)
def vac(d=0.55, f=172, g=0.3):
    """A vacuum cleaner that passes by."""
    t = T(d); u = t / d; p = f * (1.09 - 0.18 / (1 + np.exp(-(u - 0.5) * 14))); ph = osc(p, d); x = sum(np.sin(ph * k) / k for k in (1, 2, 3, 5, 7)) + 0.9 * norm(smoothn(nz(len(t)), 9)) + 0.25 * np.sin(ph * 11.3); return g * x * (0.25 + 0.75 * np.sin(np.pi * u) ** 1.2) * np.clip(t * 60, 0, 1) * np.clip((d - t) * 40, 0, 1)
def swish(d=0.1, g=0.2): t = T(d); x = nz(len(t)); x = smoothn(x, 4) - smoothn(x, 26); return g * norm(x) * np.sin(np.pi * t / d) ** 1.6
def snare(v=0.2): t = T(0.12); x = nz(len(t)); return v * (0.8 * (x - smoothn(x, 7)) * np.exp(-t * 34) + 0.6 * np.sin(2 * np.pi * 205 * t) * np.exp(-t * 42))
def cym(d=1.3, v=0.2): n = int(d * SR); x = nz(n); x = x - smoothn(x, 4); return v * x * np.exp(-T(d)[:n] * 3.4)
def boom(g=1.0, f=58, d=0.9): t = T(d); return g * (np.sin(2 * np.pi * (f * t + 26 * (1 - np.exp(-t * 26)) / 26 * 2)) * np.exp(-t * 4.2) + 0.35 * norm(smoothn(nz(len(t)), 60)) * np.exp(-t * 9))
def heart(t, g=1.0): u = T(0.2); x = np.sin(2 * np.pi * (66 * u - 70 * u * u)) * np.exp(-u * 21); F.add(1.0 * g * x, t); F.add(0.7 * g * x, t + 0.13)
def honk(d=0.3, f0=310, g=0.7): t = T(d); u = t / d; f = f0 * (0.8 + 0.46 * np.sin(np.pi * u ** 0.5) - 0.1 * u); x = voicebox(f, (1020 + 160 * np.sin(np.pi * u), 2050), d, 0.22, 0.12); return g * np.tanh(2.4 * x) * np.clip(t * 80, 0, 1) * np.clip((d - t) * 20, 0, 1)
def chatter(a, b, n=84, v=0.12, step=0.055):
    """Teeth."""
    t = a; k = 0
    while t < b: F.add(block(n + 3 * (k % 2), v * (0.7 + 0.3 * (k % 3 == 0))), t); t += step; k += 1


# ---------------- the number ----------------
def number(t, k):
    """k 0: Mom, 1: her mother, 2: hers, 3: hers.  The same blow, always smaller."""
    if k == 0: F.add(boom(1.15, 46, 1.1), t); on("thump", t - 0.01, 1.0); on("crash", t, 0.42); [M.add(brass(n, 0.55, 0.12), t) for n in (33, 40, 45, 46)]; M.add(deong(1.0), t); F.add(cym(0.9, 0.1), t)
    elif k == 1: F.add(boom(0.6, 92, 0.45), t); on("thump", t - 0.01, 0.5); [M.add(reed(n, 0.42, 0.13), t) for n in (45, 57, 58)]
    elif k == 2: F.add(boom(0.3, 180, 0.2), t); on("knock", t, 0.6); [M.add(pizz(n, 0.42, 0.5), t) for n in (69, 70)]; F.add(block(80, 0.5), t)
    else: [F.add(mbox(n, 1.1, 0.34), t) for n in (93, 94)]; on("tick", t, 1.0); F.add(block(104, 0.3), t)
def three(t, k, step=0.15):
    """The three notes that lead down into the next silence."""
    N = (57, 56, 51); f = {0: lambda n: brass(n - 12, 0.2, 0.09), 1: lambda n: reed(n, 0.16, 0.13), 2: lambda n: pizz(n + 12, 0.36, 0.3), 3: lambda n: mbox(n + 36, 0.7, 0.24)}[k]; [M.add(f(n), t + i * step) for i, n in enumerate(N)]


RUN = (69, 68, 69, 71, 72, 71, 72, 74, 76, 75, 76, 77, 76, 74, 72, 71, 69, 68, 69, 71, 72, 74, 76, 78, 80, 81, 83, 84, 86, 88); BASS = (45, 52, 45, 52, 41, 40, 45, 52)
def panic(a, b, up=0, st=1 / 12, v=0.2):
    k = 0; t = a
    while t < b - 0.03:
        n = RUN[k % len(RUN)] + up; M.add(pizz(n, v, 0.2), t); M.add(reed(n - 12, st * 0.9, 0.035), t)
        if k % 2 == 0: M.add(pizz(BASS[(k // 2) % 8] + up, 0.3, 0.22), t)
        M.add(snare(0.075 if k % 4 == 2 else 0.028), t); k += 1; t += st


# 0 ONE
number(0.125, 0); [on(k, 0.125 + d, g) for k, d, g in (("clink", 0.27, 0.8), ("clink", 0.33, 0.6), ("knock", 0.36, 0.5), ("pop", 0.31, 0.3))]; three(0.62, 0, 0.17); M.add(strings(45, 1.4, 0.05, 0.3, 0.3), 0.3); M.add(strings(46, 1.4, 0.04, 0.3, 0.3), 0.3)
# 1 two chips
t1 = S[1] + 0.36; on("fall", t1 - 0.02, 0.35, 0.36); F.add(block(98, 0.36), t1 + 0.4); F.add(block(95, 0.36), t1 + 0.44)
# 2 vacuum, 3 the wardrobe
panic(S[2], S[4] - 0.02); F.add(vac(0.58, 172, 0.34), S[2] - 0.02); F.add(vac(0.56, 232, 0.34), S[2] + 0.62); on("whoosh", S[2] + 0.52, 0.5, 0.2)
s = S[3]; [F.add(block(70 + 4 * (k % 2), 0.32), s + 0.02 + 0.062 * k) for k in range(8)]; [on("clink", s + a, 0.35) for a in (0.08, 0.2, 0.33)]; F.add(boom(0.8, 62, 0.5), s + 0.5); on("thump", s + 0.49, 1.2); on("crash", s + 0.5, 0.35); [(on("creak", s + a, g, 0.14), on("knock", s + a, 0.55 * g)) for a, g in ((0.6, 0.6), (0.81, 0.5), (1.02, 0.45))]; F.add(scream(0.2, 470, 0.4), s + 0.52)
# 4 TWO
h = w(1) - 0.02; M.gate(S[4], S[4] + 0.02, 0.02); number(h, 0); on("thunder", h + 0.02, 1.25, 1.2); three(h + 0.5, 0, 0.13); M.add(strings(46, 1.1, 0.06, 0.2, 0.2), h); M.add(strings(52, 1.1, 0.05, 0.2, 0.2), h)
# 5 the street
s = S[5]; panic(s, S[6] - 0.02, 2, 0.0811, 0.21); [F.add(fx("click"), s + 0.12 + 0.075 * i, 0.8) for i in range(7)]; [F.add(swish(0.09, 0.17), s + 0.105 * k + 0.02) for k in range(13)]; F.add(honk(0.24, 320, 0.5), s + 0.66); on("fall", s + 0.92, 0.75, 0.38)
# 6 the news
s = S[6]; [F.add(block(91 if k % 4 else 96, 0.2), s + 0.0833 * k) for k in range(6)]
for t, ns, d in ((0.0, (57, 64, 69, 72), 0.11), (0.125, (57, 64, 69, 72), 0.07), (0.208, (57, 64, 69, 72), 0.07), (0.29, (58, 65, 70, 74), 0.2)): [M.add(brass(n, d, 0.075), s + t) for n in ns]
[M.add(brass(n, 0.3, 0.06, n - 17), s + 0.5) for n in (57, 64, 69)]; on("leaves", s + 0.52, 1.5, 0.45); on("thump", s + 0.74, 0.55); on("squeak", s + 0.88, 0.4, 0.12); on("snap", s + 1.08, 0.7); on("knock", s + 1.09, 0.9); on("squeak", s + 1.26, 0.25, 0.14)
# 7 TWO AND A HALF
a, b = w(2) - 0.02, w(2, 3) - 0.03; F.add(boom(0.75, 52, 0.7), a); [M.add(brass(n, 0.4, 0.075), a) for n in (34, 41, 46, 47)]; on("shing", a, 1.0); on("shing", b, 1.1); on("clink", b, 0.6); F.add(boom(0.55, 58, 0.6), b); [M.add(strings(n, 1.25, 0.05, 0.25, 0.1), a) for n in (46, 52, 58)]; heart(S[7] + 1.12, 0.6)
# 8 the last sock, slowly
s = S[8]; F.add(slowno(1.38), s + 0.04); on("wind", s, 0.5, 1.45); heart(s + 0.2, 0.9); heart(s + 0.95, 0.9); M.add(strings(81, 1.5, 0.035, 0.4, 0.05), s); M.add(strings(82, 1.2, 0.03, 0.5, 0.05), s + 0.3); M.add(strings(33, 1.5, 0.06, 0.4, 0.05), s); on("rise", s + 0.55, 0.6, 0.95)
# 9 it lands
s = S[9] + 0.17; M.gate(S[9] + 0.1, S[9] + 0.12, 0.05); on("thump", s, 0.55); on("pop", s, 0.7); on("sparkle", s + 0.08, 0.8); [M.add(mbox(n, 1.3, 0.12), s + 0.08 + 0.045 * i) for i, n in enumerate((72, 76, 79, 84, 88, 91))]; [M.add(strings(n, 1.5, 0.045, 0.12, 0.6), s + 0.08) for n in (60, 64, 67)]
# 10 good boy
s = S[10]; [(on("knock", s + a, 0.32), F.add(block(62, 0.25), s + a)) for a in (0.23, 0.52, 0.8)]; on("yip", s + 0.98, 0.4); [M.add(mbox(n, 0.9, 0.09), s + 0.06 + 0.31 * i) for i, n in enumerate((79, 76, 72, 67))]
# 11 the question
s = S[11]; [M.add(pizz(n, 0.34, 0.4), s + 0.02 + 0.33 * i) for i, n in enumerate((45, 48, 47, 44, 45, 51))]; on("tick", s + 0.16, 0.5); on("tick", s + 0.34, 0.5)
# 12 the answer
s = S[12]; on("squeak", s + 0.08, 0.3, 0.12); on("squeak", s + 0.38, 0.33, 0.12); M.add(pizz(45, 0.36, 0.5), s + 0.02); M.add(pizz(52, 0.3, 0.5), s + 0.4); M.add(pizz(44, 0.36, 0.6), s + 0.8); on("cricket", s + 2.06, 0.7, 0.35)
# 13, 14, 15 smaller and smaller
h = w(6) - 0.01; number(h, 1); M.add(strings(57, 0.9, 0.03, 0.2, 0.1), h + 0.1); j = h + 0.4; on("boing", j, 0.9); F.add(scream(0.42, 640, 0.34), j - 0.02); on("thump", j + 0.2, 0.7); three(j + 0.24, 1, 0.13)
h = w(7) - 0.01; number(h, 2); j = h + 0.4; on("boing", j, 0.6); F.add(scream(0.32, 860, 0.24), j - 0.02); on("whoosh", j, 0.5, 0.22); three(j + 0.24, 2, 0.12)
h = w(8) - 0.01; chatter(S[15] + 0.02, h - 0.03, 84, 0.13); number(h, 3); j = h + 0.34; F.add(scream(0.26, 1180, 0.16), j - 0.02); on("pop", j, 0.4); on("squeak", j + 0.3, 0.35, 0.12); three(h + 0.62, 3, 0.13); chatter(j + 0.36, END - 0.12, 84, 0.14)
[F.add(snare(0.02 + 0.016 * k), END - 0.3 + 0.03 * k) for k in range(10)]

os.makedirs(os.path.join(HERE, "build"), exist_ok=True)
for name, tr in (("music", M), ("fx", F)):
    x = tr.out(); x = x / max(1.0, np.abs(x).max() / 0.98); o = wave.open(os.path.join(HERE, f"build/{name}.wav"), "wb"); o.setnchannels(1); o.setsampwidth(2); o.setframerate(SR); o.writeframes((x * 32767).astype(np.int16).tobytes()); o.close(); print(name, round(float(np.abs(x).max()), 2), "rms", round(float(np.sqrt((x ** 2).mean())), 3))
