"""Folk-tale instruments and sound effects, all synthesised here (no third-party audio, nothing from any library).
Instruments: zither, flute, strings, mbox (music box), deong/deok (hand drum), block.  Each returns a mono numpy signal.
Track().add(signal, at_seconds, gain) collects them; fx(name, dur) makes a sound effect."""
import numpy as np

SR = 44100
rng = np.random.default_rng(11)
hz = lambda n: 440.0 * 2 ** ((np.asarray(n, float) - 69) / 12)
T = lambda d: np.arange(int(d * SR)) / SR
norm = lambda x: x / (np.abs(x).max() + 1e-9)


def smoothn(x, k):
    w = np.hanning(k + 2)[1:-1]; return np.convolve(x, w / w.sum(), "same")


def osc(f, d): return 2 * np.pi * np.cumsum(np.broadcast_to(f, (int(d * SR),))) / SR


def fade(x, a=0.004, r=0.03):
    n, m = int(a * SR), min(len(x), int(r * SR)); x = x.copy()
    if n: x[:n] *= np.linspace(0, 1, n)
    x[-m:] *= np.linspace(1, 0, m); return x


class Track:
    def __init__(self, dur): self.x = np.zeros(int((dur + 3) * SR)); self.dur = dur

    def add(self, s, at, g=1.0):
        i = int(at * SR)
        if i < 0: s = s[-i:]; i = 0
        j = min(len(self.x), i + len(s))
        if j > i: self.x[i:j] += g * s[: j - i]

    def gate(self, a, b, r=0.08):
        """Silence the track between a and b seconds."""
        i, j, n = int(a * SR), int(b * SR), int(r * SR); self.x[i:j] = 0.0; self.x[max(0, i - n):i] *= np.linspace(1, 0, i - max(0, i - n))

    def out(self): return self.x[: int(self.dur * SR)]


# ---------------- instruments ----------------
def zither(n, d=1.4, v=0.25, vib=0.6, bend=0.0):
    """Plucked silk-string zither: bright attack, string-dependent decay, slow wide vibrato on the tail."""
    t = T(d); f = hz(n) * (1 + 0.010 * np.exp(-t * 26) + bend * np.exp(-t * 9) + vib * 0.009 * np.sin(2 * np.pi * 5.3 * t) * np.clip((t - 0.22) / 0.35, 0, 1)); ph = osc(f, d); s = np.zeros_like(t); k0 = float(hz(n)) / 300
    for k in range(1, 11): s += np.sin(ph * k * (1 + 0.00035 * k * k)) * abs(np.sin(k * np.pi * 0.17)) / k ** 0.8 * np.exp(-t * (1.5 + 0.75 * k) * (0.7 + 0.5 * k0))
    p = rng.standard_normal(len(t)) * np.exp(-t * 420) * 0.35; return fade(v * (s + p) * (1 - np.exp(-t * 1400)), 0.001, 0.06)


def flute(n, d=1.0, v=0.16, n0=None):
    """Bamboo flute: breathy attack, growing vibrato; n0 slides up into the note."""
    t = T(d + 0.12); sl = 0 if n0 is None else (n0 - n) * np.exp(-t * 18); f = hz(n + sl + 0.0) * (1 + 0.007 * np.sin(2 * np.pi * 5.6 * t) * np.clip((t - 0.18) / 0.4, 0, 1)); ph = osc(f, d + 0.12)[: len(t)]
    e = np.clip(t / 0.055, 0, 1) ** 0.7 * np.clip((d + 0.12 - t) / 0.14, 0, 1); b = rng.standard_normal(len(t)); b = smoothn(b, 9) - smoothn(b, 60)
    return v * e * (np.sin(ph) + 0.36 * np.sin(2 * ph) + 0.17 * np.sin(3 * ph) + 0.05 * np.sin(4 * ph) + 0.5 * b * (0.35 + np.exp(-t * 14)))


def strings(n, d=3.0, v=0.05, a=0.5, r=0.7):
    t = T(d + r); s = np.zeros_like(t)
    for det, p in ((-0.06, 0.1), (0.05, 1.7), (0.0, 3.1)):
        ph = osc(hz(n + det) * (1 + 0.003 * np.sin(2 * np.pi * 5.1 * t + p)), d + r)[: len(t)] + p
        for k in range(1, 8): s += np.sin(ph * k) / k ** 1.75
    return v * s * np.clip(t / a, 0, 1) ** 1.3 * np.clip((d + r - t) / r, 0, 1)


def mbox(n, d=2.0, v=0.12):
    t = T(d); f = float(hz(n)); return fade(v * (1 - np.exp(-t * 900)) * (np.sin(2 * np.pi * f * t) * np.exp(-t * 2.6) + 0.35 * np.sin(2 * np.pi * f * 2.76 * t) * np.exp(-t * 5) + 0.16 * np.sin(2 * np.pi * f * 5.4 * t) * np.exp(-t * 11)), 0.001, 0.1)


def whistle(n, d=1.0, v=0.12, n0=None):
    """Lonely human whistle, slides in from n0 (default a tone below)."""
    t = T(d); f0 = hz(n0 if n0 is not None else n - 2); f1 = hz(n); f = f1 + (f0 - f1) * np.exp(-t * 26); f = f * (1 + 0.011 * np.sin(2 * np.pi * 5.6 * t) * np.clip((t - 0.16) * 5, 0, 1)); ph = osc(f, d)
    x = np.sin(ph) + 0.07 * np.sin(2 * ph) + 0.03 * smoothn(rng.standard_normal(len(t)), 3); return v * x * np.clip(t * 28, 0, 1) * np.clip((d - t) * 14, 0, 1) * (0.85 + 0.15 * np.sin(2 * np.pi * 5.6 * t))


def twang(n, d=1.6, v=0.3):
    """Low dusty guitar: a plucked string through a wobbling amplifier."""
    t = T(d); x = zither(n, d, v, 0.2, 0.0)[: len(t)]; x = np.pad(x, (0, len(t) - len(x))); return x * (0.72 + 0.28 * np.sin(2 * np.pi * 6.2 * t))


def deong(v=0.6):
    t = T(0.55); return v * (np.sin(2 * np.pi * (72 * t + 2.2 * (1 - np.exp(-t * 28)))) * np.exp(-t * 8.5) + 0.22 * smoothn(rng.standard_normal(len(t)), 40) * 6 * np.exp(-t * 45))


def deok(v=0.35):
    t = T(0.16); return v * (0.7 * np.sin(2 * np.pi * (300 * t + 3 * (1 - np.exp(-t * 60)))) * np.exp(-t * 40) + 0.35 * np.diff(rng.standard_normal(len(t)), prepend=0) * np.exp(-t * 75))


def block(n=88, v=0.2):
    t = T(0.12); f = float(hz(n)); return v * (np.sin(2 * np.pi * f * t) + 0.5 * np.sin(2 * np.pi * f * 1.52 * t)) * np.exp(-t * 52)


# ---------------- sound effects ----------------
def voicebox(f, fm, d, tilt=0.6, breath=0.05):
    """Buzz through two moving resonances: cartoon animals."""
    t = T(d); f = np.broadcast_to(f, t.shape); ph = osc(f, d); x = np.zeros_like(t)
    for h in range(1, 18): x += np.sin(ph * h) / h ** tilt * (0.1 + np.exp(-((f * h - fm[0]) / 230) ** 2) + 0.65 * np.exp(-((f * h - fm[1]) / 330) ** 2))
    return norm(x + breath * 8 * smoothn(rng.standard_normal(len(t)), 6))


def fx(kind, d=1.0):
    nz = lambda t: rng.standard_normal(len(t))
    if kind == "knock":
        t = T(0.22); return 0.75 * (np.sin(2 * np.pi * 190 * t) * np.exp(-t * 34) + 0.5 * np.sin(2 * np.pi * 430 * t) * np.exp(-t * 48) + 0.25 * np.sin(2 * np.pi * 910 * t) * np.exp(-t * 80))
    if kind == "pop":
        t = T(0.16); return 0.6 * np.sin(2 * np.pi * (360 * t + 2100 * t * t)) * np.exp(-t * 24) * (1 - np.exp(-t * 900))
    if kind == "boing":
        t = T(0.55); return 0.4 * np.sin(osc(300 + 150 * np.sin(2 * np.pi * 11 * t) * np.exp(-t * 5), 0.55)) * np.exp(-t * 6)
    if kind == "cough":
        t = T(0.42); e = np.exp(-((t - 0.05) / 0.035) ** 2) + 0.85 * np.exp(-((t - 0.27) / 0.045) ** 2); return 0.6 * voicebox(150 - 60 * t, (620, 1150), 0.42, 0.4, 0.6) * e
    if kind == "rip":
        t = T(0.32); x = nz(t); x = x - smoothn(x, 6); g = np.clip(np.sin(2 * np.pi * (38 * t + 70 * t * t)), 0, 1) ** 0.5; return 0.5 * norm(x * g) * np.exp(-t * 5) + 0.4 * np.sin(2 * np.pi * 95 * t) * np.exp(-t * 22)
    if kind == "shing":
        t = T(0.7); x = sum(a * np.sin(2 * np.pi * f * t * (1 + 0.02 * np.exp(-t * 30))) for f, a in ((2650, 1), (3910, .7), (5230, .5), (7040, .3))); h = nz(t); return 0.16 * x * np.exp(-t * 7) * (1 - np.exp(-t * 300)) + 0.12 * (h - smoothn(h, 4)) * np.exp(-t * 40)
    if kind == "squeak":
        t = T(d); f = 1250 - 700 * (t / d) ** 0.8 + 45 * np.sin(2 * np.pi * 17 * t); ph = osc(f, d); return 0.17 * (np.sin(ph) + 0.4 * np.sin(2 * ph)) * np.clip(t * 40, 0, 1) * np.clip((d - t) * 18, 0, 1) * (0.7 + 0.3 * np.sin(2 * np.pi * 31 * t))
    if kind == "cricket":
        t = T(d); return 0.05 * np.sin(2 * np.pi * 4300 * t) * (np.sin(2 * np.pi * 27 * t) > 0) * (np.sin(2 * np.pi * 2.6 * t + 0.6) > 0.1)
    if kind == "roar":
        t = T(d); f = 92 + 46 * np.sin(np.pi * t / d) + 5 * np.sin(2 * np.pi * 27 * t); x = voicebox(f, (520 + 260 * np.sin(np.pi * t / d), 1080), d, 0.35, 0.45); return 0.85 * np.tanh(1.8 * x) * (0.72 + 0.28 * np.sin(2 * np.pi * 27 * t)) * np.clip(t * 14, 0, 1) * np.clip((d - t) * 5, 0, 1)
    if kind == "growl":
        t = T(d); return 0.5 * voicebox(62 + 6 * np.sin(2 * np.pi * 1.3 * t), (330, 800), d, 0.35, 0.3) * (0.6 + 0.4 * np.sin(2 * np.pi * 23 * t)) * np.sin(np.pi * t / d) ** 0.6
    if kind == "gulp":
        t = T(0.26); return 0.6 * np.sin(osc(190 + 300 * np.sin(np.pi * t / 0.26), 0.26)) * np.sin(np.pi * t / 0.26)
    if kind == "munch":
        t = T(0.14); return 0.45 * norm(smoothn(nz(t), 14)) * np.exp(-((t - 0.05) / 0.028) ** 2)
    if kind == "whoosh":
        t = T(d); x = nz(t); return 0.5 * norm(smoothn(x, 14) - smoothn(x, 70)) * np.sin(np.pi * t / d) ** 2
    if kind == "crash":
        t = T(1.2); x = 0.7 * norm(smoothn(nz(t), 6)) * np.exp(-t * 5.5) + 0.75 * np.sin(2 * np.pi * 58 * t) * np.exp(-t * 7)
        for a in (0.07, 0.13, 0.22, 0.31, 0.45, 0.6): i = int(a * SR); x[i:] += 0.35 * norm(np.diff(nz(t[i:]), prepend=0)) * np.exp(-t[: len(t) - i] * 55)
        return x
    if kind == "thump":
        t = T(0.7); return 0.95 * np.sin(2 * np.pi * (50 * t + 1.6 * (1 - np.exp(-t * 30)))) * np.exp(-t * 6.5) + 0.3 * norm(smoothn(nz(t), 30)) * np.exp(-t * 18)
    if kind == "steps":  # small running feet
        t = T(d); x = np.zeros_like(t); i = 0
        while i / 11.5 < d - 0.06: u = T(0.055); a = int(i / 11.5 * SR); x[a:a + len(u)] += (0.5 if i % 2 else 0.38) * np.sin(2 * np.pi * (170 * u - 900 * u * u)) * np.exp(-u * 60); i += 1
        return x
    if kind == "heavy":  # big paws running
        t = T(d); x = np.zeros_like(t); i = 0
        while i / 4.6 < d - 0.2: u = T(0.2); a = int(i / 4.6 * SR); x[a:a + len(u)] += 0.7 * np.sin(2 * np.pi * (70 * u - 60 * u * u)) * np.exp(-u * 18); i += 1
        return x
    if kind == "leaves":
        t = T(d); x = nz(t); x = x - smoothn(x, 5); g = np.zeros_like(t)
        for a in rng.uniform(0, d, int(34 * d)): i = int(a * SR); m = min(1500, len(t) - i); g[i:i + m] += rng.uniform(.2, 1) * np.exp(-np.arange(m) / 330)
        return 0.28 * norm(x * g)
    if kind == "scratch":
        t = T(d); x = nz(t); x = smoothn(x, 3) - smoothn(x, 16); return 0.4 * norm(x) * np.clip(np.sin(2 * np.pi * 8 * t), 0, 1) ** 1.5
    if kind == "wind":
        t = T(d); x = nz(t); y = smoothn(x, 260); y2 = smoothn(x, 90) - smoothn(x, 400); m = 0.55 + 0.45 * np.sin(2 * np.pi * 0.23 * t) * np.sin(2 * np.pi * 0.11 * t + 1); return 0.4 * (0.7 * norm(y) + 0.5 * norm(y2) * m) * np.clip(t / 0.5, 0, 1) * np.clip((d - t) / 0.5, 0, 1)
    if kind == "shimmer":
        x = np.zeros(int((d + 1.3) * SR)); P = (91, 93, 95, 98, 100, 103, 105, 107)
        for k in range(int(20 * d)): a = d * (k / (20 * d)); s = mbox(P[int(rng.integers(0, 8))], 1.1, 0.045 * (1 - 0.6 * a / d)); i = int(a * SR); x[i:i + len(s)] += s
        return x
    if kind == "gliss":  # zither sweep upwards (d<0: downwards)
        P = [55, 57, 59, 62, 64, 67, 69, 71, 74, 76, 79, 81, 83, 86, 88]; P = P if d > 0 else P[::-1]; d = abs(d); x = np.zeros(int((d + 1.4) * SR))
        for k, n in enumerate(P): s = zither(n, 1.3, 0.13, 0); i = int(d * k / len(P) * SR); x[i:i + len(s)] += s
        return x
    if kind == "creak":
        t = T(d); f = 34 + 16 * np.sin(2 * np.pi * 0.9 * t); p = np.clip(np.sin(osc(f, d)), 0, 1) ** 18; return 0.42 * norm(np.convolve(p, np.sin(2 * np.pi * 620 * T(0.02)) * np.exp(-T(0.02) * 190), "same")) * np.clip((d - t) * 10, 0, 1)
    if kind == "snap":
        t = T(0.3); x = nz(t); return 0.8 * (x - smoothn(x, 4)) * np.exp(-t * 95) * 0.5 + 0.7 * np.sin(2 * np.pi * 240 * t) * np.exp(-t * 40)
    if kind == "fall":
        t = T(d); return 0.24 * np.sin(osc(1500 * (0.22 ** (t / d)) + 14 * np.sin(2 * np.pi * 8 * t), d)) * np.clip(t * 25, 0, 1) * np.clip((d - t) * 14, 0, 1)
    if kind == "meow":
        d = 0.62; t = T(d); u = t / d; f = 520 + 260 * np.sin(np.pi * u ** 0.75) - 90 * u; return 0.5 * voicebox(f, (420 + 620 * np.sin(np.pi * u) ** 1.2, 2300 - 950 * u), d, 0.7, 0.04) * np.sin(np.pi * u ** 0.8) ** 0.8
    if kind == "tick":
        t = T(0.05); return 0.35 * np.sin(2 * np.pi * 1500 * t) * np.exp(-t * 130)
    if kind == "rise":  # breath in before a big moment
        t = T(d); x = nz(t); return 0.35 * norm(smoothn(x, 22) - smoothn(x, 120)) * (t / d) ** 2.2 * np.clip((d - t) * 30, 0, 1)
    if kind == "sparkle":
        x = np.zeros(int(1.6 * SR))
        for k, n in enumerate((86, 91, 95, 98)): s = mbox(n, 1.3, 0.12); i = int(k * 0.065 * SR); x[i:i + len(s)] += s
        return x
    if kind == "whirr":  # electric fan: air plus motor hum, blades beating
        t = T(d); x = nz(t); y = norm(smoothn(x, 24) - smoothn(x, 140)); return (0.2 * y * (0.78 + 0.22 * np.sin(2 * np.pi * 17 * t)) + 0.05 * np.sin(2 * np.pi * 118 * t) + 0.025 * np.sin(2 * np.pi * 236 * t)) * np.clip(t * 9, 0, 1) * np.clip((d - t) * 9, 0, 1)
    if kind == "winddown":  # the fan after the switch
        t = T(d); x = nz(t); k = np.exp(-2.6 * t / d); y = norm(smoothn(x, 24) - smoothn(x, 140)); return 0.2 * y * k ** 1.6 * (0.6 + 0.4 * np.sin(osc(17 * k, d))) + 0.07 * np.sin(osc(118 * k, d)) * k
    if kind == "click":
        t = T(0.16); x = nz(t); y = x - smoothn(x, 5); return 0.7 * y * np.exp(-t * 260) + 0.6 * np.sin(2 * np.pi * 1150 * t) * np.exp(-t * 95) + 0.5 * np.sin(2 * np.pi * 210 * t) * np.exp(-t * 60) + np.pad(0.45 * y * np.exp(-t * 300), (int(0.045 * SR), 0))[: len(t)]
    if kind == "cicada":
        t = T(d); a = 0.55 + 0.45 * np.sin(2 * np.pi * 0.55 * t - 1.2); x = nz(t); y = norm(x - smoothn(x, 4)); return 0.16 * (0.55 * np.sin(2 * np.pi * 5200 * t) + 0.35 * np.sin(2 * np.pi * 6100 * t) + 0.5 * y) * np.clip(np.sin(2 * np.pi * 58 * t), 0, 1) * a * np.clip(t * 6, 0, 1) * np.clip((d - t) * 8, 0, 1)
    if kind == "snip":
        t = T(0.2); x = nz(t); y = x - smoothn(x, 5); e = np.exp(-((t - 0.03) / 0.02) ** 2) * 0.5 + np.exp(-np.clip(t - 0.085, 0, 1) * 70) * (t > 0.085); return 0.4 * y * e * 0.6 + 0.22 * np.sin(2 * np.pi * 3300 * t) * np.exp(-np.clip(t - 0.085, 0, 1) * 40) * (t > 0.085)
    if kind == "beep":
        t = T(0.12); return 0.16 * np.sign(np.sin(2 * np.pi * 1980 * t)) * 0.5 * np.clip(t * 400, 0, 1) * np.clip((0.12 - t) * 400, 0, 1)
    if kind == "clink":
        t = T(0.5); return 0.2 * sum(a * np.sin(2 * np.pi * f * t) for f, a in ((3120, 1), (4710, .6), (7350, .35))) * np.exp(-t * 14) * (1 - np.exp(-t * 900))
    if kind == "splat":
        t = T(0.35); return 0.8 * norm(smoothn(nz(t), 9)) * np.exp(-t * 26) + 0.5 * np.sin(osc(260 - 420 * t, 0.35)) * np.exp(-t * 16)
    if kind == "snore":
        t = T(d); u = t / d; e = np.sin(np.pi * np.clip(u / 0.55, 0, 1)) ** 0.8 * 0.9; f = 74 + 10 * np.sin(np.pi * u); x = voicebox(f, (430, 980), d, 0.3, 0.55) * (0.6 + 0.4 * np.sin(2 * np.pi * 31 * t)); w = 0.10 * np.sin(osc(760 - 260 * np.clip((u - 0.62) / 0.38, 0, 1), d)) * np.clip(np.sin(np.pi * np.clip((u - 0.62) / 0.36, 0, 1)), 0, 1); return 0.45 * x * e + w
    if kind == "bark":
        t = T(0.24); f = 300 + 190 * np.sin(np.pi * t / 0.24); return 0.7 * voicebox(f, (760, 1500), 0.24, 0.4, 0.35) * np.clip(t * 60, 0, 1) * np.exp(-t * 9)
    if kind == "flap":  # one stroke of a paper fan
        t = T(d); x = nz(t); return 0.26 * norm(smoothn(x, 34) - smoothn(x, 220)) * np.sin(np.pi * t / d) ** 2.4
    if kind == "dingdong":  # door chime, E then C
        x = np.zeros(int(2.8 * SR))
        for n, a in ((76, 0.0), (72, 0.42)):
            t = T(2.3); f = float(hz(n)); y = 0.3 * (1 - np.exp(-t * 700)) * (np.sin(2 * np.pi * f * t) * np.exp(-t * 1.9) + 0.4 * np.sin(2 * np.pi * f * 2.0 * t) * np.exp(-t * 3) + 0.22 * np.sin(2 * np.pi * f * 2.76 * t) * np.exp(-t * 5) + 0.1 * np.sin(2 * np.pi * f * 5.4 * t) * np.exp(-t * 12)); i = int(a * SR); x[i:i + len(y)] += y
        return fade(x, 0, 0.2)
    if kind == "toll":  # one stroke of a big old clock
        t = T(2.6); f = 196.0; return 0.3 * (1 - np.exp(-t * 300)) * sum(a * np.sin(2 * np.pi * f * r * t) * np.exp(-t * q) for r, a, q in ((0.5, .5, 1.2), (1, 1, 1.5), (1.19, .5, 2.2), (1.5, .3, 2.6), (2, .5, 3), (2.74, .25, 5), (3.76, .15, 8)))
    if kind == "bok":  # one word of a chicken
        t = T(0.1); return 0.5 * voicebox(470 - 900 * t, (950, 2100), 0.1, 0.35, 0.05) * np.sin(np.pi * t / 0.1) ** 0.7
    if kind == "cluck":  # bok bok bokaaw
        x = np.zeros(int(0.85 * SR))
        for a in (0.0, 0.15): y = fx("bok"); i = int(a * SR); x[i:i + len(y)] += y
        t = T(0.42); u = t / 0.42; y = 0.6 * voicebox(430 + 420 * np.sin(np.pi * u ** 0.6) - 60 * u, (1000 + 300 * u, 2400), 0.42, 0.35, 0.06) * np.clip(u * 12, 0, 1) * (1 - u) ** 0.7; i = int(0.31 * SR); x[i:i + len(y)] += y; return x
    if kind == "rain":
        t = T(d); x = nz(t); y = norm(smoothn(x, 3) - smoothn(x, 40)) * 0.075 + 0.05 * norm(smoothn(x, 300)); g = np.zeros_like(t)
        for a in rng.uniform(0, max(0.05, d - 0.05), int(26 * d)): i = int(a * SR); u = T(0.03); m = min(len(u), len(t) - i); g[i:i + m] += (rng.uniform(.3, 1) * np.sin(2 * np.pi * rng.uniform(1400, 3600) * u) * np.exp(-u * 190))[:m]
        return (y + 0.05 * g) * np.clip(t * 8, 0, 1) * np.clip((d - t) * 8, 0, 1)
    if kind == "ring":  # bicycle bell, twice
        x = np.zeros(int(1.3 * SR))
        for a in (0.0, 0.3): t = T(0.9); y = 0.16 * sum(b * np.sin(2 * np.pi * f * t) for f, b in ((2340, 1), (2352, .8), (3890, .5), (5620, .25))) * np.exp(-t * 7) * (0.55 + 0.45 * (np.sin(2 * np.pi * 19 * t) > 0) * (t < 0.22) + 0.45 * (t >= 0.22)); i = int(a * SR); x[i:i + len(y)] += y
        return x
    if kind == "needle":  # two wooden needles touching
        t = T(0.05); return 0.3 * (np.sin(2 * np.pi * 1850 * t) + 0.6 * np.sin(2 * np.pi * 2960 * t)) * np.exp(-t * 150) + 0.12 * nz(t) * np.exp(-t * 500)
    if kind == "fire":  # logs in the fireplace
        t = T(d); x = nz(t); g = np.zeros_like(t)
        for a in rng.uniform(0, max(0.05, d - 0.05), int(9 * d) + 1): i = int(a * SR); m = min(700, len(t) - i); g[i:i + m] += rng.uniform(.15, 1) ** 2 * x[i:i + m] * np.exp(-np.arange(m) / rng.uniform(40, 160))
        return (0.09 * norm(smoothn(x, 200)) + 0.12 * (g - smoothn(g, 5))) * np.clip(t * 6, 0, 1) * np.clip((d - t) * 6, 0, 1)
    if kind == "thunder":
        t = T(d); x = nz(t); y = norm(smoothn(x, 500)) * np.exp(-t * 1.6) + 0.5 * norm(smoothn(x, 160)) * np.exp(-t * 7) + 0.25 * norm(smoothn(x, 20)) * np.exp(-t * 16); return 0.9 * np.tanh(1.5 * y) * np.clip(t * 60, 0, 1) * np.clip((d - t) * 3, 0, 1) * (0.75 + 0.25 * np.sin(2 * np.pi * 3.1 * t + 1))
    if kind == "whimper":
        t = T(d); u = t / d; f = 760 - 240 * u + 26 * np.sin(2 * np.pi * 9 * t); return 0.32 * voicebox(f, (800, 1700), d, 1.1, 0.03) * np.sin(np.pi * u) ** 0.7 * (0.8 + 0.2 * np.sin(2 * np.pi * 9 * t))
    if kind == "yip":
        t = T(0.13); return 0.55 * voicebox(560 + 420 * np.sin(np.pi * t / 0.13), (950, 1900), 0.13, 0.5, 0.15) * np.clip(t * 90, 0, 1) * np.exp(-t * 13)
    if kind == "sneeze":  # a small dog
        t = T(0.5); x = nz(t); a = 0.35 * voicebox(420 + 500 * t, (900, 1900), 0.5, 0.7, 0.4) * np.clip(t / 0.2, 0, 1) ** 2 * (t < 0.22); u = np.clip(t - 0.24, 0, 1); return a + 0.75 * norm(smoothn(x, 3) - smoothn(x, 14)) * (t > 0.24) * np.exp(-u * 17) + 0.4 * np.sin(osc(900 - 1500 * u, 0.5)) * (t > 0.24) * np.exp(-u * 24)
    if kind == "quack":
        t = T(0.2); return 0.5 * voicebox(265 - 260 * t, (1150, 2500), 0.2, 0.15, 0.1) * np.sin(np.pi * t / 0.2) ** 0.5 * (0.75 + 0.25 * np.sin(2 * np.pi * 47 * t))
    if kind == "flick":  # flash cut
        t = T(0.5); x = nz(t); return 0.3 * norm(smoothn(x, 8) - smoothn(x, 60)) * np.exp(-t * 11) + 0.35 * np.sin(2 * np.pi * 70 * t) * np.exp(-t * 9)
    raise KeyError(kind)
