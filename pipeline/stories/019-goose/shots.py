"""Story 019 - THE GOOSE AT THE DOOR.  A boy, his grandpa, a dog who listens, and a goose in a sock.  From the puppy's world (013), but it stands alone.  Told by Leo.
Rewatch details: four bowls are already on the table in 6; Leo wears his mother's red scarf from 6 on; Max sleeps on the rug in 11 and the rug is empty in 12-13;
the window over the bench says LOST & FOUND (30, 31, 35-42); the animals keep their socks to the end; 44 runs into 0.
Mirrors: 0/44, 1/2/31/38 (the white toe), 6/26/42 (the bare foot), 9/21 against 32/33 (wear red, I'll find you)."""
import json, os, sys
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.join(HERE, "..", ".."))
from goose import *  # noqa: F401,F403

P = json.load(open(os.path.join(HERE, "plan.json"))); SC.view_settings.exposure = -0.8
DUR = P["dur"]; D = DUR[SHOT]; T0 = P["starts"][SHOT]


# ---------------- small helpers ----------------
def say(who, t): i = int(round((T0 + t) * FPS)); return P["env"][who][i] if 0 <= i < len(P["env"][who]) else 0.0
def at(line, word=0): return P["line"][line] + P["words"][line][word][0] - T0
def bump(t, a, b): return math.sin(PI * min(max((t - a) / (b - a), 0), 1))
def back(t, a, b, k=1.7): u = min(max((t - a) / (b - a), 0), 1) - 1; return 1 + (k + 1) * u ** 3 + k * u * u
def W(o, p=(0, 0, 0)): bpy.context.view_layer.update(); return (o.root if hasattr(o, "root") else o).matrix_world @ V3(p)
def pose(c, armL=(0, 0, 0.08), armR=(0, 0, -0.08), **k): c.pose(armL=armL, armR=armR, **k)
def fill(loc=(-1.4, -3, 2.4), e=40, col=(1.0, 0.86, 0.72), to=(0, 0, 1.2), s=0.9): return lamp("AREA", loc, e, col, to, s)
def nostars(): [setattr(o, "hide_render", True) for o in bpy.data.objects if o.name.startswith("star")]
def face(c, kind, t=0.5, look=(0, 0), k=None): c.face(kind, t, look); k is not None and k >= 0.12 and talk_mouth(c, k)


def redsock(w, sides="LR"):
    """The socks Walt knits himself: red, the toe white because the red runs out."""
    for sd in sides:
        p = w.c.hip[sd]; [o.data.materials.__setitem__(0, RED3M()) for o in p.children if "_shoe" in o.name]; [o.data.materials.__setitem__(0, RIB) for o in w.sock[sd]]; box("stoe", (0.44, 0.24, 0.215), (0, -0.265, -0.935), WYARN, p, bevel=0.08, seg=4)


def flakes(ymin=-1.2, ymax=5, n=220, x=4.0, sp=1.2, drift=0.2, zr=9): S = precip("snow", x, ymin, ymax, n, zr); return lambda t, k=1.0: precip_update(S, t, sp * k, drift)


def leo(scarf_=True): b = make_leo2(0.72, scarf_); return b
def walt(coat=False, feet="left", socks="L"): g = Walt("old", coat, feet); redsock(g, socks); [setattr(o, "scale", (1.06, 1.06, 1.0)) for v in g.sock.values() for o in v]; return g


def four(loc=(0, 0, 0), s=1.0):
    """The table with FOUR bowls."""
    e = table(loc, 2.7, 1.2, 0.92, (0.16, 0.36, 0.3)); B = []
    for i, x in enumerate((-0.96, -0.32, 0.32, 0.96)):
        b = empty("bw4", (x, -0.12 + 0.1 * (i % 2), 0.965), e); C = mat("bw4" + str(i), ((0.16, 0.3, 0.55), (0.85, 0.25, 0.2), (0.95, 0.75, 0.2), (0.93, 0.92, 0.9))[i], 0.35); cyl("bo1", 0.12, 0.17, (0, 0, 0.085), C, b, r2=0.235, seg=28); cyl("bo2", 0.21, 0.02, (0, 0, 0.158), mat("soup", (0.95, 0.5, 0.12), 0.35), b, seg=28); B.append(b)
    return e, B


# ---------------- 1. who is at the door ----------------
def porch(warm=230, sun=900):
    """Inside the front door on a white morning; whoever it is stands on the step (y 0.95)."""
    entry(1.75, warm=warm, cool=300); nostars(); BG.inputs[0].default_value = (0.5, 0.72, 1.0, 1); BG.inputs[1].default_value = 1.3; F = mat("hframe", (0.95, 0.9, 0.8), 0.6); TW = mat("hwall", WALLIN, 0.95)
    for x in (1, -1): box("jm", (0.17, 0.4, 4), (0.86 * x, 0.0, 1.0), F, bevel=0.02); box("jm3", (1.0, 0.3, 5), (1.44 * x, 0.02, 2.0), TW)
    box("jm2", (3.8, 0.46, 0.24), (0, 0.0, 2.43), F, bevel=0.02); box("jm4", (3.4, 0.3, 2.0), (0, 0.02, 3.5), TW); box("jm5", (6.0, 0.1, 6.0), (0, 0.32, 5.2), TW); [box("jm6", (2.0, 0.1, 8.0), (1.98 * x, 0.32, 2.0), TW) for x in (1, -1)]; q = empty("dr19", (0.76, -0.2, 0)); q.rotation_euler = (0, 0, -1.72); box("dl", (1.5, 0.09, 2.3), (0.75, 0, 1.16), mat("reddoor", (0.05, 0.2, 0.15), 0.45), q, bevel=0.02); [box("dl2", (1.0, 0.03, 0.8), (0.75, y, z), mat("reddoor2", (0.035, 0.15, 0.11), 0.45), q, bevel=0.01) for y in (-0.05, 0.05) for z in (0.65, 1.7)]; [sphere("dk", (0.07,) * 3, (1.34, y, 1.12), GOLD, q, seg=16) for y in (-0.1, 0.1)]; tint("ngrass", (0.86, 0.91, 1.0)); tint("stepm", (0.86, 0.9, 1.0)); town(((9.5, -0.25), (15, 0.9)), 7, 0.35, 7); pine_s((-2.1, 6.2, -0.1), 0.8); pine_s((2.7, 7.2, -0.1), 0.95)
    lamp("AREA", (2.6, 6.0, 7.0), sun, (1.0, 0.95, 0.86), (0, 0.9, 0.7), 3); lamp("AREA", (0.0, -1.6, 3.4), 60, (1.0, 0.9, 0.78), (0, 1.0, 1.0), 1.2); S = precip("snow", 2.6, 1.7, 7, 260); return lambda t: precip_update(S, t, 1.1, 0.12)


def s0():
    f = porch(); g = Goose(0.98); g.root.location = (0.0, 0.92, 0.0)
    def up(t): f(t); g.up(t, lid=0.5, flop=(0.03 * math.sin(t * 3), 0, 0), look=(0, 0.0, 0.0)); cam((0.0, -3.25 + 0.3 * t, 1.42), (0.02, 0.9, 1.2), 32, 5.6, (0, 0.6, 1.4))
    return dict(up=up)


def s1():
    f = porch(); g = Goose(0.98); g.root.location = (0.0, 0.92, 0.0); n = at(1, 1)
    def up(t):
        k = back(t, n, n + 0.34); h = bump(t, 1.46, 1.78); f(t); g.up(t, lid=0.5 - 0.4 * h, beak=1.2 * h, head=(0, -0.45 - 0.05 * h, 0.93 - 0.08 * h), look=(0.05 * k - 0.1 * h, 0.3 * k, 0.12 * k), flop=(0.1 * k + 0.09 * math.sin((t - n) * 13) * math.exp(-3 * max(0, t - n)) * (t > n), 0, -0.04 * k)); cam((0.2, -1.2 - 0.1 * t, 1.66), (0.12, 0.6, 1.56), 38, 5.6, (0, 0.4, 1.55)); kick(t, 1.5, 0.03)
    return dict(up=up)


def s2():
    f = porch(); g = Goose(0.98); g.root.location = (-0.18, 0.92, 0.0); g.root.rotation_euler = (0, 0, 0.5); fill((1.2, -0.8, 2.3), 16, (1, 0.95, 0.9), (0.2, 0.7, 1.7), 0.6)
    def up(t): f(t); w = math.sin(t * 9) * math.exp(-1.6 * t); g.up(t, lid=0.5, flop=(0.06 + 0.12 * w, 0, -0.1 + 0.05 * w)); p = W(g.hat.e, (0.4, 0, 0.36)); cam((0.5, -0.62, 1.84), (p.x - 0.13, p.y, p.z - 0.07), 40, 4.0, (p.x, p.y - 0.1, p.z))
    return dict(up=up)


def s3():
    fi, _ = den(photo=True, chair=False, key=420); armchair((-0.15, 1.5, 0)); g = walt(); K = Sock(None, (0, 0, 0), 0.8, "hang"); N = [cyl("ndl", 0.018, 0.75, (0, 0, 0), mat("ndl", (0.75, 0.78, 0.85), 0.25, metal=0.8), seg=8) for _ in range(2)]; R = ball((0.62, -0.62, 0.22), 0.24); wb = ball((0.92, -0.05, 0.2), 0.2, WYARN); o, put = strand("yarn19", [(0, 0, 0)] * 4, mat("thr", (0.95, 0.02, 0.05), 0.8, emit=0.35), 0.02); a = at(2, 6); L_ = [q for q in ([R] + list(R.children_recursive))]
    def up(t):
        k = min(1, max(0, t / a)); fi(t); g.sit((-0.15, 1.28, 0), 0.06, 0.7, 0.1, (0.28 - 0.12 * (t > a), 0, 0.16 * (t > a))); q = 0.05 * math.sin(t * 22) * (t < a); H = (-0.12, 0.52, 1.24)
        for sd, x in (("L", 1), ("R", -1)): g.reach(sd, (H[0] + 0.3 * x, H[1] + 0.02, H[2] - 0.05 + q * x), (-x, -0.3, 0), (0, -0.8, 0.3), (x, 0.4, -1.0), 0.5)
        K.e.location = (H[0] + 0.02, H[1] - 0.33, H[2] + 0.12 + q * 0.4); K.e.rotation_euler = (0.1, 0, 0.0)
        for n, x in zip(N, (1, -1)): n.location = (H[0] + 0.1 * x, H[1] - 0.36, H[2] + 0.24); n.rotation_euler = (0.2, 0.75 * x + q, 0)
        s = 1 - 0.93 * k; R.scale = (s,) * 3; R.location = (0.62 + 0.18 * math.sin(t * 7), -0.62 + 0.1 * math.cos(t * 5), 0.24 * s); R.rotation_euler = (t * 9, 0, t * 4); [setattr(q_, "hide_render", t > a) for q_ in L_]
        e = V3((R.location.x, R.location.y, 0.05)) if t < a else V3((0.35, -0.1 + 0.3 * math.sin(t * 6), 0.7 + 0.08 * math.sin(t * 16))); put([(H[0] + 0.05, H[1] - 0.22, H[2] + 0.03), (0.35, 0.05, 0.75), (0.55, -0.35, 0.25 if t < a else 0.72), tuple(e)]); g.face("neutral" if t < a + 0.06 else "stare", 0.5, (0.35, -0.5) if t < a else (0.0, 0.1)); cam((0.25, -3.35 + 0.1 * t, 1.62), (0.14, 0.4, 0.98), 33, 5.6, (0, 0.6, 1.2))
    return dict(up=up)


def s4():
    f = porch(); p = Pigeon(1.95); p.root.location = (0.0, 0.62, 0.0)
    def up(t): f(t); k = ramp(t, 0.55, 0.66); p.up(t, look=(0.05, 0.42 * k, 0.1 * k)); p.b.location.z = 0.24 + 0.02 * abs(math.sin(t * 6)); cam((0.0, -2.95 + 0.2 * t, 1.22), (0.02, 0.9, 0.86), 33, 5.6, (0, 0.5, 0.8))
    return dict(up=up)


def s5():
    f = porch(); a = Alley(1.45); a.root.location = (0.12, 0.72, 0.0); a.root.rotation_euler = (0, 0, 0.5)
    def up(t): f(t); a.up(t, look=(0.0, 0.0, -0.42), tail=-0.4 + 0.13 * math.sin(t * 6)); cam((0.0, -2.95 + 0.2 * t, 1.28), (0.0, 0.9, 0.95), 33, 5.6, (0, 0.5, 1.0))
    return dict(up=up)


def s6():
    """From the step, looking in: the boy, the old man on one leg, the fire, the table with four bowls."""
    fi, ph = den(key=560, chair=False, rug=True); four((-0.75, 1.9, 0), 1.0); g = walt(); b = leo(); F = mat("hframe", (0.95, 0.9, 0.8), 0.6); [box("jm", (0.16, 0.2, 5), (1.13 * x, -1.75, 2.3), F, bevel=0.02) for x in (1, -1)]; box("jm2", (3.4, 0.2, 0.18), (0, -1.75, 3.12), F, bevel=0.02); [box("jm3", (2, 0.2, 6), (2.2 * x, -1.74, 2.3), mat("jmw", (0.34, 0.42, 0.62), 0.9)) for x in (1, -1)]; lamp("AREA", (0.4, -5.2, 3.6), 210, (0.82, 0.9, 1.0), (0, 0, 1.3), 2); S = precip("snow", 1.6, -2.3, -1.2, 60)
    def up(t):
        precip_update(S, t, 1.1, 0.1); fi(t); h = abs(math.sin(t * 8.5)); g.place((-0.46, 0.3, 0.16 * h), 0.03); g.lean(0.06, 0, (0.06, 0, 0.0), (0.12 - 0.25 * h, -1.2), 0.05 * math.sin(t * 8.5)); g.rest(); g.sh["L"].rotation_euler = (-1.72, 0.0, -0.1); g.el["L"].rotation_euler = (-0.12, 0, 0); g.hand["L"].curl(0.9); q, r = g.hand["L"].f[0]; q.rotation_euler = r.rotation_euler = (0, 0, 0); g.sh["R"].rotation_euler = (0.3, 0.9, 0); g.face("shock", t, (0, -0.35), k=say("W", t))
        b.place((0.78, -0.5, 0), -0.2); pose(b, armL=(-0.7, 0, -0.35), armR=(0.05, 0, -0.1), head=(0.0, 0, -0.55 - 0.1 * h), body_z=0.01 * math.sin(t * 3)); face(b, "neutral", t, (-0.6, 0.5)); cam((0.05, -4.95, 1.62), (0.1, 0, 1.36), 32, 5.6, (0, 0.2, 1.5)); kick(t, 0.02, 0.03)
    return dict(up=up)


# ---------------- 2. lost things ----------------
def s7():
    outside("day", 420, fall=False); f = flakes(); park((0, 0.75, 0)); e, h, k = teddy((-0.28, 0.42, 0.6), 1.15, 0.12); n = [sphere("sn", (0.1, 0.05, 0.03), (x, y, z), SNOW, e, seg=12) for x, y, z in ((0.17, -0.3, 0.19), (-0.17, -0.3, 0.19))]
    def up(t): f(t); h.rotation_euler = (0.12, 0.1, 0.1); k.flop(0.03 * math.sin(t * 4)); cam((0.32, -2.55 + 0.35 * t, 1.36), (-0.12, 0.6, 1.16), 36, 5.6, (-0.2, 0.3, 1.2))
    return dict(up=up)


def s8():
    outside("day", 420, fall=False, pines=False); f = flakes(); town(((8, 0.0), (13, 1.2)), 5, 0.4, 8); e, k = cone((0, 0, 0), 1.35); e.rotation_euler = (0, 0.1, 0.4); [sphere("dr", (a, b, c), (x, y, 0), SNOW, seg=20) for a, b, c, x, y in ((0.9, 0.6, 0.22, -0.7, 0.3), (0.8, 0.5, 0.3, 0.8, 0.5), (0.5, 0.3, 0.12, 0.35, -0.4))]
    def up(t): f(t); k.flop(0.04 * math.sin(t * 5)); cam((-0.35, -3.2 + 0.4 * t, 0.95), (0.05, 0, 0.98), 36, 5.6, (0, 0, 1.0))
    return dict(up=up)


def s9():
    outside("day", 420, fall=False); f = flakes(); e = cart((0.05, 0.2, 0.02), 1.4, 2.62); Sock(e, (0.72, 0.0, 1.13), 0.72, "hat").e.rotation_euler = (0, 0.25, 0); sphere("sn", (0.55, 0.26, 0.16), (-0.05, 0, 0.72), SNOW, e, seg=20); [sphere("dr", (a, b, c), (x, y, 0), SNOW, seg=20) for a, b, c, x, y in ((1.0, 0.6, 0.24, 0.8, 0.4), (0.7, 0.5, 0.16, -0.7, 0.2))]
    def up(t): f(t); cam((0.3, -4.0 + 0.4 * t, 1.5), (0.04, 0.1, 1.05), 34, 5.6, (0, 0, 0.9))
    return dict(up=up)


# ---------------- 3. three in the morning ----------------
def bow(parent, loc=(0, 0, 0), s=1.0):
    e = empty("bow", loc, parent); e.scale = (s,) * 3; M = mat("thr", (0.95, 0.02, 0.05), 0.8, emit=0.35); sphere("bw0", (0.05, 0.045, 0.05), (0, 0, 0), M, e, seg=12)
    for x in (1, -1): ring("bw1", 0.085, (0.1 * x, 0, 0.035), M, e, 0.017, 1.15, (0, -0.35 * x, 0)); cyl("bw2", 0.017, 0.2, (0.06 * x, 0, -0.1), M, e, seg=8).rotation_euler = (0, -0.5 * x, 0)
    return e


def s10():
    fi, _ = den(key=430, chair=True); desk = box("dsk", (2.0, 1.0, 0.12), (0, -0.1, 0.72), mat("dskm", (0.42, 0.22, 0.09), 0.5), bevel=0.03); [box("dskl", (0.12, 0.12, 0.7), (x, y, 0.35), mat("dskm", (0.42, 0.22, 0.09), 0.5)) for x in (-0.88, 0.88) for y in (-0.5, 0.3)]
    k = Sock(None, (-0.36, -0.22, 0.93), 0.98, "hang"); k.e.rotation_euler = (0, -PI2, 0); b = leo(); w = bow(None, (-0.24, -0.39, 1.02), 0.8); o, put = thread("t1", [(0, 0, 0)] * 3, 0.017); o2, put2 = thread("t2", [(0, 0, 0)] * 3, 0.017); a = at(6, 2) + 0.12; r = ring("cr", 0.165, (-0.2, -0.22, 0.93), mat("thr", (0.95, 0.02, 0.05), 0.8, emit=0.35), None, 0.02, rot=(0, 0, PI2))
    def up(t):
        fi(t); q = back(t, a, a + 0.16, 2.6) if t > a else 0; b.place((-0.12, 0.72, 0.12), 0.0); pull = ramp(t, a - 0.28, a + 0.05); pose(b, armL=(-1.12 + 0.2 * pull, 0, -0.2 + 0.55 * pull), armR=(-1.12 + 0.2 * pull, 0, 0.2 - 0.55 * pull), head=(0.32 - 0.24 * ramp(t, a + 0.3, a + 0.5), 0, 0.1 * math.sin(t * 5) * (t < a)), body_rot=(0.12, 0, 0)); face(b, "neutral" if t < a + 0.35 else "happy", 0.5, (0, -0.55) if t < a + 0.35 else (0, 0))
        w.scale = (max(0.001, 0.25 + 0.6 * q),) * 3; hl, hr = W(b.sh["L"], (0, -0.1, -0.95)), W(b.sh["R"], (0, -0.1, -0.95)); put([(-0.17, -0.38, 1.0), tuple((V3((-0.17, -0.38, 1.0)) + hl) / 2 - V3((0, 0, 0.1 * (1 - pull)))), tuple(hl)]); put2([(-0.23, -0.38, 1.0), tuple((V3((-0.23, -0.38, 1.0)) + hr) / 2 - V3((0, 0, 0.1 * (1 - pull)))), tuple(hr)]); cam((0.1, -3.1 + 0.2 * t, 1.72), (-0.04, 0.1, 1.24), 35, 5.6, (0, -0.1, 1.1)); kick(t, a, 0.012)
    return dict(up=up)


def night_den(hm, dog=True):
    """The armchair, the fire almost out, the clock; Max sleeps on the rug.  Same picture in 11 and 12."""
    fi, ph = den(key=150, chair=False, fire=0.65, amb=0.4); armchair((-0.42, 1.5, 0), 0.12, 1.0); wall_clock((-1.38, 3.55, 3.2), hm, 0.52); b = leo(); lamp("AREA", (-3.0, -3.0, 4.6), 95, (0.5, 0.64, 1.0), (-0.2, 1.0, 1.0), 2.0); lamp("AREA", (1.8, 1.6, 1.3), 34, (1.0, 0.55, 0.22), (-0.3, 1.0, 1.0), 0.8); d = None
    if dog: d = make_max(0.8, scarf_=False); d.root.location = (0.82, 0.32, 0); d.root.rotation_euler = (0, 0, -0.75); sphere("dbed", (0.8, 0.62, 0.1), (0.82, 0.36, 0.02), mat("dbed", (0.2, 0.3, 0.42), 0.95), seg=28)
    else: sphere("dbed", (0.8, 0.62, 0.1), (0.82, 0.36, 0.02), mat("dbed", (0.2, 0.3, 0.42), 0.95), seg=28); sphere("dbd2", (0.5, 0.36, 0.04), (0.82, 0.34, 0.1), mat("dbd2", (0.14, 0.22, 0.32), 0.95), seg=24)
    o, put = thread("t3", [(0, 0, 0)] * 5, 0.018); return fi, b, d, put


def inchair(b, t, head=(0, 0, 0), armL=(-0.85, 0, -0.18), armR=(-0.85, 0, 0.18), up_=0.0): b.place((-0.4, 1.1, 0.14 + up_), 0.12); pose(b, armL=armL, armR=armR, legL=(-1.42, 0, 0.06), legR=(-1.42, 0, -0.06), head=head, body_rot=(-0.08, 0, 0))
def tied(b, put, t, sag=0.0): h = W(b.sh["L"], (0, -0.12, -0.98)); put([tuple(h), (0.16, 0.1, 0.42 - sag), (0.5, -0.65, 0.05 + 0.1 * (sag < 0)), (0.95, -1.5, 0.04), (1.4, -2.6, 0.04)])


def s11():
    fi, b, d, put = night_den((9, 30)); Z = [text_obj("zz", "z", 0.26 - 0.05 * i, (0, 0, 0), WHITE, extrude=0.01) for i in range(2)]
    def up(t):
        fi(t); inchair(b, t); face(b, "stare", t, (0.0, 0.0)); tied(b, put, t); d.pose(t, 0, (0.55, 0.0, 0.25), (-1.35, -1.35, 1.35, 1.35), -0.52 + 0.012 * math.sin(t * 2), (0, 0, 0)); d.look("joy", 0.5)
        for i, z in enumerate(Z): u = (t * 0.7 + 0.5 * i) % 1; z.location = (0.55 + 0.3 * u, 0.0, 0.85 + 0.6 * u); z.scale = (0.4 + 0.8 * u,) * 3
        cam((0.05, -3.9 + 0.12 * t, 1.85), (0.0, 1.0, 1.36), 33, 5.6, (0, 0.9, 1.2))
    return dict(up=up)


def s12():
    fi, b, d, put = night_den((3, 0), dog=False); B = sphere("snot", (0.1,) * 3, (0, 0, 0), ghost("snot", (0.75, 0.9, 1.0), 0.35, 0.15), b.head, seg=20)
    def up(t): fi(t); inchair(b, t, (0.18 + 0.03 * math.sin(t * 3), 0.34, 0.1)); lids(b, 0.5); tied(b, put, t); q = 0.05 + 0.07 * (0.5 + 0.5 * math.sin(t * 5)); B.scale = (q,) * 3; B.location = (0.12, -0.5 - 0.6 * q, -0.06); cam((0.05, -3.9 + 0.12 * t, 1.85), (0.0, 1.0, 1.36), 33, 5.6, (0, 0.9, 1.2))
    return dict(up=up)


def s13():
    fi, b, d, put = night_den((3, 0), dog=False); a = at(7, 5) - 0.02; fill((0.6, -1.4, 1.9), 13, (1.0, 0.8, 0.6), (-0.4, 0.9, 1.3), 0.6)
    def up(t):
        fi(t); k = 0 if t < a else 1; j = back(t, a, a + 0.12, 3) if k else 0; inchair(b, t, (0.18 * (1 - k), 0.34 * (1 - k), 0.16 * k), armL=(-0.85 - 0.62 * j, 0, -0.18 + 0.25 * j), up_=0.05 * bump(t, a, a + 0.25)); face(b, "stare", t, (0.6, -0.2)) if k else lids(b, 0.5); tied(b, put, t, -0.35 * j if k else 0.0); cam((0.22, -1.75, 1.62), (-0.18, 0.7, 1.33), 33, 5.6, (0, 0.5, 1.3)); kick(t, a, 0.03)
    return dict(up=up)


# ---------------- 4. the red line through the white town ----------------
NSNOW = mat("nsnow", (0.5, 0.58, 0.86), 0.92)
def xc(y): return 1.25 * math.sin(0.42 * y + 0.3)


def village(moon=(3.6, 17.0), key=430, houses=True, lamps_=True, amb=0.85):
    """Winding street at night: houses left and right, a red line in the middle."""
    sky17("night", y=52, moon=moon, r=2.4, amb=amb); box("sgr", (90, 90, 0.2), (0, 20, -0.1), NSNOW); r = random.Random(11); C = ((0.72, 0.36, 0.32), (0.32, 0.45, 0.68), (0.8, 0.62, 0.36), (0.42, 0.56, 0.48), (0.66, 0.5, 0.66))
    if houses:
        for i in range(9): y = 2.2 + 3.5 * i; [setattr(cottage((xc(y) + sg * (4.1 + r.uniform(0, 0.4)), y + (0.9 if sg > 0 else 0), 0), r.uniform(2.8, 3.3), r.uniform(2.1, 2.7), 2.6, C[(2 * i + (sg > 0)) % 5], (r.random() < 0.6, r.random() < 0.6)), "rotation_euler", (0, 0, sg * 0.32)) for sg in (1, -1)]
    if lamps_: [street_lamp((xc(y) + 1.5 * sg, y, 0), 260, 3.2, 0 if sg < 0 else PI) for y, sg in ((4.4, -1), (12.0, 1))]
    [pine_s((x, y, 0), k) for x, y, k in ((-8, 9, 1.3), (8.6, 14, 1.5), (-9, 20, 1.6), (4.5, 33, 1.7), (-3.5, 35, 1.5))]
    lamp("AREA", (-5, -7, 8), key, (0.62, 0.72, 1.0), (0, 4, 0), 5); lamp("AREA", (5, 10, 9), key * 1.2, (0.55, 0.64, 1.0), (0, 8, 0), 5)


def redline(y0=-4, y1=34, z=0.05, r=0.045): return thread("line", [(xc(y) + 0.16 * math.sin(2.3 * y), y, z) for y in [y0 + 1.0 * i for i in range(int(y1 - y0) + 1)]], r)


def lantern19(e, h, energy=None): e.location = (h.x, h.y, h.z - 0.34)


def s14():
    village(key=620); redline(); b = leo(); e = lantern3(None, (0, 0, 0), 75, 1.0); f = flakes(-1.0, 16, 420, 7, 1.0)
    def up(t): f(t); y = 1.0 + 1.35 * t; b.place((xc(y) + 0.22, y, 0), PI + 0.42 * 1.25 * math.cos(0.42 * y + 0.3)); b.walk(t, 1.15, arms=False); b.sh["R"].rotation_euler = (-1.0, 0, -0.1); lantern19(e, W(b.sh["R"], (0, -0.05, -0.95))); cam((0.4, -7.0 + 0.5 * t, 9.4 + 0.3 * t), (0.3, 5.4, 0.0), 32, 9, (0, 3, 0))
    return dict(up=up)


def s15():
    village(moon=(-3.4, 15.5), key=520); redline(-6, 34, 0.05, 0.03); f = flakes(-1.6, 6, 260, 4, 1.0); b = leo(); e = lantern3(None, (0, 0, 0), 55, 1.0); g = Goose(0.95); p = Pigeon(1.5); a = Alley(1.15); H = at(8, 10) + 0.3; fill((-1.6, -5.2, 2.6), 90, (0.8, 0.86, 1.0), (0, 0, 1.0), 1.4)
    def up(t):
        f(t); q = min(t, H + 0.06); y = 0.35 - 0.75 * q; st = 1 if t < H + 0.06 else 0; b.place((-0.86, y - 0.3, 0), 0.0); b.walk(t if st else H, 1.1, arms=False); b.sh["L"].rotation_euler = (-1.0, 0, 0.1); lantern19(e, W(b.sh["L"], (0, -0.05, -0.95))); h = ramp(t, H - 0.02, H + 0.08)
        if not st: b.root.location.z = 0.22 * bump(t, H + 0.06, H + 0.3); b.sh["R"].rotation_euler = (-0.6, 0, -0.9)
        face(b, "neutral" if st else "stare", t, (0.1, 0) if st else (0.7, 0)); g.root.location = (0.3, y + 0.2, 0); g.root.rotation_euler = (0, 0, -0.2 * h); g.up(t, head=(0, -0.45 - 0.22 * h, 0.93 + 0.08 * h), look=(-0.12 * h, 0, 0), beak=1.25 * h * (1 if t < H + 0.42 else 0.0), lid=0.5 - 0.25 * h, step=1.0 * st, wings=0.75 * h * (t < H + 0.5), flop=(0.04 * math.sin(t * 9), 0, 0)); p.root.location = (0.86, y + 0.8, 0); p.up(t, 1.0 * st, (0, 0.1 * math.sin(t * 9), 0)); a.root.location = (1.2, y + 2.0, 0); a.up(t, 1.0 * st)
        cam((-0.04, -4.8, 1.45), (-0.04, 0, 1.0), 34, 6.3, (0, -0.4, 1.0)); kick(t, H + 0.02, 0.035)
    return dict(up=up)


def spot_dark(k=1.0, moon=(-4.5, 13.0)):
    """The edge of town, only the boy's lantern."""
    sky17("night", y=46, moon=moon, r=2.0, amb=0.7); snowground(NSNOW); [pine_s((x, y, 0), q) for x, y, q in ((-3.4, 5.0, 1.0), (3.7, 6.2, 1.2), (-6.5, 9, 1.5), (7.4, 11, 1.7), (1.0, 13, 1.5))]; town(((17, 0.0), (22, 1.2)), 9, 0.4, 9); lamp("AREA", (-5, -8, 7), 260 * k, (0.6, 0.72, 1.0), (0, 0, 1.0), 4); lamp("AREA", (5, 5, 6), 330 * k, (0.55, 0.66, 1.0), (0, 0, 1.0), 2.5)


def mouthsock(d, s=0.82): k = Sock(d.head, (0.0, -0.66, -0.24), s / 0.95, "hang"); k.e.rotation_euler = (0, 0, 0); return k


def s16():
    spot_dark(0.8); f = flakes(-1.2, 5, 160, 3); d = make_max(0.95, scarf_=False); k = mouthsock(d, 0.95); L_ = lamp("SPOT", (-1.0, -3.6, 1.6), 0, (1.0, 0.78, 0.46), (0.1, 0, 0.95), 0.25); L_.data.spot_size = 0.78; L_.data.spot_blend = 0.4; sm, h, _ = snowman((1.5, 1.7, 0), 1.0, -0.2); a = 0.12
    def up(t):
        f(t); on = t > a; L_.data.energy = 620 if on else 0; j = back(t, a + 0.06, a + 0.22, 2.4) if t > a + 0.06 else 0; d.root.location = (-0.05, 0.15, 0.1 * bump(t, a + 0.06, a + 0.24)); d.root.rotation_euler = (0, 0, 0.95); d.pose(t, 0.0, (0.05, 0, -0.95 * j), (0, 0, 0, 0)); d.look("scared" if on else "neutral", 0.5, (0, 0)); k.flop(0.1 * math.sin(t * 14) * math.exp(-3 * max(0, t - a)) * on)
        for (p, sg) in d.ears: p.rotation_euler = (0, sg * (0.5 - 1.7 * j), 0)
        cam((0.1, -3.75 - 0.05 * t, 1.36), (0.16, 0.1, 0.98), 34, 5.6, (0, -0.3, 1.2)); kick(t, a, 0.02)
    return dict(up=up)


def s17():
    spot_dark(1.0); f = flakes(-1.2, 5, 160, 3); sm, h, _ = snowman((0.5, 0.25, 0), 1.0, -0.15); d = make_max(0.86, scarf_=False); k = Sock(h, (0, 0.0, 0.42), 1.28, "hat"); fill((-1.6, -3.6, 2.4), 95, (1.0, 0.8, 0.5), (0.2, 0, 1.3), 0.8)
    def up(t):
        f(t); w = math.sin(t * 13); q = 0.42 - 0.26 * ramp(t, 0.2, 1.05) + 0.02 * w; k.e.location = (0, 0.0, q); d.root.location = (0.14, 0.02, 0.02); d.root.rotation_euler = (0, 0, PI2); d.pose(t, 1.0, (0.55 + 0.1 * w, 0, 0), (-0.5 + 0.12 * w, -0.5 - 0.12 * w, 1.12, 1.12), 0.36, (-1.12, 0, 0)); d.look("neutral", 0.5, (0.2, 0.2)); h.rotation_euler = (0.03 * w, 0.05 * w, 0); cam((-0.05, -4.6 + 0.2 * t, 1.5), (-0.02, 0.1, 1.28), 34, 5.6, (0, 0, 1.4))
    return dict(up=up)


def s18():
    spot_dark(1.0); f = flakes(-1.2, 5, 160, 3); sm, h, _ = snowman((0.0, 0.25, 0), 1.0, 0.0); k = Sock(h, (0, 0.0, 0.16), 1.28, "hat"); d = make_max(0.82, scarf_=False); g = Goose(0.95); fill((-1.6, -3.6, 2.4), 100, (1.0, 0.8, 0.5), (0.2, 0, 1.3), 0.8); a = 0.55
    def up(t): f(t); d.root.location = (0.98, -0.12, 0); d.root.rotation_euler = (0, 0, -0.25); dog_sit(d, t, 1.0, (-0.1, 0, 0)); d.look("happy", 0.5); q = back(t, a, a + 0.24); g.root.location = (-1.02, -0.2, 0); g.root.rotation_euler = (0, 0, 0.75); g.up(t, look=(0, 0, 0.35 - 1.05 * q), lid=0.5, flop=(0.1 * math.sin((t - a) * 14) * math.exp(-4 * max(0, t - a)) * (t > a), 0, 0)); k.flop(0.03 * math.sin(t * 4)); cam((0.0, -4.7 + 0.15 * t, 1.5), (0.0, 0.1, 1.22), 33, 6.3, (0, -0.2, 1.3))
    return dict(up=up)


def s19():
    spot_dark(1.0); f = flakes(-1.2, 5, 170, 3); g = walt(True, "socks", "LR"); e = lantern3(None, (0, 0, 0), 60, 1.15); b = leo(); sm, h, _ = snowman((1.5, 0.9, 0), 0.9, -0.5); Sock(h, (0, 0.0, 0.16), 1.28, "hat"); fill((-1.4, -3.4, 2.6), 60, (1.0, 0.82, 0.56), (-0.2, 0, 1.8), 0.8)
    def up(t):
        f(t); g.place((-0.42, 0.25, 0), 0.32); g.lean(0.07, 0, (0.05, 0, 0.35 - 0.25 * ramp(t, 0.5, 0.9))); g.rest(); g.sh["R"].rotation_euler = (-0.95, 0.1, 0.0); g.el["R"].rotation_euler = (-0.5, 0, 0); hold_lantern(g, e, "R", 0, 0.05 * math.sin(t * 3)); g.face("sad", t, (0.3, -0.25), k=say("W", t)); b.place((0.6, -0.35, 0), -0.55); pose(b, head=(-0.28, 0, 0.0)); face(b, "neutral", t, (-0.4, 0.6)); cam((0.05, -4.8 + 0.2 * t, 1.72), (0.08, 0, 1.46), 33, 5.6, (0, 0, 1.6))
    return dict(up=up)


def kneeling(warm=66):
    spot_dark(0.9); f = flakes(-1.2, 5, 170, 3); g = walt(True, "socks", "LR"); b = leo(); e = lantern3(None, (0.12, 0.35, 0.36), 40, 1.1); fill((0.3, -3.2, 2.3), warm, (1.0, 0.8, 0.52), (0, 0, 1.2), 0.8); return f, g, b


def s20():
    f, g, b = kneeling(); w = at(11, 9)
    def up(t):
        f(t); g.kneel((-0.86, 0.1, 0), 1.0, 0.2, (0.1, 0, -0.1)); b.place((0.52, 0.0, 0), -0.85); pose(b, head=(-0.12, 0, 0.1)); face(b, "neutral", t, (-0.45, 0.35)); g.face("happy", 0.62, (0.1, 0.0), k=say("W", t)); n = W(b.neck); j = 0.03 * math.sin(t * 5)
        g.reach("L", (n.x - 0.42, n.y - 0.18, n.z - 0.12 + j), (0.6, 0.6, 0), (0.7, 0.3, 0.2), (0.5, 0.3, -1.0), 0.45); g.reach("R", (n.x - 0.36, n.y + 0.3, n.z - 0.12 - j), (0.6, -0.6, 0), (0.7, -0.3, 0.2), (-0.5, 0.3, -1.0), 0.45); b.st.rotation_euler = (0.05 * math.sin(t * 4), 0, 0); k = ramp(t, w - 0.35, w + 0.5); cam((lerp(-0.1, 0.05, k), lerp(-4.6, -3.7, k), 1.5), (lerp(-0.14, 0.02, k), 0, lerp(1.26, 1.2, k)), 34, 5.0, (0, 0, 1.2))
    return dict(up=up)


def s21():
    f, g, b = kneeling(60); b.root.location = (9, 9, 0)
    def up(t): f(t); g.kneel((0.0, 0.1, 0), 0.22, 0.12, (0.03, 0.05 * math.sin(t * 1.5), 0.02)); g.face("happy" if t > at(11, 14) + 0.3 else "neutral", 0.62, (0.15, -0.25), k=say("W", t)); cam((0.12, -2.95 + 0.18 * t, 1.5), (0.03, 0, 1.44), 36, 5.0, (0, -0.3, 1.4))
    return dict(up=up)


def crowd(z=0.0):
    """Everybody who followed the string, in one row."""
    g = walt(True, "socks", "LR"); b = leo(); q = Goose(0.95); p = Pigeon(1.5); a = Alley(1.15); sm, h, _ = snowman((1.72, 1.35, 0), 0.95, 0.0); Sock(h, (0, 0.0, 0.16), 1.28, "hat"); return g, b, q, p, a, h


def s22():
    spot_dark(1.1); f = flakes(-1.2, 5, 170, 4); g, b, q, p, a, h = crowd(); e = lantern3(None, (0, 0, 0), 60, 1.15); fill((0.0, -4.4, 2.4), 120, (1.0, 0.82, 0.56), (0, 0, 1.2), 1.2); a0 = at(12, 1) + 0.02
    def up(t):
        f(t); k = lambda i: back(t, a0 + 0.045 * i, a0 + 0.045 * i + 0.16, 2.2) if t > a0 + 0.045 * i else 0.0; z = lambda i, r: r * (1 - k(i)); g.place((-0.5, 0.85, 0), 0); g.lean(0.04, 0, (0.08, 0, z(1, 1.0))); g.rest(); g.face("neutral", 0.5, (0, -0.2)); e.location = (0.62, -0.72, 0.36); b.place((0.22, 0.0, 0), 0); pose(b, head=(0.05, 0, z(0, -0.9))); face(b, "neutral", 0.5, (0, -0.1)); q.root.location = (1.02, 0.3, 0); q.up(t, look=(0, 0, z(2, -1.2)), lid=0.5); p.root.location = (-0.42, -0.5, 0); p.up(t, look=(0, 0, z(3, 1.3))); a.root.location = (-1.12, 0.05, 0); a.up(t, look=(0, 0, z(4, 0.9))); h.rotation_euler = (0, 0, z(5.5, -1.1)); cam((0.05, -5.0, 1.62), (0.05, 0, 1.18), 33, 7, (0, 0, 1.2))
    return dict(up=up)


def s23():
    spot_dark(1.0, moon=(-6.0, 17.0)); f = flakes(-1.2, 5, 150, 3); d = make_max(0.95, scarf_=False); fill((-0.8, -3.6, 2.2), 85, (1.0, 0.82, 0.56), (0, 0, 0.9), 0.9); a = 0.35; b = at(12, 6)
    def up(t):
        f(t); k = back(t, a, a + 0.2) if t > a else 0; j = back(t, b, b + 0.18) if t > b else 0; d.root.location = (0, 0.1, 0); dog_sit(d, t, 0.35 + 0.65 * (t > b), (-0.06, 0.34 * k - 0.62 * j, 0.0)); d.look("neutral", 0.5, (0, 0.25))
        for i, (p, sg) in enumerate(d.ears): p.rotation_euler = (0, sg * (0.55 - 1.75 * (k if i == 0 else j)), 0)
        cam((0.0, -3.0 + 0.2 * t, 1.12), (0.0, 0, 1.0), 35, 5.6, (0, -0.4, 1.1))
    return dict(up=up)


# ---------------- 5. Mom's lost, too ----------------
def s24():
    spot_dark(0.8, moon=(-2.6, 12.0)); f = flakes(-0.9, 5, 170, 3); b = leo(); fill((1.1, -2.6, 1.0), 30, (1.0, 0.76, 0.46), (0, 0, 1.3), 0.6); show(b.st, True)
    def up(t): f(t); b.place((0, 0.1, 0), 0.12); pose(b, armL=(-1.08, 0, -0.66), armR=(-1.08, 0, 0.66), head=(0.2 - 0.06 * ramp(t, 0.9, 1.6), 0.0, 0.05), body_z=0.012 * math.sin(t * 2.4)); b.st.rotation_euler = (-0.75, 0, 0); face(b, "sad", 0.5, (0.0, -0.6), k=0.75 * say("L", t)); cam((0.12, -2.5 + 0.16 * t, 1.5), (0.02, 0, 1.36), 37, 5.0, (0, -0.2, 1.4))
    return dict(up=up)


def s25():
    spot_dark(0.9, moon=(-6.4, 16.5)); f = flakes(-1.0, 5, 120, 3); d = make_max(0.95, scarf_=False); T = empty("T", (0.5, -0.62, 2.05)); scarf_end(T, 0.34, 1.35); fill((-1.0, -2.8, 1.8), 42, (1.0, 0.82, 0.56), (0, -0.3, 1.1), 0.7)
    def up(t):
        f(t); k = back(t, 0.22, 0.38) if t > 0.22 else 0; n = 0.03 * math.sin(t * 40) * (t < 0.24); d.root.location = (-0.24, 0.35, 0); d.root.rotation_euler = (0, 0, 0.4); dog_sit(d, t, 0, (-0.1 + n - 0.12 * k, 0, 0.12 - 0.4 * k)); d.look("scared" if k else "neutral", 0.5, (0.3, 0)); T.rotation_euler = (0.1 * math.sin(t * 6), 0, 0.2)
        for (p, sg) in d.ears: p.rotation_euler = (0, sg * (0.55 - 1.8 * k), 0)
        cam((0.12, -2.45, 1.3), (0.06, 0, 1.16), 38, 5.0, (0, -0.5, 1.1))
    return dict(up=up)


def s26():
    spot_dark(1.1); f = flakes(-1.2, 5, 170, 4); g = walt(True, "socks", "R"); redsock(g, "R"); d = make_max(0.86, scarf_=False); q = Goose(0.95); fill((-0.4, -4.4, 2.6), 120, (1.0, 0.82, 0.56), (0, 0, 1.0), 1.2); a = at(14, 7) - 0.02; bare = Walt.feet
    foot = g.c.hip["L"]; SK_ = [o for o in foot.children if "_shoe" in o.name] + list(g.sock["L"]); [o.data.materials.__setitem__(0, L3.SKIN) for o in SK_]; toes = [sphere("toe", (0.062 if i else 0.08, 0.08, 0.062 if i else 0.08), (-0.17 + 0.09 * i, -0.3, -0.94), L3.SKIN, foot, seg=12) for i in range(5)]
    pts0 = [(0, 0, 0)] * 6; K = Loft("ssk", [(0, 0, 0.1 * i) for i in range(6)], (0.2, 0.22, 0.2, 0.17, 0.15, 0.02), [(0, K_PLAIN()), (0.62, WYARN)], None); F = puffs(9, (0.9, 0.94, 1.0), 4, "snp")
    def up(t):
        f(t); off = t > a; j = back(t, a, a + 0.2) if off else 0; w = math.sin(t * 17) * (not off); fall = ramp(t, a + 0.02, a + 0.3); g.place((-1.0, 0.15, 0.03 * abs(w) * (not off) - 0.62 * fall), 0.95); g.lean(-0.12 - 0.28 * fall, 0, (0.1 + 0.2 * fall, 0, 0.0), (-1.2 + 0.05 * w - 0.35 * fall, 0.05 - 1.2 * fall), 0.06 * w)
        g.rest(); A = 1.3 + 0.35 * w; g.sh["L"].rotation_euler = (-0.6, -A, 0); g.sh["R"].rotation_euler = (-0.6, A, 0); g.face("shock", t, (0.4, -0.5)); ft = W(foot, (0, -0.02, -0.72)); toe = W(foot, (0, -0.42, -0.95)); x = 0.0 if not off else 1.0
        d.root.location = (1.5 + 0.09 * w + 0.22 * j, 0.3, 0); d.root.rotation_euler = (0, 0, -PI2 + 0.62); d.pose(t, 0.8, (-0.1 + 0.08 * w, 0, 0.1), (-0.45, -0.45, 0.35, 0.35), -0.1 * (not off), (0.12, 0, 0)); d.look("neutral", 0.5, (0.2, 0.2)); m = W(d.head, (0, -0.68, -0.22))
        if not off: K.set([tuple(ft), tuple(ft.lerp(toe, 0.55) + V3((0, 0, -0.04))), tuple(toe), tuple(toe.lerp(m, 0.4)), tuple(toe.lerp(m, 0.85)), tuple(m)])
        else: s_ = 0.12 * math.sin(t * 20); K.set([tuple(m + V3(v)) for v in ((0.02, 0, 0.0), (-0.12, 0, -0.1), (-0.2, s_, -0.28), (-0.24, s_, -0.45), (-0.34, s_, -0.54), (-0.44, s_, -0.56))])
        [setattr(o, "hide_render", not off) for o in toes]; F((-0.95, 0.1, 0.05), (t - a - 0.2) / 0.6, 0.7); q.root.location = (30, 30, 0); q.up(t); cam((0.1, -5.2, 1.45), (0.12, 0, 1.12), 32, 6.3, (0, 0, 1.0)); kick(t, a, 0.04)
    return dict(up=up)


def gallop(d, t, sp=1.0, head=(0, 0, 0)): a = t * 15 * sp; q = math.sin(a); d.pose(t, 0.4, (head[0] - 0.1 * q, head[1], head[2]), (0.95 * q, 0.95 * math.sin(a + 0.5), -0.95 * q, -0.95 * math.sin(a + 0.5)), 0.13 * max(0, math.cos(a)), (0.1 * math.cos(a), 0, 0))


def s27():
    spot_dark(1.1); f = flakes(-0.6, 6, 200, 4); g = walt(True, "left", "L"); d = make_max(0.95, scarf_=False); k = mouthsock(d, 0.95); q = Goose(0.95); b = leo(); fill((0.4, -4.6, 2.4), 130, (1.0, 0.86, 0.66), (0, 0, 1.0), 1.2); F = puffs(12, (0.9, 0.94, 1.0), 4, "snp"); F2 = puffs(12, (0.9, 0.94, 1.0), 9, "snp2")
    def up(t):
        f(t); y = 2.6 - 3.7 * min(t / 1.05, 1.6) ** 1.25; d.root.location = (0.22 + 0.1 * math.sin(t * 5), y, 0); d.root.rotation_euler = (0, 0, 0.12); gallop(d, t); d.look("neutral", 0.5, (0, 0)); k.flop(0.1 * math.sin(t * 15), 0.5, 0.35); g.place((-0.95, 3.6, -0.62), 0.35); g.lean(-0.3, 0, (0.25, 0, 0), (-1.5, -1.3)); g.rest(); g.face("shock", t, (0.2, -0.2)); g.sh["R"].rotation_euler = (-2.2, 0.5, 0); g.sh["L"].rotation_euler = (-2.2, -0.5, 0); b.place((0.95, 4.0, 0), -0.15); pose(b, armL=(-0.4, 0, 0.6), armR=(-0.4, 0, -0.6)); face(b, "stare", t, (-0.3, -0.2)); q.root.location = (1.75, 4.2, 0); q.up(t, look=(0, 0, -0.2), lid=0.2)
        F((0.22, y + 0.9, 0.05), (t % 0.4) / 0.4, 0.5); F2((0.22, y + 1.5, 0.05), ((t + 0.2) % 0.4) / 0.4, 0.5); cam((0.0, -4.3, 0.95), (0.05, 0.6, 1.0), 31, 6.3, (0, -0.4, 0.9))
    return dict(up=up)


def s28():
    village(moon=(-6.0, 15.0), key=460, houses=False, lamps_=False); town(((9, 0.0), (15, 0.8)), 6, 0.5, 10); f = flakes(-1.0, 6, 220, 5); d = make_max(0.95, scarf_=False); k = mouthsock(d, 0.95); P_ = mat("polec", (0.12, 0.13, 0.15), 0.4, metal=0.6); [cyl("sgp", 0.05, 2.6, (x, 1.3, 1.3), P_, seg=10) for x in (-0.75, 0.75)]; box("sgb", (2.2, 0.1, 0.8), (0, 1.25, 2.5), mat("sgg", (0.05, 0.25, 0.16), 0.6), bevel=0.03); text_obj("sgt", "GOODBYE", 0.34, (0, 1.18, 2.52), WHITE, extrude=0.01); text_obj("sgt2", "COME BACK SOON", 0.17, (0, 1.18, 2.24), WHITE, extrude=0.008); box("sgs", (2.3, 0.2, 0.1), (0, 1.25, 2.93), SNOW, bevel=0.04); F = puffs(12, (0.9, 0.94, 1.0), 4, "snp"); fill((-0.4, -4.4, 2.4), 120, (0.8, 0.88, 1.0), (0, 0, 1.0), 1.2)
    def up(t): f(t); x = -1.9 + 6.2 * t; d.root.location = (x, 0, 0); d.root.rotation_euler = (0, 0, PI2 - 0.25); gallop(d, t, 1.1); d.look("neutral", 0.5, (0, 0)); k.flop(0.1 * math.sin(t * 15), 0.55, 0.3); F((x - 0.9, 0, 0.05), (t % 0.35) / 0.35, 0.5); cam((0.1 + 1.0 * t, -5.0, 1.4), (0.0 + 1.0 * t, 0.2, 1.45), 31, 6.3, (0, 0, 1.0))
    return dict(up=up)


def s29():
    """The whole procession on the bridge, black against the moon."""
    BG.inputs[0].default_value = (0.05, 0.07, 0.22, 1); BG.inputs[1].default_value = 0.55; sky17("night", y=60, moon=None, amb=0.5); disc(8.4, (0.6, 50, 11.6), (1.0, 0.92, 0.7), 1.5); box("sgr", (90, 60, 0.2), (0, 20, -1.3), NSNOW); bridge(); ridge(1.4, 1.2, 40, (0.08, 0.1, 0.28), 3); [pine_s((x, y, -1.0), k) for x, y, k in ((-7.4, 9, 1.5), (8.4, 11, 1.7))]; [sphere("bnk", (4.4, 5, 1.3), (6.6 * x, 0.6, -0.95), NSNOW, seg=36) for x in (1, -1)]
    f = flakes(-2.0, 8, 240, 6); lamp("AREA", (-5, -9, 5), 150, (0.5, 0.62, 1.0), (0, 0, 1.6), 5); lamp("AREA", (0.5, 7, 7), 700, (0.95, 0.9, 1.0), (0, 0, 1.6), 3.0); d = make_max(0.8, scarf_=False); k = mouthsock(d, 0.95); b = leo(); b.root.scale = (0.62,) * 3; g = walt(True, "left", "L"); g.root.scale = (0.86,) * 3; e = lantern3(None, (0, 0, 0), 34, 0.9); q = Goose(0.8); p = Pigeon(1.2); a = Alley(0.95); C = [(d.root, 2.55, 0), (b.root, 1.3, 0.1), (q.root, 0.45, -0.1), (g.root, -0.75, 0.1), (a.root, -1.85, 0.0), (p.root, -2.6, -0.1)]
    def z(x): return bz(x) if abs(x) < 3.9 else 0.12
    def up(t):
        f(t, 0.7); v = -2.15 + 1.02 * t
        for o, x, y in C: X = x + v; o.location = (X, y, z(X)); o.rotation_euler = (0, 0, PI2)
        gallop(d, t, 0.8); d.look("neutral", 0.5); k.flop(0.08 * math.sin(t * 12), 0.4, 0.2); b.walk(t, 1.5); b.root.location.z += 0.0; face(b, "neutral", 0.5); l = b.root.location.copy(); q.up(t, step=1.6, head=(0, -0.55, 0.9), wings=0.25 + 0.2 * math.sin(t * 14)); G = g.root.location.copy(); g.walk(t, 1.15, (0, 0, 0), 0.22); g.root.location = G; g.sh["L"].rotation_euler = (-1.5, 0, 0); g.el["L"].rotation_euler = (-0.2, 0, 0); hold_lantern(g, e, "L", 0, 0.1 * math.sin(t * 8)); g.face("neutral", 0.5); a.up(t, 1.3); p.up(t, 1.6); cam((0.0 + 0.12 * t, -11.6, 1.5), (0.0 + 0.12 * t, 0, 2.35), 44, 11, (0, 0, 1.6))
    return dict(up=up)


# ---------------- 6. lost and found ----------------
def sockhand(c, sd="L"):
    """The red sock as a glove on a square hand, white toe at the tip."""
    p = c.sh[sd]; e = empty("skh", (0, 0, 0), p); box("sk1", (0.55, 0.58, 0.44), (0, 0, -0.8), K_PLAIN(), e, bevel=0.12, seg=4); box("sk2", (0.585, 0.615, 0.13), (0, 0, -0.57), RIB, e, bevel=0.05); box("sk3", (0.535, 0.565, 0.3), (0, 0, -1.07), WYARN, e, bevel=0.14, seg=5); return e


def ruby(sock_=True, snow=True, shawl=True):
    r = make_ruby(30, False); r.sk = sockhand(r, "L") if sock_ else None; G = mat("shawl", (0.5, 0.53, 0.6), 0.95)
    if shawl: r.sw = [cyl("shw", 0.84, 0.62, (0, 0.03, 1.72), G, r.body, r2=0.5, seg=36), cyl("shr", 0.52, 0.16, (0, 0.0, 2.0), G, r.body, r2=0.5, seg=36)]; r.sw[0].scale = (1, 0.8, 1); r.sw[1].scale = (1, 0.8, 1)
    if snow: [sphere("rsn", (a, b, 0.07), (x, y, 0.53), SNOW, r.head, seg=16) for a, b, x, y in ((0.3, 0.26, 0.08, 0.0), (0.2, 0.2, -0.24, 0.08))]
    return r


def onbench(r, t, head=(0.32, 0.3, 0.0), armL=(-0.75, 0, -0.3), armR=(-0.7, 0, 0.3), x=0.0): r.place((x, 0.86, 0.62 - 0.86 * 0.94 + 0.06), 0.0); pose(r, armL=armL, armR=armR, legL=(-1.42, 0, 0.03), legR=(-1.42, 0, -0.03), head=(head[0] + 0.015 * math.sin(t * 2), head[1], head[2]), body_z=0.01 * math.sin(t * 2), body_rot=(-0.05, 0, 0))


def dogrest(d, t, loc, rz, head=(0.5, 0, 0)): d.root.location = loc; d.root.rotation_euler = (0, 0, rz); d.pose(t, 0, head, (-1.35, -1.35, 1.35, 1.35), -0.52 + 0.012 * math.sin(t * 2), (0, 0, 0))


def s30():
    f = station("dawn", 460, 230); r = ruby(); d = make_max(0.86, scarf_=False); show(d.tongue, False) if hasattr(d, "tongue") else None
    def up(t): f(t); onbench(r, t); lids(r, 0.5); [setattr(m, "hide_render", True) for m in r.mouths.values()]; dogrest(d, t, (0.42, -0.28, 0.05), 0.55, (0.3, 0, 0.1)); d.look("neutral", 0.5, (0, 0.1)); cam((0.0, -7.3 + 0.35 * t, 1.75), (0.0, 0.9, 1.86), 34, 7, (0, 0.8, 1.2))
    return dict(up=up)


def s31():
    f = station("dawn", 460, 230); r = ruby(); d = make_max(0.86, scarf_=False)
    def up(t): f(t); onbench(r, t, (0.36, 0.3, 0.1), armL=(-0.92, 0, -0.42)); lids(r, 0.5); [setattr(m, "hide_render", True) for m in r.mouths.values()]; d.root.location = (0.98, 0.0, 0.05); d.root.rotation_euler = (0, 0, -0.75); dog_sit(d, t, 0.5, (-0.16, 0.12, -0.35)); d.look("happy", 0.5, (-0.3, 0.2)); cam((0.24, -3.5 + 0.25 * t, 1.5), (0.24, 0.6, 1.2), 34, 5.0, (0.1, 0.2, 0.95))
    return dict(up=up)


def storm(n=900, thick=0.35, col=(0.86, 0.9, 0.97), ymin=-1.6, key=330):
    """White-out.  Returns (snow update, set(thickness))."""
    BG.inputs[0].default_value = (*col, 1); BG.inputs[1].default_value = 1.05; box("sgr", (60, 60, 0.2), (0, 0, -0.1), mat("stormg", (0.9, 0.93, 1.0), 0.95)); S = precip("snow", 5.5, ymin, 6, n, 9); M = []
    for i, y in enumerate((-1.3, 1.4, 3.2, 5.5)): m = ghost("mist" + str(i), col, thick, 0.75); plane("mst", 24, 14, (0, y, 5), m); M.append(next(q for q in m.node_tree.nodes if q.type == "MIX_SHADER"))
    lamp("AREA", (-3.0, -5.5, 4.4), key, (0.92, 0.95, 1.0), (0, 0, 1.0), 4)
    def thick_(*k): [setattr(m.inputs[0], "default_value", v) for m, v in zip(M, k)]
    return (lambda t, sp=3.4: precip_update(S, t, sp, 1.9)), thick_


def kneelc(c, loc, rz, head=(0, 0, 0), armL=(0, 0, 0), armR=(0, 0, 0), lean=0.1): s = c.root.scale[0]; c.place((loc[0], loc[1], loc[2] - 0.5 * s), rz); pose(c, armL=armL, armR=armR, legL=(1.42, 0, 0), legR=(1.42, 0, 0), head=head, body_rot=(lean, 0, 0))


def s32():
    f, k = storm(900, 0.3); r = ruby(False, True, False); b = leo(); a = at(17, 6); fill((0.2, -3.0, 1.6), 24, (1.0, 0.9, 0.82), (0.1, 0, 1.2), 0.7)
    def up(t):
        f(t); k(0.0, 0.34, 0.4, 0.5); w = 0.06 * math.sin(t * 9); pull = ramp(t, a, a + 0.35); kneelc(r, (-0.86, 0.14, 0), 1.0, (0.14, 0, -0.12), (-1.42 + w, 0, -0.1 + 0.18 * pull), (-1.42 - w, 0, 0.1 - 0.18 * pull), 0.16); b.place((0.62, 0.0, 0), -0.85); pose(b, armL=(-0.3, 0, 0.0), armR=(-0.3, 0, 0.0), head=(-0.1, 0.03 * math.sin(t * 24), 0.12)); face(r, "sad", 0.5, (0.2, 0.0)); face(b, "sad", 0.5, (-0.2, 0.2)); b.st.rotation_euler = (-0.5 + 0.12 * math.sin(t * 7), 0.5 + 0.15 * math.sin(t * 9), 0); cam((-0.06, -4.7 + 0.25 * t, 1.42), (-0.1, 0, 1.24), 34, 5.6, (0, 0, 1.2))
    return dict(up=up)


def shadow_person(i, s=1.0):
    c = Char("shp" + str(i), (0.5, 0.53, 0.6), (0.44, 0.47, 0.55), s, hair_mom if i % 2 else hair_boy, (0.4, 0.42, 0.5)); M = mat("shp", (0.42, 0.46, 0.56), 1.0)
    for o in c.root.children_recursive:
        if o.type in ("MESH", "CURVE"): o.data.materials.clear(); o.data.materials.append(M)
    return c


def s33():
    f, k = storm(1100, 0.3, ymin=-3.0); b = leo(); C = [shadow_person(i, 0.98 + 0.05 * (i % 3)) for i in range(6)]
    def up(t):
        f(t); k(0.0, 0.3, 0.45, 0.6); b.place((0.0, 0.2, 0), 0.0); pose(b, armL=(-0.5, 0, -0.4), armR=(-0.5, 0, 0.4), head=(-0.06, 0, 0.55 * math.sin(t * 2.6))); face(b, "sad", 0.5, (0.3 * math.sin(t * 2.6), 0.15)); b.st.rotation_euler = (-0.4 + 0.12 * math.sin(t * 7), 0.6 + 0.15 * math.sin(t * 9), 0)
        for i, c in enumerate(C): sg = 1 if i % 2 else -1; y = (-0.9, 1.3, 1.9, -1.4, 2.6, 1.1)[i]; c.place((sg * (-2.6 + (0.0, 0.5, 1.5, -1.2, 2.6, 3.2)[i] + 2.1 * t), y, 0), sg * PI2); c.walk(t + 0.3 * i, 1.0); [setattr(e, "hide_render", True) for e in c.eyes]
        cam((0.0, -4.6 - 1.1 * t, 1.75 + 0.2 * t), (0.0, 0, 1.05), 34, 8, (0, 0.2, 1.0))
    return dict(up=up)


def s34():
    f, k = storm(1300, 0.3, ymin=-2.2); r = ruby(False, True, False)
    def up(t): f(t); q = ramp(t, 0.55, 2.3); k(0.04 + 0.6 * q, 0.6, 0.7, 0.8); r.place((0.0 + 0.1 * t, 0.2 + 0.5 * t, 0), 0.5 * math.sin(t * 1.9)); pose(r, armL=(-2.1, 0, -0.72), armR=(-2.1, 0, 0.72), head=(-0.08, 0, 0.2 * math.sin(t * 2.4)), body_rot=(0.05, 0, 0)); face(r, "shock", 0.5, (0.2 * math.sin(t * 2), 0)); cam((0.0, -4.5 - 0.2 * t, 1.65), (0.05, 0, 1.45), 34, 6, (0, 0.2, 1.4))
    return dict(up=up)


def dawn_out(key=520): outside("dawn", key, fall=False); return flakes(-1.1, 5, 170, 3.4)


def s35():
    f = dawn_out(); b = leo(); g = walt(True, "left", "L"); q = Goose(0.95); fill((0.8, -2.8, 2.0), 40, (1.0, 0.84, 0.72), (0, 0, 1.3), 0.7)
    def up(t): f(t); b.place((0.0, 0.1, 0.02 * abs(math.sin(t * 6))), 0.05); pose(b, armL=(-0.15, 0, 0.08), armR=(-0.15, 0, -0.08), head=(-0.1, 0, 0), body_z=0.018 * math.sin(t * 9)); face(b, "sad", 0.5, (0, 0.12), k=say("L", t)); [setattr(x, "hide_render", False) for x in b.tears[:1]]; g.place((-1.5, 5.0, 0), 0.2); g.walk(t); q.root.location = (1.4, 4.4, 0); q.up(t, step=1.0); cam((0.03, -2.5 + 0.12 * t, 1.34), (0.0, 0, 1.36), 36, 2.8, (0, -0.2, 1.35))
    return dict(up=up)


def s36():
    f = station("dawn", 470, 200); r = ruby(); a = 0.24
    def up(t):
        f(t); k = ramp(t, a, a + 0.14); onbench(r, t, (0.3 - 0.36 * k, 0.28 * (1 - k), 0.0))
        if t < a: lids(r, 0.5); [setattr(m, "hide_render", True) for m in r.mouths.values()]
        else: face(r, "shock" if t > a + 0.08 else "sad", 0.5, (0, -0.1))
        cam((0.05, -1.9 + 0.1 * t, 1.62), (0.02, 0.8, 1.72), 36, 4.5, (0, 0.4, 1.7))
    return dict(up=up)


def s37():
    f = station("dawn", 520, 230); r = ruby(); b = leo(); d = make_max(0.8, scarf_=False); q = Goose(0.9); a = 0.3
    def up(t):
        f(t); k = ramp(t, 0.0, a); sw = 0.05 * math.sin((t - a) * 3.2) * (t > a); kneelc(r, (0.52, 0.12, 0.05), -0.95, (0.04, 0.14 * k + sw, 0.62 * k), (-1.5, 0, -0.5 * k), (-1.45, 0, 0.25 * k), 0.1); b.place((lerp(-1.6, -0.5, k), 0.05, 0.05 + 0.25 * bump(t, 0.0, a)), 1.0); pose(b, armL=(-1.62, 0, -0.32 * k), armR=(-1.62, 0, 0.32 * k), legL=(0.45 * bump(t, 0, a), 0, 0), legR=(-0.45 * bump(t, 0, a), 0, 0), head=(-0.05, -0.14 * k + sw, -0.66 * k), body_rot=(0.1, 0, 0)); face(r, "joy", t); face(b, "joy", t); b.st.rotation_euler = (0.1, -0.3 * math.exp(-2 * t), 0)
        z = abs(math.sin(t * 8)); d.root.location = (1.42, -0.5, 0.05 + 0.2 * z); d.root.rotation_euler = (0, 0, -0.6); d.pose(t, 1.0, (-0.1, 0.1 * math.sin(t * 8), 0), (0.3 * z, 0.3 * z, -0.3 * z, -0.3 * z)); d.look("happy", 0.5); q.root.location = (-1.32, 0.45, 0.05); q.root.rotation_euler = (0, 0, 0.6); q.up(t, wings=0.8 * bump(t, a, a + 0.8), beak=0.7 * bump(t, a, a + 0.35), lid=0.3); cam((0.12, -5.5 + 0.35 * t, 1.55), (0.14, 0.1, 1.36), 33, 5.6, (0, 0, 1.3)); kick(t, a, 0.02)
    return dict(up=up)


def together(key=500):
    f = station("dawn", key, 230); r = ruby(); b = leo(); return f, r, b


def s38():
    f, r, b = together(); a = at(20, 0); n = at(20, 5); lamp("AREA", (0.9, -2.2, 2.2), 26, (1.0, 0.86, 0.74), (0.2, 0.2, 1.6), 0.7)
    def up(t):
        f(t); k = ramp(t, 0.0, a + 0.25); r.place((-0.08, 0.25, 0.05), 0.0); w = 0.12 * bump(t, n - 0.05, n + 0.25); pose(r, armL=(-2.1 * k - w, 0, 0.2), armR=(-0.55, 0, -0.15), head=(0.04, 0.05 + 0.1 * bump(t, n, n + 0.4), 0.42 * k), body_z=0.01 * math.sin(t * 4)); face(r, "cry" if t < n else "joy", t * 0.6, (0.45, 0.0), k=say("R", t)) if t < n + 0.05 else (face(r, "happy", 0.62, (0.1, -0.1), k=say("R", t)), [setattr(x, "hide_render", False) for x in r.tears])
        b.place((-0.72, -0.1, 0.05), 0.5); pose(b, armL=(-0.9, 0, -0.5), armR=(-0.35, 0, 0.1), head=(-0.2, 0.12, 0.25)); face(b, "happy", 0.62, (0.4, 0.45)); cam((0.1, -4.2 + 0.12 * t, 1.72), (0.12, 0.1, 1.56), 34, 5.0, (0.1, -0.1, 1.7))
    return dict(up=up)


def frosty(g): [sphere("fr", (a, 0.06, 0.035), (x, y, z), SNOW, g.head, seg=10) for a, x, y, z in ((0.1, 0.18, -0.48, -0.36), (0.12, -0.12, -0.49, -0.35), (0.07, 0.02, -0.55, -0.06), (0.16, 0.2, 0.0, 0.5), (0.12, -0.25, 0.1, 0.5))]


def s39():
    f = dawn_out(560); g = walt(True, "left", "L"); frosty(g); e = lantern3(None, (0, 0, 0), 40, 1.1); fill((-1.0, -3.2, 2.4), 60, (1.0, 0.84, 0.72), (0, 0, 1.9), 0.8); q = Goose(0.95)
    def up(t):
        f(t); br_ = 0.03 * math.sin(t * 8.5) * math.exp(-0.7 * t); g.place((0.05, 0.1, 0), 0.05); g.lean(0.1 + br_, 0, (0.02 - br_, 0, 0.02)); g.rest(); g.sh["R"].rotation_euler = (-0.45, 0.1, 0); hold_lantern(g, e, "R", 0, 0.05 * math.sin(t * 5)); g.face("sad", t, (0.05, -0.1), k=say("W", t)); [setattr(x, "hide_render", False) for x in g.c.tears]; q.root.location = (1.12, 1.2, 0); q.root.rotation_euler = (0, 0, -0.3); q.up(t, lid=0.5); cam((0.0, -3.7 + 0.15 * t, 1.86), (0.05, 0, 1.66), 34, 4.5, (0, -0.2, 1.9))
    return dict(up=up)


def s40():
    f, r, b = together(520); lamp("AREA", (0.9, -2.2, 2.2), 26, (1.0, 0.86, 0.74), (0.2, 0.2, 1.6), 0.7)
    def up(t): f(t); r.place((0.1, 0.25, 0.05), 0.0); pose(r, armL=(-0.9, 0, -0.5), armR=(-0.5, 0, -0.2), head=(0.02, 0.1, 0.0), body_z=0.01 * math.sin(t * 4)); face(r, "happy", 0.62, (0.0, 0.05), k=say("R", t)); [setattr(x, "hide_render", False) for x in r.tears]; b.place((-0.62, -0.15, 0.05), 0.45); pose(b, armL=(-0.9, 0, -0.5), head=(-0.1, 0.1, 0.3)); face(b, "happy", 0.62, (0, 0.1)); cam((0.05, -2.75 + 0.1 * t, 1.78), (0.02, 0.1, 1.68), 36, 4.5, (0.1, -0.1, 1.75))
    return dict(up=up)


def s41():
    f = dawn_out(560); g = walt(True, "left", "L"); frosty(g); fill((-1.0, -3.2, 2.4), 52, (1.0, 0.84, 0.72), (0, 0, 1.9), 0.8)
    def up(t): f(t); g.place((0.0, 0.1, 0), 0.0); g.lean(0.08, 0, (0.02 + 0.3 * ramp(t, D - 0.3, D), 0, 0.0)); g.rest(); g.face("sad", t, (0.0, 0.0 - 0.5 * ramp(t, D - 0.3, D)), k=say("W", t)); [setattr(x, "hide_render", False) for x in g.c.tears]; cam((0.05, -2.75, 1.98), (0.02, 0, 1.92), 36, 4.5, (0, -0.2, 1.95))
    return dict(up=up)


def s42():
    f = dawn_out(560); g = walt(True, "left", "L"); q = Goose(0.95); fill((-0.6, -2.8, 1.8), 46, (1.0, 0.86, 0.76), (0, 0, 0.4), 0.8); [sphere("dr", (a, b, c), (x, y, 0), SNOW, seg=20) for a, b, c, x, y in ((0.9, 0.5, 0.12, -0.9, 0.5), (0.7, 0.5, 0.1, 0.9, 0.7))]; T = g.toes["R"]; z0 = [o.location.z for o in T]
    def up(t):
        f(t); g.place((-0.04, 0.2, 0), 0.0); g.lean(0.05, 0, (0, 0, 0), (0.0, -0.32 * back(t, 0.3, 0.55) if t > 0.3 else 0.0)); g.rest(); [setattr(o.location, "z", z + 0.045 * abs(math.sin(t * 9 - 0.7 * i)) * (t > 0.45)) for i, (o, z) in enumerate(zip(T, z0))]
        k = back(t, 0.55, 0.8, 1.2) if t > 0.55 else 0; j = ramp(t, 1.05, 1.2); q.root.location = (lerp(2.0, 1.12, k), -0.05, 0); q.root.rotation_euler = (0, 0, -1.15); q.up(t, head=(0, -0.7, lerp(0.1, 0.42, j)), look=(0.35 * (1 - j), 0, 1.05 * j), lid=0.5, flop=(0.05 * math.sin(t * 6), 0, 0)); cam((0.1, -2.85, 0.52), (0.12, 0, 0.47), 34, 5.0, (0, -0.2, 0.3))
    return dict(up=up)


# ---------------- 7. four bowls ----------------
def supper():
    fi, ph = den(key=600, chair=False); e, B = four((0, -0.25, 0), 1.06); g = walt(); b = leo(); r = ruby(False, False, False); d = make_max(0.86, scarf_=False); lamp("AREA", (0.0, -3.4, 2.8), 60, (1.0, 0.84, 0.64), (0, 0.3, 1.3), 1.2); st = [sphere("stm", (0.05, 0.04, 0.09), (0, 0, 0), ghost("stm", (1, 1, 1), 0.22, 0.3), seg=10) for _ in range(8)]
    def base(t):
        fi(t)
        for i, o in enumerate(st): u = (t * 0.55 + i * 0.27) % 1; x = (-0.96, -0.32, 0.32, 0.96)[i % 4]; o.location = (x * 1.0 + 0.05 * math.sin(5 * u + i), -0.35, 1.2 + 0.45 * u); o.scale = tuple(v * (0.5 + u) for v in (0.05, 0.04, 0.09))
    return base, g, b, r, d


def s43():
    f, g, b, r, d = supper()
    def up(t):
        f(t); q = 0.03 * math.sin(t * 5); g.place((-1.02, 0.95, 0), 0.12); g.lean(0.12, 0, (0.05, 0, 0.32)); g.rest(); g.face("happy", 0.62, (0.3, -0.1)); r.place((0.3, 1.0, 0), -0.1); pose(r, armL=(-0.7, 0, -0.2), armR=(-0.7, 0, 0.2), head=(0.05, 0.03, -0.3 + q)); face(r, "happy", 0.62, (-0.3, -0.05)); b.place((-0.36, 0.72, 0.28), 0.0); pose(b, armL=(-0.8, 0, -0.1), armR=(-0.8, 0, 0.1), head=(0.02, 0.05 * math.sin(t * 4), 0.0)); face(b, "grin", t); d.root.location = (1.02, 0.86, 0.36); d.root.rotation_euler = (0, 0, -0.1); dog_sit(d, t, 1.0, (0.1, 0, -0.25)); d.look("happy", 0.5, (-0.2, -0.1)); cam((0.0, -5.0 + 0.2 * t, 1.75), (0.0, 0.2, 1.42), 32, 6.3, (0, 0.5, 1.5))
    return dict(up=up)


K1, K2 = 0.42, 0.64  # the knocks (also in score.py)
def s44():
    f, g, b, r, d = supper()
    def up(t):
        f(t); k = ramp(t, K1 + 0.05, K1 + 0.17); j = lambda i: back(t, 1.0 + 0.05 * i, 1.16 + 0.05 * i) if t > 1.0 + 0.05 * i else 0.0; z = (t + D) * 0 + D
        g.place((-1.02, 0.95, 0), 0.12); g.lean(0.12, 0, (0.05 - 0.05 * k, 0, 0.32 * (1 - k) - 0.12 * k + 0.75 * j(0))); g.rest(); g.face("happy" if t < K1 + 0.05 else "neutral", 0.62, (0.3 * (1 - k) + 0.4 * j(0), -0.1 * (1 - k))); r.place((0.3, 1.0, 0), -0.1); pose(r, armL=(-0.7, 0, -0.2), armR=(-0.7, 0, 0.2), head=(0.05 * (1 - k), 0.03, -0.3 * (1 - k) + 0.1 * k + 0.6 * j(1))); face(r, "happy" if t < K1 + 0.05 else "neutral", 0.62, (-0.3 * (1 - k) + 0.4 * j(1), -0.05)); b.place((-0.36, 0.72, 0.28), 0.0); pose(b, armL=(-0.8, 0, -0.1), armR=(-0.8, 0, 0.1), head=(0.02, 0, 0.75 * j(2))); face(b, "happy" if t < K1 + 0.05 else "neutral", 0.62, (0.4 * j(2), 0)); d.root.location = (1.02, 0.86, 0.36); d.root.rotation_euler = (0, 0, -0.1); a = back(t, 1.3, 1.5) if t > 1.3 else 0; dog_sit(d, t, 1.0 - k, (0.1 - 0.1 * k - 0.25 * a, 0, -0.25 * (1 - k) + 0.1 * k + 0.75 * a)); d.look("happy" if t < K1 + 0.05 else "neutral", 0.5, (0.35 * a, 0.35 * a)); cam((0.0, -5.0 + 0.2 * 1.5 + 0.1 * t, 1.75), (0.0, 0.2, 1.42), 32, 6.3, (0, 0.5, 1.5)); kick(t, K1, 0.012); kick(t, K2, 0.012)
    return dict(up=up)


def park(loc=(0, 0, 0), w=1.9):
    e = empty("park", loc); B = mat("bnw", (0.42, 0.22, 0.09), 0.6); I = mat("bni", (0.05, 0.06, 0.08), 0.5, metal=0.5); [box("bn1", (w, 0.15, 0.06), (0, -0.4 + 0.18 * i, 0.52), B, e, bevel=0.015) for i in range(3)]; [box("bn2", (w, 0.06, 0.15), (0, 0.16 + 0.03 * i, 0.76 + 0.2 * i), B, e, bevel=0.015) for i in range(2)]; box("bns", (w * 0.96, 0.5, 0.06), (0, -0.2, 0.57), SNOW, e, bevel=0.028); box("bns2", (w, 0.1, 0.06), (0, 0.19, 1.06), SNOW, e, bevel=0.028)
    for x in (-w * 0.42, w * 0.42): [box("bn4", (0.07, 0.06, 0.5), (x, y, 0.25), I, e) for y in (-0.42, 0.1)]
    return e


def build(s):
    r = globals()[f"s{s}"](); flat_all(); return r


if __name__ == "__main__": run(build, DUR)
