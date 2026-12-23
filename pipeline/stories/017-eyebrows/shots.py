"""Story 017 - NO EXCEPTIONS.  Our own story about an old Korean New Year's Eve belief (sleep, and your eyebrows turn white; parents used to help with flour) and
another real custom (everybody turns a year older with the first bowl of rice cake soup on New Year's morning).  Told by the girl who does the painting.
Rewatch details: there are two bowls on Haru's table in every year from the first night on (12, 14, 18, 19, 23, 27); the flour stands in the corner from
the seventh year on; his name sign has a sun on it; the pencil mark on her side never moves; the sign on her door answers his first sentence.
Mirrors: 0/47, 5/47, 10/51, 13/50, 14/34, 24-26/59, 30/57.  The orange cat of story 010 is in shots 8 and 59."""
import json, os, sys
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.join(HERE, "..", ".."))
from seollal import *  # noqa: F401,F403

P = json.load(open(os.path.join(HERE, "plan.json"))); SC.view_settings.exposure = -0.8
DUR = P["dur"]; D = DUR[SHOT]; T0 = P["starts"][SHOT]; PI = math.pi


def say(who, t): i = int(round((T0 + t) * FPS)); return P["env"][who][i] if 0 <= i < len(P["env"][who]) else 0.0
def at(line, word=0): return P["line"][line] + P["words"][line][word][0] - T0
def pose(c, armL=(0, 0, 0.08), armR=(0, 0, -0.08), **k): c.pose(armL=armL, armR=armR, **k)
def bump(t, a, b): return math.sin(PI * min(max((t - a) / (b - a), 0), 1))
def W(o, p): bpy.context.view_layer.update(); return o.matrix_world @ V3(p)
def breathe(t, a=0.012): return a * math.sin(t * 2.2)


# ---------------- staging ----------------
GX, BX = -0.92, 0.92
def duo(age=6, kind="night", clock_=(11, 58), flour_=None, table=True, **k):
    """The picture that comes back every year: she on the left, he on the right, the table with two bowls between them."""
    home(kind, clock_=clock_, **k); g = make_nari(); b = make_boy17(age); u = two_bowls((0.2, 1.55, 0))[1] if table else None
    if flour_ or (flour_ is None and age >= 7): flour((2.05, 2.35, 0), 0.7)
    return g, b, u
def duocam(t=0.0, push=0.0, z=1.35): cam((0, -6.7 + push * t, 1.95), (0, 0.2, z), 36, 9, (0, 0.2, 1.2))
def stroke(br, a, b, k, tilt=(0.5, 0.35, 0)): br.location = vlerp(a, b, k); br.rotation_euler = tilt


# ---------------- 1. what happens if you fall asleep ----------------
def s0():
    home(key=200, moon=260, warm=90, wx=-0.6); bedding(0.0, 0.0); c = sleeper(0, 0.98); br = brush(None, (0, 0, 0), 0.62)
    def up(t):
        z = 0.56 + 0.012 * math.sin(t * 2.4); c.place((0, 0.95, z - 1.96), 0); c.neck.rotation_euler = (0, 0.04, 0); c.mouths["flat"].hide_render = True; o = c.mouths["open"]; o.hide_render = False; o.scale = (0.06 + 0.02 * math.sin(t * 2.4), 0.02, 0.05 + 0.03 * math.sin(t * 2.4)); a, b = ramp(t, 0.42, 0.78), ramp(t, 1.12, 1.48); c.fr(a, b)
        L_, R_ = W(c.head, (0.36, -0.52, 0.27)), W(c.head, (0.04, -0.52, 0.27)); L2, R2 = W(c.head, (-0.04, -0.52, 0.27)), W(c.head, (-0.38, -0.52, 0.27)); far = V3((1.5, -0.6, 2.3))
        p = far.lerp(R_, ramp(t, 0.05, 0.4)) if t < 0.4 else R_.lerp(L_, a) if t < 0.8 else L_.lerp(L2, ramp(t, 0.8, 1.1)) if t < 1.12 else L2.lerp(R2, b); br.location = p; br.rotation_euler = (-0.55, 0.5 + 0.12 * math.sin(t * 9), 0); cam((0.1, -2.75 + 0.18 * t, 1.55), (0.02, 0.6, 0.78), 38, 5.6, (0, 0.5, 0.9))
    return dict(up=up)


def s1():
    home(key=190, moon=260, warm=110, wx=0.0); PQ = [((0.95, 0.32, 0.5), 0), ((0.3, 0.55, 0.85), 2), ((1.0, 0.75, 0.3), 3)]; H = [(-1.15, 2, 0.8), (0.0, 1, 0.9), (1.12, 3, 0.66)]; C = []
    box("yo", (4.4, 3.3, 0.16), (0, -0.45, 0.08), mat("yo", (0.93, 0.9, 0.95), 0.95), bevel=0.07); box("qlt", (4.5, 2.4, 0.46), (0, -0.9, 0.34), floral("peony17", (0.98, 0.55, 0.62), ((1.0, 0.95, 0.9), (1.0, 0.8, 0.3), (0.95, 0.25, 0.4)), 2.6, 0.3), bevel=0.2, seg=5)
    for x, i, s in H: box("pil", (1.0, 0.5, 0.3), (x, 0.95, 0.32), mat("pilw", (0.98, 0.96, 0.9), 0.9), bevel=0.13); c = sleeper(i, s); c.place((x, 0.8, 0.56 - 2.0 * s), 0); C.append(c)
    g = make_nari(); hold(g); C[0].fr(1); C[1].fr(1)
    def up(t):
        k = ramp(t, 0.25, 0.75); C[2].fr(k); x = lerp(0.62, 0.86, ramp(t, 0.0, 0.5)); g.place((x + 0.35, 1.75, 0), 0.0); pose(g, armR=(-0.75 - 0.22 * k, 0, -0.1), armL=(0.3, 0, 0.5), head=(0.35, 0, -0.1), body_rot=(0.12, 0, 0)); g.face("happy", 0.5, (-0.1, -0.6)); [setattr(c.neck, "rotation_euler", (0.03 * math.sin(t * 2.2 + i), 0, 0)) for i, c in enumerate(C)]
        cam((0, -6.6 + 0.2 * t, 2.9), (0, 0.6, 1.18), 38, 8, (0, 0.8, 0.9))
    return dict(up=up)


def s2():
    home(key=250, moon=300, wx=0.35); g = make_nari(); hold(g); g.hb.location = (0, -0.16, -0.78); g.hb.rotation_euler = (PI, 0, 0); lamp("AREA", (-1.8, -3, 2.6), 60, (1.0, 0.85, 0.7), (0, 0, 1.8), 1.0)
    def up(t):
        k = ramp(t, at(1, 0) - 0.08, at(1, 0) + 0.1); g.place((0, 0, 0), lerp(0.5, 0, ramp(t, 0, 0.25))); pose(g, armR=(-0.4 - 0.5 * k, 0, -0.55), armL=(-0.1, 0, 0.75), head=(0.0, 0.12 * k, -0.1 * k), body_z=0.03 * bump(t, at(1, 0) - 0.05, at(1, 0) + 0.25)); g.face("happy", 0.5, (0, 0)); talk_mouth(g, 1.2 * say("N", t)); cam((0.0, -4.1 + 0.25 * t, 1.75), (0.0, 0, 1.62), 38, 4, (0, -0.3, 1.8))
    return dict(up=up)


def s3():
    sky17("night", moon=(0.4, 12.5), r=5.2); roofline(0); roof_light(); town(((9, -5.5), (15, -3.8), (22, -1.4))); g = make_nari(); hold(g); S = precip("snow", 5, -4, 3, 240, 9)
    def up(t):
        u = t / D; x = lerp(-1.75, 1.7, u); z = 0.25 + 2.1 * math.sin(PI * min(1, u * 1.02)); g.place((x, 0, z), 0.95); g.c = None; g.pose(armL=(-2.7, 0, 0.6), armR=(-2.9, 0, -0.75), legL=(-1.1, 0, 0), legR=(0.8, 0, 0), head=(-0.1, 0, -0.5), body_rot=(0.2, 0, 0)); g.face("joy" if u > 0.2 else "happy", 0.5); g.tears and [setattr(q, "hide_render", True) for q in g.tears]; precip_update(S, t, 1.2, 0.4); cam((0.1, -8.6, 1.6), (0.0, 0, 2.35), 36, 9)
    return dict(up=up)


def s4():
    """Every house: a wall of windows, somebody asleep in each."""
    sky17("night", moon=(-4.4, 17.5), r=2.4); W_ = mat("apt", (0.33, 0.3, 0.55), 0.9); box("apt", (7.4, 1.0, 16), (0, 1.2, 4.0), W_); roof_light(380); F = mat("cwf", (0.95, 0.9, 0.8), 0.6); C = []; G_ = mat("aptg", (1.0, 0.7, 0.36), 1, emit=1.0); n = 0
    for r_ in range(4):
        for q in range(3):
            x, z = -1.45 + 1.45 * q, 0.35 + 1.62 * r_; box("aw", (1.2, 0.2, 1.22), (x, 0.66, z), F, bevel=0.03); plane("awg", 1.04, 1.06, (x, 0.55, z), G_); c = sleeper(n * 5 + r_, 0.62 if n % 4 else 0.52); s = c.root.scale[0]; c.place((x, 0.42, z - 0.06 - 2.28 * s), 0); c.neck.rotation_euler = (0, 0.12 * (-1) ** n, 0); box("asn", (1.34, 0.42, 0.13), (x, 0.42, z - 0.63), SNOW, bevel=0.05); C.append(c); n += 1
    lamp("AREA", (0, -9, 4), 700, (1.0, 0.86, 0.7), (0, 0.5, 2.8), 4)
    box("asm", (7.6, 1.6, 0.4), (0, 0.9, 7.2), SNOW, bevel=0.12); O = [9, 10, 11, 8, 7, 6, 3, 4, 5, 2, 1, 0]
    def up(t):
        for k, i in enumerate(O): C[i].fr(ramp(t, 0.12 + 0.075 * k, 0.2 + 0.075 * k))
        cam((0, -9.6 + 0.5 * t, 3.1), (0, 0.5, 2.75), 38, 11)
    return dict(up=up)


def s5():
    """The rule."""
    home(key=300, moon=120, warm=170, win=False, wall=(0.24, 0.13, 0.3)); B = mat("rb1", (0.45, 0.03, 0.07), 0.6); PG = mat("rbp", (0.98, 0.93, 0.78), 0.85); K = mat("rbk", (0.1, 0.05, 0.05), 0.7); R = mat("rbr", (0.85, 0.03, 0.06), 0.5); e = empty("book", (0, 0, 1.75)); e.rotation_euler = (-0.12, 0, 0); box("bk", (2.5, 0.2, 3.1), (0, 0.12, 0), B, e, bevel=0.06); box("pg", (2.28, 0.06, 2.86), (0, 0, 0), PG, e, bevel=0.02); [box("bkc", (0.4, 0.05, 0.4), (1.08 * x, -0.01, 1.38 * z), GOLD, e, bevel=0.06) for x in (1, -1) for z in (1, -1)]
    text_obj("r1", "THE RULES", 0.27, (0, -0.05, 1.05), K, extrude=0.004, parent=e); box("rl_", (1.7, 0.01, 0.03), (0, -0.04, 0.84), K, e); st = empty("st", (0, -0.06, 0.12), e); text_obj("r2", "NO", 0.62, (0, 0, 0.3), R, extrude=0.012, parent=st); text_obj("r3", "EXCEPTIONS", 0.3, (0, 0, -0.2), R, extrude=0.012, parent=st); [box("sf", s, p, R, st, bevel=0.01) for s, p in (((2.1, 0.02, 0.05), (0, 0, 0.68)), ((2.1, 0.02, 0.05), (0, 0, -0.45)), ((0.05, 0.02, 1.18), (1.05, 0, 0.115)), ((0.05, 0.02, 1.18), (-1.05, 0, 0.115)))]
    st.rotation_euler = (0, -0.09, 0); th = at(2, 6) + 0.12
    def up(t): k = max(0, min(1, (th - t) / 0.12)); st.location.y = -0.06 - 1.6 * k; st.scale = (1 + 0.8 * k,) * 3; show(st, t > th - 0.12); cam((0.25, -5.3 + 0.22 * t, 1.95), (0, 0, 1.7), 40, 6); kick(t, th, 0.07)
    return dict(up=up)


def s6():
    home(key=170, moon=150, warm=150, wx=-1.4); couch((0, 0.7, 0)); c = sleeper(0, 0.92, True); u_ = 0.0; tv = lamp("AREA", (0.5, -3.4, 0.7), 60, (0.4, 0.65, 1.0), (0, 0.5, 1.3), 1.2); r = box("rmt", (0.14, 0.09, 0.42), (0, -0.2, -0.95), mat("rmt", (0.06, 0.06, 0.08), 0.4), c.sh["R"], bevel=0.03); bw = empty("pop", (0, -0.45, 1.05), c.body); cyl("pb", 0.24, 0.32, (0, 0, 0), mat("popb", (0.9, 0.1, 0.12), 0.6), bw, r2=0.33); [sphere("pc", (0.09,) * 3, (0.2 * math.cos(i * 2.4) * (i % 3) / 2, 0.2 * math.sin(i * 2.4) * (i % 3) / 2, 0.2), mat("popc", (1, 0.93, 0.7), 0.8), bw, seg=8) for i in range(9)]
    def up(t): on_c(c, (0.0, 0.25, 0.88), t); c.neck.rotation_euler = (0.12, 0.28 + 0.03 * math.sin(t * 3), 0); c.fr(ramp(t, 0.1, 0.24), ramp(t, 0.22, 0.36)); c.mouths["flat"].hide_render = True; o = c.mouths["open"]; o.hide_render = False; o.scale = (0.08, 0.02, 0.08); tv.data.energy = 60 + 30 * math.sin(t * 23); cam((0.05, -4.6 + 0.3 * t, 1.95), (0, 0.3, 1.72), 38, 5.6, (0, 0.0, 2.0))
    return dict(up=up)


def on_c(c, loc, t=0.0, armL=(-0.5, 0, -0.3), armR=(-0.3, 0, -0.35)): s = c.root.scale[0]; c.place((loc[0], loc[1], loc[2] - 0.98 * s), 0); c.pose(armL=armL, armR=armR, legL=(-1.45, 0, 0.1), legR=(-1.45, 0, -0.1), body_z=0.012 * math.sin(t * 2.2))


def s7():
    sky17("night", moon=(-3.6, 9.5), r=1.6, z=(-14, 30)); town(((9, -1), (15, 0.6)), 7, 0.5, 6); c = cop(); BL = mat("cbl", (0.12, 0.3, 0.75), 0.5); Wt = mat("cwht", (0.93, 0.94, 0.97), 0.6); box("gr", (40, 30, 0.2), (0, 0, -0.1), SNOW); box("cbt", (3.3, 0.5, 1.2), (0, -0.75, 0.6), BL, bevel=0.04); box("cbs", (3.34, 0.52, 0.16), (0, -0.76, 0.78), Wt); box("cbl_", (3.5, 0.7, 0.12), (0, -0.75, 1.24), Wt, bevel=0.03)
    for x in (1, -1): box("cbp", (0.22, 0.5, 4.4), (1.65 * x, -0.55, 2.2), BL, bevel=0.03)
    box("cbr", (3.9, 2.4, 0.5), (0, 0, 4.35), BL, bevel=0.05); box("cbn", (3.8, 2.4, 0.22), (0, 0, 4.7), SNOW, bevel=0.1); box("cbk", (3.3, 0.1, 4.4), (0, 1.0, 2.2), mat("cbk", (0.6, 0.55, 0.5), 0.9)); text_obj("pol", "POLICE", 0.5, (0, -1.22, 4.34), mat("polt", (1, 1, 1), 0.5, emit=0.8)); S_ = [sphere("srn", (0.2, 0.2, 0.2), (0.35 * x, -0.4, 4.95), mat("srn" + str(x), (1.0, 0.05, 0.08) if x > 0 else (0.1, 0.3, 1.0), 0.4, emit=4.0), seg=16) for x in (1, -1)]
    lamp("AREA", (0, -0.6, 4.0), 90, (1.0, 0.86, 0.66), (0, -0.2, 1.8), 1.2); lamp("AREA", (-3, -7, 4), 560, (0.75, 0.82, 1.0), (0, 0, 2), 3)
    def up(t): c.place((0, 0.1, 0), 0); pose(c, armL=(-0.9, 0, -0.45), armR=(-0.9, 0, 0.45), head=(0.16 + 0.05 * math.sin(t * 3), 0.2, 0), body_rot=(0.05, 0, 0)); c.fr(ramp(t, 0.1, 0.24), ramp(t, 0.22, 0.36)); cam((0.1, -6.9 + 0.3 * t, 2.55), (0, 0, 2.62), 36, 8, (0, 0, 2.2))
    return dict(up=up)


def s8():
    home(key=190, moon=200, wx=0.0); e, u = cat((0, 0, 0.4), 1.15); cyl("csh", 1.0, 0.4, (0, 0, 0.2), mat("csh", (0.15, 0.4, 0.75), 0.9), seg=40); ch = next(o for o in e.children if o.name.startswith("ch")); hd = next(o for o in ch.children if o.name.startswith("chd"))
    [setattr(q, "hide_render", True) for q in e.children_recursive if q.name.startswith("cl")]; B = []
    for x in (0.21, -0.21): q = empty("cfr", (x, -0.47, 0.3), ch); q.rotation_euler = (0, -0.12 if x > 0 else 0.12, 0); [box("frb", (0.12, 0.06, 0.1), (0.085 * i, 0, 0.012 * (1 - abs(i))), WBROW, q, bevel=0.02) for i in (-1, 0, 1)]; B.append(q)
    P_ = [o for o in ch.children if o.name.startswith("cpp")]
    def up(t):
        u(t, (0.02, 0, 0.12 * ramp(t, 0.45, 0.7)))
        for q, a in zip(B, (0.08, 0.2)): k = ramp(t, a, a + 0.12); show(q, k > 0.05); q.scale = (max(0.01, k), 1, 1)
        k = 1.0 if t < 0.4 else 0.45; [setattr(o, "scale", (0.05 / k * 0.9, 0.02, 0.1 * (0.8 if k == 1 else 1))) for o in P_]; cam((0.0, -4.0 + 0.35 * t, 1.7), (0, 0, 1.4), 38, 5.6, (0, -0.5, 1.6))
    return dict(up=up)


def s9():
    sky17("night", moon=(-3.4, 14.5), r=2.8); roofline(0); roof_light(); town(((9, -5.5), (15, -3.8), (22, -1.4)), 6); box("chm", (1.5, 1.2, 1.6), (0.75, 0.1, 0.1), mat("cbrick", (0.5, 0.2, 0.15), 0.9), bevel=0.03); box("chs", (1.7, 1.4, 0.24), (0.75, 0.1, 0.98), SNOW, bevel=0.1); c = make_santa(0.86); g = make_nari(); S = precip("snow", 5, -4, 3, 220, 9); C = mat("cook", (0.75, 0.42, 0.14), 0.8); K = mat("cookc", (0.2, 0.08, 0.03), 0.6)
    pl = empty("plt", (0, -0.98, 1.3), c.body); cyl("pl", 0.42, 0.05, (0, 0, 0), mat("plate", (0.97, 0.97, 1), 0.25), pl, r2=0.5)
    for i in range(7): a = i * 1.05; q = 0.24 if i < 6 else 0; o = cyl("ck", 0.17, 0.06, (q * math.cos(a), q * math.sin(a), 0.07 + 0.012 * i), C, pl, seg=20); [sphere("ckc", (0.03,) * 3, (0.08 * math.cos(b), 0.08 * math.sin(b), 0.035), K, o, seg=8) for b in (0.5, 2.5, 4.6)]
    hc = cyl("hc", 0.17, 0.06, (0, -0.42, -0.98), C, c.sh["R"], seg=20, rot=(0.6, 0, 0)); [sphere("ckc", (0.03,) * 3, (0.08 * math.cos(b), 0.08 * math.sin(b), 0.035), K, hc, seg=8) for b in (0.5, 2.5, 4.6)]
    def up(t):
        k = bump(t, 0.3, 1.0); s = 0.86; c.place((0.75, -0.35, 1.05 - 0.98 * s), 0.0); c.pose(armL=(-1.15, 0, -0.3), armR=(-1.3 - 0.75 * k, 0, 0.55 * k + 0.2), legL=(-1.35, 0, 0.12), legR=(-1.35, 0, -0.12), head=(0.05, 0.1 * math.sin(t * 5), 0)); c.face("happy", 0.5, (-0.3, -0.2)); g.place((-1.05, -0.1, 0.02), 0.55); pose(g, head=(-0.02, 0, 0.35), body_z=breathe(t)); g.face("deadpan", 0.5, (0.9, 0.1)); precip_update(S, t, 1.2); cam((-0.05, -7.1 + 0.25 * t, 1.9), (-0.05, 0, 1.5), 37, 9)
    return dict(up=up)


def s10():
    sky17("night", moon=(3.2, 11.5), r=2.0); roofline(0); roof_light(620); town(((9, -5.5), (15, -3.8)), 6); g = make_nari(); S = precip("snow", 4, -3, 3, 260, 9); pl = empty("plt", (0, -0.98, 1.22), g.body); cyl("pl", 0.42, 0.05, (0, 0, 0), mat("plate", (0.97, 0.97, 1), 0.25), pl, r2=0.52); lump = sphere("lmp", (0.42, 0.36, 0.16), (0, 0, 0.6), SNOW, g.head, seg=20); tl = at(4, 5) + 0.12
    def up(t): k = min(1, max(0, (tl - t) / 0.16)); g.place((0, 0, 0), 0); pose(g, armL=(-1.0, 0, -0.42), armR=(-1.0, 0, 0.42), head=(0.1 + 0.12 * bump(t, tl, tl + 0.2), 0, 0)); g.face("deadpan", 0.5, (0, -0.35)); lump.location.z = 0.6 + 2.4 * k; show(lump, t > tl - 0.16); precip_update(S, t, 1.2); cam((0.0, -4.6 + 0.2 * t, 1.95), (0, 0, 1.6), 38, 5.6, (0, -0.2, 1.8))
    return dict(up=up)


# ---------------- 2. the kid who was still awake ----------------
def s11():
    home("night", key=110, moon=300, warm=60, open_=True, wx=0.0); g = make_nari(); hold(g); S = precip("snow", 3, 3.4, 6, 120, 6)
    def up(t): k = ramp(t, 0.0, 0.7); g.place((0.0, lerp(3.4, 2.75, k), lerp(0.2, 1.05, k)), 0.0); g.pose(armL=(-1.2, 0, 0.35), armR=(-0.7, 0, -0.35), legL=(-1.0 * k, 0, 0), legR=(0.1, 0, 0), head=(0.12, 0, 0.35 * math.sin(max(0, t - 0.45) * 7)), body_rot=(0.12, 0, 0)); g.face("happy", 0.5, (0, -0.3)); precip_update(S, t, 1.2); cam((0.35, -3.6 + 0.3 * t, 1.75), (0.0, 2.8, 2.35), 36, 8, (0, 2.7, 2.4))
    return dict(up=up)


def s12():
    home("night", clock_=(11, 58), key=210); u = two_bowls((-0.75, 1.75, 0))[1]; b = make_boy17(6); box("cu", (1.5, 1.3, 0.2), (0.25, 0, 0.1), mat("cush", (0.15, 0.35, 0.75), 0.9), bevel=0.09); J = [cyl("jc", 0.13, 0.34, (x, y, 0.17), mat("jc" + str(i % 2), ((0.1, 0.5, 0.85), (0.95, 0.35, 0.1))[i % 2], 0.35), seg=16) for i, (x, y) in enumerate(((1.35, -0.3), (1.6, 0.05), (1.25, 0.25), (-0.95, -0.5)))]; J[3].rotation_euler = (PI2, 0, 0.6); J[3].location.z = 0.13
    def up(t): sitb(b, (0.25, 0, 0.2), 0.0, t, (0.0, 0, -0.05), (-0.9, 0, -0.45), (-0.9, 0, 0.45)); b.face("stare", t, (0, 0)); k = ramp(t, 0.15, 0.5); cam((lerp(0.0, 0.2, k), lerp(-6.4, -4.0, k) + 0.1 * t, 1.75), (lerp(0.0, 0.22, k), 0.2, lerp(1.45, 1.05, k)), 38, 7, (0.25, 0, 1.0))
    return dict(up=up)


def s13():
    home("night", key=220, wx=-1.3); two_bowls((-0.9, 2.2, 0)); b = make_boy17(6); lamp("AREA", (-1.2, -2.6, 1.8), 34, (1.0, 0.85, 0.7), (0, 0, 1.0), 0.8)
    def up(t): sitb(b, (0, 0, 0.2), 0, t, (-0.06, 0, 0)); b.face("deadpan", 0.5, (0, 0.25)); talk_mouth(b, 1.3 * say("A", t)); cam((0.03, -2.15 + 0.12 * t, 1.12), (0, 0, 0.98), 38, 5.6, (0, -0.3, 1.0))
    return dict(up=up)


def standing(age, t, g, b, look=True):
    g.place((GX, 0, 0), 0.62); b.place((BX, 0, 0), -0.62)


def s14():
    g, b, u = duo(6); hold(g)
    def up(t): standing(6, t, g, b); pose(g, armR=(-0.25, 0, -0.1), head=(0.22, 0, 0.12), body_z=breathe(t)); g.face("shock" if t < 0.45 else "deadpan", 0.5, (0.6, -0.5)); pose(b, armL=(0, 0, 0.12), armR=(0, 0, -0.12), head=(-0.3, 0, -0.1), body_z=breathe(t + 1)); b.face("deadpan", 0.5, (-0.6, 0.5)); duocam(t, 0.2)
    return dict(up=up)


def sun_sign(parent=None, loc=(0, 0, 0), s=1.0):
    """His name sign: HARU, and a sun."""
    e = empty("sgn", loc, parent); e.scale = (s,) * 3; box("sg0", (2.3, 0.14, 1.9), (0, 0, 0), mat("sgw", (0.72, 0.45, 0.2), 0.7), e, bevel=0.12, seg=4); box("sg1", (2.1, 0.06, 1.7), (0, -0.06, 0), mat("sgi", (0.98, 0.9, 0.7), 0.8), e, bevel=0.1, seg=4); Y = mat("sgs", (1.0, 0.55, 0.04), 0.6, emit=0.35); su = empty("ssn", (0, -0.12, 0.32), e); cyl("ssd", 0.27, 0.06, (0, 0, 0), Y, su, rot=(PI2, 0, 0), seg=32); q = empty("ssr", (0, 0, 0), su)
    for i in range(10): a = i * math.tau / 10; o = box("ssy", (0.075, 0.05, 0.17), (0.42 * math.sin(a), 0, 0.42 * math.cos(a)), Y, q, bevel=0.02); o.rotation_euler = (0, a, 0)
    text_obj("sgt", "HARU", 0.52, (0, -0.1, -0.47), mat("sgk", (0.1, 0.45, 0.18), 0.6), extrude=0.03, parent=e); [cyl("sgr", 0.02, 0.98, (0.37 * x, 0.02, 1.3), WOOD, e, seg=8).__setattr__("rotation_euler", (0, -0.88 * x, 0)) for x in (-1, 1)]; sphere("sgn", (0.07,) * 3, (0, -0.02, 1.62), GOLD, e, seg=12); return e, q


def s15():
    home(key=190, win=False, wall=(0.55, 0.72, 0.7), warm=90); e, q = sun_sign(None, (0, 2.6, 1.95)); box("dr", (3.3, 0.16, 6.0), (0, 2.86, 3.0), mat("drw", (0.9, 0.86, 0.76), 0.6), bevel=0.04)
    def up(t): e.rotation_euler = (0, 0.05 * math.sin(t * 4) * math.exp(-t), 0); q.rotation_euler = (0, 0.25 * t, 0); cam((0.35 - 0.1 * t, -2.7 + 0.2 * t, 2.0), (0, 2.6, 1.95), 38, 7)
    return dict(up=up)


def s16():
    """Haru = a day: one page of the calendar, one sun."""
    home(key=200, win=False, wall=(0.35, 0.5, 0.75), warm=90); e = empty("cal", (0, 2.6, 1.85)); box("cl0", (2.1, 0.12, 2.6), (0, 0.02, 0), mat("clb", (0.75, 0.05, 0.08), 0.6), e, bevel=0.05); PG = mat("clp", (0.99, 0.97, 0.9), 0.85); K = mat("clk_", (0.75, 0.03, 0.06), 0.6); box("cl1", (1.9, 0.05, 1.95), (0, -0.06, -0.2), PG, e, bevel=0.02); text_obj("clt", "1", 1.15, (0, -0.1, -0.12), K, extrude=0.006, parent=e); text_obj("clh", "JANUARY", 0.24, (0, -0.1, 0.56), mat("clg", (0.2, 0.2, 0.25), 0.7), extrude=0.004, parent=e)
    pg = empty("pg", (0, -0.12, 0.78), e); q = empty("pgq", (0, 0, 0), pg); box("cl2", (1.9, 0.02, 1.95), (0, 0, -0.98), PG, q); text_obj("clt", "31", 1.15, (0, -0.02, -0.9), mat("clg", (0.2, 0.2, 0.25), 0.7), extrude=0.006, parent=q); text_obj("clh", "DECEMBER", 0.24, (0, -0.02, -0.22), mat("clg", (0.2, 0.2, 0.25), 0.7), extrude=0.004, parent=q); td = at(7, 10)
    def up(t): k = ramp(t, td - 0.1, td + 0.35); pg.rotation_euler = (-2.6 * k, 0.35 * k, 0); pg.location = (0.5 * k, -0.12 - 1.4 * k, 0.78 - 2.6 * k * k); show(pg, k < 0.98); cam((-0.3 + 0.1 * t, -2.6 + 0.16 * t, 1.95), (0, 2.6, 1.85), 38, 7)
    return dict(up=up)


def s17():
    home("night", key=210, wx=0.0); b = make_boy17(6); br = brush(None, (0, 0, 0), 0.6); b.place((0, 0, 0), 0); lamp("AREA", (-1.4, -3, 1.9), 40, (1.0, 0.85, 0.7), (0, 0, 1.1), 0.8); hd = box("hnd", (0.2, 0.22, 0.2), (0, 0, 1.0), KSKIN, br, bevel=0.06); sl = box("hsl", (0.24, 0.6, 0.24), (0, -0.4, 1.1), mat("cf(0.92, 0.08, 0.1)", (0.92, 0.08, 0.1), 0.7), br, bevel=0.04)
    tb = at(8, 2)
    def up(t):
        pose(b, head=(-0.05, 0, 0), body_z=breathe(t, 0.008)); b.face("stare", t, (-0.35 * (t < tb) , 0.35)); p = W(b.head, (-0.2, -0.62, 0.36)); k = ramp(t, 0.0, 0.32); br.location = V3((-1.3, -1.0, 2.2)).lerp(p, k) + V3((0.03 * math.sin(t * 40) * (t > 0.35), 0, 0.02 * math.sin(t * 33))); br.rotation_euler = (0.35, -0.75, 0); cam((0.06, -2.7 + 0.12 * t, 1.42), (0.0, 0, 1.3), 38, 5.6, (0, -0.3, 1.25))
    return dict(up=up)


def waiting(hm, tired):
    home("night", clock_=hm, key=200 - 40 * tired); u = two_bowls((0.28, 1.75, 0))[1]; g = make_nari(); hold(g); b = make_boy17(6)
    def up(t):
        sitg(g, (GX + 0.1, 0, 0), 0.7, t, (0.1 + 0.3 * tired, 0.22 * tired, 0.0), armL=(-0.62, 0, -0.3), armR=(-0.75, 0, 0.2)); sitb(b, (BX - 0.1, 0, 0.0), -0.7, t, (-0.12, 0, 0), (-0.75, 0, -0.45), (-0.75, 0, 0.45)); g.hb.rotation_euler = (-0.5, 0, 0); b.face("stare", t, (-0.5, 0.4))
        g.face("neutral" if not tired else "deadpan", 0.5, (0.6, -0.3)); cam((-0.12, -6.3 + 0.15 * t, 2.0), (-0.12, 0.3, 1.38), 38, 9, (0, 0.2, 1.0))
    return dict(up=up)


def s18(): return waiting((1, 0), 0)
def s19(): return waiting((5, 0), 1)


def s20():
    home("dawn", key=170, warm=50, wx=0.35, open_=True, moon=420); g = make_nari(); hold(g, False); ts = at(9, 6)
    def up(t):
        k = ramp(t, ts - 0.9, ts - 0.55); g.place((-0.35, 1.25, 0), lerp(0.5, 2.45, k) if t < ts + 0.35 else lerp(2.45, 0.35, ramp(t, ts + 0.35, ts + 0.6))); s_ = ramp(t, ts - 0.4, ts); pose(g, armL=(-1.9 * s_, 0, 0.5 * s_), armR=(-1.9 * s_, 0, -0.5 * s_), head=(0.02, 0, 0), body_z=0.1 * abs(math.sin(max(0, t - ts + 0.3) * 9)) * (t > ts - 0.3)); g.face("neutral" if t < ts else "scream", t); cam((0.1, -4.4 + 0.2 * t, 1.9), (0.05, 1.4, 1.85), 36, 6, (-0.3, 1.2, 1.7))
    return dict(up=up)


def s21():
    sky17("dawn", moon=None); roofline(0); roof_light(620); lamp("AREA", (-7, 9, 3), 900, (1.0, 0.5, 0.4), (0, 0, 1.2), 3); town(((9, -5.0), (15, -3.2), (22, -1.0)), 9, 0.2); g = make_nari()
    def up(t): x = lerp(-1.5, 1.1, t / D); g.place((x, 0, 0.02), 1.15); stride(g, t, 1.7, (0.05, 0, -0.55)); g.sh["L"].rotation_euler.x *= 1.5; g.sh["R"].rotation_euler.x *= 1.5; g.body.rotation_euler = (0.24, 0, 0); g.face("shock", 0.5, (0.2, 0)); cam((lerp(-0.3, 0.3, t / D), -7.6, 1.7), (lerp(-0.3, 0.3, t / D), 0, 1.75), 37, 9)
    return dict(up=up)


def s22():
    sky17("dawn", moon=None); roofline(0); roof_light(640); lamp("AREA", (-7, 9, 3), 700, (1.0, 0.5, 0.4), (0, 0, 1.2), 3); town(((9, -5.0), (15, -3.2)), 9, 0.2); e, d, T = home_door((0.1, 0.1, 0), 0.98, ("BACK\nNEXT YEAR",)); g = make_nari(); tc = at(9, 13) - 0.02
    def up(t):
        k = 1 - ramp(t, tc - 0.22, tc); d.rotation_euler = (0, 0, -1.9 * k); u = ramp(t, -0.1, tc - 0.3); g.place((lerp(-1.6, 0.1, min(1, u * 1.4)), lerp(-0.9, 0.35, u), 0.02), lerp(1.9, PI, u)); stride(g, t, 1.6); g.face("shock", 0.5); show(g.root, t < tc - 0.05); g.bb.hide_render = False; T[0].rotation_euler = (0, 0.22 * math.sin((t - tc) * 14) * math.exp(-(t - tc) * 4) if t > tc else 0, 0); cam((-0.25, -7.0 + 0.2 * t, 1.75), (0, 0, 1.72), 37, 9); kick(t, tc, 0.05)
        if t >= tc - 0.05: show(g.root, False)
    return dict(up=up)


# ---------------- 3. every year ----------------
def s23():
    g, b, u = duo(7, clock_=(11, 58), open_=True); hold(g)
    def up(t):
        k = ramp(t, 0.0, 0.4); g.place((lerp(-1.6, GX - 0.05, k), lerp(1.2, 0, k), 0), 0.75); g.pose(armR=(-0.7, 0, -0.1), armL=(0, 0, 0.2), head=(0.12, 0, 0.0), body_z=0.12 * bump(t, 0.05, 0.4)); g.face("happy" if t < 0.62 else "deadpan", 0.5, (0.6, -0.3)); sa = ramp(t, 0.35, 0.6); b.place((BX, 0, 0), -0.55); pose(b, armR=(-2.55 * sa, 0, 0.25 * sa), armL=(0, 0, 0.5), head=(-0.18, 0, 0)); b.face("deadpan", 0.5, (-0.6, 0.4)); duocam(t, 0.12)
    return dict(up=up)


CHX = 0.0
def measured(age, kind="night", upto=None, tl=0.0, twelve=False):
    """Both against the wall, the pencil marks between them."""
    home(kind, win=False, key=250, warm=120, wall=(0.36, 0.62, 0.66)); chart(CHX, 2.86, upto or age, True, twelve); g = make_nari(); b = make_boy17(age); g.place((-0.98, 2.2, 0), 0.06); b.place((0.95, 2.2, 0), -0.06); return g, b
def mcam(t=0.0, push=0.0): cam((0, -3.8 + push * t, 1.75), (0, 2.4, 1.42), 38, 9, (0, 2.3, 1.5))


def year(age):
    g, b = measured(age); br = {7: ((0.95, 0.35, 0.55), 0.3), 8: ((0.3, 0.6, 1.0), 0.2), 9: ((1.0, 0.7, 0.1), 0.1)}[age]
    def up(t):
        k = bump(t, 0.0, 0.3); b.root.scale = (SIZE[age] * (1 - 0.05 * k), SIZE[age] * (1 - 0.05 * k), SIZE[age] * (1 + 0.07 * k)); pose(b, armL=(0, 0, 0.35 * (age == 9) + 0.08), armR=((-2.7, 0, 0.15) if age == 8 else (0, 0, -0.1)), head=(0, 0, -0.08)); b.face({7: "happy", 8: "grin", 9: "happy"}[age], 0.5, (-0.3, 0.2)); pose(g, head=(0.0, 0, 0.12), body_z=breathe(t)); g.face("deadpan", 0.5, (0.7, -0.35 if age < 9 else -0.1)); mcam(t, 0.1); kick(t, 0.0, 0.025)
    return dict(up=up)


def s24(): return year(7)
def s25(): return year(8)
def s26(): return year(9)


def s27():
    g, b, u = duo(9); lamp("AREA", (-1.0, -3.4, 2.2), 40, (1.0, 0.85, 0.7), (0.6, 0, 1.4), 1.0)
    def up(t): g.place((-0.72, 0, 0), 0.75); b.place((0.72, 0, 0), -0.75); pose(g, head=(0.05, 0, 0)); g.face("neutral" if t < 0.9 else "deadpan", 0.6, (0.6, -0.1)); pose(b, armL=(-0.3, 0, 0.1), armR=(-1.0, 0, 0.0), head=(-0.08, 0.16, 0)); b.face("neutral", 0.6, (-0.6, 0.2)); talk_mouth(b, 1.3 * say("B", t)); cam((0.12, -5.0 + 0.15 * t, 1.9), (0.02, 0, 1.55), 38, 7, (0.3, -0.1, 1.6))
    return dict(up=up)


def pop_num(txt, col, size=0.62, parent=None): e = empty("pn", (0, 0, 0), parent); text_obj("pnb", txt, size, (0, 0.05, 0), mat("pnk", (0.05, 0.03, 0.08), 0.8), extrude=0.02, parent=e).data.offset = 0.045; text_obj("pnt", txt, size, (0, -0.02, 0), mat("pn" + str(col), col, 0.5, emit=1.1), extrude=0.02, parent=e); return e


def s28():
    """New Year's morning: everybody at the table turns a year older at once."""
    home("morning", wx=0.0, key=230); tb = low_table((0, 0, 0), False); tb.scale = (1.35, 1.0, 0.85); tb.location = (0, -0.35, 0); U = [ttbowl((x, -0.5 + 0.1 * abs(x), 0.66), None, 0.85)[1] for x in (-1.02, -0.34, 0.34, 1.02)]; R = [(-1.4, 2, 0.74, "71", "72"), (-0.48, 0, 0.92, "38", "39"), (0.5, 1, 0.86, "36", "37"), (1.36, 4, 0.56, "8", "9")]; C = []; tn = at(12, 5)
    for x, i, s, a, b_ in R: c = sleeper(i, s, True); wake(c); style2(c, (0.3, 0.14, 0.05), lash=i in (1, 4), k=(1.4, 1.2)); c.fr(0); C.append((c, x, s, pop_num(a, (1, 1, 1), 0.46), pop_num(b_, (1.0, 0.82, 0.05), 0.56)))
    def up(t):
        for j, (c, x, s, n0, n1) in enumerate(C):
            q = tn + 0.07 * j; c.place((x, 0.75, -0.02 if s > 0.6 else 0.25), -x * 0.12); c.pose(armL=(-0.8, 0, -0.2), armR=(-0.8, 0, 0.2), legL=(-1.45, 0, 0.2), legR=(-1.45, 0, -0.2), body_z=-0.72 + 0.12 * bump(t, q, q + 0.3)); c.face("happy" if t < q else "joy", 0.5 + t); [setattr(o, "hide_render", True) for o in c.tears]; z = c.root.location.z + 3.42 * s - 0.72 * s + 0.12; k = ramp(t, q - 0.04, q + 0.06)
            for n, on in ((n0, t < q), (n1, t >= q)): show(n, on); n.location = (x * 1.02, 0.55, z + 0.12)
            n1.scale = (1 + 0.7 * bump(t, q, q + 0.25),) * 3
        [u(t + i) for i, u in enumerate(U)]; cam((0, -6.9 + 0.12 * t, 2.35), (0, 0.4, 1.3), 38, 9, (0, 0.4, 1.3))
    return dict(up=up)


def s29():
    home("morning", win=False, key=260, warm=160); low_table((0, 0.3, 0), False); e, u = ttbowl((0, 0, 0.77), None, 1.5); sp = empty("sp", (0, 0, 0)); cyl("spn", 0.035, 0.9, (0, 0, 0.45), GOLD, sp, seg=10); sphere("sph", (0.15, 0.045, 0.19), (0, 0, -0.05), GOLD, sp, seg=16); sphere("spr", (0.13, 0.05, 0.09), (0, -0.05, -0.04), mat("ricec", (1, 0.99, 0.96), 0.4, emit=0.12), sp, seg=16)
    def up(t): u(t); k = ramp(t, 0.1, 1.2); sp.location = (0.25, -0.12, 1.42 + 0.55 * k); sp.rotation_euler = (-0.75, 0.55, 0); cam((0.0, -2.5 + 0.12 * t, 2.65), (0.02, 0, 1.38), 38, 6, (0, -0.2, 1.4))
    return dict(up=up)


def s30():
    """The place at the table where nobody sits."""
    home("morning", wx=0.0, key=200, warm=60, open_=True); T_, u = two_bowls((0.0, 0.55, 0), 1.0, True); b = make_boy17(9); box("cu", (1.25, 1.15, 0.18), (-1.0, 0.0, 0.09), mat("cush", (0.15, 0.35, 0.75), 0.9), bevel=0.08); box("cu", (1.25, 1.15, 0.18), (1.0, 0.0, 0.09), mat("cush2", (0.85, 0.3, 0.2), 0.9), bevel=0.08)
    def up(t): u(t); sitb(b, (1.02, 0.1, 0.18), -0.5, t, (0.12, 0, -0.35)); b.face("sad" if t > 0.6 else "neutral", 0.5, (-0.8, -0.3)); cam((0.12, -6.7 + 0.25 * t, 2.2), (0.12, 0.3, 1.25), 38, 8, (0, 0.2, 1.0))
    return dict(up=up)


def s31():
    """Six hundred years of the same photo."""
    home(win=False, key=300, warm=110, wall=(0.2, 0.3, 0.32)); F = GOLD; Y = [("1426", (0.42, 0.3, 0.17)), ("1726", (0.5, 0.42, 0.3)), ("2026", (0.25, 0.5, 0.75))]; G = []; XS = (0.0, 3.0, 6.0)
    for (y, c), x in zip(Y, XS):
        plane("phb", 2.1, 2.9, (x, 3.0, 1.95), mat("phb" + y, c, 0.9)); [box("phf", s, (x + dx, 1.75, 1.95 + dz), F, bevel=0.03) for s, dx, dz in (((2.4, 0.2, 0.16), 0, 1.5), ((2.4, 0.2, 0.16), 0, -1.5), ((0.16, 0.2, 3.0), 1.15, 0), ((0.16, 0.2, 3.0), -1.15, 0))]; box("plq", (1.0, 0.08, 0.34), (x, 1.6, 0.42), GOLD, bevel=0.03); text_obj("plt", y, 0.27, (x, 1.55, 0.42), mat("plk", (0.12, 0.06, 0.02), 0.6), extrude=0.004)
        g = make_nari(0.86); g.place((x, 2.4, 0.12), 0); pose(g, armL=(0, 0, 0.1), armR=(0, 0, -0.1)); g.face("deadpan", 0.5); G.append(g); lamp("AREA", (x, -0.6, 4.3), 60, (1.0, 0.9, 0.75), (x, 2.6, 1.9), 1.0)
    box("low", (16, 0.2, 0.6), (3, 1.82, 0.25), mat("w17" + str((0.2, 0.3, 0.32)), (0.2, 0.3, 0.32), 0.95))
    def up(t):
        a, b_ = at(13, 8) - 0.1, at(13, 9) + 0.25; x = 3.0 * ramp(t, a - 0.45, a - 0.1) + 3.0 * ramp(t, b_ - 0.2, b_ + 0.15); cam((x, -4.3, 1.95), (x, 2.5, 1.72), 38, 8)
        for i, g in enumerate(G): g.neck.rotation_euler = (0, 0.05 * (i - 1), 0)
    return dict(up=up)


def s32():
    home("night", key=230, wx=-1.3); two_bowls((-0.9, 2.0, 0)); flour((1.75, 2.35, 0), 0.7); b = make_boy17(9); lamp("AREA", (-1.4, -3, 2.2), 40, (1.0, 0.85, 0.7), (0, 0, 1.6), 0.9)
    def up(t): b.place((0.05, 0, 0), -0.25); pose(b, head=(-0.06, 0.1, 0), armL=(-0.2, 0, 0.1), armR=(-0.2, 0, -0.1)); b.face("sad", 0.6, (-0.4, 0.15)); talk_mouth(b, 1.3 * say("B", t)); cam((-0.1, -2.95 + 0.15 * t, 1.72), (0.05, 0, 1.58), 38, 5.6, (0.05, -0.3, 1.65))
    return dict(up=up)


def s33():
    home("night", key=150, warm=40, moon=420, wx=-0.2); g = make_nari(); tb = at(15, 0)
    def up(t): k = ramp(t, 0.55, 0.85); g.place((0.15, 1.7, 0), lerp(2.75, 0.35, k * 0.0) if t < 0.5 else lerp(2.75, 0.45, k)); pose(g, armL=(-0.65, 0, -0.35), armR=(-0.65, 0, 0.35), head=(0.12 * ramp(t, tb + 0.6, tb + 1.0), 0, 0), body_z=breathe(t)); g.face("neutral" if t < tb + 0.65 else "sad", 0.5, (0.5, -0.2)); talk_mouth(g, 1.2 * say("N", t)); cam((0.0, -3.0 + 0.12 * t, 1.9), (0.05, 1.7, 1.72), 38, 6, (0.1, 1.5, 1.8))
    return dict(up=up)


# ---------------- 4. eleven ----------------
def s34():
    g, b = measured(11)
    def up(t): k = ramp(t, 0.75, 1.0); pose(b, armL=(0, 0, 0.1), armR=(0, 0, -0.1), head=(0, 0, -0.22 * k)); b.face("happy", 0.5, (-0.6 * k, 0)); pose(g, head=(0, 0, 0.22 * k), body_z=0.05 * bump(t, 1.0, 1.25)); g.face("neutral" if t < 1.0 else "shock", 0.5, (0.6 * k, 0)); mcam(t, 0.35)
    return dict(up=up)


def yawner(big=False):
    home("night", key=220, wx=-1.2); two_bowls((-1.0, 2.0, 0)); flour((1.65, 2.35, 0), 0.7); b = make_boy17(11); lamp("AREA", (-1.4, -3, 2.4), 40, (1.0, 0.85, 0.7), (0, 0, 1.8), 0.9); return b


def s35():
    b = yawner(); ty = at(16, 9)
    def up(t): k = ramp(t, ty - 0.12, ty + 0.12) * (1 - ramp(t, ty + 0.75, ty + 1.0)); b.place((0, 0, 0), -0.1); pose(b, armR=(-2.5 * k, 0, 0.42 * k - 0.06), armL=(0, 0, 0.1), head=(-0.2 * k, 0, 0.05)); yawn(b, k); cam((-0.02, -3.2 + 0.18 * t, 1.92), (0, 0, 1.82), 38, 5.6, (0, -0.3, 1.9))
    return dict(up=up)


def s36():
    home("night", key=70, warm=0, moon=520, wx=0.0); g = make_nari(); hold(g); g.hb.location = (0, -0.16, -0.78); g.hb.rotation_euler = (PI, 0, 0); lamp("AREA", (0.6, -2.6, 0.5), 70, (0.75, 0.55, 1.0), (0, 0, 1.8), 0.8)
    def up(t): k = ramp(t, 0.05, 0.4); g.place((0, 0, 0), 0); pose(g, armR=(-0.5 - 0.7 * k, 0, -0.45), armL=(-0.8 * k, 0, 0.6), head=(0.14, 0, 0)); smug(g); cam((0.05, -3.5 + 0.35 * t, 1.5), (0, 0, 1.72), 38, 5.6, (0, -0.3, 1.8)); kick(t, at(17, 0), 0.03)
    return dict(up=up)


def s37():
    b = yawner(); 
    def up(t): k = ramp(t, 0.12, 0.34); b.place((0, 0, 0), 0.0); pose(b, armR=(-2.7 * k, 0, -0.5 * k - 0.06), armL=(-2.7 * k, 0, 0.5 * k + 0.06), head=(-0.28 * k, 0.05 * math.sin(t * 8) * k, 0), body_z=0.03 * k); yawn(b, 1.25 * k); cam((0.0, -3.7 + 0.3 * t, 1.95), (0, 0, 1.85), 38, 5.6, (0, -0.3, 1.9))
    return dict(up=up)


def s38():
    home("night", key=220, wx=0.4); g = make_nari(); hold(g, False); lamp("AREA", (-1.4, -3, 2.4), 36, (1.0, 0.85, 0.7), (0, 0, 1.8), 0.9)
    def up(t): k = ramp(t, 0.1, 0.36); g.place((0, 0, 0), 0.0); pose(g, armR=(0, 0, -0.08), armL=(-2.4 * k, 0, -0.42 * k), head=(-0.24 * k, 0, 0)); yawn(g, 1.15 * k); cam((0.0, -3.4 + 0.25 * t, 1.95), (0, 0, 1.82), 38, 5.6, (0, -0.3, 1.9))
    return dict(up=up)


def s39():
    home("night", key=210, wx=0.4); g = make_nari(); lamp("AREA", (-1.4, -3, 2.4), 36, (1.0, 0.85, 0.7), (0, 0, 1.8), 0.9)
    def up(t):
        g.place((0, 0, 0), 0.0); pose(g, head=(0.05 + 0.1 * bump(t, 0.6, 1.1), 0.1 * math.sin(t * 2.5), 0)); g.face("deadpan", 0.5, (0, 0)); q = 0.42 if t < 0.55 else 0.42 - 0.25 * bump(t, 0.55, 1.05)
        for e in g.eyes: e.scale = (e.scale[0], e.scale[1], e.scale[2] * q / 0.62)
        cam((0.0, -2.75, 1.92), (0, 0, 1.84), 38, 5.6, (0, -0.3, 1.9))
    return dict(up=up)


def heat(n=7, x=(-1.6, 1.6), y=0.35, col=(1.0, 0.45, 0.08)):
    """Wavy lines that rise from a heated floor."""
    M = mat("heat", col, 0.8, emit=1.3); H = [(wisp(None, 0.55, M, 0.03, 13), lerp(*x, i / (n - 1)), i) for i in range(n)]
    def up(t):
        for o, px, i in H: u = (t * 0.75 + i * 0.37) % 1.0; o.location = (px, y + 0.25 * (i % 2), 0.05 + 0.55 * u); q = math.sin(PI * u); o.scale = (1, 1, max(0.02, q)); show(o, q > 0.08)
    return up


def s40():
    home("night", key=190, warm=190, wx=-1.0, clock_=(4, 30)); two_bowls((0.95, 1.9, 0)); g = make_nari(); H = heat(8, (-1.7, 1.7), -0.55); lamp("AREA", (0, -1.8, 0.25), 30, (1.0, 0.5, 0.15), (0, 0, 0.9), 2.2); t1 = 0.55
    def up(t): k = ramp(t, 0.0, t1); sitg(g, (0, 0.2, lerp(0.75, 0.0, k)), 0.0, t, (0.1 + 0.16 * ramp(t, 0.8, 1.6), 0.14 * ramp(t, 0.7, 1.4), 0), (-0.45, 0, 0.45), (-0.45, 0, -0.45)); g.face("deadpan" if t > 0.75 else "happy", 0.5, (0, -0.6)); H(t); cam((0, -5.2 + 0.25 * t, 1.3), (0, 0.2, 1.12), 38, 7, (0, 0, 1.2))
    return dict(up=up)


def s41():
    home("night", key=180, warm=190, wx=-1.0); two_bowls((1.05, 1.9, 0)); g = make_nari(back=False); wr = wrap(g); b = make_boy17(11); lamp("AREA", (-1.4, -3, 2.0), 30, (1.0, 0.75, 0.5), (0, 0, 1.3), 0.9)
    def up(t):
        sitg(g, (-0.05, 0, 0), 0.0, t, (0.1, 0.1, 0.35 * bump(t, 0.35, 1.3)), (-0.3, 0, -0.35), (-0.3, 0, 0.35)); g.face("deadpan", 0.5, (0.8 * bump(t, 0.3, 1.4), -0.5)); k = ramp(t, 0.1, 0.9); b.place((lerp(0.55, 1.45, k), 1.15, 0), lerp(0.25, 1.35, k)); b.walk(t, 0.55, (0, 0, -0.4)) ; b.face("happy", 0.5, (-0.5, -0.2)); cam((0.0, -4.0 + 0.12 * t, 1.65), (0.05, 0.1, 1.42), 38, 6, (0, -0.2, 1.5))
    return dict(up=up)


def s42():
    """Wait."""
    home("night", key=170, warm=170, wx=-1.0); two_bowls((-0.95, 2.1, 0)); g = make_nari(back=False); wrap(g); b = make_boy17(11); fl = brush(b.sh["R"], (0, -0.16, -0.8), 0.42); fl.rotation_euler = (PI, 0, 0); lamp("AREA", (-1.4, -3, 2.0), 30, (1.0, 0.75, 0.5), (0, 0, 1.3), 0.9); tw = at(20, 0)
    def up(t):
        k = ramp(t, tw + 0.35, D - 0.1); b.place((0.72, 1.25, 0), -0.15); pose(b, armR=(-1.35, 0, 0.0), armL=(0, 0, 0.1), head=(0.05, 0, 0.1)); smug(b, (-0.3, -0.3)); sitg(g, (-0.35, -0.1, 0), 0.0, t, (0.08 + 0.35 * k, 0.1 + 0.3 * k, 0), (-0.3, 0, -0.35), (-0.3, 0, 0.35))
        if t < tw - 0.02: g.face("deadpan", 0.5, (0, -0.4))
        elif t < tw + 0.6: g.face("neutral", 0.62, (0.5, 0.3)); [setattr(e, "scale", (e.scale[0], e.scale[1], e.scale[2] * lerp(1.0, 0.2, ramp(t, tw + 0.2, tw + 0.6)))) for e in g.eyes]
        else: shut(g)
        cam((0.05, -3.7 + 0.1 * t, 1.72), (0.08, 0.2, 1.52), 38, 9, (0, 0.2, 1.5))
    return dict(up=up)


# ---------------- 5. a day ----------------
def s43():
    """Dark. Only the moon in the window."""
    BG.inputs[0].default_value = (0.012, 0.014, 0.04, 1); BG.inputs[1].default_value = 1.0; w = mat("dkw", (0.03, 0.035, 0.09), 1); box("dw", (20, 0.2, 20), (0, 3, 2), w); m = disc(0.42, (0.0, 2.7, 2.35), (0.75, 0.82, 1.0), 0.5); z = [text_obj("zz", "Z", 0.32 + 0.12 * i, (0, 2.5, 0), mat("zzz", (0.6, 0.7, 1.0), 0.7, emit=0.5)) for i in range(3)]
    def up(t):
        for i, o in enumerate(z): u = ramp(t, 0.12 * i, 0.12 * i + 0.3); o.location = (0.35 + 0.42 * i, 2.5, 1.0 + 0.45 * i + 0.15 * t); o.hide_render = u < 0.05; o.scale = (max(0.01, u),) * 3
        cam((0, -4, 1.7), (0, 2.6, 1.7), 38, 8)
    return dict(up=up)


def lying(t, g, x=0.0, y=0.0, k=0.0): g.place((x, y + 0.95, 0.56 - 1.98 * 0.8), 0); g.neck.rotation_euler = (0.0, 0.16 * (1 - k), 0)


def s44():
    home("morning", key=60, warm=0, wx=0.0, moon=120); bedding(0.0, 0.0, False); q = floral("peony17", (0.98, 0.55, 0.62), ((1.0, 0.95, 0.9), (1.0, 0.8, 0.3), (0.95, 0.25, 0.4)), 2.6, 0.3); box("ql", (1.9, 2.7, 0.5), (0, -0.95, 0.36), q, bevel=0.2, seg=5); g = make_nari(back=False); head_only(g); g.white(True); sw = lamp("AREA", (-3.2, -1.2, 1.9), 0, (1.0, 0.66, 0.22), (0, 0.7, 0.85), 0.7); tw = at(21, 1)
    def up(t):
        lying(t, g); k = ramp(t, 0.05, 0.7); sw.data.energy = 330 * k
        if t < tw: shut(g)
        else: wake(g); g.face("neutral", 0.6, (0, 0)); [setattr(e, "scale", (e.scale[0], e.scale[1], e.scale[2] * lerp(0.15, 1.0, ramp(t, tw, tw + 0.3)))) for e in g.eyes]
        [setattr(b, "hide_render", True) for b in g.brows]; g.hb.hide_render = True; cam((0.0, -1.75 + 0.1 * t, 1.62), (0, 0.6, 0.86), 38, 5.6, (0, 0.5, 0.95))
    return dict(up=up)


def s45():
    """Everything was gold."""
    sky17("morning", sun=None); d = disc(3.6, (0.0, 40, 7.4), (1.0, 0.97, 0.75), 3.2); [disc(3.6 * q, (0.0, 41 + i, 7.4), c, 1.7) for i, (q, c) in enumerate(((1.3, (1.0, 0.88, 0.45)), (1.75, (1.0, 0.8, 0.38))))]; R = rays(6.9, 17, 18, (1.0, 0.86, 0.48), 1.7, (0.0, 43.5, 7.4), 1.6); town(((8, -6.8), (13, -5.4), (19, -3.9), (26, -2.2)), 5, 0.0, 9)
    lamp("AREA", (0, 0, 12), 4200, (1.0, 0.76, 0.42), (0, 14, -4), 6); lamp("AREA", (0.4, 9, 6), 900, (1.0, 0.66, 0.22), (0, 0, 1.2), 3); lamp("AREA", (-3, -7, 4), 160, (1.0, 0.75, 0.6), (0, 0, 1.4), 4); box("prch", (14, 5, 0.3), (0, -0.6, -0.15), mat("prch", (0.5, 0.25, 0.1), 0.6)); box("prs", (14, 0.5, 0.2), (0, 1.75, 0.06), SNOW, bevel=0.09)
    [box("rlp", (0.16, 0.16, 1.1), (x, 1.75, 0.55), mat("prch2", (0.62, 0.3, 0.12), 0.6), bevel=0.02) for x in (-3, -1.8, -0.6, 0.6, 1.8, 3)]; box("rlt", (9, 0.24, 0.16), (0, 1.75, 1.12), mat("prch2", (0.62, 0.3, 0.12), 0.6), bevel=0.03); box("rls", (9, 0.26, 0.1), (0, 1.75, 1.24), SNOW, bevel=0.045); g = make_nari(back=False); wrap(g)
    def up(t): k = ramp(t, 0.0, D); g.place((0.0, 0.7, 0), PI); pose(g, armL=(-0.3, 0, -0.3), armR=(-0.3, 0, 0.3), head=(-0.1 * k, 0, 0)); g.face("neutral", 0.5); R.rotation_euler = (0, 0.25 * t, 0); cam((0.0, -5.4 - 0.9 * k, 1.9 + 0.2 * k), (0, 1.8, 2.55), 36, 9, (0, 3, 2.2))
    return dict(up=up)


def s46():
    wall = (0.36, 0.62, 0.66); home("morning", win=False, key=300, warm=140, wall=wall); g = make_nari(back=False); g.white(True); M = mat("mrf", (0.62, 0.3, 0.1), 0.4); WL = mat("w17f", wall, 0.95); y = -0.95; tm = at(22, 4)
    for s, x, z in (((3, 0.1, 9), 2.27, 2.0), ((3, 0.1, 9), -2.27, 2.0), ((1.62, 0.07, 3), 0, 4.32), ((1.62, 0.07, 2), 0, -0.2)): box("mw_", s, (x, y, z), WL)
    for s, x, z in (((0.17, 0.2, 2.05), 0.78, 1.81), ((0.17, 0.2, 2.05), -0.78, 1.81), ((1.73, 0.2, 0.17), 0, 2.83), ((1.73, 0.2, 0.17), 0, 0.8)): box("mfr", s, (x, y - 0.06, z), M, bevel=0.04)
    lamp("AREA", (-0.5, -0.75, 3.0), 40, (1.0, 0.85, 0.6), (0, 0, 1.8), 0.8); shn = [box("shn", (0.07, 0.01, 0.75), (-0.5 + 0.14 * i, y + 0.03, 2.35), mat("shn", (1, 1, 1), 1, emit=0.7), None) for i in range(2)]; [setattr(o, "rotation_euler", (0, 0.5, 0)) for o in shn]
    def up(t):
        k = ramp(t, 0.1, 0.55); g.place((lerp(1.3, 0, k), 0, 0), lerp(0.4, 0, k)); q = ramp(t, tm + 0.1, tm + 0.3); pose(g, armL=(-2.55 * q, 0, -0.32 * q), armR=(-2.55 * q, 0, 0.32 * q), head=(0.03, 0, 0.0)); g.face("neutral" if t < tm else "stare", t, (0, 0.2 if t > tm else 0))
        cam((0, -4.3 + 0.55 * ramp(t, tm, D), 1.86), (0, 0, 1.82), 38, 6, (0, -0.35, 1.85)); kick(t, tm, 0.04)
    return dict(up=up)


def s47():
    home("morning", key=230, warm=70, wx=0.0); b = make_boy17(11); br = brush(b.sh["R"], (0, -0.16, -0.78), 0.5); br.rotation_euler = (PI, 0, 0); fl = flour((0, -0.72, 0.98), 0.72, b.body, True); lamp("AREA", (-1.4, -3, 2.4), 36, (1.0, 0.85, 0.7), (0, 0, 1.8), 0.9); F = puffs(8, (1, 1, 1), 5, "flp"); t0 = at(23, 0); [sphere("fsm", (0.07, 0.015, 0.045), (x, -0.455, z), PAINT, b.head, seg=10) for x, z in ((0.28, -0.12), (-0.05, -0.02))]
    def up(t): k = ramp(t, t0 - 0.25, t0); b.place((0, 0, 0), 0.0); pose(b, armR=(-0.75, 0, -0.55 + 0.1 * math.sin(t * 9) * (t < t0)), armL=(-1.0, 0, -0.42), head=(0.03, 0.1 * k, 0)); b.face("happy", 0.5); talk_mouth(b, 1.25 * say("C", t)); F((-0.8, -0.5, 2.0), ramp(t, t0 - 0.2, t0 + 0.75), 0.24); cam((0.0, -4.2 + 0.25 * t, 1.75), (-0.02, 0, 1.6), 38, 5.6, (0, -0.4, 1.7))
    return dict(up=up)


def s48():
    home("morning", key=230, warm=70, wx=0.35); g = make_nari(back=False); g.white(True); f = flour((0.78, -0.35, 0.72), 0.78, None, True); low_table((0.78, -0.3, 0), False); F = puffs(12, (1, 1, 1), 6, "flp"); th = at(24, 1); lamp("AREA", (-1.4, -3, 2.4), 36, (1.0, 0.85, 0.7), (0, 0, 1.8), 0.9)
    def up(t): k = ramp(t, th - 0.18, th); g.place((-0.6, 0, 0), 0.35); pose(g, armL=(-1.42 * k, 0, -0.5 * k), armR=(0, 0, -0.35 * k), head=(0.05, 0, 0.12)); g.face("shock" if t < th else "angry", t, (0.6, -0.4)); t > th and talk_mouth(g, 1.0 * say("N", t)); F((0.78, -0.4, 1.8), ramp(t, th, th + 1.1), 0.5); f.scale = (0.78, 0.78, 0.78 * (1 - 0.12 * bump(t, th, th + 0.3))); cam((0.05, -4.7 + 0.2 * t, 1.85), (0.05, 0, 1.55), 38, 7, (0, -0.2, 1.6))
    return dict(up=up)


def s49():
    home("morning", key=230, warm=60, wx=-0.6, open_=True); g = make_nari(); g.white(True)
    def up(t): k = ramp(t, 0, 0.55); g.place((lerp(0.8, -0.3, k), lerp(-0.3, 1.0, k), 0), lerp(1.6, 2.4, k)); stride(g, t, 1.6, (0, 0, -0.9)); g.face("shock", 0.5); cam((0.1, -4.4, 1.9), (0.0, 1.0, 1.75), 36, 7, (0, 0.6, 1.6))
    return dict(up=up)


def s50():
    """Her door, in the sun. It says what he said to her on the first night."""
    sky17("morning", sun=(5.2, 8.0), r=2.2); roofline(0); roof_light(620, "day"); town(((9, -5.0), (15, -3.2), (22, -1.0)), 9, 0.0); e, d, T = home_door((0.1, 0.1, 0), 0.98, ("BACK\nNEXT YEAR", "YOU'RE\nLATE")); tf = at(25, 7)
    def up(t): k = ramp(t, tf - 0.15, tf + 0.15); [show(T[i], (k >= 0.5) == bool(i)) for i in (0, 1)]; [setattr(n, "scale", (max(0.03, abs(1 - 2 * k)), 1, 1)) for n in T.values()]; cam((-0.25, -6.6 + 0.45 * t, 1.75), (0.05, 0, 1.72), 37, 9)
    return dict(up=up)


def breakfast(boy=11, steam=False, white=True, wx=0.0, key=215, ty=-0.55):
    """The two of them behind the low table, the sun behind them, one bowl each."""
    home("morning", key=key, warm=70, wx=wx); T_, u = two_bowls((0, ty, 0), 1.0, steam, False); g = make_nari(back=False); g.white(white); b = make_boy17(boy); return g, b, u, T_


def s51():
    home("morning", key=230, warm=80, wx=-0.6); T_ = low_table((0, 0, 0), False); g = make_nari(back=False); g.white(True); e, u = ttbowl((0, 0, 0.77), None, 1.15, False); hd = box("hnd", (0.3, 0.42, 0.26), (0, 0, 0), KSKIN, None, bevel=0.09); sl = box("hsl", (0.4, 1.2, 0.36), (0, 0, 0), mat("Haru17top", (0.1, 0.58, 0.2), 0.6), None, bevel=0.07); ts = at(26, 0)
    def up(t): k = ramp(t, 0.05, ts + 0.25); x = lerp(1.5, 0.28, k); y = lerp(-0.95, -0.5, k); e.location = (x - 0.25, y, 0.77); hd.location = (x + 0.28, y - 0.25, 0.98); hd.rotation_euler = sl.rotation_euler = (0, 0, 0.85); sl.location = (x + 0.85, y - 0.76, 1.0); u(t); sitg(g, (0, 0.95, 0.12), 0, t, (0.24, 0, 0)); g.face("shock" if t > ts else "sad", 0.5, (0.1, -0.7)); cam((0.0, -3.9 + 0.12 * t, 2.15), (0.05, 0.3, 1.2), 38, 7, (0, 0.3, 1.2))
    return dict(up=up)


def s52():
    home("morning", key=225, warm=70, wx=-0.45); b = make_boy17(11); lamp("AREA", (-1.4, -3, 2.2), 36, (1.0, 0.85, 0.7), (0, 0, 1.5), 0.9); lamp("AREA", (1.6, 1.8, 3.0), 60, (1.0, 0.7, 0.3), (0, 0, 1.4), 1.0)
    def up(t): sitb(b, (0.0, 0, 0.12), -0.12, t, (0.02, 0.06 * math.sin(t * 2), 0)); b.face("happy", 0.62, (-0.3, 0)); talk_mouth(b, 1.25 * say("C", t)); cam((-0.05, -3.0 + 0.2 * t, 1.62), (0, 0, 1.36), 38, 5.6, (0, -0.3, 1.45))
    return dict(up=up)


def s53():
    home("morning", win=False, key=260, warm=150); T_ = low_table((0, 0, 0), False); U = [ttbowl((0.5 * x, -0.1, 0.77), None, 1.05)[1] for x in (-1, 1)]; [(cyl("spn", 0.022, 0.5, (0.5 * x + 0.02, -0.72, 0.79), GOLD, seg=8, rot=(PI2, 0, 0)), sphere("sph", (0.08, 0.11, 0.02), (0.5 * x + 0.02, -0.43, 0.79), GOLD, seg=12)) for x in (-1, 1)]
    def up(t): [u(t + i) for i, u in enumerate(U)]; cam((0, -2.35 + 0.1 * t, 4.0 - 0.12 * t), (0, -0.05, 0.6), 38, 7, (0, -0.1, 0.9))
    return dict(up=up)


def past(age):
    """The same picture as every year, but now we look at the table."""
    g, b, u = duo(age, clock_=None, key=170); two = lamp("AREA", (0, 0.3, 3.2), 70, (1.0, 0.85, 0.6), (0, 1.5, 0.6), 0.7); hold(g)
    def up(t): g.place((-1.32, 2.0, 0), 0.5); b.place((1.28, 2.0, 0), -0.5); pose(g, armR=(-0.25, 0, -0.1), head=(0.15, 0, 0.1)); g.face("deadpan", 0.5, (0.6, -0.4)); pose(b, head=(-0.2, 0, -0.1)); b.face("deadpan", 0.5, (-0.6, 0.4)); cam((0, -3.9 + 0.35 * t, 2.1), (0, 1.5, 1.0), 38, 6, (0, 1.35, 0.7)); kick(t, 0, 0.025)
    return dict(up=up)


def s54(): return past(6)
def s55(): return past(7)
def s56(): return past(9)


def s57():
    g, b, u, T_ = breakfast(); ST = []; 
    for c in (g, b): e = empty("sp", (0, -0.42, -0.98), c.sh["R"]); cyl("spn", 0.028, 0.5, (0, 0, 0), GOLD, e, seg=8, rot=(PI2, 0, 0)); sphere("sph", (0.09, 0.12, 0.03), (0, -0.3, 0), GOLD, e, seg=12)
    def up(t):
        u(t); k = 0.5 - 0.5 * math.cos(max(0, t - 0.3) * 3.2); q = 0.5 - 0.5 * math.cos(t * 4.2 + 1); sitg(g, (-0.72, 0.55, 0.12), 0.22, t, (0.12 - 0.05 * k, 0, 0), (-0.75, 0, -0.35), (-1.25 - 0.75 * k, 0, 0.45)); sitb(b, (0.74, 0.55, 0.14), -0.22, t, (0.1, 0, 0), (-0.75, 0, -0.35), (-1.25 - 0.75 * q, 0, 0.45)); g.face("happy", 0.62, (0.2, -0.3)); b.face("happy", 0.62, (-0.5, -0.1)); cam((0.0, -5.6 + 0.25 * t, 1.95), (0, 0.3, 1.3), 38, 9, (0, 0.3, 1.2))
    return dict(up=up)


def s58():
    """She is twelve."""
    home("morning", key=225, warm=80, wx=0.35); g = make_nari(back=False); g.white(True); n0, n1 = pop_num("11", (1, 1, 1), 0.44), pop_num("12", (1.0, 0.82, 0.05), 0.56); tn = at(29, 3) + 0.12; lamp("AREA", (-1.4, -3, 2.2), 36, (1.0, 0.85, 0.7), (0, 0, 1.6), 0.9); tr = sphere("tr", (0.04, 0.035, 0.055), (0, 0, 0), TEAR, g.head, seg=12); W_ = 0.0
    def up(t):
        sitg(g, (0, 0, 0.12), 0, t, (-0.02 + 0.1 * bump(t, 0.1, 0.6), 0, 0)); 
        if t < tn: lids(g, 0.5) if t < 0.5 else g.face("happy", 0.62, (0, 0.2))
        else: g.face("happy", 0.62, (0, 0.85 * ramp(t, tn, tn + 0.15)))
        k = ramp(t, 0.55, 1.5); tr.location = (0.3, -0.46, -0.02 - 0.26 * k); tr.hide_render = t < 0.55; z = 2.5 + 0.03 * math.sin(t * 3)
        for n, on in ((n0, 0.2 < t < tn), (n1, t >= tn)): show(n, on); n.location = (0, -0.1, z)
        n1.scale = (1 + 0.8 * bump(t, tn, tn + 0.28),) * 3; cam((0.0, -3.7 + 0.15 * t, 1.95), (0, 0, 1.72), 38, 5.6, (0, -0.3, 1.6))
    return dict(up=up)


def s59():
    """The mark on her side has moved."""
    g, b = measured(12, "morning", 12, twelve=True); g.root.scale = (0.85,) * 3; g.white(True); show(g.bb, False); e, u = cat((-0.98, 1.15, 0), 0.42); ch = next(o for o in e.children if o.name.startswith("ch")); [setattr(q, "hide_render", True) for q in e.children_recursive if q.name.startswith("cl")]; b.white(True, (0,)); R = mat("chr", (0.85, 0.06, 0.15), 0.6)
    for x in (0.21, -0.21): [box("frb", (0.12, 0.06, 0.1), (x + 0.085 * i, -0.47, 0.3), WBROW, ch, bevel=0.02) for i in (-1, 0, 1)]
    def up(t):
        k = ramp(t, 0.15, 0.4); g.place((-0.88, 2.2, 0), 0.06); pose(g, armL=(0, 0, 0.15), armR=(0, 0, -0.1), head=(0, 0, 0.2 * k), body_z=0.09 * bump(t, 0.2, 0.55) + 0.05 * bump(t, 0.55, 0.8)); g.face("grin", 0.5); pose(b, head=(0, 0, -0.2 * k), armL=(0, 0, 0.1), armR=(-2.8 * k, 0, -0.3 * k), body_z=0.09 * bump(t, 0.3, 0.65)); b.face("grin", 0.5); u(t, (0, 0, 0.1)); mcam(t, 0.2)
    return dict(up=up)


def build(s):
    r = globals()[f"s{s}"](); flat_all(); return r


if __name__ == "__main__": run(build, DUR)
