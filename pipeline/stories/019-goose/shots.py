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


def leo(scarf_=True): b = make_leo2(0.72, scarf_); return b
def walt(coat=False, feet="left", socks="L"): g = Walt("old", coat, feet); redsock(g, socks); return g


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
    box("jm2", (1.9, 0.4, 0.2), (0, 0.0, 2.42), F, bevel=0.02); box("jm4", (3.4, 0.3, 2.0), (0, 0.02, 3.5), TW); q = empty("dr19", (0.76, -0.2, 0)); q.rotation_euler = (0, 0, -1.72); box("dl", (1.5, 0.09, 2.3), (0.75, 0, 1.16), mat("reddoor", (0.05, 0.2, 0.15), 0.45), q, bevel=0.02); [box("dl2", (1.0, 0.03, 0.8), (0.75, y, z), mat("reddoor2", (0.035, 0.15, 0.11), 0.45), q, bevel=0.01) for y in (-0.05, 0.05) for z in (0.65, 1.7)]; [sphere("dk", (0.07,) * 3, (1.34, y, 1.12), GOLD, q, seg=16) for y in (-0.1, 0.1)]; tint("ngrass", (0.86, 0.91, 1.0)); tint("stepm", (0.86, 0.9, 1.0)); town(((9.5, -0.25), (15, 0.9)), 7, 0.35, 7); pine_s((-2.1, 6.2, -0.1), 0.8); pine_s((2.7, 7.2, -0.1), 0.95)
    lamp("AREA", (2.6, 6.0, 7.0), sun, (1.0, 0.95, 0.86), (0, 0.9, 0.7), 3); lamp("AREA", (0.0, -1.6, 3.4), 60, (1.0, 0.9, 0.78), (0, 1.0, 1.0), 1.2); S = precip("snow", 2.6, 1.7, 7, 260); return lambda t: precip_update(S, t, 1.1, 0.12)


def s0():
    f = porch(); g = Goose(0.98); g.root.location = (0.0, 0.92, 0.0)
    def up(t): f(t); g.up(t, lid=0.5, flop=(0.03 * math.sin(t * 3), 0, 0), look=(0, 0.0, 0.0)); cam((0.0, -3.25 + 0.3 * t, 1.42), (0.02, 0.9, 1.2), 32, 5.6, (0, 0.6, 1.4))
    return dict(up=up)


def s1():
    f = porch(); g = Goose(0.98); g.root.location = (0.0, 0.92, 0.0); n = at(1, 1)
    def up(t):
        k = back(t, n, n + 0.34); f(t); g.up(t, lid=0.5, look=(0.05 * k, 0.3 * k, 0.12 * k), flop=(0.1 * k + 0.09 * math.sin((t - n) * 13) * math.exp(-3 * max(0, t - n)) * (t > n), 0, -0.04 * k)); cam((0.2, -1.2 - 0.1 * t, 1.66), (0.12, 0.6, 1.56), 38, 5.6, (0, 0.4, 1.55))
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
    fi, ph = den(key=560, chair=False, rug=True); four((-0.95, 1.75, 0), 1.0); g = walt(); b = leo(); F = mat("hframe", (0.95, 0.9, 0.8), 0.6); [box("jm", (0.16, 0.2, 5), (1.13 * x, -1.75, 2.3), F, bevel=0.02) for x in (1, -1)]; box("jm2", (3.4, 0.2, 0.18), (0, -1.75, 3.12), F, bevel=0.02); [box("jm3", (2, 0.2, 6), (2.2 * x, -1.74, 2.3), mat("jmw", (0.34, 0.42, 0.62), 0.9)) for x in (1, -1)]; lamp("AREA", (0.4, -5.2, 3.6), 210, (0.82, 0.9, 1.0), (0, 0, 1.3), 2); S = precip("snow", 1.6, -3.4, -2.0, 60)
    def up(t):
        precip_update(S, t, 1.1, 0.1); fi(t); h = abs(math.sin(t * 8.5)); g.place((-0.22, 0.3, 0.16 * h), 0.03); g.lean(0.06, 0, (0.06, 0, 0.0), (0.12 - 0.25 * h, -1.2), 0.05 * math.sin(t * 8.5)); g.rest(); g.sh["L"].rotation_euler = (-1.5, 0.0, -0.32); g.el["L"].rotation_euler = (-0.12, 0, 0); g.hand["L"].curl(0.9); q, r = g.hand["L"].f[0]; q.rotation_euler = r.rotation_euler = (0, 0, 0); g.sh["R"].rotation_euler = (0.3, 0.9, 0); g.face("shock", t, (0, -0.35), k=say("W", t))
        b.place((0.56, -0.55, 0), -0.1); pose(b, armL=(-0.7, 0, -0.35), armR=(0.05, 0, -0.1), head=(0.0, 0, -0.55 - 0.1 * h), body_z=0.01 * math.sin(t * 3)); face(b, "neutral", t, (-0.6, 0.5)); cam((-0.05, -4.85, 1.62), (0.02, 0, 1.36), 32, 5.6, (0, 0.2, 1.5)); kick(t, 0.02, 0.03)
    return dict(up=up)


# ---------------- 2. lost things ----------------
def s7():
    f = outside("day", 420, fall=True); park((0, 0.75, 0)); e, h, k = teddy((-0.28, 0.42, 0.6), 1.15, 0.12); n = [sphere("sn", (0.1, 0.05, 0.03), (x, y, z), SNOW, e, seg=12) for x, y, z in ((0.17, -0.3, 0.19), (-0.17, -0.3, 0.19))]
    def up(t): f(t, 1.2); h.rotation_euler = (0.12, 0.1, 0.1); k.flop(0.03 * math.sin(t * 4)); cam((0.32, -2.55 + 0.35 * t, 1.36), (-0.12, 0.6, 1.16), 36, 5.6, (-0.2, 0.3, 1.2))
    return dict(up=up)


def s8():
    f = outside("day", 420, fall=True, pines=False); town(((8, 0.0), (13, 1.2)), 5, 0.4, 8); e, k = cone((0, 0, 0), 1.35); e.rotation_euler = (0, 0.1, 0.4); [sphere("dr", (a, b, c), (x, y, 0), SNOW, seg=20) for a, b, c, x, y in ((0.9, 0.6, 0.22, -0.7, 0.3), (0.8, 0.5, 0.3, 0.8, 0.5), (0.5, 0.3, 0.12, 0.35, -0.4))]
    def up(t): f(t, 1.2); k.flop(0.04 * math.sin(t * 5)); cam((-0.35, -3.2 + 0.4 * t, 0.95), (0.05, 0, 0.98), 36, 5.6, (0, 0, 1.0))
    return dict(up=up)


def s9():
    f = outside("day", 420, fall=True); e = cart((0.05, 0.2, 0.02), 1.4, 2.62); Sock(e, (0.72, 0.0, 1.13), 0.72, "hat").e.rotation_euler = (0, 0.25, 0); sphere("sn", (0.55, 0.26, 0.16), (-0.05, 0, 0.72), SNOW, e, seg=20); [sphere("dr", (a, b, c), (x, y, 0), SNOW, seg=20) for a, b, c, x, y in ((1.0, 0.6, 0.24, 0.8, 0.4), (0.7, 0.5, 0.16, -0.7, 0.2))]
    def up(t): f(t, 1.2); cam((0.2, -3.75 + 0.4 * t, 1.5), (-0.1, 0.1, 1.08), 36, 5.6, (0, 0, 0.9))
    return dict(up=up)


def park(loc=(0, 0, 0), w=1.9):
    e = empty("park", loc); B = mat("bnw", (0.42, 0.22, 0.09), 0.6); I = mat("bni", (0.05, 0.06, 0.08), 0.5, metal=0.5); [box("bn1", (w, 0.15, 0.06), (0, -0.4 + 0.18 * i, 0.52), B, e, bevel=0.015) for i in range(3)]; [box("bn2", (w, 0.06, 0.15), (0, 0.16 + 0.03 * i, 0.76 + 0.2 * i), B, e, bevel=0.015) for i in range(2)]; box("bns", (w * 0.96, 0.5, 0.06), (0, -0.2, 0.57), SNOW, e, bevel=0.028); box("bns2", (w, 0.1, 0.06), (0, 0.19, 1.06), SNOW, e, bevel=0.028)
    for x in (-w * 0.42, w * 0.42): [box("bn4", (0.07, 0.06, 0.5), (x, y, 0.25), I, e) for y in (-0.42, 0.1)]
    return e


def build(s):
    r = globals()[f"s{s}"](); flat_all(); return r


if __name__ == "__main__": run(build, DUR)
