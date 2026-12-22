"""Story 010 - MOM HAS A TAIL.  Our own version of the old Korean folk tale of the sun and the moon (public domain), told by the big sister.
Rewatch details: nobody is eaten (Mom gets her scarf back from the cat); Haru means "day" and Dal means "moon" in Korean;
there is no sun, moon or star in any shot before the lantern goes up, so people carry lanterns all the time."""
import json, os, sys
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.join(HERE, "..", ".."))
from joseon import *  # noqa: F401,F403

P = json.load(open(os.path.join(HERE, "plan.json")))
SC.view_settings.exposure = -0.8
DUR = P["dur"]; D = DUR[SHOT]; T0 = P["starts"][SHOT]


def say(who, t):
    """How loud a speaker is right now (0..1): drives the mouth."""
    i = int(round((T0 + t) * FPS)); return P["env"][who][i] if 0 <= i < len(P["env"][who]) else 0.0


def at(line, word=0):
    """When a word starts, in this shot's own time."""
    return P["line"][line] + P["words"][line][word][0] - T0


def pose(c, armL=(0, 0, 0.08), armR=(0, 0, -0.08), **k): c.pose(armL=armL, armR=armR, **k)


# ---------------- sets ----------------
def inside(glow=1.5, w=4.1, h=5.2, y=3.0, fill=330):
    """Room at night, the paper door in the back wall glowing."""
    BG.inputs[0].default_value = (0.05, 0.045, 0.075, 1); BG.inputs[1].default_value = 1.0
    CL = mat("clayin", (0.5, 0.34, 0.22), 0.95); box("floor", (14, 14, 0.2), (0, 0, -0.1), mat("ondol", (0.5, 0.29, 0.1), 0.3))
    for x in (1, -1):
        box("wl", (4, 0.3, 8), (x * (w / 2 + 2), y + 0.12, 4), CL); box("po", (0.28, 0.34, h + 0.5), (x * (w / 2 + 0.12), y, h / 2), WOOD, bevel=0.03)
    box("wt", (w + 0.4, 0.3, 4), (0, y + 0.12, h + 2.1), CL); box("bm", (w + 5, 0.36, 0.32), (0, y - 0.02, h + 0.2), WOOD, bevel=0.03)
    d = empty("door", (0, y, 0)); d["n"] = 0; bars = paper_door(d, w, h, glow); lamp("AREA", (-1.8, -6.5, 4.2), fill, (1.0, 0.86, 0.74), (0, 0, 1.6), 4); lamp("AREA", (0, y - 0.3, 2.4), 60, (1.0, 0.62, 0.3), (0, -2, 1.2), 3)
    return d, bars


def shadow(d, s=1.22, x=0.0, basket=True):
    """The visitor's shadow on the paper door. Returns the Tiger (all black, flattened)."""
    f = empty("flat", (x, -0.03, 0), d); f.scale = (1, 0.012, 1); T = Tiger(s); T.root.parent = f; S = mat("shade", (0.035, 0.012, 0.006), 1.0, emit=0.12)
    for o in T.root.children_recursive:
        if o.type in ("MESH", "CURVE"):
            for i in range(len(o.data.materials)): o.data.materials[i] = S
            if o.name.startswith(("mw", "mp")): o.scale = (0, 0, 0)
            if o.name.startswith("wh"): o.scale = (3.2, 3.2, 2.5)
    box("nk", (0.7, 0.3, 0.5), (0, 0, 2.0), S, T.c.body); T.st = [sphere("stl", (0.115,) * 3, (0, 0, 0), S, T.c.body, seg=14) for _ in range(16)]; T.ear(1.3)

    def wag(t):
        x, z = 0.5, 0.62
        for i, o in enumerate(T.st): a = 0.35 + 0.1 * i + 0.22 * math.sin(t * 5 - i * 0.35); x += 0.125 * math.cos(a) * (1 if i < 9 else 0.35 if i < 13 else -0.5); z += 0.15 * math.sin(a); o.location = (x, 0, z)
    T.wag = wag; wag(0); return T


def room2(fill=230):
    """The same room seen from the door: chest, blankets, unlit wall."""
    BG.inputs[0].default_value = (0.05, 0.045, 0.075, 1); BG.inputs[1].default_value = 1.0
    CL = mat("clayin", (0.5, 0.34, 0.22), 0.95); box("floor", (14, 14, 0.2), (0, 0, -0.1), mat("ondol", (0.5, 0.29, 0.1), 0.3)); box("wall", (14, 0.3, 9), (0, 2.6, 4), CL)
    box("bm", (14, 0.4, 0.3), (0, 2.5, 4.6), WOOD, bevel=0.03)
    for x in (-2.6, 2.6): box("po", (0.3, 0.4, 9), (x, 2.45, 4), WOOD, bevel=0.03)
    box("chest", (2.1, 0.8, 1.25), (-1.5, 2.0, 0.63), mat("chest", (0.32, 0.12, 0.05), 0.35), bevel=0.05); G = mat("brass", (0.95, 0.65, 0.2), 0.3, metal=0.8)
    for x in (-2.1, -1.5, -0.9): cyl("hd", 0.12, 0.05, (x, 1.58, 0.75), G, rot=(math.pi / 2, 0, 0), seg=18)
    for i, c in enumerate(((0.9, 0.2, 0.3), (0.95, 0.8, 0.3), (0.2, 0.55, 0.8), (0.95, 0.93, 0.9))): box("bk", (1.7, 0.7, 0.2), (-1.5, 2.0, 1.37 + 0.2 * i), mat("bk" + str(i), c, 0.9), bevel=0.08)
    lamp("AREA", (0.8, -5, 3.6), fill, (1.0, 0.82, 0.62), (0, 0, 1.5), 3.5); lamp("AREA", (-4, -2, 5), 60, (0.5, 0.62, 1.0), (0, 0, 1.4), 3)
    l = lantern_ko(None, (1.75, 1.9, 2.9), 45, 0.85); return l


def yard(back=True):
    """Outside at the door, looking away from the house. Only the light from the room."""
    night(150, 0.7); ground((0.12, 0.11, 0.1)); hills((0.035, 0.055, 0.1), y=17, seed=4, h=(5, 9)); ST = mat("kstone", (0.42, 0.42, 0.44), 0.9); r = random.Random(3)
    for i in range(26): sphere("wallst", (r.uniform(0.4, 0.62), 0.4, r.uniform(0.28, 0.4)), (-7 + (i % 13) * 1.15 + r.uniform(-0.1, 0.1), 6.5, 0.3 + 0.55 * (i // 13)), ST, seg=12)
    box("wallroof", (17, 1.2, 0.3), (0, 6.5, 1.45), STRAW, bevel=0.1); J = mat("onggi", (0.24, 0.1, 0.05), 0.25)
    for x, s in ((-2.7, 1.0), (2.9, 1.2)): sphere("jar", (0.6 * s, 0.6 * s, 0.75 * s), (x, 4.6, 0.7 * s), J)
    lamp("AREA", (0.3, -4.5, 3.2), 300, (1.0, 0.76, 0.5), (0, 0, 2.6), 1.6); lamp("AREA", (3.5, 5, 6), 260, (0.4, 0.55, 1.0), (0, 0, 2.5), 2.5)


class Gap:
    """Two dark door panels in front of the camera: we peek out through the gap."""

    def __init__(self, g=0.25):
        self.g = g; self.o = []
        for x in (1, -1):
            e = empty("gp"); box("ge", (0.07, 0.05, 6), (0.035 * x, 0, 0), WOOD, e); box("gp", (1.4, 0.02, 6), (0.75 * x, 0.02, 0), mat("gpap", (0.32, 0.2, 0.1), 0.95), e); self.o.append((e, x))
            for z in range(-8, 9): box("gl", (1.4, 0.03, 0.035), (0.75 * x, -0.01, z * 0.3), WOOD, e)

    def cam(self, target, dist, lens=42, fstop=2.0, dx=0.0, dz=0.0, g=None):
        p = (target[0] + dx, target[1] - dist, target[2] + dz); cam(p, target, lens, fstop)
        for e, x in self.o: e.location = (p[0] + x * (g or self.g) + (target[0] - p[0]) * 1.05 / dist, p[1] + 1.05, p[2])


def path(mode="day", clear=0):
    """Mountain pass, long before there was a sun: a violet dusk is all the day they have."""
    top = {"day": (0.17, 0.13, 0.33), "eve": (0.07, 0.06, 0.18), "night": (0.02, 0.03, 0.09)}[mode]; BG.inputs[0].default_value = (*top, 1); BG.inputs[1].default_value = 1.0
    G = {"day": (0.13, 0.24, 0.2), "eve": (0.07, 0.14, 0.15), "night": (0.04, 0.08, 0.1)}[mode]; box("gr", (80, 60, 0.2), (0, 0, -0.1), mat("pgr", G, 0.95)); box("road", (80, 2.6, 0.02), (0, 0, 0.012), mat("proad", tuple(v * 2.4 for v in G[:1]) + (G[1] * 1.25, G[2] * 1.1), 0.95))
    for k, (y, col) in enumerate(((13, 0.55), (22, 0.8), (33, 1.1))): hills(tuple(min(1, v * col + 0.01 * k) for v in top), y=y, seed=5 + k, h=(5 + 3 * k, 8 + 5 * k), n=8)
    r = random.Random(6)
    for i in range(12):
        x = -15 + 2.7 * i + r.uniform(-0.6, 0.6); q = (x, r.uniform(3.4, 8), 0), r.uniform(0.9, 1.6)
        if not (clear and -1 < x < clear): pine(*q, snowy=False)
    for i in range(16): sphere("bush", (r.uniform(0.3, 0.6),) * 3, (r.uniform(-12, 12), r.choice((1.9, 2.3, 2.8)), 0.1), mat("bush", tuple(v * 1.3 for v in G), 0.95), seg=12)
    lamp("AREA", (-4, -8, 7), {"day": 520, "eve": 330, "night": 240}[mode], {"day": (0.85, 0.8, 1.0), "eve": (0.7, 0.68, 1.0), "night": (0.55, 0.68, 1.0)}[mode], (0, 0, 1.6), 7); lamp("AREA", (5, 6, 6), 240, (0.75, 0.5, 1.0), (0, 0, 2), 3)


def mom_with_basket(full=True):
    m = make_mother(); b, c = basket((0, 0, 0.55), m.head, full); b.scale = (1.15,) * 3; return m, b, c


# ---------------- 0-11: the visitor ----------------
def s0():
    d, _ = inside(1.6); T = shadow(d, 1.42); a, h = make_sister(), make_haru(); a.place((-0.72, 0.2, 0)); h.place((0.72, 0.1, 0)); T.pose(armL=(0, 0, 0.3), armR=(0, 2.5, 0))
    def up(t):
        k = ramp(t, 0.75, 1.25); a.sit(t); h.sit(t); a.neck.rotation_euler = (-0.05, 0, 0.75 * k); h.neck.rotation_euler = (-0.1, 0, -0.7 * k); T.ear(1.3, 0.1 * math.sin(t * 9)); T.wag(t); T.sh["R"].rotation_euler = (0, 2.45 + 0.22 * math.sin(t * 15), 0)
        a.face("stare", t, (0.9 * ramp(t, .25, .4), 0.4)); h.face("stare", t, (-0.9 * ramp(t, .35, .5), 0.4)); z = smooth(t / D); cam((0, lerp(-5.9, -5.3, z), 1.95), (0, 2, 2.22), 34, 5.6, (0, 0.5, 1.4))
    return dict(up=up)


def s1():
    night(260, 0.7); ground((0.13, 0.12, 0.1)); hut(glow=1.7); T = Tiger(); T.place((0.1, -2.5, 0), 2.35); b, _ = basket((0, -0.25, -1.05), T.sh["R"], False); lamp("AREA", (0.2, -0.8, 2.6), 90, (1.0, 0.62, 0.3), (0, -4, 2.2), 2); lamp("AREA", (6, -6, 3.5), 200, (0.8, 0.8, 1.0), (0, -2.4, 2.4), 2)
    def up(t):
        kn = abs(math.sin(t * 11)) * (t < 0.7); T.pose(armL=(-1.75 - 0.35 * kn, 0, 0), armR=(-0.15, 0, -0.1), head=(0, 0, -0.55 - 0.75 * ramp(t, 0.75, 1.0))); T.tail(t, sp=6); T.ear(1.25, 0.12 * math.sin(t * 8)); T.face("sweet" if t < 0.8 else "evil", t, (-0.5, 0), say("T", t) if t < 0.85 else None)
        cam((4.6 - 0.35 * t, -7.4, 2.2), (0.15, -2.2, 2.55), 36, 4)
    return dict(up=up)


def s2():
    yard(); T = Tiger(); g = Gap()
    def up(t):
        T.pose(armL=(-2.45, 0, -0.5 + 0.05 * math.sin(t * 14)), armR=(0.05, 0, -0.1), head=(0, 0.1 * math.sin(t * 4), 0.1)); T.tail(t); T.ear(0.05); T.face("sweet", t, (0, 0)); g.cam((0, -0.4, 3.15), 4.5 - 0.2 * t)
    return dict(up=up)


def s3():
    yard(); T = Tiger(); g = Gap(); b, _ = basket((0, -0.95, 1.2), T.c.body, False); b.rotation_euler = (0.5, 0, 0); b.scale = (0.8,) * 3; ricecake(1, (0.1, 0.05, 0.33), b, 0.7)
    def up(t):
        k = ramp(t, 0.0, 0.28); T.pose(armL=(-1.05, 0, -0.35), armR=(-1.05, 0, 0.35), head=(0.12, 0, 0)); T.tail(t); T.ear(0.05); T.face("sweet", t, (0, -0.5)); b.rotation_euler = (0.55 + 0.12 * math.sin(t * 12) * (t > 0.45), 0, 0)
        g.cam((0, -0.4, lerp(3.0, 2.25, k)), 5.2, dz=lerp(0, 0.7, k))
    return dict(up=up)


def s4():
    yard(); T = Tiger(); g = Gap(); t1, t2 = at(3, 2), at(3, 5)
    def up(t):
        T.pose(armL=(0, 0, 0.1), armR=(0, 0, -0.1)); T.tail(t); T.face("sweet" if t < t1 else "stare", t, (0.5 if t < t2 else 0, 1.0 if t > t1 else 0)); T.ear(1)
        for e, x, q in zip(T.ears, (1, -1), (t1, t2)): e.scale = (max(0.02, elastic(t, q, 0.02, 1.35, 0.5)),) * 3; e.rotation_euler = (0, 0.5 * x, 0)
        g.cam((0, -0.3, 3.3), 4.4 - 0.2 * t); kick(t, t1, 0.03); kick(t, t2, 0.05)
    return dict(up=up)


def s5():
    room2(); a, h = make_sister(), make_haru(); a.place((-0.42, 0, 0), 0.12); h.place((0.62, 0.35, 0), -0.25)
    def up(t):
        k = ramp(t, 0.55, 0.85); pose(a, (0, 0, 0.12), (-1.0 * k, 0, 0.5 * k), head=(0.1 * k, 0.16 * k, 0.05), body_rot=(0.12 * k, 0, 0)); a.face("deadpan", t, (0.1, 0.15)); talk_mouth(a, say("N", t)); a.brows[0].location.z += 0.1 * k
        pose(h, (-0.9, 0, -0.5), (-1.2, 0, 0.3), head=(0, 0, 0.2)); h.face("sad", t, (0, 0.4)); cam((0.12, -4.7 + 0.2 * smooth(t / D), 1.75), (0.05, 0, 1.6), 42, 2.8)
    return dict(up=up)


def s6():
    yard(); T = Tiger(); g = Gap(); P2 = puffs(9, (0.9, 0.9, 0.95), 2)
    def up(t):
        c = max(0.0, 1 - abs(t - 1.13) / 0.16); T.pose(armL=(-2.35 * ramp(t, 0.75, 1.0), 0, -0.65), armR=(0, 0, -0.1), head=(0.5 * c, 0.18 * math.sin(t * 5), 0), body_rot=(0.1 * c, 0, 0)); T.tail(t); T.ear(1.25, -0.25 * ramp(t, 0, 0.3)); T.face("sweet", t, (0, 0.2), say("T", t) if t < 1.0 else 0.8 * c)
        P2((0, -1.1, 2.8), (t - 1.12) / 0.4, 0.45); g.cam((0, -0.4, 3.0), 4.6); kick(t, 1.12, 0.04)
    return dict(up=up)


def paw(parent, loc):
    """A huge striped arm coming at the camera, claws not quite hidden."""
    e = empty("paw", loc, parent); box("pa", (0.72, 2.0, 0.72), (0, 1.0, 0), ORANGE, e, bevel=0.14); sphere("ph", (0.52, 0.42, 0.5), (0, 0.05, 0), ORANGE, e)
    for y in (0.75, 1.2, 1.65): box("ps", (0.75, 0.13, 0.75), (0, y, 0), STRIPE, e, bevel=0.12)
    sphere("pd", (0.25, 0.1, 0.2), (0, -0.33, -0.1), mat("pad", (1.0, 0.5, 0.5), 0.5), e); cl = []
    for x, z in ((-0.3, 0.14), (-0.11, 0.27), (0.11, 0.27), (0.3, 0.14)):
        sphere("pt", (0.1, 0.07, 0.1), (x, -0.3, z), mat("pad", (1.0, 0.5, 0.5), 0.5), e, seg=12); cl.append(cyl("pc", 0.05, 0.3, (x, -0.42, z + 0.08), WHITE, e, r2=0.004, seg=10, rot=(math.pi / 2, 0, 0)))
    return e, cl


def s7():
    d, bars = inside(1.5, fill=210); T = shadow(d, 1.4); T.pose(armL=(0, 0, 0.2), armR=(0, 0, -0.2)); p, cl = paw(None, (0, 3.1, 2.05)); a, h = make_sister(), make_haru(); a.place((-1.0, 1.3, 0), 0.85); h.place((1.0, 1.15, 0), -0.9); r = random.Random(2)
    W = mat("torn", (1.0, 0.86, 0.66), 0.9, emit=0.5); hole = [box("tr", (0.34, 0.03, 0.5), (0.62 * math.cos(i * math.tau / 11), 2.86, 2.05 + 0.62 * math.sin(i * math.tau / 11)), W) for i in range(11)]
    for i, o in enumerate(hole): o.rotation_euler = (r.uniform(-0.6, 0.2), math.pi / 2 - i * math.tau / 11, 0)
    def up(t):
        q = ramp(t, -0.06, 0.1); p.location.y = lerp(3.0, 1.25, q) - 0.12 * math.sin(t * 5) * q; p.rotation_euler = (0.06 * math.sin(t * 6), 0.12 * math.sin(t * 4), 0)
        T.wag(t)
        for o in cl: o.scale = (1, 1, 0.35)
        pk = max(0, math.sin((t - 0.45) * 12)) * (t > 0.45); pose(a, (-1.45, 0, 0.1 - 0.12 * pk), (0, 0, -0.1), head=(0.02, 0, -0.25)); a.face("deadpan", t, (0.7, 0.4)); talk_mouth(a, say("N", t)); pose(h, (0, 0, 0.1), (0, 0, -0.1), head=(-0.15, 0, 0.25)); h.face("stare", t, (-0.7, 0.6))
        cam((0, -4.6 + 0.25 * t, 1.9), (0, 1.6, 1.95), 38, 4); kick(t, 0.05, 0.08)
    return dict(up=up)


def s8():
    yard(); T = Tiger(); g = Gap(); sw = sphere("sweat", (0.075, 0.05, 0.11), (0.42, -0.5, 0.3), TEAR, T.head); t1 = at(7, 2) + 0.2
    def up(t):
        c = ramp(t, t1, t1 + 0.05) * (1 - ramp(t, t1 + 0.32, t1 + 0.4)); T.pose(armR=(0, 2.72 + 0.08 * math.sin(t * 13), 0), armL=(0, 0, 0.1), head=(0, 0.12, 0)); T.claws(c * 1.5); T.tail(t); T.ear(1.25); T.face("sweet" if t < t1 or t > t1 + 0.4 else "stare", t, (-0.8 if t > t1 else 0, 0.35 if t > t1 else 0), say("T", t) if t < t1 + 0.3 else None)
        sw.location.z = 0.3 - 0.35 * min(1, t / D); g.cam((-0.3, -0.4, 3.15), 5.0)
    return dict(up=up)


def tail_in(n=20):
    """A long tail that comes in from the right and lies in someone's hands."""
    return [sphere("tl", (0.15,) * 3, (0, 0, 0), STRIPE if i % 4 == 3 or i > n - 3 else ORANGE, seg=14) for i in range(n)]


def tail_put(o, t, end, k=1.0, start=(3.4, 0.4, 0.35)):
    n = len(o)
    for i, q in enumerate(o):
        u = i / (n - 5) if i < n - 4 else 1; x, y, z = vlerp(start, end, u); z += -0.35 * math.sin(math.pi * min(1, u)) + 0.04 * math.sin(t * 5 - i * 0.6)
        if i >= n - 4: j = i - n + 5; x -= 0.1 * j; z += 0.045 * j + 0.1 * math.sin(t * 7) * j / 4
        q.location = (x + (1 - k) * 4 - (0.16 * (i - n + 5) if i >= n - 4 else 0), y, z)


def s9():
    room2(); a, h = make_sister(), make_haru(); a.place((-0.8, 0.2, 0), 0.25); h.place((0.6, -0.15, 0), 0.0); tl = tail_in(); t1 = at(8, 2)
    def up(t):
        pose(h, (-1.25, 0, -0.42), (-1.25, 0, 0.42), head=(0.0, 0, -0.35 * ramp(t, 0.1, 0.3) + 0.35 * ramp(t, t1, t1 + 0.25))); h.face("deadpan", t, (-0.8 + 0.8 * ramp(t, t1, t1 + .2), 0.35)); talk_mouth(h, say("H", t)); tail_put(tl, t, (0.56, -0.86, 1.16))
        pose(a, (0, 0, 0.1), (0, 0, -0.1), head=(0.12 * ramp(t, 0.5, 0.8), 0, 0.42)); a.face("stare" if t > t1 + 0.1 else "deadpan", t, (0.7, -0.7 * ramp(t, t1, t1 + 0.1))); cam((0.05, -4.9 + 0.3 * smooth(t / D), 1.6), (0.0, 0, 1.4), 41, 3.2)
    return dict(up=up)


def s10():
    yard(); T = Tiger(); g = Gap()
    def up(t):
        k = t > 0.3; T.pose(armL=(-0.2, 0, 0.1) if not k else (-2.2, 0, -0.55), armR=(0, 0, -0.1), head=(0, 0.15 * math.sin(t * 5) * k, 0)); T.tail(t, "scarf" if k else "wag"); T.ear(1.25, 0.1 * math.sin(t * 10)); T.face("stare" if t < 0.3 else "sweet", t, (0.9 if t < 0.2 else 0, 0), say("T", t) if t > 0.25 else None)
        g.cam((0, -0.4, 2.85), 4.7); kick(t, 0.3, 0.05)
    return dict(up=up)


def s11():
    room2(); a, h = make_sister(), make_haru(); a.place((-0.55, 0.05, 0), 0.05); h.place((0.62, -0.1, 0), -0.05); tl = tail_in()
    def up(t):
        pose(a); a.face("deadpan", t); pose(h, (-1.25, 0, -0.42), (-1.25, 0, 0.42)); h.face("deadpan", t); tail_put(tl, t, (0.6, -0.82, 1.22), 1 - ramp(t, 0.06, 0.3)); cam((0.0, -4.9, 1.62), (0.0, 0, 1.5), 41, 3.2)
    return dict(up=up)


# ---------------- 12-21: what happened on the mountain ----------------
def s12():
    night(120, 1.0); ground((0.05, 0.08, 0.08)); e = hut((0, 0, 0), glow=2.2); e.scale = (0.55,) * 3; M = mat("bigm", (0.05, 0.075, 0.15), 1)
    for x, y, r, z, c in ((-9, 26, 13, 13, 0), (8, 30, 15, 19, 0), (0, 40, 20, 27, 1)): cyl("mt", r, z, (x, y, z / 2 - 0.5), M if not c else mat("bigm2", (0.075, 0.09, 0.2), 1), r2=0.4, seg=9)
    r = random.Random(4)
    for i in range(14): pine((r.choice((-1, 1)) * r.uniform(3.4, 9), r.uniform(2, 9), 0), r.uniform(0.8, 1.5), snowy=False)
    m = [sphere("lt", (0.22,) * 3, (0, 0, 0), mat("lglow(1.0, 0.68, 0.32)", (1.0, 0.68, 0.32), 0.6, emit=14), seg=10)]
    def up(t):
        k = smooth(t / D); m[0].location = (2.4 - 0.5 * t, 21, 11.5 - 0.35 * t); cam((0, -11.5, 2.6), (0, 6, lerp(2.7, 6.6, k)), 30, 11)
    return dict(up=up)


def s13():
    path("day"); m, b, c = mom_with_basket(); l = lantern_ko(m.sh["L"], (0, -0.1, -1.55), 40, 0.8)
    def up(t):
        x = -1.6 + 1.5 * t; m.place((x, 0, 0), 1.15); stride(m, t, 0.72, head=(0, 0, -0.45)); m.sh["R"].rotation_euler = (0, 2.75, 0); m.sh["L"].rotation_euler = (-0.55 + 0.1 * math.sin(t * 6), 0, 0.1); l.rotation_euler = (0.55 + 0.15 * math.sin(t * 6), 0, 0); m.face("happy", t, (0.2, 0)); cam((x + 0.25, -7.2, 2.0), (x + 0.1, 0, 2.35), 35, 4)
    return dict(up=up)


def s14():
    path("eve"); m, b, c = mom_with_basket(); l = lantern_ko(m.sh["L"], (0, -0.1, -1.55), 70, 0.8)
    for o in c[6:]: o.hide_render = True
    ey = [sphere("ey", (0.09, 0.05, 0.06), (1.75 + x, 2.6, 2.7), mat("eyeglow", (1, 0.85, 0.2), 1, emit=6), seg=10) for x in (-0.17, 0.17)]
    def up(t):
        y = 1.2 - 1.5 * t; m.place((-0.35, y, 0), 0.0); stride(m, t, 0.72, head=(0, 0, 0.25)); m.sh["R"].rotation_euler = (0, 2.75, 0); m.sh["L"].rotation_euler = (-0.55, 0, 0.1); l.rotation_euler = (0.55, 0, 0); m.face("neutral", t, (0.7, 0.1)); cam((0, -6.4, 1.8), (0.1, 0, 2.2), 35, 4)
        for o in ey: o.scale = (0.09, 0.05, 0.06 * (t > 0.25))
    return dict(up=up)


def s15():
    path("night"); m, b, c = mom_with_basket(); T = Tiger(1.35); T.dress(False); t0 = 0.3; lamp("AREA", (1.5, -5, 1.2), 260, (1.0, 0.75, 0.5), (0.8, 0, 3), 1.6); pf = puffs(14, (0.45, 0.4, 0.5), 5); m.place((-1.15, -0.2, 0), 0.7)
    for o in c[6:]: o.hide_render = True
    def up(t):
        T.place((1.05, 0.35, drop(t, t0, 5.5, 0.2)), -0.6); T.pose(armL=(0, -2.3, 0), armR=(0, 2.3, 0), body_z=-0.25 * max(0, 1 - abs(t - t0 - 0.08) / 0.12)); T.claws(1.6); T.tail(t, sp=7); T.ear(1.25); T.face("evil", t, (-0.6, -0.3))
        sc = t > t0; m.face("scream" if sc else "neutral", t, (0.7, 0.5)); pose(m, (0, -2.3 if sc else -0.1, 0), (0, 2.3 if sc else 2.75, 0), body_z=0.25 * max(0, 1 - abs(t - t0 - 0.15) / 0.13)); pf((1.05, 0.2, 0.1), (t - t0) / 0.6, 1.3); cam((-0.1, -7.4, 1.35), (0.0, 0, 2.35), 35, 5); kick(t, t0, 0.28)
    return dict(up=up)


def s16():
    path("night"); T = Tiger(1.35); T.dress(False); T.place((0.25, 0.6, 0), 0.0); lamp("AREA", (-2, -4, 1.5), 120, (1.0, 0.68, 0.36), (0, 0, 3), 1.2); t1 = at(12, 6); p, cl = paw(None, (0, 0, 0)); p.scale = (0.62,) * 3
    for o in cl: o.scale = (1, 1, 0.5)
    def up(t):
        k = ramp(t, 0.05, 0.3); T.pose(armL=(0, 0, 0.1), armR=(-1.2, 0, 0.1), head=(0.12, 0.14 * math.sin(t * 2.6), -0.05), body_rot=(0.2, 0, 0)); T.tail(t, sp=5); T.ear(1.25, 0.1 * math.sin(t * 6)); T.face("evil" if t > t1 else "sweet", t, (-0.2, -0.3), say("T", t)); T.sh["R"].scale = (0.001,) * 3
        p.location = (-0.72, lerp(-1.0, -2.0, k), 1.95 + 0.05 * math.sin(t * 4)); p.rotation_euler = (-0.75, 0, -0.12); cam((-0.35, -5.6 + 0.35 * smooth(t / D), 2.2), (0.05, 0, 2.95), 36, 3.5, (0.1, -0.2, 3))
    return dict(up=up)


def feeding(tummy=0.0):
    path("night"); T = Tiger(1.35); T.dress(False); T.place((0.35, 0.3, 0), -0.12); m = make_mother(); lamp("AREA", (-2.5, -5, 3), 150, (1.0, 0.72, 0.42), (0, 0, 2.5), 1.5); B = sphere("tum", (0.6, 0.4, 0.6), (0, -0.05, 1.35), CREAM, T.c.body); B.hide_render = tummy <= 0; return T, m, B


def cheeks(T, k):
    for o in T.head.children:
        if o.name.startswith("puff"): o.scale = (0.135 * (1 + 1.0 * k), 0.07 * (1 + 2.0 * k), 0.1 * (1 + 0.85 * k)); o.location.z = -0.1 - 0.05 * k


def s17():
    T, m, B = feeding(); m.place((-1.55, -0.1, 0), 1.0); o = ricecake(0, (0, 0, 0), None, 1.15)
    def up(t):
        k = ramp(t, 0.12, 0.34); g = t > 0.36; mo = Vector((0.27, -0.75, 3.05)); o.location = Vector((-0.95, -0.75, 2.3)).lerp(mo, k) + Vector((0, 0, 0.35 * math.sin(math.pi * k))); o.hide_render = g; pose(m, (-1.2 - 0.6 * k, 0, 0.1), (0, 0, -0.1), head=(-0.15, 0, -0.2)); m.face("deadpan", t, (0.6, 0.5))
        T.pose(armL=(0, 0, 0.15), armR=(0, 0, -0.15), head=(0.12, 0, -0.1)); T.tail(t); T.ear(1.25); T.face("sweet", t, (-0.3, -0.2), 1.0 if not g else 0.5 * abs(math.sin(t * 16))); cheeks(T, 0.4 * g); cam((-0.15, -5.4, 2.55), (-0.1, 0, 2.7), 37, 4)
    return dict(up=up)


def s18():
    T, m, B = feeding(); m.place((-1.55, -0.1, 0), 1.0); o = [ricecake(i, (0, 0, 0), None, 1.1) for i in range(10)]
    def up(t):
        pose(m, (-1.5 - 0.4 * math.sin(t * 60), 0, 0.1), (-1.5 + 0.4 * math.sin(t * 60), 0, -0.1), head=(-0.15, 0, -0.2)); m.face("angry", t, (0.6, 0.5)); T.pose(armL=(0, 0, 0.15), armR=(0, 0, -0.15), head=(0.1, 0, -0.1)); T.tail(t, sp=9); T.ear(1.25); T.face("stare", t, (-0.3, -0.2), 1.0); cheeks(T, 0.4 + 1.0 * t / D)
        for i, q in enumerate(o): k = (t * 1.0 / D * 1.25 * 10 - i) / 2.2; q.hide_render = not 0 <= k <= 1; k = min(max(k, 0), 1); q.location = Vector((-1.0, -0.8, 2.2)).lerp(Vector((0.27, -0.85, 3.05)), k) + Vector((0, 0, 0.3 * math.sin(math.pi * k)))
        cam((-0.05, -4.9, 2.6), (0.0, 0, 2.75), 37, 4); CAM.location.x += 0.02 * math.sin(t * 50)
    return dict(up=up)


def s19():
    T, m, B = feeding(0.1); m.place((-1.5, 0.0, 0.0), 1.0); b, c = basket((0, 0, 0)); r = random.Random(1); o = [(ricecake(i, (0, 0, 0), None, 1.0), r.uniform(-0.25, 0.25), r.uniform(0, 1)) for i in range(16)]
    for q in c: q.hide_render = True
    def up(t):
        k = ramp(t, 0.0, 0.18); b.location = (0.05, -0.75, 4.72 + 0.06 * math.sin(t * 40)); b.rotation_euler = (0.0, 2.55 * k + 0.35, 0); pose(m, (-2.75, 0, 0.35), (-2.75, 0, 0.0), head=(-0.3, 0, -0.2)); m.face("angry", t, (0.6, 0.8)); T.pose(armL=(0, -0.5, 0), armR=(0, 0.5, 0), head=(-0.62, 0, 0)); T.tail(t, sp=9); T.ear(1.2)
        T.face("stare", t, (0, 0.6), 1.0); cheeks(T, 1.0); f = 0.62 + 0.5 * smooth(t / D); B.scale = (f, 0.72 * f, f)
        for q, x, u in o: k = (t * 2.6 + u) % 1.0; q.hide_render = t < 0.12; q.location = (0.28 + x * (1 - k), -0.85, 4.55 - 1.15 * k)
        cam((-0.25, -7.0, 2.7), (-0.15, 0, 2.75), 36, 4)
    return dict(up=up)


def s20():
    T, m, B = feeding(1.0); m.wear(False); m.place((-1.5, 0.0, 0), 0.55); T.dress(True, skirt=False); pf = puffs(8, (1, 0.8, 0.9), 4)
    def up(t):
        f = 1.05; B.scale = (f, 0.72 * f, f); s = elastic(t, 0.02, 0.6, 1.0, 0.45); T.scarf.scale = (s,) * 3; T.pose(armL=(-2.5, 0, -0.45), armR=(-0.4, 0, 0.7), head=(0, 0.2 * math.sin(t * 6), 0.15)); T.tail(t); T.ear(1.25); T.face("sweet", t, (-0.2, 0)); cheeks(T, 0.3)
        pose(m, (-0.95, 0, -0.75), (-0.95, 0, 0.75), head=(0.05, 0, 0.1)); m.face("deadpan", t, (0.5, 0.2)); pf((0.35, -0.6, 3.6), t / 0.4, 0.6); cam((-0.25, -6.6, 2.4), (-0.12, 0, 2.6), 36, 4)
    return dict(up=up)


def s21():
    path("night", clear=9); T = Tiger(1.35); T.dress(True, skirt=False); T.place((-0.6, 0, 0), 0.0); H = hut((3.75, 15, 1.7), glow=6.0, detail=False); H.scale = (0.3,) * 3; sphere("knoll", (3.4, 2.2, 1.6), (3.75, 15.3, 0.2), mat("pgr2", (0.04, 0.08, 0.1), 0.95)); lamp("AREA", (-1.6, -4, 1.0), 150, (1.0, 0.5, 0.25), (-0.5, 0, 3.2), 1.0)
    def up(t):
        k = ramp(t, 0.5, 1.0); T.pose(armL=(-1.5, 0, -0.95 + 0.06 * math.sin(t * 12)), armR=(-1.5, 0, 0.95 + 0.06 * math.sin(t * 12)), head=(0.08, 0, 0.75 * k)); T.tail(t, sp=4); T.ear(1.25, 0.05 * math.sin(t * 6)); T.claws(1.0); T.face("evil", t, (0.9 * ramp(t, 0.3, 0.5), 0)); cam((0.0, -6.7, 2.8), (0.03, 0, 2.95), 38, 9, (0, 0, 3))
    return dict(up=up)


# ---------------- 22-24: run ----------------
def s22():
    d, _ = inside(1.6); T = shadow(d, 1.42); a, h = make_sister(), make_haru(); a.place((-0.62, 0.0, 0)); h.place((0.68, -0.1, 0))
    def up(t):
        k = ramp(t, 0.12, 0.4); T.pose(armL=(0, -2.35 * k, 0), armR=(0, 2.35 * k, 0)); T.claws(2.2 * k); T.ear(1.3, 0.05 * math.sin(t * 20)); T.wag(t * 1.6); g = ramp(t, 0.5, 0.62); pose(a, body_z=0.0); pose(h); a.neck.rotation_euler = (0, 0, 0.9 * (1 - g) * ramp(t, 0.05, 0.2)); h.neck.rotation_euler = (0, 0, -0.9 * (1 - g) * ramp(t, 0.05, 0.2))
        a.face("stare", t, (0.8 * (1 - g), 0.4 * (1 - g))); h.face("scream" if t > 0.6 else "stare", t, (-0.8 * (1 - g), 0.4 * (1 - g))); cam((0, -5.2 + 0.5 * g, 1.9), (0, 1.5, 2.3), 34, 5.6, (0, 0, 2))
    return dict(up=up)


def s23():
    d, bars = inside(1.6, fill=260); T = Tiger(1.25); T.dress(True); a, h = make_sister(), make_haru(); l = lantern_ko(a.sh["L"], (0, -0.1, -1.5), 60, 0.8); r = random.Random(3); W = mat("torn", (1.0, 0.86, 0.66), 0.9, emit=0.5); BK = mat("dkn", (0.012, 0.018, 0.05), 1)
    plane("hole", 3.7, 4.6, (0, 2.95, 2.35), BK); lamp("AREA", (0, 0.5, 5), 140, (1.0, 0.7, 0.4), (0, 2, 2), 2); fly = []
    for i in range(34): o = box("fl", (r.uniform(0.1, 0.5), 0.04, r.uniform(0.1, 0.7)) if i % 2 else (0.07, 0.06, r.uniform(0.5, 1.3)), (0, 0, 0), W if i % 2 else WOOD); fly.append((o, Vector((r.uniform(-1.7, 1.7), 2.8, r.uniform(0.6, 4.3))), Vector((r.uniform(-3, 3), r.uniform(-9, -4), r.uniform(-1, 4))), r.uniform(-9, 9)))
    for o in bars: o.hide_render = o.name.startswith(("lv", "lh"))
    for o in d.children:
        if o.name.startswith("paper"): o.hide_render = True
    def up(t):
        y = lerp(2.9, 1.0, smooth(t / 0.5)); T.place((0.1, y, 0.1), 0.0); T.pose(armL=(-2.3, 0, 0.5), armR=(-2.3, 0, -0.5), head=(-0.05, 0, 0), body_rot=(0.3, 0, 0)); T.claws(1.6); T.ear(1.25); T.tail(t, sp=9); T.face("evil", t, (0, -0.3), 1.0 if t < 0.6 else None)
        for c, x, ph in ((a, -0.75, 0), (h, 0.72, 1.3)): c.place((x, 0.6 - 3.0 * t, 0), 0.0); stride(c, t + ph, 2.2, head=(-0.1, 0, 0)); c.face("scream", t); c.sh["R"].rotation_euler = (-2.6, 0, -0.3)
        h.sh["L"].rotation_euler = (-2.6, 0, 0.3); a.sh["L"].rotation_euler = (-1.0, 0, 0.1); l.rotation_euler = (1.0 + 0.4 * math.sin(t * 20), 0, 0)
        for o, p, v, w in fly: o.location = p + v * t + Vector((0, 0, -4.5 * t * t)); o.rotation_euler = (w * t, w * 0.7 * t, w * 1.3 * t)
        cam((0, -6.6, 1.7), (0, 0.8, 1.95), 33, 5.6); kick(t, 0.0, 0.2)
    return dict(up=up)


def s24():
    BG.inputs[0].default_value = (0.012, 0.017, 0.05, 1); BG.inputs[1].default_value = 1.0; G = mat("ridge", (0.09, 0.15, 0.14), 0.95); r = random.Random(2)
    for i in range(9): sphere("rg", (7.5, 4, 3.0 + 0.5 * math.sin(i * 2)), (-24 + 6 * i, 2, -2.2), G, seg=40)
    for i in range(16): pine((-22 + 2.9 * i, r.uniform(4, 6.5), -0.2), r.uniform(0.7, 1.25), snowy=False)
    a, h = make_sister(), make_haru(); T = Tiger(1.25); T.dress(True); l = lantern_ko(a.sh["L"], (0, -0.1, -1.5), 900, 0.9); lamp("SUN", (0, 0, 10), 0.9, (0.5, 0.62, 1.0), rot=(0.6, -0.4, 0.3), angle=0.3); lamp("AREA", (-4, -9, 5), 900, (0.55, 0.66, 1.0), (0, 0, 1), 5)
    def gz(x):
        i = min(range(9), key=lambda q: abs(-24 + 6 * q - x)); return max((3.0 + 0.5 * math.sin(q * 2)) * math.sqrt(max(0.0, 1 - ((x + 24 - 6 * q) / 7.5) ** 2 - 0.17)) - 2.2 for q in range(max(0, i - 1), min(9, i + 2)))
    def up(t):
        x = -3.6 + 2.6 * t
        for c, dx, ph in ((a, 0, 0), (h, 1.6, 1.0)): c.place((x + dx, 0.3, gz(x + dx)), 1.35); stride(c, t + ph, 1.7); c.face("scream", t)
        a.sh["L"].rotation_euler = (-1.9, 0, 0.1); l.rotation_euler = (1.9 + 0.2 * math.sin(t * 15), 0, 0); T.place((x - 4.6 + 0.35 * t, 0.4, gz(x - 4.6)), 1.35); T.pose(armL=(-1.7 + 0.5 * math.sin(t * 14), 0, 0), armR=(-1.7 - 0.5 * math.sin(t * 14), 0, 0), legL=(0.7 * math.sin(t * 14), 0, 0), legR=(-0.7 * math.sin(t * 14), 0, 0), body_z=0.15 * abs(math.sin(t * 14))); T.claws(1.3); T.tail(t, sp=8); T.ear(1.25); T.face("evil", t)
        k = smooth((t - 1.4) / 1.8); cam((x - 0.9, -15.5, 2.6), (x - 0.9, 0, lerp(4.4, 6.3, k)), 33, 11)
    return dict(up=up)


# ---------------- 25-34: the tree ----------------
LEAF = [mat("leafn" + str(i), c, 0.9) for i, c in enumerate(((0.05, 0.2, 0.1), (0.07, 0.27, 0.12), (0.04, 0.15, 0.09)))]; BARK = mat("kbark", (0.24, 0.14, 0.09), 0.95)


def void(k=1.0):
    BG.inputs[0].default_value = (0.012, 0.017, 0.05, 1); BG.inputs[1].default_value = k


def branch(light=110):
    """High up on a big branch, lantern on a twig, nothing but black behind."""
    void(); cyl("br", 0.34, 16, (0, 0.05, -0.34), BARK, rot=(0, math.pi / 2, 0), seg=18); cyl("tk", 1.05, 22, (2.7, 1.9, 0), BARK, seg=20); r = random.Random(9)
    for i in range(26):
        x, y, z = r.uniform(-5, 5), r.uniform(1.8, 5), r.uniform(-4, 7.5)
        if abs(x) < 1.7 and 0.5 < z < 4.2: y += 2.5
        sphere("leaf", (r.uniform(0.7, 1.3),) * 3, (x, y, z), LEAF[i % 3], seg=14)
    for x, y, z, q in ((-2.5, -1.2, 4.6, 0.8), (2.6, -1.0, 4.9, 0.9), (-2.7, -0.9, -1.5, 0.7), (2.5, -1.2, -1.7, 0.7)): sphere("leaf", (q,) * 3, (x, y, z), LEAF[1], seg=14)
    l = lantern_ko(None, (-1.75, 0.3, 2.75), light, 0.85); lamp("AREA", (0.8, -6, 3), 400, (1.0, 0.9, 0.78), (0, 0, 1.5), 3); lamp("AREA", (-3, 4, 6), 200, (0.4, 0.55, 1.0), (0, 0, 1.5), 3); return l


def bigtree(h=26):
    void(); ground((0.07, 0.1, 0.08)); hills((0.03, 0.045, 0.09), y=30, h=(4, 7)); big_tree(0, h, 1.2, True); r = random.Random(7)
    for i in range(9): z = 7 + i * 2.1; x = (-1) ** i; cyl("bra", 0.22, 4.2, (x * 2.2, 0, z), BARK, r2=0.12, rot=(0, x * 1.15, 0), seg=12); [sphere("leaf", (r.uniform(0.8, 1.2),) * 3, (x * r.uniform(2.6, 4.6), r.uniform(-0.8, 1.2), z + r.uniform(0.2, 1.4)), LEAF[q % 3], seg=14) for q in range(4)]


def climb(c, t, sp=1.0):
    s = math.sin(t * 13 * sp); c.pose(armL=(-2.35 - 0.45 * s, 0, 0.15), armR=(-2.35 + 0.45 * s, 0, -0.15), legL=(-0.5 + 0.45 * s, 0, 0.25), legR=(-0.5 - 0.45 * s, 0, -0.25), head=(-0.35, 0, 0))
    if hasattr(c, "skirt"):
        for h in c.hip.values(): h.rotation_euler.x *= 0.5


def s25():
    bigtree(); a, h = make_sister(), make_haru(); l = lantern_ko(a.sh["L"], (0, -0.1, -1.55), 160, 0.8); lamp("AREA", (-3, -8, 3), 420, (0.75, 0.8, 1.0), (0, 0, 4), 4); lamp("AREA", (4, -7, 14), 500, (0.45, 0.58, 1.0), (0, 0, 12), 5)
    def up(t):
        z = 1.2 + 2.9 * t
        for c, x, dz, ph in ((a, -0.62, 0.9, 0), (h, 0.55, -0.6, 0.7)): c.place((x, -1.5, z + dz), math.pi + 0.2 * (1 if x < 0 else -1)); climb(c, t + ph)
        k = smooth((t - 0.45) / 1.2); cam((1.2, -9.5, 1.2), (0, 0, lerp(3.2, 14.5, k)), 26, 8); l.rotation_euler = (2.4, 0, 0)
    return dict(up=up)


def s26():
    void(); ground((0.1, 0.13, 0.1)); big_tree(0, 16, 1.2, False); T = Tiger(); T.place((-0.15, -2.1, 0), 0.0); lamp("AREA", (-2.6, -6.5, 4.4), 420, (1.0, 0.8, 0.6), (0, -2, 2), 2.2); r = random.Random(4)
    for i in range(20): sphere("tuft", (0.35, 0.35, 0.18), (r.uniform(-6, 6), r.uniform(-7, 5), 0), LEAF[1], seg=10)
    cyl("br", 0.26, 9, (0, -3.6, 7.0), BARK, rot=(0, math.pi / 2, 0.1), seg=14); [sphere("leaf", (q,) * 3, (x, -3.6, z), LEAF[2], seg=14) for x, z, q in ((-1.5, 7.2, 0.5), (1.6, 7.1, 0.55))]
    def up(t):
        T.pose(armL=(-0.35, 0, 0.2), armR=(-2.3 + 0.12 * math.sin(t * 9), 0, 0.45), head=(-0.95, 0.14 * math.sin(t * 3), 0)); T.tail(t); T.ear(1.25, 0.1 * math.sin(t * 6)); T.face("sweet", t, (0, 0.2), say("T", t)); cam((0.15, -5.6 + 0.2 * t, 8.6), (-0.05, -2.15, 2.65), 40, 4, (-0.1, -2.5, 3.2))
    return dict(up=up)


def s27():
    branch(); a, h = make_sister(), make_haru(); a.place((-0.62, -0.1, 0), 0.25); h.place((0.72, 0.1, 0), -0.3)
    def up(t):
        pose(a, (-1.92, 0, -0.26), (-1.92, 0, 0.26), head=(0.1, 0, 0), body_rot=(0.2, 0, 0)); a.face("grin" if t > 1.15 else "neutral", t, (0.1, -0.8)); talk_mouth(a, say("N", t)); a.brows[0].rotation_euler = (0, -0.3, 0); a.brows[1].rotation_euler = (0, 0.3, 0); pose(h, head=(0, 0, 0.65)); h.face("stare", t, (-0.8, 0.5)); cam((0.0, -5.6, 1.0), (0.0, 0, 1.5), 40, 3.2)
    return dict(up=up)


def s28():
    void(); ground((0.1, 0.13, 0.1)); big_tree(0, 16, 1.2, False); T = Tiger(); lamp("AREA", (-4, -7, 5), 620, (1.0, 0.85, 0.7), (-0.8, 0, 3), 3); lamp("AREA", (4, 3, 7), 260, (0.45, 0.58, 1.0), (0, 0, 3), 3)
    cyl("oil", 1.13, 9, (0, 0, 4.5), mat("oil", (0.5, 0.3, 0.03), 0.04, spec=1.0), r2=1.08, seg=24); SM = mat("tally", (1.0, 0.95, 0.8), 0.8, emit=0.8); tm = []
    for i in range(11): g, q = divmod(i, 5); o = box("ty", (0.07, 0.05, 0.62), (0.18 + 0.17 * q + (0.0 if q < 4 else -0.42), -1.42, 5.0 - 0.95 * g), SM); o.rotation_euler = (0, 0.0 if q < 4 else 1.0, 0); o.scale = (1, 1, 1.0 if q < 4 else 1.35); tm.append(o)
    def up(t):
        p = 0.5; u = (t % p) / p; n = int(t / p); z = 3.6 * (1 - smooth(u) ** 1.3) if t < 4 * p else 0; T.place((-1.95, -0.8, z), 1.85); T.pose(armL=(-1.5, 0, -0.1), armR=(-1.5, 0, -0.35), legL=(-0.9, 0, 0), legR=(-0.9, 0, 0), head=(-0.15, 0, -1.0)); T.tail(t, sp=8); T.ear(1.25, 0.2 * math.sin(t * 20)); T.face(("sweet", "stare", "stare", "deadpan", "deadpan")[min(n, 4)], t, (0, 0.2))
        for i, o in enumerate(tm): o.hide_render = i > 11 * (t + 0.12) / (D - 0.25)
        cam((-0.5, -10.4, 3.7), (-0.55, 0, 3.75), 36, 8)
    return dict(up=up)


def s29():
    branch(); a, h = make_sister(), make_haru(); a.place((-0.85, 0.35, 0), 0.2); h.place((0.4, -0.25, 0), -0.1); t1 = at(21, 3)
    def up(t):
        lf = 0.05 * abs(math.sin(t * 12)); pose(h, (-1.0, 0, -0.75), (-0.75, 0, 0.1), head=(0.12 - lf, 0.1 * math.sin(t * 12), 0), body_z=lf, body_rot=(0.12, 0, 0)); h.face("grin", t, (0, -0.6)); talk_mouth(h, say("H", t)); g = t > t1 + 0.1; pose(a, head=(0.05, 0, 0.6 * ramp(t, t1 + 0.1, t1 + 0.25))); a.face("stare" if g else "happy", t, (0.7 if g else 0, -0.3)); cam((0.1, -5.3 + 0.35 * smooth(t / D), 1.35), (0.0, 0, 1.55), 41, 3.2)
    return dict(up=up)


def s30():
    void(); ground((0.1, 0.13, 0.1)); big_tree(0, 16, 1.2, False).__class__; T = Tiger(); T.place((0.2, -2.2, 0), 0.0); lamp("AREA", (-2, -7, 2), 330, (1.0, 0.78, 0.55), (0, -2, 3), 1.6); p, cl = paw(None, (0, 0, 0)); p.scale = (0.62,) * 3
    def up(t):
        e = ramp(t, 0.72, 0.9); T.pose(armL=(0, 0, 0.1), head=(0, 0, -0.45 * (1 - e)), armR=(0, 0, 0)); T.sh["R"].scale = (0.001,) * 3; T.tail(t, sp=3 + 5 * e); T.ear(1.25); T.face("evil" if t > 0.72 else "stare", t, (-0.9 * (1 - e), 0)); p.location = (-0.92, -3.0, 2.7); p.rotation_euler = (-1.0, 0, 0.15 * math.sin(t * 5))
        for i, o in enumerate(cl): k = ramp(t, 0.3 + 0.09 * i, 0.34 + 0.09 * i); o.scale = (1.3, 1.3, 0.05 + 1.75 * k); o.location.y = -0.32 - 0.28 * k
        cam((-0.2, -7.6 + 0.3 * t, 2.85), (-0.15, -2, 3.0), 42, 4.5, (0, -2.8, 3)); kick(t, 0.72, 0.03)
    return dict(up=up)


def s31():
    branch(); a, h = make_sister(), make_haru(); a.place((-0.58, 0, 0), 0.06); h.place((0.68, 0.0, 0), -0.1); t1, t2 = at(22, 3), at(22, 8)
    def up(t):
        k = ramp(t, t1 - 0.2, t1 + 0.1) * (1 - ramp(t, t2 - 0.1, t2 + 0.15)); pose(a, head=(0.08 * k, 0, 0.75 * k)); a.face("deadpan", t, (0.6 * k, -0.2 * k)); pose(h, (-1.8, 0, -0.62), (-1.8, 0, 0.62), head=(0.06, 0, -0.35 * k)); h.face("stare", t, (-0.8 * k, 0.3 * k)); j = 0.035 * max(0, math.sin(t * 13)) ** 4; cam((0.02, -5.3 + 0.3 * smooth(t / D), 1.5 + j), (0.02, 0, 1.5 + j), 41, 3.2)
    return dict(up=up)


def s32():
    void(); big_tree(-6, 26, 1.2, False); T = Tiger(); lamp("AREA", (-4, -7, 3), 560, (1.0, 0.75, 0.5), (-0.8, 0, 3), 2); r = random.Random(5); W = mat("chip", (0.8, 0.55, 0.3), 0.8); ch = [(box("chp", (0.12, 0.05, 0.2), (0, 0, 0), W), r.uniform(-2.5, 1), r.uniform(-3, 0), r.uniform(1, 5), r.uniform(0, 0.4), r.uniform(-9, 9)) for _ in range(18)]
    def up(t):
        T.place((-1.75, -0.35, -0.2 + 5.2 * t), 1.75); s = math.sin(t * 26); T.pose(armL=(-1.9 - 0.5 * s, 0, -0.1), armR=(-1.9 + 0.5 * s, 0, -0.35), legL=(-0.9 + 0.4 * s, 0, 0), legR=(-0.9 - 0.4 * s, 0, 0), head=(-0.3, 0, -0.8)); T.claws(1.8); T.tail(t, sp=10); T.ear(1.25); T.face("evil", t, (0.4, 0.5))
        for o, vx, vy, vz, t0, w in ch: q = t - t0; o.hide_render = q < 0; o.location = (-0.9 + vx * q, -1.2 + vy * q, 2.6 + 5 * t0 + vz * q - 6 * q * q); o.rotation_euler = (w * q, w * q, 0)
        cam((-0.6, -8.6, 2.3 + 2.8 * t), (-0.7, 0, 2.6 + 3.2 * t), 38, 5); CAM.location.x += 0.05 * math.sin(t * 52)
    return dict(up=up)


def s33():
    void(); big_tree(-8, 26, 0.9, False); r = random.Random(3); a, h = make_sister(), make_haru(); l = lantern_ko(a.sh["L"], (0, -0.1, -1.55), 170, 0.8); lamp("AREA", (2, -6, 1), 330, (0.9, 0.88, 1.0), (0, 0, 3), 3); lf = [(sphere("leaf", (0.13, 0.05, 0.09), (0, 0, 0), LEAF[1], seg=8), r.uniform(-2, 2), r.uniform(-2.5, -1), r.uniform(1, 6), r.uniform(1, 3)) for _ in range(22)]
    for i in range(22): x = r.choice((-1, 1)) * r.uniform(1.7, 3.6); sphere("leaf", (r.uniform(0.6, 1.1),) * 3, (x, r.uniform(-1.6, 1.5), r.uniform(-3, 9)), LEAF[i % 3], seg=14)
    def up(t):
        for c, x, dz, ph in ((a, -0.5, 1.6, 0), (h, 0.45, 0.0, 0.7)): c.place((x, -1.25, 0.5 + 3.2 * t + dz), math.pi + (0.5 if x < 0 else -0.5)); climb(c, t + ph, 1.7); c.neck.rotation_euler = (-0.2, 0, 1.2 if x < 0 else -1.2); c.face("scream", t)
        l.rotation_euler = (2.4, 0, 0)
        for o, x, y, z, v in lf: o.location = (x + 0.2 * math.sin(t * 9 + z), y, z - v * t); o.rotation_euler = (t * 5 + x, t * 4, 0)
        cam((0.1, -7.2, 1.0 + 2.2 * t), (0, 0, 3.0 + 3.0 * t), 36, 4)
    return dict(up=up)


def treetop(n=34, seed=5, spire=3.0):
    """The very tip: a cone of leaves under your feet, then nothing. Standing height z=0."""
    r = random.Random(seed); cyl("tip", 0.24, spire + 4, (0, 0.5, spire / 2 - 2), BARK, r2=0.07, seg=12)
    for i in range(n): z = -0.75 - 9.5 * (i / n) ** 1.1; R = 0.35 + 0.42 * -z; a = i * 2.4; q = r.uniform(0.75, 1.15) * (0.75 + 0.05 * -z); sphere("leaf", (q, q, q * 0.8), (R * math.cos(a) * 0.8, 0.5 + R * math.sin(a) * 0.8, z), LEAF[i % 3], seg=14)
    for x, z in ((0.22, 2.0), (-0.2, 2.5), (0.12, 3.0)): sphere("leaf", (0.2, 0.16, 0.16), (x, 0.5, z), LEAF[1], seg=10)


def s34():
    void(); treetop(60); cyl("tk", 1.4, 40, (0, 0.8, -29), BARK, seg=16); a, h = make_sister(), make_haru(); a.place((-0.62, 0.1, 0), 0.5); h.place((0.55, 0.05, 0), -0.4); l = lantern_ko(a.sh["R"], (0, -0.1, -1.55), 110, 0.8); lamp("AREA", (-6, -12, 6), 1100, (0.5, 0.62, 1.0), (0, 0, -3), 6)
    T = Tiger(1.2); T.place((0.9, -2.6, -10.5), 0.0); T.claws(1.5); T.face("evil", 0, (0, 0.6)); T.pose(armL=(-2.6, 0, 0), armR=(-2.2, 0, 0), head=(-0.7, 0, 0))
    def up(t):
        sw = 0.05 * math.sin(t * 3); pose(a, (-1.2, 0, -0.7), (-0.5, 0, -0.1), head=(0.25, 0, 0)); hold_up(a, l, 0.12, "R"); a.face("stare", t, (0, -0.8)); pose(h, (-1.2, 0, 0.5), (-1.2, 0, 0.5), head=(0.2, 0, 0)); h.face("stare", t, (0, -0.8)); T.root.location.z = -10.5 + 1.6 * t; k = smooth(t / D); cam((2.0 * (1 - k), lerp(-13, -25, k), lerp(1.8, 2.6, k)), (sw, 0, lerp(0.8, -0.6, k)), 34, 11)
    return dict(up=up)


# ---------------- 35-45: the lantern, the rope, the cat ----------------
def lean(a, h, t):
    """Haru holds on to his sister."""
    pose(h, (-1.25, 0, 0.55), (-1.25, 0, 0.25), head=(0, 0, -0.25)); pose(a, (0, 0, 0.1), (-0.85, 0, 0.75))


def s35():
    void(); treetop(20); a, h = make_sister(), make_haru(); a.place((-0.6, 0.1, 0), 0.35); h.place((0.42, -0.35, 0), -0.25); l = lantern_ko(a.sh["R"], (0, -0.1, -1.55), 60, 0.75); lamp("AREA", (-1.0, -5, 2.2), 130, (1.0, 0.74, 0.48), (0, 0, 1.4), 1.5); lamp("AREA", (4, -3, 4), 90, (0.4, 0.52, 1.0), (0, 0, 1.4), 3)
    def up(t):
        lean(a, h, t); hold_up(a, l, 0.05, "R"); a.neck.rotation_euler = (0.2 * ramp(t, 0.5, 0.9), 0, 0.45 * ramp(t, 0.5, 0.9)); a.face("sad" if t > 0.5 else "neutral", t, (0.6, -0.5)); h.body.location.x = 0.008 * math.sin(t * 60); h.face("sad", t, (-0.2, 0.5 - 0.5 * ramp(t, 0, .3))); talk_mouth(h, say("H", t)); cam((0.35, -4.9 + 0.35 * smooth(t / D), 1.45), (0.1, 0, 1.45), 42, 2.8, (0.4, -0.6, 1.5))
    return dict(up=up)


def s36():
    void(); treetop(20); a, h = make_sister(), make_haru(); a.place((-0.35, 0.15, 0), 0.55); h.place((0.6, -0.45, 0), -1.4); l = lantern_ko(None, (0.35, -1.0, 0.45), 95, 0.75); lamp("AREA", (1.5, -5, 1.2), 90, (1.0, 0.72, 0.45), (-0.2, 0, 2), 1.5); lamp("AREA", (-4, 2, 4), 90, (0.4, 0.52, 1.0), (0, 0, 1.6), 3)
    def up(t):
        pose(h, (-1.3, 0, 0.1), (-1.3, 0, 0.35), head=(0.3, 0, 0.0)); h.face("cry", t); pose(a, (-1.0, 0, 0.1), (-0.5, 0, 0.3), head=(0.28, 0.06 * math.sin(t * 2), 0.15)); g = ramp(t, 0.8, 1.05); a.neck.rotation_euler = (lerp(0.28, 0.05, g), 0, lerp(0.15, -0.3, g)); a.face("sad" if t < 0.9 else "neutral", t, (0.5 - 0.5 * g, -0.7)); l.rotation_euler = (0.06 * math.sin(t * 3), 0.06 * math.sin(t * 2.3), 0); cam((0.25, -4.7, 1.75), (0.05, 0, 1.6), 43, 2.8, (-0.3, -0.3, 2))
    return dict(up=up)


def s37():
    room2(60); a, h = make_sister(), make_haru(); a.place((-0.95, 0.75, 0), 0.75); h.place((0.75, 1.25, -0.8), -0.1); [setattr(o, "hide_render", True) for o in h.body.children_recursive if o not in set(h.neck.children_recursive)]; l = lantern_ko(a.sh["L"], (0, -0.1, -1.55), 120, 0.85); t1 = at(25, 10)
    box("futon", (1.5, 3.4, 0.22), (0.75, -0.35, 0.11), mat("fut", (0.95, 0.92, 0.85), 0.95), bevel=0.08); box("pil", (1.0, 0.5, 0.3), (0.75, 1.35, 0.36), mat("pil", (0.95, 0.35, 0.4), 0.9), bevel=0.12)
    for i, c in enumerate(((0.95, 0.25, 0.35), (1.0, 0.8, 0.25), (0.25, 0.65, 0.45), (0.25, 0.45, 0.9), (0.95, 0.5, 0.75), (0.95, 0.9, 0.85))): box("qlt", (1.62, 0.44, 0.46), (0.75, 0.66 - 0.42 * i, 0.38), mat("q" + str(i), c, 0.95), bevel=0.1)
    def up(t):
        nod = max(0.0, math.sin((t - 1.1) * 3.6)) * (t > 1.1); a.sit(t, hug=False); a.body.location.z = -0.72; hold_up(a, l, 0.93 - 0.12 * nod, "L", -0.1); a.sh["R"].rotation_euler = (-0.5, 0, 0); a.neck.rotation_euler = (0.1 + 0.32 * nod, 0, 0.2); a.face("happy" if nod < 0.2 else "deadpan", t, (0.4, -0.5))
        h.neck.rotation_euler = (-0.5, -0.12, 0); h.face("neutral" if t < t1 - 0.1 else "grin", t, (-0.5, 0.5)); h.mouths["grin"].hide_render = True; h.mouths["smile"].hide_render = t < t1 - 0.1; h.kids_follow()
        cam((0.3 - 0.2 * t, -5.9 + 0.2 * t, 3.1), (0.0, 0.5, 1.25), 38, 4)
    return dict(up=up)


def s38():
    void(); treetop(26, spire=0.6); a, h = make_sister(), make_haru(); a.place((-0.2, -0.1, 0), 0.0); h.place((0.75, 0.1, 0), -0.9); l = lantern_ko(a.sh["L"], (0, -0.1, -1.55), 60, 0.8); L = bpy.data.objects[l["light"]].data; t1 = at(26, 5); lamp("AREA", (-3, -5, 3), 90, (0.5, 0.62, 1.0), (0, 0, 2), 3); W = lamp("AREA", (0.6, -3.5, 4.6), 0, (1.0, 0.72, 0.42), (-0.2, 0, 2), 1.5)
    def up(t):
        k = ramp(t, 0.15, 0.7); q = ramp(t, t1, t1 + 0.7); pose(a, (0, 0, 0), (0, 0, -0.1), head=(-0.5 * k - 0.15 * q, 0, 0), body_z=0.22 * q); hold_up(a, l, k, "L", 0.0); a.sh["L"].location.z = 1.9 + 0.16 * q; a.face("neutral" if t < 1.0 else "happy", t, (0.2, 0.9 * k)); pose(h, (-1.2, 0, 0.4), (-1.2, 0, 0.3), head=(-0.55 * k, 0, 0)); h.face("neutral", t, (-0.2, 0.9 * k)); L.energy = 60 + 260 * k + 420 * q; W.data.energy = 60 * k + 90 * q
        cam((0.25, lerp(-6.0, -5.2, k), lerp(1.4, 1.0, k)), (0.05, 0, lerp(1.7, 2.75, smooth(t / 1.4))), 34, 4, (-0.2, -0.3, 2.4))
    return dict(up=up)


class Sky:
    """The Sky itself: a huge sleepy cloud face. open(k) opens the eyes."""

    def __init__(self, loc, s=1.0, m=None):
        e = self.e = empty("Sky", loc); e.scale = (s,) * 3; M = m or mat("skyc", (0.32, 0.38, 0.62), 0.95, emit=0.12); r = random.Random(12)
        for i in range(30): a = i * 2.4; q = math.sqrt(i / 30); sphere("sc", (r.uniform(1.6, 2.4), 1.3, r.uniform(1.2, 1.8)), (6.2 * q * math.cos(a), 1.6 + 0.6 * q, 3.3 * q * math.sin(a) + 0.3), M, e, seg=18)
        self.eye = []; self.arc = []
        for x in (-1.9, 1.9):
            w = sphere("sw", (0.95, 0.3, 1.0), (x, -0.15, 0.1), EYEW, e, seg=28); i = sphere("si", (0.66, 0.5, 0.68), (0, -0.72, -0.12), mat("skyi", (1.0, 0.68, 0.12), 0.3, emit=1.1), w, seg=24); p = sphere("sp", (0.36, 0.5, 0.4), (0, -1.02, -0.14), BLACK, w, seg=18); g = sphere("sg", (0.17, 0.3, 0.16), (0.2, -1.4, 0.2), WHITE_E, w, seg=10); self.eye.append((w, i, p, g))
            self.arc.append(arc_curve("sa", [(x - 0.85, -0.45, 0.2), (x, -0.5, -0.75), (x + 0.85, -0.45, 0.2)], mat("skyl", (0.05, 0.06, 0.16), 0.8), e, 0.09))
        for x in (-3.4, 3.4): sphere("sb", (0.6, 0.12, 0.3), (x, -0.25, -0.9), mat("skyb", (1.0, 0.5, 0.6), 0.9, emit=0.2), e, seg=16)
        self.smile = arc_curve("sm", [(-0.6, -0.35, -1.0), (0, -0.4, -1.35), (0.6, -0.35, -1.0)], mat("skyl", (0.05, 0.06, 0.16), 0.8), e, 0.08); self.open(0)

    def open(self, k, look=(0, -0.3)):
        for (w, i, p, g), a in zip(self.eye, self.arc):
            show(w, k > 0.08); a.hide_render = k > 0.08; w.scale = (0.95, 0.3, max(0.02, k)); i.location = (0.3 * look[0], -0.72, 0.3 * look[1]); p.location = (0.34 * look[0], -1.02, 0.34 * look[1]); g.location = (0.2 + 0.3 * look[0], -1.4, 0.24 + 0.3 * look[1])


def s39():
    void(); r = random.Random(3); treetop(60); S = Sky((0, 9, 14.3), 1.8); a, h = make_sister(), make_haru(); a.place((-0.35, 0, 0), 0.0); h.place((0.75, 0, 0), 0.0); l = lantern_ko(a.sh["L"], (0, -0.1, -1.55), 260, 0.9); lamp("AREA", (0, -2, 4), 2600, (1.0, 0.75, 0.45), (0, 9, 14), 3); lamp("AREA", (-5, -10, 4), 320, (0.5, 0.62, 1.0), (0, 0, 0), 5)
    def up(t):
        k = ramp(t, 0.45, 0.7) * (1 - 0.95 * max(0, 1 - abs(t - 1.02) / 0.07)); S.open(k); S.e.location.z = 14.3 + 0.15 * math.sin(t * 2); pose(a, head=(-0.4, 0, 0)); hold_up(a, l, 1.0, "L", 0.0); a.face("neutral", t, (0, 0.9)); pose(h, head=(-0.4, 0, 0)); h.face("neutral", t, (0, 0.9)); cam((0, -17.5, 1.5), (0, 3, 6.6), 27, 11)
    return dict(up=up)


GOLD = (1.0, 0.72, 0.28)


def s40():
    void(); treetop(22); a, h = make_sister(), make_haru(); a.place((-0.75, 0.0, 0), 0.35); h.place((0.75, -0.05, 0), -0.35); R = rope((0, 0, 14), (0, -0.55, 0), 0.075); K = sphere("knot", (0.16, 0.16, 0.2), (0, 0, 0.05), mat("ropeN", (1.0, 0.8, 0.3), 0.8, emit=0.9), R); G = lamp("POINT", (0, -1.2, 3.2), 0, GOLD, size=0.6); lamp("AREA", (0, -6, 2.5), 110, (0.9, 0.85, 0.9), (0, 0, 1.5), 3); r = random.Random(5); sp = [(sphere("spk", (0.05,) * 3, (0, 0, 0), mat("spark", (1.0, 0.72, 0.15), 1, emit=2.2), seg=8), r.uniform(-1.3, 1.3), r.uniform(-1, 0.4), r.uniform(0, 4), r.uniform(0.5, 1.5)) for _ in range(26)]
    def up(t):
        k = ramp(t, 0.12, 0.42); R.location = (0, -0.6, lerp(6.5, 1.35, k) + 0.12 * math.sin((t - 0.42) * 14) * math.exp(-5 * max(0, t - 0.42)) * (t > 0.42)); G.location.z = lerp(7, 3.0, k); G.data.energy = 330 * k
        for o, x, y, z, v in sp: o.location = (x, y, z - v * t * 0.6 + (1 - k) * 5); o.scale = (0.05 * (0.6 + 0.4 * math.sin(t * 12 + z * 5)),) * 3
        for c, s_ in ((a, 1), (h, -1)): pose(c, (0, 0, 0.1) if t < 0.5 else (-1.5, 0, 0.2), (0, 0, -0.1) if t < 0.5 else (-1.5, 0, -0.2), head=(-0.42 * k + 0.3 * ramp(t, 0.5, 0.75), 0, 0)); c.face("shock" if t < 0.72 else "joy" if c is h else "happy", t, (0.4 * s_, 0.8 - 1.0 * ramp(t, 0.5, 0.7)))
        cam((0, -6.1 + 0.3 * t, 1.6), (0, 0, 1.85), 38, 4)
    return dict(up=up)


def s41():
    void(); treetop(26); T = Tiger(); T.place((-0.1, -0.35, -0.2), 0.0); R = rope((1.9, 5, 40), (1.9, 5, 8.6), 0.09); a, h = make_sister(), make_haru(); a.place((1.62, 5, 8.6), 0.6); h.place((2.2, 5, 7.3), -0.6); lamp("POINT", (1.9, 3.4, 9.5), 420, GOLD, size=0.6); lamp("AREA", (0.6, -5, 1.6), 300, (1.0, 0.82, 0.6), (0, 0, 3), 1.8)
    def up(t):
        u = 1.7 * t; R.location.z = 8.6 + u; a.root.location.z = 8.0 + u; h.root.location.z = 6.6 + u
        for c in (a, h): c.pose(armL=(-2.8, 0, 0.2), armR=(-2.8, 0, -0.2), legL=(0.3 * math.sin(t * 5), 0, 0), legR=(-0.3 * math.sin(t * 5), 0, 0)); c.face("joy" if c is h else "happy", t)
        T.pose(armL=(-1.75 + 0.1 * math.sin(t * 14), 0, -0.72), armR=(-1.75 + 0.1 * math.sin(t * 14), 0, 0.72), head=(-0.42, 0.1 * math.sin(t * 5), 0.12)); T.tail(t, sp=6); T.ear(1.25, 0.15 * math.sin(t * 9)); T.face("sweet", t, (0.25, 0.9)); cam((0.1, -7.6, 2.0), (0.1, 0, lerp(3.2, 4.1, smooth(t / D))), 32, 7)
    return dict(up=up)


def old_rope(z=0.0):
    R = rope((0, 0, 9), (0, 0, z), 0.085, new=False); W = mat("fray", (0.55, 0.45, 0.3), 0.9); st = []
    tg = empty("tag", (0.12, -0.14, 3.15), R); box("tg", (0.86, 0.03, 0.42), (0.42, 0, -0.15), mat("tagc", (1.0, 0.93, 0.7), 0.8), tg, bevel=0.01); text_obj("tt", "USED", 0.27, (0.45, -0.025, -0.16), mat("tagt", (0.75, 0.08, 0.05), 0.8), parent=tg, extrude=0.004); cyl("ts", 0.01, 0.2, (0, 0, 0.05), W, tg, seg=6)
    return R, tg, W


def s42():
    void(); T = Tiger(); R, tg, W = old_rope(2.0); r = random.Random(3); lamp("AREA", (-1.4, -6, 3), 380, (1.0, 0.82, 0.6), (0, 0, 3), 2); lamp("AREA", (3, 4, 8), 200, (0.45, 0.58, 1.0), (0, 0, 3), 3)
    fr = [(box("frs", (0.02, 0.02, 0.5), (0.05 * math.cos(i), 0.06 * math.sin(i), 4.3), W, R), i) for i in range(7)]; fl = [sphere("moth", (0.05, 0.02, 0.05), (0, 0, 0), W, seg=6) for _ in range(3)]
    def up(t):
        sw = 0.11 * math.sin(t * 4.5); R.location = (0, 0, 2.0); R.rotation_euler = (0, sw * 0.4, 0); T.place((0.0, 0.35, -0.25 + 0.5 * t + 0.1 * abs(math.sin(t * 8))), 0.0); T.pose(armL=(-2.95, 0, -0.42), armR=(-2.95 + 0.3 * math.sin(t * 8), 0, 0.42), legL=(0.3 * math.sin(t * 6), 0, 0), legR=(-0.3 * math.sin(t * 6), 0, 0), head=(-0.1, sw, 0)); T.tail(t, sp=6); T.ear(1.25, 0.1 * math.sin(t * 9)); T.face("sweet", t, (0, 0.6)); tg.rotation_euler = (0, 0.25 * math.sin(t * 7), 0)
        for i, (o, n) in enumerate(fr): k = ramp(t, 0.45 + 0.13 * i, 0.55 + 0.13 * i); o.rotation_euler = (0, (1.25 if n % 2 else -1.25) * k, n); o.location.x = (0.24 if n % 2 else -0.24) * k
        for i, o in enumerate(fl): a = t * 7 + i * 2; o.location = (0.7 * math.cos(a) * (0.6 + 0.2 * i), -0.5, 5.9 + 0.25 * math.sin(a * 1.7)); o.scale = (0.06 * abs(math.sin(t * 30 + i)) + 0.015, 0.02, 0.05)
        cam((0.12, -7.6, 3.5), (0.12, 0, 3.95), 34, 5)
    return dict(up=up)


def s43():
    void(); T = Tiger(); W = mat("fray", (0.55, 0.45, 0.3), 0.9); up_r = rope((0, 0, 10), (0, 0, 0), 0.085, new=False); lo = rope((0, 0, 1.3), (0, 0, 0), 0.085, new=False); lamp("AREA", (-1.4, -6, 3), 400, (1.0, 0.82, 0.6), (0, 0, 3), 2); lamp("AREA", (3, 4, 8), 200, (0.45, 0.58, 1.0), (0, 0, 3), 3); pf = puffs(9, (0.8, 0.8, 0.85), 4); t1 = 0.62
    for i in range(6): box("fe", (0.025, 0.025, 0.3), (0.06 * math.cos(i), 0.06 * math.sin(i), -0.1), W, up_r).rotation_euler = (0.4 * math.sin(i * 2), 0.4 * math.cos(i * 2), 0)
    def up(t):
        f = max(0.0, t - t1); z = 0.35 - 26 * f * f; T.place((0, 0.35, z), 0.0); T.pose(armL=(-2.95, 0, -0.42) if f <= 0 else (-3.0, 0, 0.3), armR=(-2.95, 0, 0.42) if f <= 0 else (-3.0, 0, -0.3), head=(0, 0, 0)); T.tail(t, sp=2 if f <= 0 else 14); T.ear(1.25, -0.35 * (t > 0.1)); T.face("sad" if t < t1 - 0.05 and t > 0.12 else "sweet" if t <= 0.12 else "scream", t, (0, 0.8 * (t < 0.3))); s_ = 0.0 if t < 0.08 else 1.0
        up_r.location = (0, 0, 4.75 + 1.4 * ramp(t, 0.08, 0.2)); up_r.rotation_euler = (0, 0.25 * math.sin(t * 16) * math.exp(-2 * t) * s_, 0); lo.location = (0, -0.05, z + 3.1); lo.rotation_euler = (0, 0.5 * ramp(t, 0.08, 0.25), 0); pf((0, 0.2, 1.2), (t - t1 - 0.12) / 0.4, 1.0); cam((0.1, -7.4 + 0.5 * ramp(t, 0.12, 0.5), 3.3), (0.05, 0, 3.55), 35, 5); kick(t, 0.08, 0.05)
    return dict(up=up)


def s44():
    night(330, 0.9); ground((0.13, 0.15, 0.1)); hills((0.035, 0.055, 0.1), y=20); r = random.Random(4); lamp("AREA", (1.5, -5, 3), 260, (1.0, 0.82, 0.62), (0, 0, 0.8), 2); e, cu = cat((0.0, -0.2, 0.12), 0.85); cyl("crat", 1.75, 0.03, (0, 0, 0.02), mat("crat", (0.05, 0.05, 0.05), 0.95), seg=26); pf = puffs(34, (0.42, 0.37, 0.32), 5); st = [sphere("dz", (0.08,) * 3, (0, 0, 0), mat("spark", (1.0, 0.72, 0.15), 1, emit=2.2), seg=8) for _ in range(4)]
    for i in range(11): a = i * math.tau / 11; box("rub", (r.uniform(0.3, 0.55),) * 3, (1.85 * math.cos(a), 1.7 * math.sin(a) * 0.8, 0.08), mat("rub", (0.2, 0.17, 0.13), 0.95), bevel=0.06).rotation_euler = (r.random(), r.random(), a)
    for x, y in ((-3.2, 4), (3.4, 5), (-5, 7), (5.5, 8)): pine((x, y, 0), 1.2, snowy=False)
    def up(t):
        pf((0, -0.7, 0.3), 0.12 + t / 0.95, 1.35); cu(t, (0.1 * math.sin(t * 5), 0.14 * math.cos(t * 5), 0)); s = elastic(t, 0.0, 0.5, 0.85, 0.5); e.scale = (0.85, 0.85, s)
        for i, o in enumerate(st): a = t * 5 + i * math.tau / 4; o.location = (0.7 * math.cos(a), -0.3 + 0.5 * math.sin(a), 1.75)
        cam((0.3 - 0.2 * t, -5.6 + 0.7 * smooth(t / D), 1.35), (0, 0, 0.95), 38, 4); kick(t, 0.0, 0.22)
    return dict(up=up)


def s45():
    night(330, 0.9); ground((0.13, 0.15, 0.1)); hut((0, 7, 0), glow=1.8); e, cu = cat((0.35, -1.0, 0.0), 0.8); m = make_mother(False); m.place((-0.5, 0.35, 0), 0.25); lamp("AREA", (1.5, -6, 2.4), 300, (1.0, 0.82, 0.62), (0, 0, 1.4), 2); ks = [o for o in e.children_recursive if o.name.startswith("k") and o.type == "MESH" and o.name[:2] in ("k0", "k1", "k2", "k4", "kd", "kk")]; hk = kerchief(m.sh["L"], 0.55); hk.location = (0, -0.05, -1.12); [bpy.data.objects.remove(o) for o in list(hk.children) if o.name.startswith(("k4", "kk"))]; t1 = 0.62
    def up(t):
        k = ramp(t, 0.4, t1) * (1 - ramp(t, t1, t1 + 0.22)); pose(m, (-0.75 * k - 0.1, 0, -0.1 - 0.35 * k), (-0.85, 0, 0.85) if t > t1 else (0, 0, -0.1), head=(0.32, 0, 0.35), body_rot=(0.22 * k, 0, 0)); m.face("deadpan" if t < t1 else "happy", t, (0.4, -0.7)); g = t >= t1
        if g: m.sh["L"].rotation_euler = (-2.3 + 0.1 * math.sin(t * 9), 0, 0.35)
        show(hk, g)
        for o in ks: o.hide_render = g
        cu(t, (-0.12 if t < t1 else 0.12, 0, -0.35 * (t < t1))); cam((0.1, -6.3, 1.25), (0.0, 0, 1.55), 37, 4)
    return dict(up=up)


# ---------------- 46-60: two lights ----------------
SILVER = (0.72, 0.84, 1.0)


def emis(name, col, e=0.0, rough=0.6):
    m = mat(name, col, rough, emit=max(e, 0.001)); return m, m.node_tree.nodes["Principled BSDF"].inputs["Emission Strength"]


def grad(cols, e=1.7, y=60, w=150, h=130, z=12):
    """Sky backdrop with a vertical colour gradient. Returns its brightness input."""
    m = bpy.data.materials.new("grad"); m.use_nodes = True; nt = m.node_tree; nt.nodes.clear(); N = nt.nodes.new
    tc, sx, cr, em, ou = N("ShaderNodeTexCoord"), N("ShaderNodeSeparateXYZ"), N("ShaderNodeValToRGB"), N("ShaderNodeEmission"), N("ShaderNodeOutputMaterial"); L = nt.links.new
    L(tc.outputs["UV"], sx.inputs[0]); L(sx.outputs["Y"], cr.inputs["Fac"]); L(cr.outputs["Color"], em.inputs["Color"]); L(em.outputs[0], ou.inputs["Surface"]); el = cr.color_ramp.elements
    el[0].position, el[0].color = cols[0][0], (*cols[0][1], 1); el[1].position, el[1].color = cols[-1][0], (*cols[-1][1], 1)
    for q, c in cols[1:-1]: k = el.new(q); k.color = (*c, 1)
    plane("grad", w, h, (0, y, z), m); em.inputs["Strength"].default_value = e; return em.inputs["Strength"]


def orb(col, r=0.33, name="orb", e=1.5):
    """A small light one can hold. Returns (empty, set(k))."""
    o = empty(name); m, inp = emis(name + "m", col, e); sphere(name, (r,) * 3, (0, 0, 0), m, o, seg=24).visible_shadow = False; l = lamp("POINT", (0, 0, 0), 0, col, size=r); l.parent = o
    def setk(k, power=120): inp.default_value = 0.05 + e * k; l.data.energy = power * k
    setk(1); return o, setk


def heaven(k=1.0, n=46):
    """Top of the clouds, still dark."""
    void(); clouds(-0.05, (-9, 9), (-3, 16), n, 3, mat("kcloudn", (0.36, 0.42, 0.7), 0.95)); lamp("AREA", (-4, -7, 5), 170 * k, (0.7, 0.76, 1.0), (0, 0, 1.4), 4); lamp("AREA", (4, 5, 6), 220 * k, (0.45, 0.55, 1.0), (0, 0, 1.4), 4)


def carry(c, sp=0.36): return dict(armL=(-1.3, 0, -sp), armR=(-1.3, 0, sp))


def s46():
    heaven(1.5); S = Sky((0, 11, 9.6), 1.12, mat("skyc2", (0.4, 0.46, 0.78), 0.95, emit=0.2)); a, h = make_sister(), make_haru(); a.place((-0.6, 0, 0), math.pi); h.place((0.62, 0, 0), math.pi); g, gk = orb(GOLD, 0.95, "gold"); v, vk = orb(SILVER, 0.95, "silver", 1.25); g.location = (-2.05, 7, 4.9); v.location = (2.05, 7, 4.9); t1, t2 = at(30, 5), at(30, 9); lamp("AREA", (0, 2, 5), 420, (0.7, 0.75, 1.0), (0, 11, 9), 3)
    def up(t):
        k1, k2 = elastic(t, t1, 0.0, 1.0, 0.4), elastic(t, t2, 0.0, 1.0, 0.4); gk(k1, 900); vk(k2, 700)
        for o, k, q in ((g, k1, t1), (v, k2, t2)): o.scale = (0.75 + 0.25 * k,) * 3; o.location.z = 4.9 + 0.12 * math.sin(t * 2 + q)
        S.open(1 - 0.95 * max(0, 1 - abs(t - 1.0) / 0.07), (-0.5 * ramp(t, t1 - .1, t1 + .1) + 1.0 * ramp(t, t2 - .1, t2 + .1), -0.8)); pose(a, (0, -0.15, 0), (0, 0.12, 0), head=(-0.35, 0, 0.35 * ramp(t, t1, t1 + 0.3) - 0.7 * ramp(t, t2, t2 + 0.3))); pose(h, (0, -0.12, 0), (0, 0.4, 0), head=(-0.45, 0, 0.35 * ramp(t, t1, t1 + 0.3) - 0.7 * ramp(t, t2, t2 + 0.3)))
        cam((0, -7.6 + 0.9 * smooth(t / D), 2.1), (0, 4, 4.3), 30, 8)
    return dict(up=up)


def s47():
    heaven(1.0); a = make_sister(); a.place((0, 0, 0), 0.05); g, gk = orb(GOLD, 0.25, "gold"); R = rays(1.9, 6.0, 16, (1.0, 0.6, 0.15), 1.0, (0, 3.2, 1.9), 0.75); disc(1.92, (0, 3.3, 1.9), (1.0, 0.5, 0.1), 0.75)
    def up(t):
        k = ramp(t, -0.05, 0.3); g.location = (0, -0.95, lerp(2.9, 1.42, k) + 0.03 * math.sin(t * 8)); gk(1, 48); R.rotation_euler = (0, t * 0.5, 0); pose(a, **carry(a), head=(0.12, 0.05 * math.sin(t * 4), 0)); a.face("shock" if t < 0.3 else "happy", 0.5, (0, 0.5 - 1.0 * k)); cam((0, -4.9, 1.75), (0, 0, 1.75), 40, 3.2)
    return dict(up=up)


def s48():
    void(0.8); clouds(-0.05, (-8, 8), (-3, 12), 34, 3, mat("kcloudn", (0.36, 0.42, 0.7), 0.95)); h = make_haru(); h.place((0, 0, 0), 0.0); v, vk = orb(SILVER, 0.2, "silver", 1.0); lamp("AREA", (-3, -8, 4), 70, (0.6, 0.7, 1.0), (0, 0, 1), 3)
    def up(t):
        v.location = (0, -0.75, 1.18); vk(0.8 + 0.12 * math.sin(t * 9), 26); lk = -0.8 * ramp(t, 0.35, 0.6) + 1.6 * ramp(t, 0.8, 1.1); pose(h, **carry(h), head=(-0.12, 0, 0.55 * lk)); h.face("sad", t, (lk, 0.5)); h.body.location.x = 0.006 * math.sin(t * 60); cam((0, -8.0 - 1.5 * smooth(t / D), 1.6), (0, 0, 1.75), 34, 5, (0, -0.5, 1))
    return dict(up=up)


def s49():
    void(0.8); clouds(-0.05, (-8, 8), (0.5, 12), 26, 3, mat("kcloudn", (0.36, 0.42, 0.7), 0.95)); h = make_haru(); h.place((0, 0, 0), 0.12); v, vk = orb(SILVER, 0.2, "silver", 1.0); lamp("AREA", (-2, -5, 3), 75, (0.75, 0.8, 1.0), (0, 0, 1.4), 2)
    def up(t):
        k = ramp(t, 0.5, 0.75); v.location = (0.05, -0.75, 1.0); vk(1, 22); pose(h, **carry(h), head=(0.16 - 0.3 * k, 0, -0.35 * k)); h.face("sad", t, (-0.7 * k, -0.9 + 1.6 * k)); q = 0.02 * math.sin(t * 40); h.mouths["frown"].location.z = q * 0.4; cam((0.05, -3.5 + 0.2 * t, 1.42), (0, 0, 1.46), 44, 2.4)
    return dict(up=up)


def s50():
    heaven(0.9); a, h = make_sister(), make_haru(); a.place((-0.62, 0, 0), 0.05); h.place((0.86, -0.08, 0), -0.05); g, gk = orb(GOLD, 0.27, "gold"); v, vk = orb(SILVER, 0.18, "silver", 1.0); t1 = at(32, 6); lamp("AREA", (0, -5.5, 2), 175, (1.0, 0.9, 0.82), (0, 0, 1.4), 2)
    def up(t):
        k = ramp(t, 0.12, 0.4); sq = 0.05 * max(0, 1 - abs(t - t1 - 0.1) / 0.15); g.location = (-1.5, -0.72, 1.42); gk(1, 60); v.location = (1.55, -0.62, 1.0); vk(1, 18); q = ramp(t, t1 + 0.1, t1 + 0.35); r_ = ramp(t, t1 + 0.55, t1 + 0.8)
        a.pose(armL=(-0.12, -0.24 * k, 0), armR=(-1.25, 0, 0.1), head=(0.2 * q - 0.05 * r_, 0, 0.4 * q)); h.pose(armR=(-0.12, 0.36 * k + sq, 0), armL=(-1.25, 0, -0.1), head=(0.05, 0, 0)); a.face("neutral" if t < t1 + 0.1 else "sad", t, (0.8 * q, -0.9 * q + 0.5 * r_)); h.face("sad", t, (0, 0.1)); cam((0.08, -5.5 + 0.5 * smooth(t / D), 1.45), (0.08, 0, 1.4), 40, 3.2)
    return dict(up=up)


def s51():
    heaven(1.0); a, h = make_sister(), make_haru(); a.place((-0.95, 0, 0), 0.85); h.place((0.98, -0.05, 0), -0.85); g, gk = orb(GOLD, 0.25, "gold"); v, vk = orb(SILVER, 0.21, "silver", 1.1); lamp("AREA", (0, -5.5, 2), 100, (1.0, 0.88, 0.8), (0, 0, 1.3), 2); A, B = Vector((-0.35, -0.7, 1.62)), Vector((0.5, -0.62, 1.2))
    def up(t):
        k = ramp(t, 0.2, 0.75); g.location = A.lerp(B, k) + Vector((0, -0.25, 0.75)) * math.sin(math.pi * k); v.location = B.lerp(A, k) + Vector((0, -0.1, -0.45)) * math.sin(math.pi * k); gk(1, 60); vk(1, 34); pose(a, **carry(a, 0.3), head=(0.18, 0, 0.1)); pose(h, **carry(h, 0.3), head=(-0.12, 0, -0.1), body_z=0.12 * abs(math.sin((t - 0.9) * 9)) * (t > 0.9)); a.face("happy", t, (0.5, -0.4)); h.face("sad" if t < 0.35 else "shock" if t < 0.9 else "joy", t, (-0.5, 0.5 - 0.9 * k)); cam((0.0, -5.7 + 0.3 * t, 1.6), (0.0, 0, 1.5), 40, 3.2)
    return dict(up=up)


DAWN = [(0.0, (1.0, 0.42, 0.1)), (0.32, (1.0, 0.5, 0.16)), (0.4, (1.0, 0.72, 0.42)), (0.52, (0.5, 0.78, 1.0)), (0.8, (0.12, 0.42, 0.95))]


def sunface(loc, s=1.0, r=1.7, ray=(1.95, 3.2), n=18):
    """Haru in front of the sun disc. Returns (empty, haru, rays)."""
    e = empty("sunny", loc); e.scale = (s,) * 3; disc(r, (0, 0.6, 1.25), (1.0, 0.68, 0.13), 1.35, e); disc(r * 1.12, (0, 0.72, 1.25), (1.0, 0.45, 0.06), 1.2, e); R = rays(ray[0], ray[1], n, (1.0, 0.6, 0.08), 1.35, (0, 0.8, 1.25), 0.62, e); h = make_haru(); h.root.parent = e; return e, h, R


def moonface(loc, s=1.0, r=2.0):
    """Dal sitting in the curve of a crescent moon, lantern up. Returns (empty, dal, lantern)."""
    e = empty("moony", loc); e.scale = (s,) * 3; m, _ = emis("moonm", (1.0, 0.95, 0.78), 1.15); n = 40; vs = []; fs = []
    for i in range(n + 1):
        a = math.radians(-215 + 250 * i / n); w = 0.62 * r * math.sin(math.pi * i / n) ** 0.8 + 0.01; ca, sa = math.cos(a), math.sin(a)
        for rr in (r, r - w):
            for y in (-0.16, 0.16): vs.append((rr * ca, y, rr * sa))
    for i in range(n): a = 4 * i; fs += [(a, a + 4, a + 6, a + 2), (a + 1, a + 3, a + 7, a + 5), (a, a + 1, a + 5, a + 4), (a + 2, a + 6, a + 7, a + 3)]
    me = bpy.data.meshes.new("moon"); me.from_pydata(vs, [], fs); me.materials.append(m); o = bpy.data.objects.new("moon", me); link(o, e); o.location = (0, 0.35, 1.75); o.rotation_euler = (0, 0.12, 0)
    d = make_sister(); d.root.parent = e; [o.data.materials.__setitem__(0, d.skirt.data.materials[0]) for q in d.hip.values() for o in q.children if "_leg" in o.name]; d.root.location = (0.05, 0.1, 0.36); l = lantern_ko(d.sh["L"], (0, -0.1, -1.55), 60, 0.85, (0.95, 0.95, 1.0), 6.0); return e, d, l


def sitmoon(d, l, t, k=1.0):
    d.pose(armR=(-0.35, 0.25, 0), legL=(-1.35, 0, 0.05), legR=(-1.35, 0, -0.05), head=(0, 0.05 * math.sin(t * 1.5), 0), body_z=-0.72); hold_up(d, l, k, "L", 0.0); d.skirt.rotation_euler = (-0.35, 0, 0); d.skirt.scale = (0.9, 0.95, 0.72); d.skirt.location.z = 0.86


def s52():
    st = grad(DAWN, 0.02, 60, 150, 130, 25); BG.inputs[1].default_value = 1.0; box("gr", (120, 90, 0.2), (0, 0, -0.1), mat("grass", (0.2, 0.42, 0.1), 0.95)); hills((0.1, 0.3, 0.14), y=24, seed=3, h=(4.5, 7)); hut((-5.2, 11, 0), 0.3, glow=0.7); e, h, R = sunface((0.6, 40, -4), 5.4); m = make_mother(); m.place((0.55, 0.6, 0), math.pi - 0.15); c, cu = cat((1.75, 0.1, 0), 0.72); c.rotation_euler = (0, 0, math.pi)
    for o in c.children_recursive:
        if o.name.startswith(("k0", "k1", "k2", "k4", "kd", "kk")): o.hide_render = True
    vs = [villager(i) for i in range(3)]; [q.place(p, math.pi + z) for q, p, z in zip(vs, ((-1.35, 1.4, 0), (-2.5, 2.4, 0), (2.9, 3.4, 0)), (-0.2, -0.3, 0.3))]; sun = lamp("SUN", (0, 0, 10), 0, (1.0, 0.75, 0.45), rot=(-1.1, 0, 0), angle=0.1); f = lamp("AREA", (-4, -9, 7), 0, (1.0, 0.88, 0.75), (0, 2, 2), 6); hl = lamp("AREA", (0.6, 27, 11), 0, (1.0, 0.92, 0.78), (0.6, 40, 9), 7)
    def up(t):
        hl.data.energy = 2600 * ramp(t, 0.5, 1.2); k = ramp(t, 0.0, 1.1); st.default_value = 0.05 + 1.65 * k; BG.inputs[0].default_value = (*vlerp((0.02, 0.03, 0.09), (0.6, 0.55, 0.6), k), 1); sun.data.energy = 3.4 * k; f.data.energy = 200 + 900 * k; e.location.z = lerp(-14, 9.0, 1 - (1 - min(1, t / 1.3)) ** 2.2); R.rotation_euler = (0, t * 0.5, 0)
        h.pose(armL=(0, -1.9 + 0.25 * math.sin(t * 12), 0), armR=(0, 1.9 - 0.25 * math.sin(t * 12), 0), body_z=0.06 * abs(math.sin(t * 9))); h.face("joy" if t > 0.9 else "shock", t); cu(t, (-0.35, 0, 0)); pose(m, (0, -2.5 + 0.3 * math.sin(t * 9), 0), (0, 0, -0.1), head=(-0.35, 0, 0))
        for i, q in enumerate(vs): pose(q, (0, -0.1 - (2.3 + 0.2 * math.sin(t * 11 + i)) * (i != 1) * ramp(t, 0.6 + 0.1 * i, 0.9 + 0.1 * i), 0), (0, 0.1, 0), head=(-0.35, 0, 0))
        cam((0.2, -8.4, 2.3), (0.2, 8, lerp(3.8, 6.4, k)), 27, 11)
    return dict(up=up)


def s53():
    grad([(0.0, (0.75, 0.9, 1.0)), (0.4, (0.6, 0.85, 1.0)), (0.55, (0.25, 0.62, 1.0)), (0.75, (0.08, 0.38, 0.95))], 1.75); BG.inputs[0].default_value = (0.75, 0.8, 0.95, 1); BG.inputs[1].default_value = 0.8; e, h, R = sunface((0, 0, 0), 1.0, 1.55, (1.75, 4.4), 18); clouds(-0.1, (-7, 7), (-1.2, 7), 26, 5, mat("kcloudd", (0.95, 0.97, 1), 0.95, emit=0.08)); lamp("SUN", (0, 0, 10), 1.7, (1.0, 0.92, 0.78), rot=(0.7, -0.3, 0), angle=0.2); lamp("AREA", (0, -6, 3), 190, (1.0, 0.92, 0.8), (0, 0, 1.4), 3)
    def up(t):
        b = abs(math.sin(t * 6.2)); R.rotation_euler = (0, t * 0.55, 0); h.root.location.z = 0.32 * b; h.pose(armL=(0, -2.3 + 0.35 * math.sin(t * 12), 0), armR=(0, 2.3 - 0.35 * math.sin(t * 12), 0), legL=(0.35 * b, 0, 0), legR=(-0.35 * b, 0, 0), head=(-0.08, 0.1 * math.sin(t * 6.2), 0)); h.face("grin", t); cam((0.0, -5.4 + 0.35 * smooth(t / D), 1.3), (0, 0, 1.5), 38, 4)
    return dict(up=up)


def s54():
    grad([(0.0, (0.07, 0.1, 0.34)), (0.42, (0.06, 0.09, 0.3)), (0.58, (0.03, 0.05, 0.2)), (0.85, (0.01, 0.015, 0.08))], 1.6, 64); BG.inputs[0].default_value = (0.05, 0.07, 0.2, 1); BG.inputs[1].default_value = 1.0; stars(130, (38, 58), 26, (-20, 34)); e, d, l = moonface((0, 0, 0)); clouds(-1.4, (-7, 7), (1, 9), 22, 5, mat("kcloudn", (0.36, 0.42, 0.7), 0.95)); lamp("AREA", (-1, -6, 3), 340, (1.0, 0.92, 0.86), (0, 0, 1.6), 3); lamp("AREA", (4, 4, 6), 200, (0.5, 0.6, 1.0), (0, 0, 2), 3); t1 = at(35, 4)
    def up(t):
        k = ramp(t, t1 - 0.35, t1 + 0.1); sitmoon(d, l, t, k); bpy.data.objects[l["light"]].data.energy = 60 + 130 * k; d.face("neutral" if t < t1 else "happy", t, (0.1, 0.5 * k * (t < 1.7))); e.rotation_euler = (0, 0.03 * math.sin(t * 1.6), 0); cam((0.15, -7.3 + 0.5 * smooth(t / D), 1.75), (0.1, 0, 2.0), 36, 5)
    return dict(up=up)


def s55():
    grad([(0.0, (0.1, 0.12, 0.36)), (0.42, (0.09, 0.11, 0.34)), (0.6, (0.03, 0.05, 0.2)), (0.85, (0.01, 0.015, 0.08))], 1.6, 64); BG.inputs[0].default_value = (0.05, 0.07, 0.2, 1); BG.inputs[1].default_value = 1.0; stars(90, (45, 58), 26, (2, 40)); r = random.Random(8); W = [mat("cw" + str(i), c, 1, emit=2.0) for i, c in enumerate(((1.0, 0.8, 0.45), (0.8, 0.9, 1.0)))]
    for i in range(15):
        w, hh, x, y = r.uniform(1.8, 3.0), r.uniform(4, 11), -10.5 + 1.5 * i, r.uniform(8, 18); box("bd", (w, 2, hh), (x, y, hh / 2 - 1), mat("bd" + str(i % 3), ((0.06, 0.08, 0.18), (0.09, 0.09, 0.2), (0.05, 0.09, 0.16))[i % 3], 0.9))
        for a in range(int(w / 0.45)):
            for b in range(int(hh / 0.8)):
                if r.random() < 0.32: box("wd", (0.2, 0.04, 0.34), (x - w / 2 + 0.3 + a * 0.45, y - 1.02, b * 0.8), W[r.random() < 0.3])
    e, d, l = moonface((0.2, 7, 9.6), 1.15); lamp("AREA", (-2, -3, 10), 900, (0.95, 0.92, 0.95), (0, 8, 11), 3)
    def up(t): sitmoon(d, l, t); d.face("happy", t); cam((0, -10, 2.0 + 0.3 * t), (0, 8, 6.6 + 0.2 * t), 30, 11)
    return dict(up=up)


def s56():
    """Your own bedroom, seen from your pillow."""
    grad([(0.0, (0.07, 0.1, 0.34)), (0.42, (0.06, 0.09, 0.3)), (0.58, (0.03, 0.05, 0.2)), (0.85, (0.01, 0.015, 0.08))], 1.6, 64); BG.inputs[0].default_value = (0.05, 0.07, 0.2, 1); BG.inputs[1].default_value = 0.8; stars(110, (38, 58), 22, (-6, 34)); WL = mat("rwall", (0.2, 0.26, 0.5), 0.95); F = mat("rwhite", (0.85, 0.88, 0.95), 0.6)
    for x in (1, -1): box("wl", (5, 0.3, 9), (x * 4.25, 4, 3), WL); box("cu", (0.75, 0.14, 4.6), (x * 1.95, 3.7, 3.0), mat("curt", (0.55, 0.3, 0.55), 0.95), bevel=0.05)
    box("wb", (3.6, 0.3, 1.5), (0, 4, 0.55), WL); box("wt", (3.6, 0.3, 4), (0, 4, 7.1), WL); box("sl", (3.9, 0.6, 0.16), (0, 3.8, 1.36), F, bevel=0.03)
    for x in (-1.72, 1.72): box("wf", (0.14, 0.2, 3.9), (x, 3.9, 3.2), F)
    for z in (1.4, 5.1): box("wf", (3.5, 0.2, 0.14), (0, 3.9, z), F)
    Q = mat("duvet", (0.25, 0.4, 0.85), 0.95); box("bed", (3.4, 6, 0.5), (0, 0.2, 0.2), Q, bevel=0.2)
    for x in (-0.42, 0.42): sphere("ft", (0.36, 0.5, 0.42), (x, 1.4, 0.6), Q)
    sphere("lg", (0.85, 2.2, 0.42), (0, -0.6, 0.4), Q)
    for i in range(12): r = random.Random(i); sphere("dot", (0.13, 0.13, 0.03), (r.uniform(-1.5, 1.5), r.uniform(-1.5, 2.4), 0.46), F, seg=10)
    BR = mat("teddy", (0.62, 0.38, 0.18), 0.95); sphere("tb", (0.36, 0.3, 0.38), (1.15, 2.35, 0.8), BR); sphere("th", (0.3, 0.28, 0.28), (1.15, 2.3, 1.35), BR)
    for x in (-0.2, 0.2): sphere("te", (0.1, 0.06, 0.1), (1.15 + x, 2.3, 1.6), BR, seg=12)
    e, d, l = moonface((0.05, 10, 1.2), 1.4); lamp("AREA", (0, 5.2, 4.2), 330, (0.8, 0.88, 1.0), (0, 0.5, 0.4), 2.4); lamp("AREA", (0.4, 5.4, 4.6), 260, (1.0, 0.93, 0.88), (0.1, 10, 3.6), 1.6); lamp("AREA", (0, -4, 5), 45, (0.7, 0.75, 1.0), (0, 2, 1), 4)
    def up(t):
        sitmoon(d, l, t); d.sh["R"].rotation_euler = (0, 2.35 + 0.35 * math.sin(t * 9) * ramp(t, 0.2, 0.4), 0); d.face("happy", t); cam((0, -4.6 + 0.35 * smooth(t / D), 2.05), (0, 4, 2.95), 33, 7, (0, 8, 3))
    return dict(up=up)


def s57():
    grad([(0.0, (0.05, 0.07, 0.25)), (1.0, (0.02, 0.03, 0.14))], 1.6, 40, 120, 100, 0); BG.inputs[0].default_value = (0.05, 0.07, 0.2, 1); BG.inputs[1].default_value = 1.0; stars(110, (28, 36), 16, (-22, 22)); P0 = empty("planet"); sphere("pl", (2.0,) * 3, (0, 0, 0), mat("plg", (0.22, 0.5, 0.2), 0.95), P0, seg=40); r = random.Random(3)
    for i in range(9):
        q = empty("pt", (0, 0, 0), P0); q.rotation_euler = (0, i * math.tau / 9 + 0.2, 0)
        if i % 3 == 0: box("hb", (0.55, 0.5, 0.36), (0, 0, 2.12), mat("clay", (0.72, 0.55, 0.36), 0.95), q); cyl("hr", 0.52, 0.34, (0, 0, 2.46), STRAW, q, r2=0.12, seg=12); box("hd", (0.2, 0.02, 0.24), (0, -0.26, 2.1), mat("dg", (1.0, 0.75, 0.35), 1, emit=2), q)
        else: k = pine((0, 0, 1.92), 0.24, False); k.parent = q
    e, h, R = sunface((0, 0, 0), 1.0, 1.7, (1.95, 2.9)); m, d, l = moonface((0, 0, 0), 0.95); Lp = lamp("POINT", (0, 0, 0), 420, (1.0, 0.8, 0.5), size=1.0); Lm = lamp("POINT", (0, 0, 0), 130, (0.6, 0.72, 1.0), size=1.0); lamp("AREA", (0, -14, 2), 420, (0.95, 0.92, 1.0), (0, 0, 0), 5)
    def up(t):
        a = math.radians(lerp(118, 40, t / D)); c, s_ = math.cos(a), math.sin(a); e.location = (4.0 * c * 0.62, 0, 5.7 * s_ - 1.1); m.location = (-4.0 * c * 0.62, 0, -5.9 * s_ - 1.3); Lp.location = (2.9 * c, -1.9, 3.1 * s_); Lm.location = (-2.9 * c, -1.9, -3.1 * s_); P0.rotation_euler = (0, t * 0.35, 0); R.rotation_euler = (0, t * 0.6, 0)
        h.pose(armL=(0, -0.9 + 0.5 * math.sin(t * 9), 0), armR=(0, 0.2, 0), head=(0.35, 0, 0)); h.face("neutral" if t < 0.6 else "sad", t, (0.0, -0.9)); sitmoon(d, l, t); d.neck.rotation_euler = (-0.35, 0, 0); d.face("sad", t, (0.0, 0.9)); cam((0, -17.5, 0), (0, 0, 0), 30, 11)
    return dict(up=up)


def s58():
    grad([(0.0, (0.95, 0.5, 0.4)), (0.38, (0.95, 0.5, 0.42)), (0.47, (0.7, 0.35, 0.65)), (0.62, (0.25, 0.2, 0.6)), (0.8, (0.06, 0.07, 0.3))], 1.5); BG.inputs[0].default_value = (0.4, 0.3, 0.5, 1); BG.inputs[1].default_value = 0.8; stars(60, (45, 58), 24, (12, 40)); clouds(-0.05, (-10, 10), (-2, 12), 44, 6, mat("kcloudp", (0.85, 0.65, 0.85), 0.95, emit=0.12)); a, h = make_sister(), make_haru(); l = lantern_ko(a.sh["L"], (0, -0.1, -1.55), 60, 0.85, (0.95, 0.95, 1.0), 6.0)
    hs = empty("hs"); disc(1.15, (0, 0, 0), (1.0, 0.72, 0.16), 1.9, hs); R = rays(1.3, 2.3, 16, (1.0, 0.66, 0.12), 1.7, (0, 0.05, 0), 0.5, hs); ds = empty("ds"); disc(1.35, (0, 0, 0), (0.85, 0.9, 1.0), 1.0, ds); lamp("AREA", (3, -6, 3), 260, (1.0, 0.8, 0.5), (0, 0, 1.4), 2); lamp("AREA", (-4, -6, 3), 230, (0.7, 0.8, 1.0), (-1, 0, 1.4), 2)
    def up(t):
        k = t / D; x = lerp(3.2, 0.72, k ** 0.9); a.place((-x, 0, 0), 1.15); h.place((x, -0.1, 0), -1.15); stride(a, t, 1.15); stride(h, t + 0.3, 1.35); a.sh["R"].rotation_euler = (-1.25, 0, 0.1); hold_up(a, l, 0.8, "L", 0.0); h.sh["L"].rotation_euler = (-1.6, 0, 0.1); h.sh["R"].rotation_euler = (-1.6, 0, -0.1); a.face("happy", t, (0.6, -0.2)); h.face("joy" if t > 0.5 else "shock", t, (-0.6, 0.3)); hs.location = (x + 0.1, 0.9, 1.25); ds.location = (-x - 0.1, 0.9, 1.6); R.rotation_euler = (0, t * 0.7, 0); cam((0, lerp(-10.5, -7.4, smooth(k)), 1.7), (0, 0, 1.75), 34, 5)
    return dict(up=up)


def modern(i):
    T_ = ((0.95, 0.25, 0.3), (0.15, 0.6, 0.65), (0.98, 0.75, 0.15), (0.45, 0.3, 0.85), (0.95, 0.95, 0.97))[i % 5]; H_ = (hair_messy, hair_girl, hair_dad, hair_mom, hair_messy)[i % 5]; c = Char("M" + str(i), T_, ((0.12, 0.15, 0.35), (0.2, 0.2, 0.22), (0.35, 0.28, 0.2))[i % 3], (0.98, 0.7, 1.05, 0.95, 0.75)[i % 5], H_, ((0.05, 0.03, 0.02), (0.35, 0.16, 0.05), (0.02, 0.02, 0.02), (0.6, 0.35, 0.12))[i % 4])
    reskin(c, (KSKIN, mat("sk2", (0.45, 0.25, 0.14), 0.5), mat("sk3", (0.75, 0.48, 0.3), 0.5))[i % 3]); style2(mega(c), lash=i % 5 in (1, 3)); box("gf", (0.86, 0.06, 0.3), (0, -0.5, 0.05), mat("gfrm", (0.95, 0.95, 0.95), 0.7), c.head, bevel=0.03)
    for x in (0.21, -0.21): box("gl", (0.3, 0.03, 0.2), (x, -0.535, 0.05), mat("glns", (0.02, 0.02, 0.03), 0.1), c.head, bevel=0.02)
    return c


def eclipse(loc, r=1.7, s=1.0):
    e = empty("ecl", loc); e.scale = (s,) * 3; disc(r, (0, 0, 0), (0.004, 0.004, 0.012), 0.0, e, name="edark"); disc(r * 1.07, (0, 0.1, 0), (1.0, 0.9, 0.7), 5.0, e, name="ering"); R = rays(r * 1.05, r * 2.1, 26, (1.0, 0.75, 0.45), 1.0, (0, 0.25, 0), 0.5, e); R2 = rays(r * 1.05, r * 1.55, 19, (1.0, 0.9, 0.75), 1.6, (0, 0.2, 0), 0.6, e); return e, R, R2


def s59():
    grad([(0.0, (0.95, 0.45, 0.2)), (0.34, (0.95, 0.42, 0.2)), (0.43, (0.5, 0.24, 0.4)), (0.55, (0.12, 0.12, 0.36)), (0.8, (0.02, 0.03, 0.12))], 1.3, 60, 150, 130, 25); BG.inputs[0].default_value = (0.12, 0.12, 0.28, 1); BG.inputs[1].default_value = 1.0; stars(50, (50, 58), 22, (14, 38)); ground((0.12, 0.17, 0.12)); hills((0.05, 0.07, 0.14), y=34, h=(3, 6)); e, R, R2 = eclipse((0, 40, 17.0), 5.0); ps = [modern(i) for i in range(5)]
    for c, p, z in zip(ps, ((-1.35, 1.2, 0), (-0.15, 0.4, 0), (1.35, 1.3, 0), (-2.6, 2.8, 0), (2.6, 2.6, 0)), (1.95, -2.2, -1.95, 2.3, -2.3)): c.place(p, z)
    c, cu = cat((0.75, -0.7, 0), 0.62); c.rotation_euler = (0, 0, 2.5); hd = [o for o in c.children if o.name.startswith("ch")][0]; box("cg", (0.9, 0.06, 0.3), (0, -0.52, 0.06), mat("gfrm", (0.95, 0.95, 0.95), 0.7), hd, bevel=0.03); [box("cgl", (0.32, 0.03, 0.2), (x, -0.56, 0.06), mat("glns", (0.02, 0.02, 0.03), 0.1), hd, bevel=0.02) for x in (0.21, -0.21)]; lamp("AREA", (-3, -8, 5), 900, (0.95, 0.9, 1.0), (0, 1, 1.5), 4); lamp("AREA", (0, 12, 9), 700, (1.0, 0.8, 0.6), (0, 0, 1.5), 3)
    def up(t):
        for i, c_ in enumerate(ps): pose(c_, (0, 0, 0.1), (0, 0, -0.1), head=(-0.5 + 0.04 * math.sin(t * 2 + i), 0, 0)); c_.face("shock" if i % 2 else "grin", t); c_.sh["R" if i % 2 else "L"].rotation_euler = (-2.4 if i in (0, 4) else 0, 0, 0)
        cu(t, (-0.45, 0, 0)); R.rotation_euler = (0, t * 0.08, 0); R2.rotation_euler = (0, -t * 0.06, 0); cam((0, -7.6 + 0.3 * t, 1.9), (0, 8, 4.7), 28, 11)
    return dict(up=up)


def s60():
    grad([(0.0, (0.5, 0.25, 0.5)), (0.4, (0.4, 0.2, 0.45)), (0.56, (0.1, 0.1, 0.35)), (0.8, (0.02, 0.03, 0.14))], 1.5); BG.inputs[0].default_value = (0.2, 0.18, 0.35, 1); BG.inputs[1].default_value = 0.9; stars(120, (40, 58), 24, (-12, 34)); clouds(-0.05, (-9, 9), (-2, 9), 36, 6, mat("kcloudp", (0.85, 0.65, 0.85), 0.95, emit=0.12)); e, R, R2 = eclipse((0, 1.7, 1.75), 2.0); a, h = make_sister(), make_haru(); a.place((-0.4, 0.0, 0), 0.75); h.place((0.4, -0.28, 0), -0.95); l = lantern_ko(None, (-1.12, -0.95, 0.62), 45, 0.7, (0.95, 0.95, 1.0), 6.0); lamp("AREA", (1.5, -6, 3), 230, (1.0, 0.86, 0.7), (0, 0, 1.4), 2.5); lamp("AREA", (0, 1.4, 5), 160, GOLD, (0, -0.3, 1.5), 1.5); r = random.Random(6)
    sp = [(sphere("spk", (0.04,) * 3, (0, 0, 0), mat("spark", (1.0, 0.72, 0.15), 1, emit=2.2), seg=8), r.uniform(-2.2, 2.2), r.uniform(-0.9, 1.2), r.uniform(0, 4.5), r.uniform(0.15, 0.4)) for _ in range(30)]
    def up(t):
        q = ramp(t, 0.0, 0.35); rk = 0.03 * math.sin(t * 2.6); a.pose(armL=(-1.15, 0, -0.35 * q), armR=(-1.35, 0, 0.75 * q), head=(0.26 * q, 0.16 * q, 0.05), body_rot=(0, rk, 0)); h.pose(armL=(-1.45, 0, -0.55 * q), armR=(-1.25, 0, 0.3 * q), head=(-0.05, -0.2 * q, 0.1), body_rot=(0, rk, 0)); a.face("grin" if t > 0.25 else "happy", t); h.face("joy", t)
        for o, x, y, z, v in sp: o.location = (x, y, (z + v * t) % 4.5); o.scale = (0.045 * (0.5 + 0.5 * math.sin(t * 5 + z * 7)),) * 3
        R.rotation_euler = (0, t * 0.1, 0); R2.rotation_euler = (0, -t * 0.08, 0); l.location.z = 0.62 + 0.04 * math.sin(t * 2); cam((0, lerp(-7.6, -6.0, smooth(t / D)), 1.7), (0, 0, 1.72), 38, 5)
    return dict(up=up)


def build(s): return globals()[f"s{s}"]()


if __name__ == "__main__":
    run(build, DUR)
