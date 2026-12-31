"""Music and sound effects of story 018 (no voice), all made here.  Writes build/music.wav and build/fx.wav.
Idea: a sneaking bass in A minor on a ticking clock (one tick every half second of the stopwatch); it is pushed up a step with every new hiding place, stops dead before the bite, and turns into a fanfare in C."""
import json, os, sys, wave
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.join(HERE, "..", ".."))
from folk import *  # noqa: F401,F403

P = json.load(open(os.path.join(HERE, "plan.json"))); S = P["starts"] + [P["starts"][-1] + P["dur"][-1]]; END = S[-1]; M, F = Track(END), Track(END)
def on(kind, t, g=1.0, d=None): F.add(fx(kind) if d is None else fx(kind, d), t, g)
def nz(n): return rng.standard_normal(n)


# ---------------- instruments made for this one ----------------
def pizz(n, v=0.3, d=0.42): return zither(n, d, v, 0.0) * np.exp(-T(d) * 3.2)
def reed(n, d=0.22, v=0.1, n0=None):
    """Cheeky bassoon."""
    t = T(d); f = hz(n) if n0 is None else hz(n) + (hz(n0) - hz(n)) * np.exp(-t * 20); ph = osc(f * (1 + 0.006 * np.sin(2 * np.pi * 5.5 * t)), d); x = sum(np.sin(ph * k) * a for k, a in ((1, 0.7), (2, 0.55), (3, 0.8), (4, 0.35), (5, 0.4), (7, 0.2))); return v * x * np.clip(t / 0.014, 0, 1) * np.clip((d - t) / 0.05, 0, 1)
def brass(n, d=0.4, v=0.1, wah=0.0):
    t = T(d); x = np.zeros_like(t); e = np.clip(t / 0.03, 0, 1) * np.clip((d - t) / 0.06, 0, 1); br = 0.45 + 0.55 * np.exp(-t * 5) if not wah else 0.25 + 0.75 * np.sin(np.pi * np.clip(t / d, 0, 1)) ** 2
    for det in (-0.05, 0.05):
        ph = osc(hz(n + det) * (1 + 0.004 * np.sin(2 * np.pi * 5.8 * t) - 0.02 * np.exp(-t * 45)), d)
        for k in range(1, 12): x += np.sin(ph * k + det * 9) / k ** 0.9 * br ** (k * 0.32)
    return v * x * e
def crunch(g=1.0, d=0.34, seed=1, body=1.0):
    """A chip between the teeth: many tiny cracks, thick at first."""
    r = np.random.default_rng(seed); x = np.zeros(int((d + 0.08) * SR)); n = int(64 * g ** 0.4)
    for a, q in zip(np.sort(r.beta(1.0, 3.4, n)) * d, r.uniform(0.25, 1.0, n)):
        u = T(0.03); f = r.uniform(1500, 6200); c = (0.8 * (lambda y: y - smoothn(y, 5))(r.standard_normal(len(u))) + 0.7 * np.sin(2 * np.pi * f * u + r.uniform(0, 6))) * np.exp(-u * r.uniform(160, 520)); i = int(a * SR); x[i:i + len(u)] += q * c * (1.25 - a / d)
    t = T(d); lo = body * (0.9 * np.sin(2 * np.pi * (175 * t - 160 * t * t)) * np.exp(-t * 34) + 0.6 * norm(smoothn(r.standard_normal(len(t)), 16)) * np.exp(-t * 26)); x[: len(t)] += lo * 1.5; return 0.55 * g * np.tanh(1.1 * x)
def buzzer(d=0.42): t = T(d); x = np.sign(np.sin(2 * np.pi * 116 * t)) + np.sign(np.sin(2 * np.pi * 123 * t)) + 0.6 * np.sign(np.sin(2 * np.pi * 233 * t)); return 0.17 * smoothn(x, 9) * np.clip(t * 90, 0, 1) * np.clip((d - t) * 30, 0, 1)
def scream(d=0.44, f0=520): t = T(d); f = f0 * (1 + 0.24 * np.clip(t / 0.08, 0, 1) - 0.1 * (t / d) ** 3 + 0.035 * np.sin(2 * np.pi * 11 * t)); return 0.5 * voicebox(f, (930, 1450), d, 0.42, 0.16) * np.clip(t * 60, 0, 1) * np.clip((d - t) * 12, 0, 1)
def huh(d=0.12, f0=300, f1=430): t = T(d); return 0.32 * voicebox(f0 + (f1 - f0) * t / d, (640, 1200), d, 0.6, 0.2) * np.sin(np.pi * t / d) ** 0.6
def blowout(d=0.36): t = T(d); f = 330 + 260 * np.clip(t / 0.09, 0, 1) + 16 * np.sin(2 * np.pi * 33 * t); return 0.3 * voicebox(f, (1250, 2700), d, 0.25, 0.12) * np.clip(t * 50, 0, 1) * np.clip((d - t) * 22, 0, 1) * (0.75 + 0.25 * np.sin(2 * np.pi * 33 * t))
def crash_cym(d=1.3, v=0.2): n = int(d * SR); x = nz(n); x = x - smoothn(x, 4); return v * x * np.exp(-T(d)[:n] * 3.4)
def snare(v=0.2): t = T(0.12); x = nz(len(t)); return v * (0.8 * (x - smoothn(x, 7)) * np.exp(-t * 34) + 0.6 * np.sin(2 * np.pi * 205 * t) * np.exp(-t * 42))
def bowl(d=1.5, v=0.2): t = T(d); return v * (1 - np.exp(-t * 60)) * sum(a * np.sin(2 * np.pi * f * t + 0.3 * np.sin(2 * np.pi * 3.1 * t)) * np.exp(-t * q) for f, a, q in ((262, 1, 0.9), (264.2, .7, 0.9), (711, .45, 1.6), (1322, .2, 2.6)))
def engine(d): t = T(d); return 0.16 * norm(voicebox(58 + 26 * t / d + 3 * np.sin(2 * np.pi * 7 * t), (180, 420), d, 0.3, 0.2)) * np.clip(t * 8, 0, 1) * np.clip((d - t) * 10, 0, 1) * (0.45 + 0.55 * t / d)
def honk(d=0.13): t = T(d); return 0.2 * (np.tanh(2.5 * np.sin(2 * np.pi * 392 * t)) + np.tanh(2.5 * np.sin(2 * np.pi * 494 * t))) * np.clip(t * 90, 0, 1) * np.clip((d - t) * 60, 0, 1)
def heart(t, g=1.0): u = T(0.2); x = np.sin(2 * np.pi * (66 * u - 70 * u * u)) * np.exp(-u * 21); F.add(1.0 * g * x, t); F.add(0.7 * g * x, t + 0.13)


# ---------------- the clock: beep, then tick and tock, twice a second, until the bite ----------------
F.add(2.6 * fx("beep"), 1.0); F.add(1.6 * np.sin(2 * np.pi * 990 * T(0.16)) * 0.2 * np.exp(-T(0.16) * 14), 1.0)
for k in range(1, 22): t = 1.0 + 0.5 * k; F.add(block(96 if k % 2 == 0 else 91, 0.3 if k % 2 == 0 else 0.2), t, 1.25 if 4.75 <= t < 5.7 or t >= 10.5 else 0.8)


# ---------------- the groove ----------------
def groove(a, b, up=0, lead=None, v=0.34, hat=0.05):
    BASS = (45, None, 52, None, 45, 48, 50, 51); k = 0; t = a
    while t < b - 0.02:
        n = BASS[k % 8]
        if n: M.add(pizz(n + up, v), t); M.add(pizz(n + up + 12, v * 0.35), t)
        if k % 2: M.add(pizz(57 + up, 0.09, 0.2), t); M.add(pizz(60 + up, 0.09, 0.2), t); M.add(pizz(64 + up, 0.09, 0.2), t)
        x = nz(int(0.03 * SR)); M.add(hat * (x - smoothn(x, 4)) * np.exp(-T(0.03)[: len(x)] * 130), t + (0.0 if k % 2 else 0.125)); k += 1; t += 0.25
    for q, n, d in lead or (): M.add(reed(n + up, d, 0.1), a + q)


# S0 slam, two proud chords
on("whoosh", 0.02, 1.0, 0.26); on("thump", 0.24, 1.1); F.add(crash_cym(0.9, 0.16), 0.25); on("crash", 0.25, 0.5)
for t, ns in ((0.5, (60, 64, 67)), (0.75, (65, 69, 72))): [M.add(brass(n, 0.2, 0.055), t) for n in ns]
[M.add(brass(n, 0.24, 0.06), 1.0) for n in (55, 62, 67, 71)]
# S1 the dog: silence, a bass, a glint
M.add(pizz(45, 0.5, 0.6), 1.25); M.add(pizz(44, 0.46, 0.6), 1.5); M.add(reed(45, 0.4, 0.14, 47), 1.75); on("shing", 1.86, 1.0); M.add(pizz(52, 0.3), 2.125)
# S2 sofa
groove(2.25, 3.5, 0, ((0.0, 69, .12), (0.125, 71, .12), (0.25, 72, .2), (0.75, 76, .12), (0.875, 75, .12), (1.0, 72, .2))); on("boing", 2.6, 0.7); on("leaves", 2.62, 1.3, 0.3); on("leaves", 2.88, 1.6, 0.34); F.add(huh(), 2.86, 0.9)
# S3 the ear
M.add(pizz(45, 0.42, 0.5), 3.5); M.add(pizz(46, 0.4, 0.4), 3.75)
for i, (t, g) in enumerate(((3.83, 1.5), (4.2, 1.15), (4.5, 1.15))): F.add(crunch(g, 0.36, 3 + i), t - 0.01); [F.add(crunch(0.3, 0.12, 20 + i * 3 + j, 0.3), t + 0.17 + 0.07 * j) for j in range(2)]
# S4 the closet
on("thump", 4.74, 0.6); on("creak", 4.75, 0.35, 0.3); heart(5.02, 0.35)
for i, n in enumerate((88, 95)): F.add(mbox(n, 0.7, 0.22), 5.25 + 0.06 * i)
M.add(strings(57, 0.75, 0.05, 0.3, 0.1), 5.0); M.add(strings(63, 0.45, 0.05, 0.2, 0.1), 5.28); on("squeak", 5.47, 0.45, 0.2); on("click", 5.72, 0.9); F.add(scream(0.46, 500), 5.75, 1.15); [M.add(brass(n, 0.3, 0.07), 5.75) for n in (45, 57, 63, 66)]; on("bark", 6.02, 0.55)
# S5 the fridge
groove(6.25, 6.4, 1); on("snap", 6.36, 0.4); on("whoosh", 6.34, 0.7, 0.25); F.add(blowout(0.4), 6.5, 1.0); [M.add(mbox(n, 0.9, 0.09), 6.5 + 0.06 * i) for i, n in enumerate((73, 77, 80, 85, 89))]; [M.add(brass(n, 0.3, 0.05), 6.5) for n in (61, 65, 68)]; on("yip", 6.88, 0.8); on("thump", 7.13, 1.1); on("clink", 7.16, 0.7); on("clink", 7.24, 0.4); on("gulp", 7.33, 0.8)
# S6 the chase: gallop in B minor under an ice-cream tune in D
for k in range(12):
    t = 7.5 + 0.125 * k; n = (47, 54, 54, 47, 54, 54, 47, 54, 50, 52, 54, 57)[k]; M.add(pizz(n, 0.3, 0.2), t); M.add(snare(0.07 if k % 2 else 0.12), t)
for q, n in ((0, 81), (.125, 86), (.25, 90), (.375, 86), (.5, 88), (.625, 85), (.75, 86), (.875, 90), (1.0, 93), (1.125, 90), (1.25, 88), (1.375, 86)): F.add(mbox(n, 0.5, 0.17 + 0.09 * q), 7.5 + q)
F.add(engine(1.5), 7.5, 1.0); F.add(honk(), 7.92); F.add(honk(0.2), 8.1); on("steps", 7.5, 0.7, 1.45); F.add(scream(0.8, 470), 8.02, 0.5); on("whoosh", 8.8, 0.8, 0.35)
# S7 the mountain
M.gate(8.97, 9.0); F.add(bowl(1.0, 0.34), 9.0); on("wind", 9.0, 0.45, 1.0); M.add(flute(79, 0.4, 0.06, 76), 9.04); [M.add(strings(n, 0.6, 0.04, 0.12, 0.2), 9.0) for n in (60, 67, 72)]
on("fall", 9.42, 1.0, 0.56); on("splat", 9.97, 0.8); on("thump", 9.98, 1.0); on("boing", 10.02, 0.4); on("bark", 10.2, 0.7); F.add(huh(0.14, 260, 200), 10.08, 0.0)
# S8 the chip
for t, g in ((10.5, .75), (10.92, .85), (11.3, .95), (11.6, 1.05), (11.82, 1.1)): heart(t, g)
for n, a in ((45, 0.0), (51, 0.35), (57, 0.7), (58, 1.0)): M.add(strings(n, 1.36 - a, 0.06, 0.3, 0.02), 10.5 + a)
on("rise", 10.95, 1.0, 0.95); on("squeak", 11.2, 0.22, 0.55); [F.add(block(96 + (k % 2) * 3, 0.16 + 0.015 * k), 11.0 + 0.125 * k) for k in range(7)]; M.gate(11.9, 12.0, 0.03); F.gate(11.92, 11.985, 0.02)
# S9 the bite
F.add(crunch(2.3, 0.5, 7, 1.5), 11.99, 1.15); F.add(crunch(0.8, 0.2, 9, 0.6), 12.24, 0.8); F.add(buzzer(), 12.05, 1.0)
# S10 fanfare
for i in range(3): [M.add(brass(n, 0.075, 0.075), 12.5 + i * 0.0833) for n in (60, 64, 67)]
for t, ns, d in ((12.75, (60, 64, 67, 72), 0.46), (13.25, (65, 69, 72, 77), 0.23), (13.5, (67, 71, 74, 79), 0.23), (13.75, (72, 76, 79, 84), 0.5)): [M.add(brass(n, d, 0.07), t) for n in ns]; M.add(deong(0.6), t)
F.add(crash_cym(1.4, 0.2), 12.75); on("pop", 12.5, 1.0); on("pop", 12.56, 0.8); on("shimmer", 12.8, 0.8, 0.9); on("bark", 13.05, 0.6); on("yip", 13.42, 0.6); on("bark", 13.7, 0.6); F.add(blowout(0.3), 13.4, 0.7)
# S11 back to the start
M.gate(14.25, 14.27, 0.05); M.add(brass(58, 0.22, 0.09, 1), 14.42); M.add(brass(57, 0.3, 0.09, 1), 14.66); on("whoosh", 14.66, 0.6, 0.22); [F.add(fx("tick"), 14.76 + 0.022 * k, 0.55 - 0.02 * k) for k in range(16)]; on("clink", 14.98, 0.7); on("crash", 15.0, 0.25); on("whoosh", 15.0, 0.5, 0.22)
for k in range(13): F.add(snare(0.05 + 0.013 * k), 14.92 + 0.045 * k)

os.makedirs(os.path.join(HERE, "build"), exist_ok=True)
for name, tr in (("music", M), ("fx", F)):
    x = tr.out(); x = x / max(1.0, np.abs(x).max() / 0.98); o = wave.open(os.path.join(HERE, f"build/{name}.wav"), "wb"); o.setnchannels(1); o.setsampwidth(2); o.setframerate(SR); o.writeframes((x * 32767).astype(np.int16).tobytes()); o.close(); print(name, round(float(np.abs(x).max()), 2), "rms", round(float(np.sqrt((x ** 2).mean())), 3))
