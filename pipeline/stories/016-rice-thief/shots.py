"""Story 016 - THE RICE THIEF.  Our own telling of the old Korean legend of the two brothers of Yesan, by the little brother, who takes his brother for a burglar.
Rewatch details: the thief's big toe is out of his left shoe in 0-2, long before the toe print (24); one shadow in Bo's window in 0, 30, 44 and 45, five in 55;
Bo wears the orange coat in 56-57 before he notices; the last shot is the first shot with the brothers swapped (coat and new shoes instead of rice).
Mirrors: 0/61, 5/53, 15/19/56, 22/60, 45/55."""
import json, os, sys
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.join(HERE, "..", ".."))
from rice import *  # noqa: F401,F403

P = json.load(open(os.path.join(HERE, "plan.json"))); SC.view_settings.exposure = -0.8
DUR = P["dur"]; D = DUR[SHOT]; T0 = P["starts"][SHOT]


def say(who, t): i = int(round((T0 + t) * FPS)); return P["env"][who][i] if 0 <= i < len(P["env"][who]) else 0.0
def at(line, word=0): return P["line"][line] + P["words"][line][word][0] - T0
def pose(c, armL=(0, 0, 0.08), armR=(0, 0, -0.08), **k): c.pose(armL=armL, armR=armR, **k)
def bump(t, a, b): return math.sin(PI * min(max((t - a) / (b - a), 0), 1))
def W(o, p): bpy.context.view_layer.update(); return o.matrix_world @ V3(p)
def br(t, a=0.012): return a * math.sin(t * 2.2)
def notears(c): [setattr(q, "hide_render", True) for q in c.tears]
def fill(loc=(-1.4, -3, 2.4), e=40, col=(1.0, 0.86, 0.72), to=(0, 0, 1.7), s=0.9): return lamp("AREA", loc, e, col, to, s)
def eat(a, t): a.rotation_euler = (0, 0.55 + 0.5 * math.sin(t * 4.2), 0)
def creep(c, t, sp=1.0, armL=(-1.1, 0, 0.1), armR=(-1.1, 0, -0.1), head=(0, 0, 0), lean=0.2):
    """Tiptoe: high knees, long pauses."""
    a = t * 5.2 * sp; s = math.sin(a); c.pose(armL=armL, armR=armR, legL=(-0.95 * max(0, s), 0, 0), legR=(-0.95 * max(0, -s), 0, 0), head=head, body_z=0.05 * abs(math.cos(a)), body_rot=(lean, 0, 0))
def runn(c, t, sp=1.6, armL=None, armR=None, head=(0, 0, 0), lean=0.28):
    s = math.sin(t * 9 * sp); c.pose(armL=armL or (s * 1.0, 0, 0.08), armR=armR or (-s * 1.0, 0, -0.08), legL=(-s * 0.95, 0, 0), legR=(s * 0.95, 0, 0), head=head, body_z=0.1 * abs(math.cos(t * 9 * sp)), body_rot=(lean, 0, 0))
def thief(n=0, s=1.1): g = make_gil(s); p = backpack(g, n) if n else []; shade(g); return g, p


# ---------------- 1. the worst thief in Korea ----------------
def s0():
    f = outside("night", moon=(4.6, 15.5), key=520); h, w, S = khouse((1.95, 2.6, 0), 0.92); a = bowl_arm(S[0]); g, _ = thief(); box("wl", (9, 0.5, 1.3), (-4.6, 0.2, 0.65), mat("clay", (0.72, 0.55, 0.36), 0.95), bevel=0.05); box("wls", (9.1, 0.8, 0.24), (-4.6, 0.2, 1.38), SNOW, bevel=0.1); F = puffs(9, (0.9, 0.94, 1.0), 4, "snp"); tl = 0.42; lamp("AREA", (-0.4, 1.2, 1.9), 40, (1.0, 0.66, 0.34), (-0.4, -3, 0.4), 1.2)
    def up(t):
        f(t); eat(a, t); k = min(1, max(0, t / tl)); q = max(0, t - tl - 0.22)
        if t < tl + 0.22: g.place((lerp(-1.35, -0.85, k), lerp(0.1, -0.8, k), lerp(1.5, 0, k) + 0.75 * math.sin(PI * k) if k < 1 else 0), 0.75); d = bump(t, tl, tl + 0.24); g.pose(armL=(-2.6 + 1.6 * k, 0, 0.7), armR=(-2.6 + 1.6 * k, 0, -0.7), legL=(-0.9 * (1 - k), 0, 0), legR=(0.5 * (1 - k), 0, 0), body_z=-0.2 * d, body_rot=(0.15 + 0.3 * d, 0, 0))
        else: g.place((-0.85 + 0.5 * q, -0.8 - 0.1 * q, 0), 1.2); creep(g, q, 1.9, head=(0, 0, -0.95))
        g.face("stare", t, (-0.4, 0)); F((-0.75, -0.9, 0.05), (t - tl) / 0.6, 0.55); cam((0.0, -8.7 + 0.25 * t, 1.95), (0.05, 0, 1.75), 38, 9, (0, 0, 1.4)); kick(t, tl, 0.05)
    return dict(up=up)


def s1():
    store("bo", "night", 260, 190, door=1.15); g, p = thief(1); pile(3, (-1.35, 1.5, 0), 0.72); ja = empty("jar", (0.45, 0.35, 0)); J = mat("onggi", (0.24, 0.1, 0.05), 0.25); sphere("jr", (0.4, 0.4, 0.5), (0, 0, 0.47), J, ja); cyl("jr2", 0.3, 0.1, (0, 0, 0.95), J, ja, r2=0.2)
    def up(t):
        k = ramp(t, 0, 0.3); h = 0.28; g.place((lerp(1.15, 0.95, k), lerp(1.7, 0.75, k), 0), -0.1); creep(g, t, 1.6, head=(0, 0, 0.5 * ramp(t, h, h + 0.1)), lean=0.25); g.face("stare", t, (-0.6 * (t > h), -0.4)); ja.rotation_euler = (0, -0.42 * bump(t, h, h + 0.9) * (1 + 0.2 * math.sin(t * 20)), 0) if t > h else (0, 0, 0); cam((0.1, -6.5 + 0.2 * t, 1.9), (0.25, 0, 1.65), 37, 7, (0.6, 0.5, 1.5)); kick(t, h, 0.05)
    return dict(up=up)


def s2():
    store("bo", "night", 280, 210, door=1.4); pile(3, (-1.0, 1.35, 0), 0.8); q = sack((0, 0, 0), 0.9); g, _ = thief(); fill((0.3, -2.8, 2.3), 26, (0.7, 0.8, 1.0), (0, 0.2, 0.6)); tp = at(1, 6) - 0.05; F = puffs(6, (0.8, 0.7, 0.55), 5, "dst")
    def up(t):
        k = ramp(t, 0.0, tp); g.place((0.75, 0.35, 0), -0.5); d = 1 if t < tp + 0.1 else 0; pt = max(0, t - tp - 0.18); pose(g, armL=(-1.25 + 0.55 * k, 0, -0.25), armR=(-1.25 + 0.55 * k, 0, 0.25), body_rot=(0.5 * k * (1 - 0.6 * ramp(t, tp + 0.1, tp + 0.3)), 0, 0), head=(0.1, 0, 0)); g.face("happy", 0.5, (-0.4, -0.7))
        if t > tp + 0.15: g.sh["R"].rotation_euler = (-1.0 - 0.22 * abs(math.sin(pt * 11)), 0, 0.15)
        q.location = (0.12, -0.55, 0.75 * (1 - k) if t < tp else 0); q.scale = (0.9, 0.9, 0.9 * (1 - 0.1 * bump(t, tp, tp + 0.16) - 0.05 * abs(math.sin(pt * 11)) * (pt > 0))); F((0.12, -0.1, 0.05), (t - tp) / 0.5, 0.3); cam((0.1, -6.1 + 0.2 * t, 1.75), (0.25, 0, 1.45), 37, 7, (0.2, -0.5, 0.9))
    return dict(up=up)


# ---------------- 2. ten bags each ----------------
def field():
    sky_day(); BG.inputs[0].default_value = (0.36, 0.7, 1.0, 1); BG.inputs[1].default_value = 1.1; ridge(5.0, 2.6, 34, (0.75, 0.5, 0.2), 3); ground((0.83, 0.58, 0.16)); r = random.Random(3); Y = mat("stub", (0.95, 0.74, 0.25), 0.95)
    for x, y, s in ((-3.6, 5, 1.0), (3.9, 4.5, 1.1), (-6.4, 10, 1.3), (6.8, 11, 1.4), (0.4, 13, 1.3)): cyl("sto", 0.95 * s, 1.7 * s, (x, y, 0.85 * s), Y, r2=0.22 * s, seg=14); cyl("sto2", 0.42 * s, 0.12 * s, (x, y, 1.3 * s), STRAW, seg=14); cyl("sto3", 0.2 * s, 0.5 * s, (x, y, 1.85 * s), Y, r2=0.5 * s, seg=12)
    for i in range(70): x = r.uniform(-5, 5); y = r.uniform(-3, 7); [cyl("stb", 0.02, 0.3, (x + 0.07 * k, y, 0.12), Y, r2=0.01, seg=5, rot=(0, 0.25 * k, 0)) for k in (-1, 0, 1)]


def s3():
    field(); b, g = make_bo(), make_gil(); g.coat(False); fill((-2, -5, 3.4), 90, (1, 0.93, 0.82), (0, 0, 1.6), 2); tg = at(2, 6)
    def up(t):
        k = ramp(t, tg - 0.3, tg + 0.05); g.place((0.62, 0.1, 0), -0.12); b.place((-0.6, 0, 0), 0.12); pose(b, armL=(-0.15, 0, 1.5), armR=(0, 0, -0.35 - 0.1 * math.sin(t * 9)), head=(-0.05, 0, 0.35 * k), body_z=0.04 * abs(math.sin(t * 6))); pose(g, armR=(0.2, 0, -1.15), armL=(-2.7 * k, 0, 0.35 * k + 0.08), head=(0, 0, -0.1), body_z=0.03 * abs(math.sin(t * 6 + 1))); b.face("grin", 0.5); g.face("happy" if t < tg else "grin", 0.5); cam((0, -7.0 + 0.3 * t, 1.75), (0.05, 0, 1.68), 38, 9, (0, 0, 1.6))
    return dict(up=up)


def s4():
    """One for you, one for me: sacks fly to both sides."""
    field(); b, g = make_bo(), make_gil(); g.coat(False); fill((-2, -5, 3.4), 90, (1, 0.93, 0.82), (0, 0, 1.2), 2); K = [sack((0, 0, 0), 0.62) for _ in range(6)]
    def up(t):
        g.place((1.35, 0.35, 0), -0.7); b.place((-1.3, 0.25, 0), 0.7); s = math.sin(t * 15); pose(b, armL=(-1.2 - 0.4 * s, 0, 0), armR=(-1.2 - 0.4 * s, 0, 0)); pose(g, armL=(-1.2 + 0.4 * s, 0, 0), armR=(-1.2 + 0.4 * s, 0, 0)); b.face("happy", 0.5, (0.4, -0.4)); g.face("happy", 0.5, (-0.4, -0.4))
        for i, q in enumerate(K): sg = (-1) ** i; u = min(1, max(0, (t - 0.17 * i) / 0.32)); q.location = (sg * lerp(0, 1.15, u), lerp(-0.35, -0.75, u), 0.62 * (i // 2) * (u >= 1) + (0.3 + 1.6 * math.sin(PI * u) + 0.62 * (i // 2) * u) * (u < 1)); q.rotation_euler = (0, sg * 3.1416 * 2 * u, 0); show(q, u > 0)
        cam((0, -8.3, 1.95), (0, 0, 1.45), 38, 9, (0, -0.3, 1.2))
    return dict(up=up)


def tens(kind="day", who="bo"):
    store(who, kind, 300, 170); return pile(10, (-1.55, 1.3, 0), 0.6) + pile(10, (1.55, 1.3, 0), 0.6)


def s5():
    field(); fill((-2, -5, 3.4), 90, (1, 0.93, 0.82), (0, 0, 1.2), 2); b, g = make_bo(), make_gil(); g.coat(False); pile(10, (-1.18, 0.5, 0), 0.5); pile(10, (1.18, 0.5, 0), 0.5); N = [pop_num("10", (1.0, 0.8, 0.05), 0.62) for _ in "ab"]; tn = at(2, 11)
    def up(t):
        b.place((-1.15, 1.6, 0.5), 0.15); g.place((1.15, 1.6, 0.3), -0.15); k = ramp(t, tn - 0.05, tn + 0.15); pose(b, armL=(-2.8 * k, 0, 0.4), armR=(-2.8 * k, 0, -0.4)); pose(g, armL=(-2.8 * k, 0, 0.4), armR=(-2.8 * k, 0, -0.4)); b.face("joy", 0.5); g.face("grin", 0.5); notears(b)
        for n, x in zip(N, (-1.18, 1.18)): n.location = (x, -0.5, 0.85); n.scale = (max(0.01, k) * (1 + 0.5 * bump(t, tn, tn + 0.25)),) * 3
        cam((0, -8.2 + 0.2 * t, 2.0), (0, 0, 1.62), 38, 11, (0, 0.5, 1.4)); kick(t, tn, 0.03)
    return dict(up=up)


def pop_num(txt, col, size=0.62, parent=None): e = empty("pn", (0, 0, 0), parent); text_obj("pnb", txt, size, (0, 0.05, 0), mat("pnk", (0.05, 0.03, 0.08), 0.8), extrude=0.02, parent=e).data.offset = 0.045; text_obj("pnt", txt, size, (0, -0.02, 0), mat("pn" + str(col), col, 0.5, emit=1.1), extrude=0.02, parent=e); return e


# ---------------- 3. he's fine ----------------
def s6():
    store("gil", "night", 330, 260); g = make_gil(); b = make_baby(g.body, (0, -0.72, 1.32), 0.52); fill(); L = [box("wa", (0.05, 0.02, 0.22), (0, 0, 0), mat("wav", (1, 1, 1), 1, emit=1.0), None, bevel=0.01) for _ in range(5)]
    def up(t):
        g.place((0, 0, 0), 0.06 * math.sin(t * 9)); pose(g, armL=(-1.05, 0, -0.5), armR=(-1.05, 0, 0.5), head=(0.05, 0.1 * math.sin(t * 4.5), 0)); g.face("deadpan", 0.5, (0, -0.2)); b.face("scream", t); b.neck.rotation_euler = (-0.25, 0.12 * math.sin(t * 23), 0); s = 0.8 + 0.4 * abs(math.sin(t * 13))
        for i, o in enumerate(L): a = -1.1 + 0.55 * i; r = 0.62 + 0.18 * ((t * 3 + i * 0.3) % 1); o.location = (r * math.sin(a), -1.4, 1.72 + r * math.cos(a)); o.rotation_euler = (0, a, 0); o.scale = (1, 1, s)
        cam((0, -5.0 + 0.2 * t, 1.95), (0, 0, 1.78), 38, 6, (0, -0.6, 1.8))
    return dict(up=up)


def s7():
    """The toe."""
    f = outside("day", key=520, pines=False); g = make_gil(); lamp("AREA", (-1.0, -3.0, 1.2), 30, (1, 0.95, 0.9), (0.3, 0, 0.2), 0.8); fl = box("flk", (0.05, 0.05, 0.02), (0, 0, 0), WHITE_E, None, bevel=0.01); fl.scale = (1.6, 1.6, 1.6); tl = at(3, 8)
    def up(t):
        f(t); g.place((0, 0, 0), 0.12); pose(g); w = 0.35 * math.sin(max(0, t - tl) * 26) * math.exp(-max(0, t - tl) * 2.5) if t > tl else 0; g.toe.rotation_euler = (-abs(w), 0.6 * w, 0); g.toe.scale = (1 + 0.15 * (t > tl),) * 3; p = W(g.toe, (0, -0.1, 0.12)); fl.location = (p[0], p[1], p[2] + max(0, tl - t) * 1.6); fl.rotation_euler = (t, t * 2, 0); cam((0.55, -1.9 + 0.1 * t, 1.0), (0.3, 0, 0.27), 38, 6, (0.3, -0.4, 0.2)); kick(t, tl, 0.012)
    return dict(up=up)


def s8():
    f = outside("day", key=520); g = make_gil(); H = [sphere("snh", (0.3, 0.26, 0.12), (0.02, -0.1, 0.66), SNOW, g.head, seg=16), sphere("snh", (0.24, 0.24, 0.1), (0.55, 0, 2.16), SNOW, g.body, seg=14), sphere("snh", (0.24, 0.24, 0.1), (-0.55, 0, 2.16), SNOW, g.body, seg=14)]; fill((-1.4, -3.4, 2.6), 40)
    def up(t): f(t, 2.4); x = 0.016 * math.sin(t * 70); g.place((x, 0, 0), 0.0); pose(g, armL=(-0.75, 0, -0.62), armR=(-0.75, 0, 0.62), head=(0, 0.05 + x, 0)); g.face("grin" if t > at(4, 1) + 0.45 else "happy", 0.5, (0, 0)); g.brows and [setattr(b, "rotation_euler", (0, s * 0.35, 0)) for b, s in zip(g.brows, (1, -1))]; talk_mouth(g, 1.3 * say("G", t)); cam((0, -4.2 + 0.2 * t, 2.1), (0, 0, 2.03), 38, 5.6, (0, -0.4, 2.1))
    return dict(up=up)


def s9():
    f = outside("day", key=520); g, b = make_gil(), make_bo(); F = puffs(10, (0.92, 0.95, 1.0), 4, "snp"); ts = 0.5; fill((-1.4, -4.4, 2.4), 60, to=(-0.4, -1, 1.6))
    def up(t):
        f(t); k = ramp(t, ts, ts + 0.32); x = lerp(0.55, 1.1, min(1, t / ts)); g.place((x + 0.3 * k, 2.4, 0.55 * bump(t, ts, ts + 0.36) + 0.25 * k), 1.5); stride(g, t, 1.2)
        if t > ts: g.body.rotation_euler = (-1.45 * k, 0, 0); g.hip["L"].rotation_euler = (-1.6 * k, 0, 0); g.hip["R"].rotation_euler = (-1.1 * k, 0, 0); g.sh["L"].rotation_euler = (-2.6 * k, 0, 0.5); g.sh["R"].rotation_euler = (-2.6 * k, 0, -0.5)
        g.face("happy" if t < ts else "shock", 0.5); F((1.3, 2.4, 0.05), (t - ts - 0.3) / 0.5, 0.55); b.place((-0.85, -1.2, 0), 0.08); pose(b, body_z=br(t)); b.face("deadpan", 0.5, (0.0, 0)); cam((0, -7.4, 1.85), (0.1, 0, 1.55), 38, 9, (-0.4, -1.2, 1.6)); kick(t, ts + 0.32, 0.05)
    return dict(up=up)


def s10():
    f = outside("day", key=520); g, b = make_gil(), make_bo(); q = sack((0, -0.85, 0.82), 0.72, b.body, False, 0); fill((-1.4, -4.4, 2.6), 60, to=(0, 0, 1.6)); tr = at(5, 7)
    def up(t):
        f(t); k = ramp(t, tr - 0.1, tr + 0.2); b.place((-0.85, 0, 0), lerp(1.05, 1.05, k)); pose(b, armL=(-1.2, 0, -0.18), armR=(-1.2, 0, 0.18), head=(-0.22, 0, -0.1), body_z=br(t)); b.face("happy" if t < tr + 0.1 else "sad", 0.5, (0.5, 0.4)); g.place((0.82, 0.05, 0), lerp(-1.0, 0.75, k)); pose(g, armL=(0.2 - 0.95 * k, 0, 0.3 - 0.85 * k), armR=(-1.35 * bump(t, tr - 0.35, tr + 0.45) - 0.6 * k, 0, -0.2 + 0.75 * k), head=(-0.16 * k, 0, 0)); g.face("neutral" if t < tr else "deadpan", 0.5, (0.2, 0.3)); cam((0, -7.7 + 0.2 * t, 1.9), (0, 0, 1.6), 38, 8, (0, 0, 1.6))
    return dict(up=up)


# ---------------- 4. the polite thing ----------------
def barn_front(door=True):
    WD = mat("bfw", (0.34, 0.19, 0.11), 0.9); WD2 = mat("bfw2", (0.25, 0.135, 0.08), 0.9)
    for i in range(17):
        x = -4.4 + 0.55 * i
        if abs(x) > 0.95: box("bfp", (0.52, 0.2, 4.2), (x, 1.2, 2.1), (WD, WD2)[i % 2], bevel=0.02)
    box("bfl", (1.9, 0.2, 1.2), (0, 1.14, 3.7), WD2); [box("bfj", (0.2, 0.34, 3.2), (x, 1.12, 1.6), WOOD, bevel=0.03) for x in (-1.0, 1.0)]; box("bfj", (2.3, 0.34, 0.22), (0, 1.12, 3.2), WOOD, bevel=0.03); o = box("bfr", (11, 3.0, 0.5), (0, 0.9, 4.55), STRAW, bevel=0.15); o.rotation_euler = (0.3, 0, 0); o = box("bfr", (11.2, 3.0, 0.32), (0, 0.85, 4.88), SNOW, bevel=0.13); o.rotation_euler = (0.3, 0, 0)
    d = empty("bfd", (0, 1.02, 0)); [box("bfx", (0.46, 0.1, 3.1), (-0.72 + 0.48 * i, 0, 1.55), (WD, WD2)[(i + 1) % 2], d, bevel=0.02) for i in range(4)]; [box("bfy", (1.9, 0.06, 0.16), (0, -0.07, z), WOOD, d, bevel=0.02) for z in (0.6, 2.5)]; ring("bfk", 0.14, (0.55, -0.12, 1.55), BRASS, d, 0.03); return d


def s11():
    f = outside("night", key=600); d = barn_front(); b = make_bo(); q = sack((0, 0.62, 1.0), 0.86, b.body, False, PI); fill((-1.4, -4.4, 2.6), 60, (0.8, 0.87, 1.0), to=(0, 0, 1.4)); tp = at(6, 4)
    def up(t): f(t); k = bump(t, tp - 0.3, tp + 0.75); b.place((0, -0.55, 0), 0.0 if t < tp + 0.6 else 0); b.mask(True); pose(b, armL=(-0.45, 0, -0.55), armR=(-0.45, 0, 0.55), body_rot=(0.75 * k, 0, 0), head=(-0.3 * k, 0, 0)); b.face("happy", 0.5, (0, 0)) if t < tp + 0.5 else b.face("evil", t); cam((0, -6.8 + 0.25 * t, 1.75), (0, 0, 1.6), 38, 8, (0, -0.6, 1.4))
    return dict(up=up)


def s12():
    """The door does not survive it."""
    store("gil", "night", 300, 200, door=0.0); box("bk", (1.9, 0.2, 0.2), (0, 2.6, 3.2), WOOD); d = empty("dr", (0, 2.35, 0)); WD = mat("bfw", (0.34, 0.19, 0.11), 0.9); WD2 = mat("bfw2", (0.25, 0.135, 0.08), 0.9); [box("bfx", (0.46, 0.1, 3.1), (-0.72 + 0.48 * i, 0, 1.55), (WD, WD2)[i % 2], d, bevel=0.02) for i in range(4)]; [box("bfy", (1.9, 0.06, 0.16), (0, -0.07, z), WOOD, d, bevel=0.02) for z in (0.6, 2.5)]; b = make_bo(); sack((0, 0.62, 1.0), 0.86, b.body, False, PI); b.mask(True); pile(3, (-2.3, 1.5, 0), 0.7); F = puffs(14, (0.75, 0.62, 0.45), 6, "dst"); tb = at(6, 7); lamp("AREA", (0, 0.6, 3.6), 60, (0.75, 0.85, 1.0), (0, 2.6, 1.2), 0.8)
    def up(t): k = min(1, max(0, (t - tb) / 0.2)) ** 2; d.rotation_euler = (1.5 * k, 0, 0); q = ramp(t, tb, tb + 0.12); b.place((0, 2.75, 0.02), 0); pose(b, armL=(-1.45 * q, 0, 0.12), armR=(-1.45 * q, 0, -0.12)); b.face("stare", t, (0, -0.7 if t > tb + 0.35 else 0)); F((0, 0.3, 0.1), (t - tb - 0.2) / 0.7, 0.75); cam((0, -4.6 + 0.2 * t, 1.75), (0, 1.5, 1.55), 37, 9, (0, 2.0, 1.5)); kick(t, tb + 0.2, 0.09)
    return dict(up=up)


def s13():
    store("gil", "night", 300, 200); pile(6, (-0.95, 1.4, 0), 0.75); b = make_bo(); b.mask(True); q = sack((0, 0, 0), 0.8); tp = at(7, 3)
    def up(t): k = ramp(t, 0, tp); b.place((0.6, 0.35, 0), -0.55); pose(b, armL=(-1.2 + 0.5 * k, 0, -0.2), armR=(-1.2 + 0.5 * k, 0, 0.2), body_rot=(0.45 * k, 0, 0), head=(0.0, 0, 0.55 * ramp(t, tp + 0.1, tp + 0.25))); b.face("happy", 0.5, (0.3, -0.2)); q.location = (0.08, -0.45, 0.65 * (1 - k)); cam((0.05, -4.9 + 0.2 * t, 1.6), (0.05, 0, 1.2), 37, 7, (0.2, -0.2, 0.9)); kick(t, tp, 0.03)
    return dict(up=up)


def s14():
    f = outside("night", key=620, pines=True); b = make_bo(); b.mask(True); khouse((2.4, 6.0, 0), 0.9, ("gil",)); F = puffs(9, (0.9, 0.94, 1.0), 4, "snp"); fill((0, -5, 2.6), 60, (0.8, 0.87, 1.0), (0, 0, 1.4))
    def up(t): f(t); x = lerp(1.5, -1.6, t / D); b.place((x, 0, 0), -1.25); runn(b, t, 1.9, armL=(-1.9, 0, 1.0 + 0.3 * math.sin(t * 30)), armR=(-1.9, 0, -1.0 - 0.3 * math.sin(t * 30)), head=(0, 0, 0.8)); b.face("grin", 0.5); F((x + 0.8, 0, 0.05), (t * 2.2) % 1.0, 0.5); cam((0, -6.4, 1.55), (-0.05, 0, 1.45), 37, 9, (0, 0, 1.3))
    return dict(up=up)


# ---------------- 5. ten ----------------
def count(messy=0, n=10):
    store("bo", "day", 290, 150); p = pile(n, (0.35, 1.35, 0), 0.72); b = make_bo(); fill((-1.6, -3.4, 2.6), 44, to=(-0.8, -0.3, 1.5)); N = pop_num("10", (1.0, 0.82, 0.05), 0.85); show(N, False); return p, b, N
def ccam(t, push=0.15): cam((-0.12, -7.4 + push * t, 1.95), (-0.08, 0.3, 1.6), 38, 9, (0, 0.4, 1.5))


def s15():
    p, b, N = count()
    def up(t): i = min(9, int(t / (at(8, 5) + 0.25) * 10)); q = p[i].location; b.place((-1.15, -0.5, 0), 0.0); a = math.atan2(q[0] + 1.15, 1.85); b.root.rotation_euler = (0, 0, 1.2); pose(b, armR=(0, 0, -0.1), armL=(-1.25 - 0.32 * q[2] - 0.12 * abs(math.sin(t * 17)), 0, -0.15), head=(-0.12 * q[2], 0, -0.35)); b.face("neutral", 0.5, (0.5, 0.1)); talk_mouth(b, 0.8 * abs(math.sin(t * 17))); [setattr(o, "scale", (0.72, 0.72, 0.72 * (1 + 0.1 * (k == i) * bump((t * 7) % 1, 0, 1)))) for k, o in enumerate(p)]; ccam(t)
    return dict(up=up)


def s16():
    p, b, N = count(); tn = at(8, 6)
    def up(t): b.place((-1.15, -0.5, 0), 1.2); pose(b, armL=(-0.35, 0, 0.1), head=(-0.1, 0, -0.5 * ramp(t, tn + 0.35, tn + 0.6))); b.face("neutral" if t < tn + 0.3 else "stare", t, (0.4, 0)); show(N, t >= tn); N.location = (0.4, -0.3, 2.05); N.scale = (1 + 0.6 * bump(t, tn, tn + 0.25),) * 3; ccam(t); kick(t, tn, 0.03)
    return dict(up=up)


def s17():
    store("bo", "day", 290, 150); b = make_bo(); fill((-1.4, -3, 2.2), 44)
    def up(t): k = ramp(t, 0.1, 0.4); b.place((0, 0, 0), 0); pose(b, head=(0, 0.28 * k, 0)); b.face("stare", t, (0, 0)); t > 0 and talk_mouth(b, 1.2 * say("N", t)); cam((0, -3.0 + 0.65 * ramp(t, 0.0, D), 1.85), (0, 0, 1.96), 38, 5.6, (0, -0.4, 1.96))
    return dict(up=up)


def s18():
    store("gil", "night", 300, 200); pile(6, (-0.95, 1.4, 0), 0.75); b = make_bo(); b.mask(True); Q = [sack((0, 0, 0), 0.76) for _ in "ab"]
    def up(t): b.place((0.55, 0.45, 0), -0.4); s = min(1, t / 0.3), min(1, max(0, (t - 0.32) / 0.3)); a = -0.7 - 0.9 * abs(math.cos(t * PI / 0.31)); pose(b, armL=(a, 0, -0.2), armR=(a, 0, 0.2), body_rot=(0.3, 0, 0)); b.face("happy", 0.5, (-0.2, -0.6)); [setattr(q, "location", (-0.3 + 0.8 * i, -0.6, 1.3 * (1 - s[i] ** 2))) for i, q in enumerate(Q)]; cam((0.05, -4.9, 1.6), (0.05, 0, 1.2), 37, 7, (0.2, -0.4, 0.9)); kick(t, 0.3, 0.03); kick(t, 0.62, 0.03)
    return dict(up=up)


def s19():
    p, b, N = count(); tn = at(10, 8)
    def up(t): i = min(9, int(max(0, t - 0.1) / 1.0 * 10)); q = p[i].location; k = ramp(t, tn - 0.75, tn - 0.45); b.place((-1.15, -0.5, 0), lerp(1.2, 0.25, k)); pose(b, armL=((-1.25 - 0.32 * q[2] - 0.12 * abs(math.sin(t * 25))) * (1 - k), 0, -0.15 * (1 - k)), head=(-0.12 * q[2] * (1 - k), 0, -0.35 * (1 - k))); b.face("neutral" if t < tn - 0.7 else ("stare" if t < tn + 0.3 else "deadpan"), t, (0, 0)); show(N, t >= tn); N.location = (0.4, -0.3, 2.05); N.scale = (1 + 0.6 * bump(t, tn, tn + 0.25),) * 3; ccam(t); kick(t, tn, 0.03)
    return dict(up=up)


def s20():
    store("bo", "day", 290, 150); b = make_bo(); fill(); N = [pop_num(x, c, 0.42) for x, c in (("7", (1, 1, 1)), ("10?", (1.0, 0.82, 0.05)), ("3", (1, 1, 1)))]
    def up(t):
        b.place((0, 0, 0), 0); a = math.sin(t * 13); pose(b, armL=(-1.5 - 0.15 * a, 0, -0.3), armR=(-1.5 + 0.15 * a, 0, 0.3), head=(0.14, 0.1 * a, 0)); b.face("shock", 0.5, (0.3 * a, -0.6))
        for i, n in enumerate(N): q = t * 2.4 + i * 2.09; n.location = (0.85 * math.cos(q), 0.1 + 0.6 * math.sin(q), 2.62 + 0.08 * math.sin(q * 2)); n.scale = (0.8 + 0.2 * -math.sin(q),) * 3
        cam((0, -4.2 + 0.2 * t, 1.95), (0, 0, 1.85), 38, 6, (0, -0.3, 1.9))
    return dict(up=up)


def heart():
    e = empty("hrt", (0, 0, 0)); M = mat("hrtm", (1.0, 0.12, 0.28), 0.6, emit=0.6); [sphere("hr", (0.075, 0.03, 0.075), (0.052 * x, 0, 0.05), M, e, seg=14) for x in (1, -1)]; o = box("hr", (0.145, 0.055, 0.145), (0, 0, -0.005), M, e, bevel=0.015); o.rotation_euler = (0, PI / 4, 0); return e


def s21():
    """Mum, dad and the little one."""
    store("bo", "day", 270, 190); A, B = sack((-0.72, 0, 0), 1.15, None, True, 0.18), sack((0.72, 0.05, 0), 1.05, None, True, -0.18); C = sack((0, -0.45, 0), 0.46, None, True); tb = at(11, 8); R = mat("bowr", (0.98, 0.4, 0.6), 0.6)
    for x in (1, -1): sphere("rbw", (0.16, 0.06, 0.11), (0.14 * x, -0.1, 1.2), R, B, seg=12)
    box("pac", (0.2, 0.05, 0.13), (0, -0.345, 0.37), mat("pacm", (0.2, 0.6, 1.0), 0.5), C, bevel=0.03); sphere("pac2", (0.06, 0.06, 0.06), (0, -0.39, 0.37), mat("pacn", (1, 0.85, 0.2), 0.4), C, seg=10); F = [heart() for _ in range(4)]
    def up(t):
        k = elastic(t, tb - 0.1, 0.0, 1.0, 0.5) if t > tb - 0.1 else 0.0; show(C, k > 0.02); C.scale = (0.46 * max(0.02, k),) * 3; C.location.z = 0.16 * abs(math.sin(max(0, t - tb - 0.3) * 9)); w = 0.06 * math.sin(t * 6); A.rotation_euler = (0, w, 0.25); B.rotation_euler = (0, -w, -0.25); j = bump(t, tb - 0.05, tb + 0.35); A.location.z = B.location.z = 0.22 * j
        for i, o in enumerate(F): u = t * 0.7 + i * 0.25 - 0.3; o.location = (0.35 * math.sin(i * 2.2 + t), 0.2, 1.35 + 0.9 * (u % 1)); show(o, t > tb and u > 0)
        cam((0, -6.0 + 0.3 * t, 1.45), (0, 0, 0.98), 38, 7, (0, -0.3, 0.8)); kick(t, tb, 0.02)
    return dict(up=up)


# ---------------- 6. footprints ----------------
def prints(n=9, x0=0.2, y0=-3.4, y1=1.6):
    M = mat("fpr16", (0.3, 0.38, 0.62), 1.0); return [box("fpr", (0.24, 0.44, 0.02), (x0 + 0.2 * (1 if i % 2 else -1) + 0.5 * math.sin(i * 0.5), lerp(y0, y1, i / (n - 1)), 0.012), M, bevel=0.009) for i in range(n)]


def s22():
    f = outside("dawn", key=620); khouse((0.6, 3.2, 0), 0.92, (), lit=False); PR = prints(); fill((0, -4, 5), 60, (1, 0.85, 0.8), (0, 0, 0), 2)
    def up(t): f(t); [show(o, t > 0.1 + 0.1 * i) for i, o in enumerate(PR)]; k = t / D; cam((0.2, -7.6 + 0.9 * k, 3.9 - 0.3 * k), (0.3, 0.4, 0.75), 36, 11, (0.3, -0.5, 0.2))
    return dict(up=up)


def s23():
    f = outside("dawn", key=600); e, w, S = khouse((-1.75, 2.0, 0), 1.0, (), lit=False); b = make_bo(); dr = box("odr", (1.25, 0.14, 2.6), (0, 0, 1.6), mat("kdoor", (0.36, 0.19, 0.09), 0.8), bevel=0.03); fill((-0.6, -3.5, 2.4), 60, to=(0, 1.5, 1.5)); th = at(12, 7)
    def up(t): f(t); k = ramp(t, 0.1, 0.35); b.place((lerp(0.35, 0.0, k), 1.55, 0.3), 0); dr.location = (lerp(-0.0, -0.72, k), 1.25, 1.6); pose(b, armL=(-1.3, 0, -0.1), armR=(-1.6, 0, 0.35), head=(0.12, 0.12, 0.3 * math.sin(t * 5) * (t < th))); b.face("shock" if t < th else "stare", t, (0.5 * math.sin(t * 5), -0.6)); cam((0.1, -3.4 + 0.2 * t, 2.0), (0.05, 1.4, 1.95), 37, 6, (0, 1.1, 2.0))
    return dict(up=up)


def s24():
    """The print of a shoe with one toe out."""
    snowground(); BG.inputs[0].default_value = (0.5, 0.6, 0.95, 1); BG.inputs[1].default_value = 0.75; lamp("AREA", (-2.4, 1.6, 1.5), 170, (1.0, 0.78, 0.62), (0, 0, 0), 1.0); C = mat("fpd", (0.38, 0.47, 0.78), 1.0); C2 = mat("fpt", (1.0, 0.45, 0.4), 1.0, emit=0.35); box("fp1", (0.74, 1.3, 0.03), (0, 0, 0.01), C, bevel=0.014, seg=3); [box("fp2", (0.6, 0.07, 0.012), (0, y, 0.03), mat("fpl", (0.28, 0.36, 0.66), 1.0)) for y in (-0.35, -0.1, 0.15)]
    for i in range(26): a = i * math.tau / 26; sphere("rim", (0.13, 0.13, 0.07), (0.46 * math.copysign(abs(math.cos(a)) ** 0.5, math.cos(a)), 0.74 * math.copysign(abs(math.sin(a)) ** 0.5, math.sin(a)), 0.0), SNOW, seg=10)
    T = [cyl("fpo", 0.17, 0.02, (0.06, -0.86, 0.075), C, seg=28), cyl("fpq", 0.12, 0.02, (0.06, -0.86, 0.085), C2, seg=24)]; rg = ring("rng", 0.34, (0.06, -0.86, 0.12), mat("rngm", (1.0, 0.1, 0.1), 0.6, emit=0.9), None, 0.03); rg.rotation_euler = (PI2, 0, 0); b = make_bo(); tt = at(12, 14); fill((0.5, -1.2, 3.0), 26, to=(0, -0.4, 0))
    def up(t): show(rg, t > tt - 0.05); q = 1 + 0.9 * (1 - ramp(t, tt - 0.05, tt + 0.12)); rg.scale = (q, q, q); b.place((0.1, 1.55, -1.5), 0); pose(b, armL=(-0.3, 0, 0.3), armR=(-0.3, 0, -0.3), head=(-0.55, 0.12, 0)); b.face("deadpan" if t > tt + 0.2 else "stare", t, (0, -0.8)); cam((0.0, -2.5 + 0.1 * t, 3.1), (0.02, 0.25, 0.12), 36, 9, (0, -0.4, 0)); kick(t, tt, 0.02)
    return dict(up=up)


# ---------------- 7. the trap ----------------
def s25():
    store("bo", "night", 110, 60); b = make_bo(); lamp("AREA", (0.5, -2.4, 0.4), 70, (1.0, 0.6, 0.25), (0, 0, 1.8), 0.7)
    def up(t): a = math.sin(t * 16); b.place((0, 0, 0), 0); pose(b, armL=(-1.15 - 0.12 * a, 0, -0.62), armR=(-1.15 + 0.12 * a, 0, 0.62), head=(0.14, 0, 0), body_z=0.03 * abs(a)); b.face("evil", t, (0.3 * math.sin(t * 3), 0)); cam((0.05, -3.6 + 0.35 * t, 1.6), (0, 0, 1.75), 38, 5.6, (0, -0.3, 1.8))
    return dict(up=up)


def doorway():
    store("bo", "night", 240, 190, door=0.0); lamp("AREA", (-1.2, -2.5, 2.2), 40, (1.0, 0.75, 0.5), (0, 1.5, 0.8), 0.8)
def s26():
    doorway(); R = mat("rop", (0.95, 0.72, 0.3), 0.9); o = cyl("rp", 0.05, 2.3, (0, 2.0, 0.55), R, seg=12, rot=(0, PI2, 0)); [box("kn", (0.2, 0.2, 0.2), (x, 2.0, 0.55), R, bevel=0.07) for x in (-1.02, 1.02)]; [cyl("st", 0.07, 0.9, (x, 2.0, 0.45), WOOD, seg=10) for x in (-1.05, 1.05)]
    def up(t): k = min(1, t / 0.14); o.scale = (1, 1, k); o.location.z = 0.55 + 0.09 * math.sin(t * 40) * math.exp(-t * 6); cam((0.1, -2.6, 1.6), (0, 2.0, 1.1), 36, 7); kick(t, 0.12, 0.03)
    return dict(up=up)
def s27():
    store("bo", "night", 240, 190); e = bell(None, (0, 0, 2.1), 1.25); lamp("AREA", (-1.6, -2.6, 2.4), 60, (1.0, 0.8, 0.55), (0, 0, 1.7), 0.8); cyl("rp", 0.03, 2, (0, 0, 3.1), STRAW, seg=8)
    def up(t): k = min(1, t / 0.12); e.location.z = 2.1 + 1.5 * (1 - k); e.rotation_euler = (0, 0.6 * math.sin(t * 17) * math.exp(-t * 2), 0); cam((0, -3.0, 1.85), (0, 0, 1.82), 38, 5.6); kick(t, 0.12, 0.03)
    return dict(up=up)


def s28():
    doorway(); e, u, b, sl = guard((-0.4, 0.0, 0), 1.5); Zs = [text_obj("zz", "Z", 0.22 + 0.1 * i, (0, 0, 0), mat("zzz", (0.75, 0.85, 1.0), 0.7, emit=0.8)) for i in range(3)]; ts = at(13, 13) + 0.62; q = box("hlm", (0, 0, 0), (0, 0, 0), WOOD)
    def up(t):
        u(0); k = ramp(t, ts, ts + 0.22); b.rotation_euler = (0.0, 1.35 * k, 0); b.location.z = 0.3 + 0.04 * k + 0.02 * math.sin(t * 5) * (t < ts); e.rotation_euler = (0, 0, 0.12); sl(t > ts - 0.12 or 0.25 < t < 0.3); e.scale = (1.5, 1.5, 1.5 * (1 + 0.05 * bump(t, at(13, 12), at(13, 12) + 0.3)))
        for i, o in enumerate(Zs): v = ramp(t, ts + 0.25 + 0.15 * i, ts + 0.45 + 0.15 * i); show(o, v > 0.03); o.scale = (max(0.01, v),) * 3; o.location = (0.5 + 0.28 * i, -0.2, 1.0 + 0.38 * i)
        cam((0.0, -4.9 + 0.3 * min(t, ts), 1.25), (0.0, 0, 1.0), 38, 6, (0, -0.5, 0.9)); kick(t, ts + 0.2, 0.03)
    return dict(up=up)


# ---------------- 8. the bridge, no moon ----------------
def s29():
    f = outside("dark", key=900, fall=True); b = make_bo(); b.mask(True); p = backpack(b, 3, 0.8); lamp("AREA", (-2, -5, 3.5), 60, (0.6, 0.72, 1.0), (0, 0, 1.6), 1.6)
    def up(t): f(t); w = 0.14 * math.sin(t * 6); b.place((lerp(-0.45, 0.35, t / D), 0, 0), 0.95); stride(b, t, 1.0, (-0.1, 0, -0.5)); b.body.rotation_euler = (0.3, w, 0); b.sh["L"].rotation_euler = (0.5, 0, 0.3); b.sh["R"].rotation_euler = (0.5, 0, -0.3); b.face("deadpan", 0.5, (0.2, 0)); [setattr(q, "rotation_euler", (0, w * 0.6 * i, PI)) for i, q in enumerate(p)]; cam((0, -6.9 + 0.15 * t, 1.95), (0.0, 0, 1.75), 38, 9, (0, 0, 1.6))
    return dict(up=up)


def dark_bridge(k=1.0): f = outside("dark", key=900 * k, fall=True); bridge(); return f
def s30():
    f = dark_bridge(1.15); b = make_bo(); b.mask(True); backpack(b, 3, 0.8); khouse((3.6, 11, 0.6), 0.55, ("bo",)); ln = lamp("AREA", (0, 6, 6), 160, (0.45, 0.6, 1.0), (0, 0, 1), 3)
    def up(t): f(t); x = lerp(-2.6, -0.7, t / D); b.place((x, 0, bz(x)), 1.45); stride(b, t, 1.1); b.body.rotation_euler = (0.24, 0, 0); b.face("neutral", 0.5); cam((0.0, -11.8 + 0.4 * t, 2.3), (0, 0, 1.9), 37, 12, (0, 0, 1.6))
    return dict(up=up)


def s31():
    f = dark_bridge(1.0); b = make_bo(); b.mask(True); backpack(b, 3, 0.8); lamp("AREA", (1.6, -2.8, 3.2), 34, (0.6, 0.75, 1.0), (0, 0, 2.7), 0.8); ts = at(14, 10)
    def up(t): f(t); b.place((-0.4, 0, bz(-0.4)), 0.12); pose(b, armL=(0.4, 0, 0.3), armR=(0.4, 0, -0.3), body_rot=(0.1, 0, 0), head=(0, 0, 0.35 * ramp(t, ts + 0.3, ts + 0.5))); b.face("stare", t, (0.9 if t > ts + 0.1 else 0, 0)); cam((-0.35, -3.3 + 0.5 * t, 2.85), (-0.38, 0, 2.75), 38, 6, (-0.4, -0.5, 2.8))
    return dict(up=up)


def haze(x=0.8, z=8.5, r=9.0):
    """The moon behind thick cloud: a pale patch of sky, so that a dark shape can be read on a phone."""
    BG.inputs[0].default_value = (0.05, 0.08, 0.22, 1); [disc(r * k, (x, 30 - 0.3 * i, z), c, 1.0) for i, (k, c) in enumerate(((1.0, (0.075, 0.12, 0.31)), (0.72, (0.11, 0.17, 0.41)), (0.45, (0.17, 0.25, 0.54))))]


def shapeshot(near):
    f = dark_bridge(0.55); g, p = thief(3); bl = lamp("AREA", (2.2, 5.5, 3.6), 420, (0.45, 0.62, 1.0), (0.3, 0, 2.2), 2.6); haze(0.9 if near else 4.0, 10.0 if near else 8.5)
    def up(t): f(t); a = t * 4.4; x = (0.55 if near else 2.0) - 0.35 * t; g.place((x, 0.1, bz(x)), -0.95 if near else -1.1); s = math.sin(a); g.pose(armL=(0.4, 0, 0.3), armR=(0.4, 0, -0.3), legL=(-0.5 * s, 0, 0), legR=(0.5 * s, 0, 0), body_z=0.08 * abs(math.cos(a)), body_rot=(0.28, 0.05 * s, 0)); g.face("stare", t, (0, 0)); cam(((0.1 - 0.35 * t, -6.2 + 0.4 * t, 1.5) if near else (0.4, -8.6 + 0.3 * t, 1.6)), (0.2 - 0.35 * t if near else 0.42, 0, 2.55 if near else 2.4), 36, 9, (0.4, 0, 2)); kick(t, 0.36, 0.035); kick(t, 1.07, 0.035)
    return dict(up=up)


def s32(): return shapeshot(False)
def s33(): return shapeshot(True)


def s34():
    f = dark_bridge(1.1); b = make_bo(); b.mask(True); backpack(b, 3, 0.8); lamp("AREA", (1.0, -2.6, 3.4), 60, (0.7, 0.8, 1.0), (0, 0, 2.7), 0.8); tt = at(16, 2)
    def up(t): f(t); k = ramp(t, tt - 0.1, tt + 0.06); b.place((-0.4, 0, bz(-0.4)), 0.15); pose(b, armL=(-2.3 * k, 0, 0.5), armR=(-2.3 * k, 0, -0.5), head=(-0.12 * k, 0, 0), body_z=0.12 * bump(t, tt - 0.05, tt + 0.25)); b.face("stare" if t < tt - 0.05 else "scream", t); cam((-0.35, -3.6 + 0.9 * k, 2.8), (-0.38, 0, 2.72), 38, 6, (-0.4, -0.5, 2.8)); kick(t, tt, 0.06)
    return dict(up=up)


def s35():
    f = dark_bridge(1.35); b = make_bo(); b.mask(True); backpack(b, 3, 0.8); lamp("AREA", (-3, -5, 3.5), 90, (0.6, 0.72, 1.0), (0, 0, 2), 1.6)
    def up(t): f(t); x = lerp(-2.6, -0.4, t / D); b.place((x, 0, bz(x)), 0.95); runn(b, t, 1.9, armL=(0.9, 0, 0.35), armR=(0.9, 0, -0.35), head=(0, 0, -0.4), lean=0.4); b.face("angry", t); talk_mouth(b, 1.2); cam((x * 0.8 + 0.2, -6.0, 2.2), (x * 0.8 + 0.25, 0, 2.05), 36, 8)
    return dict(up=up)
def s36():
    f = dark_bridge(0.7); g, p = thief(3); haze(3.6, 9.0); lamp("AREA", (3, 5, 4), 380, (0.5, 0.65, 1.0), (0, 0, 2), 2.4)
    def up(t): f(t); x = lerp(2.7, 0.5, min(1, t / D)); g.place((x, 0, bz(x)), -0.95); runn(g, t, 1.7, armL=(0.9, 0, 0.35), armR=(0.9, 0, -0.35), head=(0, 0, 0.4), lean=0.4); g.face("angry", t); cam((x * 0.8 - 0.2, -6.8, 2.2), (x * 0.8 - 0.2, 0, 2.25), 36, 8)
    return dict(up=up)


def s37():
    f = dark_bridge(1.25); b = make_bo(); b.mask(True); pb = backpack(b, 3, 0.8); g, pg = thief(3); G = grains(230, 4, (0.8, 4.0)); F = puffs(9, (0.85, 0.9, 1.0), 6, "bst"); tc = 0.2; fl = lamp("AREA", (0, -4, 5), 0, (1.0, 0.95, 0.85), (0, 0, 2), 2); L = [sack((0, 0, 0), 0.8) for _ in range(6)]; r = random.Random(4); V = [(r.uniform(-2.2, 2.2), r.uniform(-0.8, 0.5), r.uniform(3.0, 6.5), r.uniform(-5, 5)) for _ in L]
    def up(t):
        f(t); k = min(1, t / tc); q = max(0, t - tc); xb, xg = lerp(-1.5, -0.45, k) - 0.8 * min(q, 0.5), lerp(1.6, 0.5, k) + 0.8 * min(q, 0.5); h = 1.1 * bump(q, 0, 0.7)
        b.place((xb, 0, bz(0) + h), 1.3); g.place((xg, 0, bz(0) + h), -1.3); [c.pose(armL=(-2.6, 0, 0.6), armR=(-2.6, 0, -0.6), legL=(-0.9, 0, 0), legR=(0.6, 0, 0), body_rot=(0.4 - 1.3 * ramp(q, 0, 0.35), 0, 0), head=(0, 0, 0.7 if c is g else -0.7)) for c in (b, g)]; b.face("scream", t); g.face("scream", t)
        [show(s_, t < tc) for s_ in pb + pg]; G(t - tc, (0, 0, 2.5), 8.0, 0.9); F((0, -0.2, 1.9), (t - tc) / 0.7, 1.3); fl.data.energy = 700 * math.exp(-q * 9) if t >= tc else 0
        for o, (vx, vy, vz, w) in zip(L, V): show(o, t >= tc); o.location = (vx * q, vy * q, 2.0 + vz * q - 5 * q * q); o.rotation_euler = (w * q, w * q * 0.7, 0)
        cam((0, -8.8, 2.4), (0, 0, 2.35), 37, 10, (0, 0, 2)); kick(t, tc, 0.16)
    return dict(up=up)


# ---------------- 9. the moon ----------------
def spill(side=1, x=1.5):
    """Three burst sacks and the rice on the planks."""
    r = random.Random(7 + side); [sack((side * (x + 0.45 * i), 0.35 - 0.5 * (i % 2), bz(x + 0.45 * i) + 0.25), 0.66, None, False, 0).__setattr__("rotation_euler", (0.1, side * (1.3 + 0.2 * i), 0.5 * i)) for i in range(3)]; M = mat("grain", (1.0, 0.98, 0.9), 0.5, emit=0.45)
    for i in range(60): px = side * r.uniform(0.1, 2.3); sphere("grn", (0.05, 0.03, 0.025), (px, r.uniform(-0.9, 0.6), bz(px) + 0.03), M, seg=6)


def moonlit(key=620, moon=(3.6, 13.5), r=2.6): f = outside("night", key=key, moon=moon, r=r, fall=True); bridge(); return f


def s38():
    """The clouds let go of the moon."""
    f = moonlit(30, (0.0, 11.8), 3.4); b, g = make_bo(), make_gil(); g.barefoot(False); spill(1); spill(-1); C = [sphere("cl", (r_, 0.8, 1.0), (x, 40, z), mat("cldk", (0.05, 0.07, 0.17), 1.0, emit=1.0), seg=24) for x, z, r_ in ((-2.4, 12.6, 4.2), (1.8, 11.0, 4.6), (0.2, 13.8, 3.9), (-1.0, 9.6, 3.9), (2.8, 13.4, 3.4))]; X = [c.location.x for c in C]; L = lamp("AREA", (0, 7, 8), 0, (0.8, 0.87, 1.0), (0, 0, 1.2), 3); L2 = lamp("AREA", (-4, -9, 6), 0, (0.68, 0.78, 1.0), (0, 0, 1.4), 4)
    def up(t):
        f(t, 0.7); k = ramp(t, 0.15, 1.35); [setattr(c.location, "x", x + (7.5 if x > 0 else -7.5) * k) for c, x in zip(C, X)]; L.data.energy = 900 * k; L2.data.energy = 480 * k
        for c, x, a in ((b, -0.95, 0.7), (g, 0.95, -0.7)): s = c.root.scale[0]; c.place((x, 0, bz(x) - 0.02), a); c.pose(armL=(0.5, 0, 0.35), armR=(0.5, 0, -0.35), legL=(-1.45, 0, 0.2), legR=(-1.45, 0, -0.2), body_z=-0.74, body_rot=(-0.12, 0, 0), head=(-0.35 * k, 0, 0)); c.face("shock", 0.5, (0, 0.6))
        b.mask(False); cam((0, -8.8 + 0.35 * t, 2.2), (0, 0, 3.0), 36, 11, (0, 0, 2))
    return dict(up=up)


def sitdown(c, x, a, t, head=(0, 0, 0), armL=(0.45, 0, 0.35), armR=(0.45, 0, -0.35), y=0.0, lean=-0.1): hasattr(c, "barefoot") and c.barefoot(False); c.place((x, y, bz(x) - 0.02), a); c.pose(armL=armL, armR=armR, legL=(-1.45, 0, 0.2), legR=(-1.45, 0, -0.2), body_z=-0.74 + br(t), body_rot=(lean, 0, 0), head=head)
def ricehair(c, n=26, seed=3): r = random.Random(seed); M = mat("grain", (1.0, 0.98, 0.9), 0.5, emit=0.45); [sphere("grn", (0.045, 0.028, 0.024), (r.uniform(-0.45, 0.45), r.uniform(-0.45, 0.2), 0.55 + r.uniform(-0.01, 0.03)), M, c.head, seg=6) for _ in range(n)]; [sphere("grn", (0.045, 0.028, 0.024), (r.uniform(-0.4, 0.4), -0.47, r.uniform(-0.35, 0.3)), M, c.head, seg=6) for _ in range(7)]


def s39():
    f = moonlit(); g = make_gil(); ricehair(g); spill(1, 1.3); fill((-0.8, -3.6, 3.2), 50, (0.85, 0.9, 1.0), (0.4, 0, 2.2))
    def up(t): f(t, 0.8); sitdown(g, 0.35, -0.25, t, (0, 0.08, 0)); g.face("stare" if t < 0.75 else "shock", t, (-0.4, 0)); cam((0.15, -4.5 + 0.3 * t, 2.35), (0.3, 0, 2.2), 38, 6, (0.35, -0.5, 2.3))
    return dict(up=up)


def s40():
    f = moonlit(); g = make_gil(); b = make_bo(); ricehair(g); ricehair(b, 20, 5); N = []; r = random.Random(3); K = [sack((1.75 + (0.42 * (i % 2)), 0.35, bz(1.7) + 0.0 + 0.66 * i * 0), 0.68) for i in range(3)]; spill(-1, 1.6); fill((0.4, -4.4, 3.2), 60, (0.85, 0.9, 1.0), (0.4, 0, 1.8)); tb = [at(19, 3), at(19, 4), at(19, 6)]; PZ = [(1.45, -0.1), (2.15, 0.1), (1.8, 0.05)]
    def up(t):
        f(t, 0.8); sitdown(g, 0.55, -0.45, t, (0.1, 0, -0.2)); g.face("neutral", 0.6, (0.6, -0.3)); sitdown(b, -1.05, 0.75, t, (0, 0, -0.1)); b.mask(False); b.face("stare", t, (0.9, 0))
        for i, (o, (x, y)) in enumerate(zip(K, PZ)): q = min(1, max(0, (t - tb[i] + 0.12) / 0.14)); show(o, q > 0); o.location = (x, y, bz(x) + (0.64 if i == 2 else 0) + 1.1 * (1 - q)); o.scale = (0.68, 0.68, 0.68 * (1 - 0.14 * bump(t, tb[i], tb[i] + 0.2)))
        cam((0.45, -7.6 + 0.2 * t, 2.35), (0.45, 0, 1.9), 38, 8, (0.4, 0, 1.8)); [kick(t, q, 0.025) for q in tb]
    return dict(up=up)


def s41():
    """Over his shoulder: the only light on the hill is mine."""
    f = outside("night", key=520, moon=(-5.2, 15.5), r=2.0); bridge(False); e, w, S = khouse((2.7, 12.5, 2.3), 0.95, ("bo",), glow=3.0); show(S[0], False); box("hl", (26, 8, 2.6), (2, 15.2, 1.0), mat("snown", (0.6, 0.68, 0.95), 0.9), bevel=0.8, seg=5); g = make_gil(); tm = at(19, 12)
    def up(t): f(t, 0.8); g.place((-0.85, -0.4, bz(0)), PI - 0.35); k = ramp(t, tm - 0.4, tm); pose(g, armR=(-1.4 * k, 0, 0.08), armL=(0, 0, 0.12)); g.face("neutral", 0.5); cam((0.25 + 0.05 * t, -6.3 + 0.35 * t, 2.7), (0.4, 6, 3.0), 38, 11, (0.4, 6, 2.6))
    return dict(up=up)


def s42():
    f = moonlit(); b = make_bo(); ricehair(b, 20, 5); fill((0.8, -3.4, 3.4), 60, (0.88, 0.92, 1.0), (-0.3, 0, 2.6)); tb = at(20, 3)
    def up(t): f(t, 0.8); k = ramp(t, tb - 0.12, tb + 0.05); b.place((-0.35, 0, bz(-0.35)), 0.25); pose(b, armL=(-1.5 * k, 0, 0.5 + 0.2 * math.sin(t * 30) * k), armR=(-1.5 * k, 0, -0.5 - 0.2 * math.sin(t * 30) * k), head=(-0.05, 0, 0), body_z=0.08 * bump(t, tb - 0.1, tb + 0.2)); b.face("cry", t, (0.4, 0.2)); talk_mouth(b, 1.7 * say("N", t)); cam((-0.2, -4.2 + 0.35 * t, 2.75), (-0.32, 0, 2.62), 38, 5.6, (-0.35, -0.4, 2.7)); kick(t, tb, 0.04)
    return dict(up=up)


def s43():
    f = moonlit(560); g = make_gil(); ricehair(g); fill((-1.2, -3.4, 3.0), 54, (0.95, 0.92, 0.95), (0.3, 0, 2.2))
    def up(t): f(t, 0.6); sitdown(g, 0.35, -0.18, t, (0.03, 0.06, 0)); g.face("sad", 0.6, (-0.4, 0.25)); talk_mouth(g, 1.3 * say("G", t)); cam((0.2, -3.1 + 0.14 * t, 2.55), (0.33, 0, 2.52), 38, 5.6, (0.35, -0.5, 2.3))
    return dict(up=up)


def s44():
    """What he looks at every night, with the baby on his arm."""
    BG.inputs[0].default_value = (0.06, 0.07, 0.2, 1); BG.inputs[1].default_value = 0.9; WL = mat("w16g", (0.36, 0.22, 0.16), 0.95); y = 1.7; [box("wl", s, p, WL) for s, p in (((6, 0.3, 9), (-4.35, y, 3)), ((6, 0.3, 9), (4.35, y, 3)), ((2.7, 0.3, 2.2), (0, y, 0.1)), ((2.7, 0.3, 4), (0, y, 5.6)))]; [box("wf", s, p, WOOD, bevel=0.03) for s, p in (((0.18, 0.44, 2.6), (-1.36, y - 0.05, 2.4)), ((0.18, 0.44, 2.6), (1.36, y - 0.05, 2.4)), ((2.9, 0.5, 0.18), (0, y - 0.08, 1.16)), ((2.9, 0.44, 0.18), (0, y - 0.05, 3.62)))]
    sky17("night", moon=(-5.5, 16.5), r=1.7); ridge(3.6, 1.8, 36, (0.13, 0.15, 0.38), 4); box("hl", (30, 10, 3), (0, 16, -0.6), mat("snown", (0.6, 0.68, 0.95), 0.9), bevel=1.2, seg=5); khouse((2.15, 11.5, 0.9), 0.46, ("bo",), glow=4.0); lamp("AREA", (-2, 4, 9), 900, (0.65, 0.75, 1.0), (0, 14, 0), 4); S = precip("snow", 4, 2.6, 7, 170, 9); g = make_gil(); b = make_baby(g.body, (0.18, -0.62, 1.42), 0.46); [setattr(o, "hide_render", True) for o in []]; lamp("AREA", (-2.4, -3.0, 2.8), 44, (1.0, 0.72, 0.45), (0, 0.4, 1.8), 1.0); lamp("AREA", (1.4, 2.6, 3.2), 50, (0.6, 0.72, 1.0), (0, 0.6, 2.0), 0.8); box("fl", (12, 12, 0.2), (0, 0, -0.1), mat("f16g", (0.32, 0.2, 0.12), 0.8))
    def up(t): precip_update(S, t, 1.0, 0.2); b.neck.rotation_euler = (0.1, 0.12, 0); shut(b); g.place((-0.72, 0.5, 0), PI - 0.95); pose(g, armL=(-1.0, 0, -0.5), armR=(-1.0, 0, 0.5), head=(-0.04, 0, -0.35 + 0.05 * math.sin(t)), body_rot=(0, 0.035 * math.sin(t * 2.2), 0)); g.face("neutral", 0.6, (0.5, 0.1)); cam((0.15 + 0.06 * t, -5.2 + 0.42 * t, 2.35), (0.25, 2.5, 2.22), 38, 9, (0.2, 1.0, 2.2))
    return dict(up=up)


def s45():
    """One shadow, one bowl."""
    f = outside("night", key=330, moon=None, pines=False); e, w, S = khouse((1.55, 0.6, -0.2), 1.35, ("bo",), glow=1.9); a = bowl_arm(S[0]); lamp("AREA", (0, -0.5, 2.0), 60, (1.0, 0.66, 0.34), (0, -4, 0.4), 1.6)
    def up(t): f(t, 0.9); eat(a, t * 0.55); S[0].rotation_euler = (0, 0.06 * ramp(t, 1.2, 2.2), 0); cam((0.12, -6.6 + 0.75 * t, 2.1), (0.12, 0, 2.35), 38, 9, (0.1, 0.5, 2.3))
    return dict(up=up)


def s46():
    f = moonlit(560); b = make_bo(); ricehair(b, 20, 5); fill((0.8, -3.2, 3.0), 50, (0.92, 0.92, 1.0), (-0.3, 0, 2.2)); sphere("tr", (0.045, 0.035, 0.06), (0.21, -0.47, -0.1), TEAR, b.head, seg=12)
    def up(t): f(t, 0.6); sitdown(b, -0.35, 0.2, t, (0.05 + 0.1 * t, 0.05, 0)); b.face("sad", 0.6, (0.4, 0.25)); b.head.children[-1].location.z = -0.08 - 0.22 * ramp(t, 0.1, 0.9); cam((-0.3, -2.75 + 0.2 * t, 2.12), (-0.34, 0, 2.02), 38, 5.6, (-0.35, -0.4, 2.05))
    return dict(up=up)


def s47():
    f = moonlit(); b, g = make_bo(), make_gil(); ricehair(b, 20, 5); ricehair(g); spill(1, 2.1); spill(-1, 2.1); fill((0, -4.4, 3.2), 60, (0.9, 0.92, 1.0), (0, 0, 2)); J = [sphere("jet", (0.05, 0.04, 0.07), (0, 0, 0), TEAR, None, seg=8) for _ in range(20)]
    def up(t):
        f(t, 0.8); a = math.sin(t * 15); sitdown(b, -0.52, 0.18, t, (-0.32, -0.25 + 0.03 * a, 0), (-0.2, 0, 1.05), (0.1, 0, -0.2)); sitdown(g, 0.55, -0.18, t, (-0.32, 0.2 + 0.03 * a, 0), (0.1, 0, 0.2), (0.0, 0, -0.9)); b.body.location.z += 0.03 * a; g.body.location.z -= 0.03 * a; b.face("scream", t); g.face("scream", t); [notears(c) for c in (b, g)]
        for c in (b, g):
            [setattr(q, "rotation_euler", (0, sg * 0.45, 0)) for q, sg in zip(c.brows, (1, -1))]
        for i, o in enumerate(J): c = (b, g)[i % 2]; sg = 1 if i % 4 < 2 else -1; u = (t * 1.5 + i * 0.13) % 1.0; p = W(c.head, (0.32 * sg, -0.45, 0.12)); o.location = (p[0] + sg * 1.0 * u, p[1] - 0.25 * u, p[2] + 1.5 * u - 2.2 * u * u); o.scale = (0.05 * (1 - 0.5 * u), 0.04, 0.07 * (1 - 0.5 * u))
        cam((0, -5.9 + 0.2 * t, 2.3), (0, 0, 2.05), 38, 7, (0, -0.4, 2))
    return dict(up=up)


def s48():
    f = moonlit(); b, g = make_bo(), make_gil(); ricehair(b, 20, 5); ricehair(g); fill((0, -4.6, 2.8), 60, (0.9, 0.92, 1.0), (0, -0.6, 1.6)); e, u, bd, sl = guard((0, 0, 0), 0.95); tq = at(23, 10)
    def up(t):
        f(t, 0.8); k = ramp(t, 0.0, tq - 0.1); x = lerp(-0.2, 0.0, k); sitdown(b, -0.95, 0.55, t, (0.1, 0, 0), (-0.2, 0, 0.5)); sitdown(g, 0.98, -0.55, t, (0.1, 0, 0), armR=(0, 0, -0.5)); [c.face("cry" if t < tq else "stare", t, (0.5 * s, -0.7)) for c, s in ((b, 1), (g, -1))]
        u(t * 1.0 if k < 1 else 0); e.location = (0.0, lerp(1.2, -0.75, k), bz(0)); e.rotation_euler = (0, 0, 0); q = bump(t, tq - 0.05, tq + 0.3); bd.rotation_euler = (-0.35 * q, 0, 0); sl(False); e.scale = (0.95, 0.95, 0.95 * (1 + 0.18 * q)); cam((0, -6.2 + 0.2 * t, 1.9), (0, 0, 1.72), 38, 7, (0, -0.9, 1.6)); kick(t, tq, 0.03)
    return dict(up=up)


# ---------------- 10. five hundred years ----------------
def stone(loc=(0, 0, 0), s=1.0):
    e = empty("stn", loc); e.scale = (s,) * 3; M = mat("stnm", (0.45, 0.46, 0.47), 0.95); M2 = mat("stnk", (0.17, 0.175, 0.19), 1.0); box("st0", (2.5, 1.5, 0.55), (0, 0, 0.27), M, e, bevel=0.14, seg=3); box("st1", (1.5, 0.42, 3.2), (0, 0, 2.1), M, e, bevel=0.05); cyl("st2", 0.748, 0.4, (0, 0, 3.69), M, e, rot=(PI2, 0, 0), seg=36); r = random.Random(12)
    for c in range(4):
        for i in range(8):  # worn letters: strokes, no real text
            x, z = -0.48 + 0.32 * c, 3.3 - 0.3 * i
            for k in range(4): v = r.random() < 0.5; box("stl", (0.035, 0.03, r.uniform(0.1, 0.17)) if v else (r.uniform(0.1, 0.18), 0.03, 0.03), (x + r.uniform(-0.06, 0.06), -0.203 - 0.003 * k, z + r.uniform(-0.07, 0.07)), M2, e)
    sphere("sts", (0.72, 0.3, 0.16), (0, 0, 4.4), SNOW, e, seg=20); [sphere("sts", (0.36, 0.3, 0.14), (0.9 * x, -0.4, 0.58), SNOW, e, seg=14) for x in (1, -1)]; [sphere("lch", (q, 0.02, q * 0.7), p, mat("lchn", (0.42, 0.5, 0.34), 1.0), e, seg=10) for q, p in ((0.12, (0.5, -0.21, 1.0)), (0.09, (-0.55, -0.21, 1.5)), (0.14, (-0.35, -0.21, 0.75)))]; return e


def s49():
    f = outside("day", key=560, pines=True); stone((0, 1.0, 0), 1.05); [sack((x, -0.55, 0), 0.5) for x in (-0.36, 0.36)]; lamp("AREA", (-3, -4, 4), 110, (1.0, 0.92, 0.82), (0, 1, 2), 1.5)
    def up(t): f(t, 1.0); cam((lerp(-0.7, 0.2, t / D), -7.4 + 0.3 * t, 1.6), (0, 1, 2.35), 37, 11, (0, 0.8, 2.2))
    return dict(up=up)
def s50():
    f = outside("day", key=420, pines=False); stone((0, 1.0, 0), 1.05); lamp("AREA", (-2.6, 0.0, 4.2), 120, (1.0, 0.85, 0.65), (0, 0.8, 2.6), 0.8)
    def up(t): f(t, 1.0); cam((0.35 - 0.3 * t, -1.85, 2.5 + 0.35 * t), (0.05 - 0.12 * t, 0.8, 2.6 + 0.4 * t), 36, 6)
    return dict(up=up)
def s51():
    """Two brothers of today."""
    f = outside("day", key=560); stone((-0.6, 1.6, 0), 1.0); a = make_boy(0.98, "Min", (0.95, 0.25, 0.15), (0.12, 0.2, 0.4)); b = make_jun(0.64); sack((-1.35, 0.5, 0), 0.5); lamp("AREA", (-3, -4, 4), 100, (1.0, 0.92, 0.82), (0, 1, 2), 1.5)
    def up(t): f(t, 1.0); a.place((1.05, -0.7, 0), PI + 0.25); pose(a, armL=(0, 0, 0.1), armR=(0, 0, -0.1)); a.sh["L"].rotation_euler = (-0.15, 0, 0.62); b.place((0.2, -0.75, 0), PI + 0.25); pose(b, head=(-0.3, 0, -0.35 * ramp(t, 0.3, 0.7)), body_z=0.05 * abs(math.sin(t * 6))); a.neck.rotation_euler = (-0.05, 0, 0.4 * ramp(t, 0.35, 0.75)); cam((0.0, -8.4 + 0.1 * t, 1.8), (0.05, 0.5, 2.1), 37, 9, (0, 0, 1.8))
    return dict(up=up)


# ---------------- 11. the deal ----------------
def s52():
    f = outside("dawn", key=640); b, g = make_bo(), make_gil(); fill((0, -4.6, 2.8), 70, (1.0, 0.9, 0.85), (0, 0, 1.7)); ts = at(25, 4)
    def up(t): f(t); w = 0.16 * math.sin(max(0, t - ts) * 17) * (t > ts); b.place((-0.98, 0, 0), 1.15); g.place((0.98, 0, 0), -1.15); pose(b, armR=(0, 0, -0.1), armL=(-1.4 + w, 0, -0.1), head=(-0.15, 0, -0.35)); pose(g, armL=(0, 0, 0.1), armR=(-1.15 + w, 0, 0.1), head=(0.1, 0, 0.35)); b.face("happy", 0.5, (0.5, 0.2)); g.face("happy", 0.5, (-0.5, -0.1)); cam((0, -7.2 + 0.2 * t, 1.8), (0, 0, 1.72), 38, 8, (0, 0, 1.6)); kick(t, ts, 0.02)
    return dict(up=up)


def s53():
    f = outside("dawn", key=640); fill((0, -4.6, 3), 70, (1.0, 0.9, 0.85), (0, 0, 1.4)); b, g = make_bo(), make_gil(); pile(10, (-1.18, 0.5, 0), 0.5); pile(10, (1.18, 0.5, 0), 0.5); N = [pop_num("10", (1.0, 0.8, 0.05), 0.62) for _ in "ab"]; T = [at(25, 5), at(25, 7)]
    def up(t):
        f(t); b.place((-1.15, 1.6, 0.5), 0.15); g.place((1.15, 1.6, 0.3), -0.15); pose(b); pose(g); b.face("happy", 0.5, (0.6, 0)); g.face("happy", 0.5, (-0.6, 0))
        for n, x, q in zip(N, (-1.18, 1.18), T): k = ramp(t, q - 0.05, q + 0.1); n.location = (x, -0.5, 0.85); n.scale = (max(0.01, k) * (1 + 0.5 * bump(t, q, q + 0.25)),) * 3
        cam((0, -8.2 + 0.2 * t, 2.0), (0, 0, 1.62), 38, 11, (0, 0.5, 1.4)); [kick(t, q, 0.02) for q in T]
    return dict(up=up)


def s54():
    """Two very honest faces."""
    f = outside("dawn", key=640); fill((0, -4.4, 2.8), 70, (1.0, 0.9, 0.85), (0, 0, 1.8)); b, g = make_bo(), make_gil(); tl = at(25, 10) + 0.15
    def up(t): f(t); b.place((-0.62, 0, 0), 0.1); g.place((0.62, 0.05, 0), -0.1); pose(b, armR=(-2.75, 0, 0.1), armL=(0.55, 0, 0.1)); pose(g, armL=(-2.75, 0, -0.1), armR=(0.55, 0, -0.1)); s = t > tl; b.face("deadpan" if s else "neutral", 0.5, (0.9 * s, 0)); g.face("deadpan" if s else "neutral", 0.5, (-0.9 * s, 0)); cam((0, -6.4 + 0.2 * t, 2.0), (0, 0, 1.9), 38, 7, (0, -0.2, 1.9))
    return dict(up=up)


def s55():
    """The same window, full."""
    f = outside("night", key=330, moon=None, pines=False); e, w, S = khouse((1.35, 0.9, 0.0), 1.18, (), big=True, glow=2.1); K = [("gil", -1.46, 0.86), ("wife", -0.62, 0.74), ("baby", 0.02, 0.48), ("bo", 0.66, 0.78)]; C = {k: shape(k, w, (x, -0.05, 0.05), s) for k, x, s in K}; C["duck"] = shape("duck", w, (1.5, -0.05, 0.05), 0.78); a = bowl_arm(C["bo"], 1); lamp("AREA", (0, -0.5, 2.0), 70, (1.0, 0.66, 0.34), (0, -4, 0.4), 1.6)
    def up(t):
        f(t, 0.9); eat(a, t * 1.2); a.rotation_euler.y *= -1
        for i, (k, o) in enumerate(C.items()): o.rotation_euler = (0, 0.09 * math.sin(t * 5 + i * 1.7), 0); o.location.z = 0.05 + 0.05 * abs(math.sin(t * 6 + i))
        cam((0.12, -10.6 + 0.5 * t, 2.1), (0.12, 0, 2.3), 38, 9, (0.1, 0.8, 2.3))
    return dict(up=up)


# ---------------- 12. warm ----------------
def s56():
    p, b, N = count(); coat(b, 1.05, 0.3); tn = at(26, 4)
    def up(t): i = min(9, int(t / (tn - 0.1) * 10)); q = p[max(0, i)].location; k = ramp(t, tn - 0.05, tn + 0.15); b.place((-1.15, -0.5, 0), 1.2); pose(b, armL=(-1.25 - 0.32 * q[2] * (1 - k) - 0.12 * abs(math.sin(t * 19)) * (1 - k), 0, -0.15), head=(-0.12 * q[2], 0, -0.35)); b.face("neutral" if t < tn else "happy", 0.5, (0.4, 0)); show(N, t >= tn); N.location = (0.4, -0.3, 2.05); N.scale = (1 + 0.6 * bump(t, tn, tn + 0.25),) * 3; ccam(t); kick(t, tn, 0.03)
    return dict(up=up)


def s57():
    p, b, N = count(); coat(b, 1.05, 0.3); show(N, True)
    def up(t): N.location = (0.4, -0.3, 2.05); k = ramp(t, 0.0, 0.3); b.place((-0.95, -0.7, 0), lerp(1.2, 0.12, k)); pose(b, armL=(-0.3, 0, 0.3 - 0.1 * k), armR=(-0.3, 0, -0.3), body_z=-0.06 * bump(t, 0.35, 0.9), head=(-0.15 * bump(t, 0.3, 0.9), 0, 0)); b.face("grin", 0.5); ccam(t + 0.8, 0.3)
    return dict(up=up)


def s58():
    store("bo", "day", 290, 170); pile(10, (0.3, 1.9, 0), 0.72); b = make_bo(); coat(b, 1.05, 0.3); fill((-1.5, -3.2, 2.4), 50, (1.0, 0.86, 0.68)); tw = at(27, 3)
    def up(t): k = ramp(t, tw - 0.45, tw - 0.1); b.place((0, 0, 0), 0); r = 0.45 * k; pose(b, armL=(-0.75 * k, 0, -0.35 * k + 0.12), armR=(-0.75 * k, 0, 0.35 * k - 0.12), head=(0.0 + 0.32 * k, 0.05, 0)); b.face("happy" if t < tw - 0.5 else "neutral", 0.6, (0, -0.85 * k)); cam((0, -4.3 + 0.32 * t, 1.75), (0, 0, 1.52 - 0.05 * t), 38, 6, (0, -0.4, 1.5))
    return dict(up=up)


def s59():
    store("bo", "day", 290, 190); b = make_bo(); coat(b, 1.05, 0.3); fill((-1.4, -2.8, 2.2), 50, (1.0, 0.84, 0.62)); tc = at(28, 3)
    def up(t): k = ramp(t, 0.1, 0.55); b.place((0, 0, 0), 0); pose(b, armL=(-0.95 * k, 0, -0.8 * k), armR=(-0.95 * k, 0, 0.8 * k), head=(0.2 - 0.1 * k, 0.1 * k, 0), body_z=br(t)); b.face("sad" if t < tc + 0.4 else "happy", 0.6, (0, -0.5)); t > tc + 0.4 and lids(b, 0.5); cam((0.0, -3.6 + 0.2 * t, 1.75), (0, 0, 1.68), 38, 5.6, (0, -0.4, 1.7))
    return dict(up=up)


def s60():
    """Meanwhile."""
    f = outside("dawn", key=620, pines=True); g = make_gil(1.1, False); fill((-1.5, -4.5, 2.6), 70, (1.0, 0.88, 0.8), (0, 0, 1.6)); PR = prints(6, 0, 0, 1); [setattr(o, "location", (2.6 - 0.55 * i, 0.12 * (-1) ** i, 0.012)) for i, o in enumerate(PR)]; [setattr(o, "rotation_euler", (0, 0, PI2)) for o in PR]
    def up(t): f(t, 1.6); x = lerp(0.75, -0.35, t / D); g.place((x + 0.012 * math.sin(t * 60), 0, 0), -0.75); s = math.sin(t * 8); g.pose(armL=(-0.8, 0, -0.62), armR=(-0.8, 0, 0.62), legL=(-0.4 * s, 0, 0), legR=(0.4 * s, 0, 0), head=(0.03, 0, 0.35), body_z=0.04 * abs(math.cos(t * 8))); g.face("grin", 0.5); g.toe.rotation_euler = (0, 0.4 * math.sin(t * 20), 0); [show(o, o.location.x > x + 0.5) for o in PR]; cam((0.05, -5.7 + 0.15 * t, 1.6), (0.1, 0, 1.5), 38, 8, (0, 0, 1.4))
    return dict(up=up)


def s61():
    """The first shot again, with the other brother."""
    f = outside("night", moon=(4.6, 15.5), key=560); h, w, S = khouse((1.45, 2.7, 0), 0.72, (), big=True); [shape(k, w, (x, -0.05, 0.05), s) for k, x, s in (("gil", -1.05, 0.86), ("wife", 0.15, 0.74), ("baby", 0.95, 0.48))]; box("wl", (9, 0.5, 1.3), (-4.6, 0.2, 0.65), mat("clay", (0.72, 0.55, 0.36), 0.95), bevel=0.05); box("wls", (9.1, 0.8, 0.24), (-4.6, 0.2, 1.38), SNOW, bevel=0.1); b = make_bo(); b.mask(True); F = puffs(9, (0.9, 0.94, 1.0), 4, "snp"); tl = at(29, 3) - 0.05; C = mat("coat16", COATC, 0.9); fd = empty("fold", (0, -0.62, 1.42), b.body); box("fd1", (0.95, 0.55, 0.3), (0, 0, 0), C, fd, bevel=0.1); box("fd2", (0.97, 0.57, 0.07), (0, 0, 0), mat("coatf", (0.96, 0.9, 0.78), 0.95), fd, bevel=0.02); box("fd3", (0.24, 0.02, 0.2), (0.25, -0.285, 0.0), mat("ptch1", (0.06, 0.28, 0.78), 0.9), fd); shoes(fd, (0, -0.02, 0.16), 0.95); fill((-0.4, -4.6, 2.6), 70, (0.85, 0.9, 1.0), (-0.3, -0.6, 1.4)); lamp("AREA", (0.2, 1.2, 1.9), 40, (1.0, 0.66, 0.34), (-0.4, -3, 0.4), 1.2); AR = dict(armL=(-1.15, 0, -0.18), armR=(-1.15, 0, 0.18))
    def up(t):
        f(t); k = min(1, max(0, (t - tl + 0.42) / 0.42)); q = max(0, t - tl - 0.35)
        if t < tl + 0.35: g_ = bump(t, tl, tl + 0.3); F((-1.0, -1.0, 0.05), (t - tl) / 0.6, 0.55); pk = ramp(t, 0.0, 0.3); b.place((-0.95, 0.95, lerp(-1.9, -0.5, pk)), 0.35 * math.sin(t * 9)) if k <= 0 else b.place((lerp(-1.1, -1.0, k), lerp(0.3, -0.9, k), lerp(1.3, 0, k) + 0.75 * math.sin(PI * k) if k < 1 else 0), 0.35); b.pose(legL=(-0.9 * (1 - k), 0, 0), legR=(0.5 * (1 - k), 0, 0), body_z=-0.18 * g_, body_rot=(0.05, 0, 0), **AR)
        else: b.place((-1.0 + 0.4 * min(q, 1.6), -0.9, 0), 0.85); creep(b, q, 1.25, AR["armL"], AR["armR"], (0, 0, -0.55 * (1 - ramp(q, 0.9, 1.2)) - 0.85 * ramp(q, 0.9, 1.2)), 0.1); F((0, 0, 0), 2, 0.1)
        b.face("neutral" if t < tl + 0.35 else "happy", 0.5, (0.2, 0)) if q < 1.0 else b.face("happy", 0.5, (0, 0))
        cam((-0.05, -8.3 + 0.3 * t, 1.85), (0.0, 0, 1.68), 38, 9, (-0.3, -0.8, 1.3)); kick(t, tl, 0.05)
    return dict(up=up)


def build(s):
    r = globals()[f"s{s}"](); flat_all(); return r


if __name__ == "__main__": run(build, DUR)
