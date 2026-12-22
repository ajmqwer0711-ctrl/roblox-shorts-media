"""Story 011 - ONE ENEMY.  Our own story about a real old belief ("sleep with a fan on and you die") and what grandma did instead.
Rewatch details: the paper fan is already tucked in her waistband in the very first shot, lies on the floor every morning, and there is one more
turn of bandage on her wrist each time we see it.  Shots 0/46, 1/47, 10/48 and 31/49 mirror each other."""
import json, os, sys
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.join(HERE, "..", ".."))
from korea_home import *  # noqa: F401,F403

P = json.load(open(os.path.join(HERE, "plan.json")))
SC.view_settings.exposure = -0.8
DUR = P["dur"]; D = DUR[SHOT]; T0 = P["starts"][SHOT]; CLICK = {10: 0.38, 27: 0.4, 48: 0.42}


def say(who, t): i = int(round((T0 + t) * FPS)); return P["env"][who][i] if 0 <= i < len(P["env"][who]) else 0.0
def at(line, word=0): return P["line"][line] + P["words"][line][word][0] - T0
def pose(c, armL=(0, 0, 0.08), armR=(0, 0, -0.08), **k): c.pose(armL=armL, armR=armR, **k)


# ---------------- sets ----------------
def doorway(bright=1.5, fill=130, warm=(1.0, 0.8, 0.5)):
    """Wall with an open sliding door; light from the corridor behind it. Returns the sliding panel (x 0 = closed)."""
    BG.inputs[0].default_value = (0.05, 0.07, 0.16, 1); BG.inputs[1].default_value = 0.9; W = mat("wallp", (0.3, 0.5, 0.52), 0.95); box("floor", (16, 20, 0.2), (0, 0, -0.1), mat("jang", (0.78, 0.55, 0.24), 0.3))
    for x in (1, -1): box("dw", (6, 0.3, 11), (x * 4.15, 3.2, 5.0), W); box("dp", (0.2, 0.42, 3.75), (x * 1.22, 3.15, 1.87), WOOD, bevel=0.02)
    box("dt", (2.6, 0.3, 8), (0, 3.2, 7.75), W); box("dl", (2.7, 0.42, 0.2), (0, 3.15, 3.7), WOOD, bevel=0.02); plane("corr", 6, 6, (0, 5.6, 2.4), mat("corr", warm, 1, emit=bright)); box("cf", (6, 3, 0.2), (0, 4.6, -0.1), mat("jang", (0.78, 0.55, 0.24), 0.3))
    lamp("AREA", (0, 5.2, 3.4), 420, warm, (0, -2, 0.6), 1.8); lamp("AREA", (-1.6, -7, 4.4), fill, (0.72, 0.8, 1.0), (0, 0, 1.4), 5); e = empty("slide", (0, 3.05, 0)); paper_door_one(e); return e


def paper_door_one(e):
    P_ = mat("paperd", (0.95, 0.88, 0.72), 0.9, emit=0.55, emit_col=(1.0, 0.8, 0.5)); plane("ppd", 2.3, 3.6, (0, 0, 1.8), P_, parent=e)
    for x in (-1.12, 1.12): box("pf", (0.12, 0.1, 3.6), (x, -0.04, 1.8), WOOD, e)
    for i in range(1, 4): box("pv", (0.04, 0.04, 3.6), (-1.12 + i * 0.56, -0.04, 1.8), WOOD, e)
    for i in range(0, 9): box("ph", (2.3, 0.04, 0.04), (0, -0.04, 0.05 + i * 0.44), WOOD, e)


def foot(pants=True, s=1.0, parent=None):
    """A bare foot with a very capable big toe. Origin = under the big toe, leg goes back and up."""
    e = empty("foot", (0, 0, 0), parent); e.scale = (s,) * 3; box("ft", (0.5, 0.9, 0.24), (0.12, 0.52, 0.2), KSKIN, e, bevel=0.11, seg=5); N = mat("nail", (1.0, 0.8, 0.75), 0.3)
    for i, (x, r) in enumerate(((0, 0.12), (0.13, 0.085), (0.225, 0.078), (0.305, 0.07), (0.375, 0.062))):
        sphere("toe", (r, r * 1.5, r), (x - 0.03, 0.05 + 0.035 * i, 0.13), KSKIN, e, seg=14)
        if i == 0: sphere("nl", (0.06, 0.06, 0.02), (x - 0.03, -0.05, 0.235), N, e, seg=10)
    lg = cyl("lgs", 0.2, 0.7, (0.12, 0.85, 0.6), KSKIN, e, rot=(-0.35, 0, 0), seg=18)
    if pants: cyl("lgp", 0.34, 1.5, (0.12, 1.2, 1.35), floral("momppe", (0.32, 0.06, 0.46), ((1.0, 0.3, 0.5), (1.0, 0.75, 0.2), (0.4, 0.85, 0.9)), 5.0, 0.2), e, rot=(-0.35, 0, 0), seg=20)
    else: cyl("lgb", 0.21, 1.6, (0.12, 1.25, 1.4), KSKIN, e, rot=(-0.35, 0, 0), seg=18)
    return e


def bow(f, k): f.neck.rotation_euler = (0.95 * k, 0, 0); f.neck.location.z = f.h - 0.1 * k


def flutter(c, t, k=1.0):
    """Hair in the wind."""
    for i, o in enumerate(x for x in c.head.children if "_tuft" in x.name): o.rotation_euler = (0.35 - 0.35 * k * (0.5 + 0.5 * math.sin(t * 13 + i * 2)), 0.3 * k * math.sin(t * 11 + i), o.rotation_euler[2])


def fanning(g, t, sp=1.0, k=1.0, x=0.0, up=-1.12, tilt=1.28):
    """Grandma's right arm waves the paper fan over the bed."""
    a = math.sin(t * 5.2 * sp); g.sh["R"].rotation_euler = (up + 0.06 * a, 0.0, x + 0.5 + 0.18 * a * k); wave_fan(g, g.fan, (0.12, tilt + 0.36 * a * k, 0.12))


def night_scene(moon=(0.4, 0.4), age=15, g_hair=GREY, vest=(0.05, 0.45, 0.42), quilt=True, patches=4):
    """The shot the whole story is about: she sits by the bed and fans him in the moonlight. Returns grandma, boy, moon, electric fan."""
    m = bedroom(120, 230, 26, win=(-0.75, 3.02, 3.35), ward=False); m.location.x = -0.75 + moon[0]; m.location.z = 3.35 + moon[1]; q = bedding(0.75, 0.55, quilt); s = {15: 0.98, 10: 0.72, 5: 0.55, 0: 0.5}[age]; b = make_boy(s); head_only(b)
    b.place((0.75, 1.5, 0.62 - 2.0 * s), -0.08); g = make_halmi(g_hair, 0.76 + (15 - age) * 0.008, vest); g.place((-1.0, 1.05, 0), 0.62); show(g.fan, True); g.patches(patches); return g, b, m


def sit_down(c, z=-0.72, t=0.0): c.pose(armL=(-0.75, 0, -0.1), armR=(-0.75, 0, 0.1), legL=(-1.45, 0, 0.3), legR=(-1.45, 0, -0.3), head=(0.1, 0, 0), body_z=z + 0.008 * math.sin(t * 2.2))


# ---------------- 1. the enemy ----------------
def duel(c, k_hair=True):
    """Seen from behind the fan: somebody in the doorway, ready to draw."""
    e = doorway(1.6, 190); e.location.x = 2.25; f = EFan((0.86, -1.7, 0), 0.98); f.root.rotation_euler = (0, 0, math.pi - 0.25); c.place((-0.42, 1.9, 0), 0.0); lamp("AREA", (-2.6, -1.5, 3.2), 160, (1.0, 0.85, 0.7), (-0.2, 1.9, 1.4), 1.5); return f


def s0():
    g = make_halmi(); show(g.tucked, True); f = duel(g)
    def up(t):
        tw = 0.06 * math.sin(t * 34) * (t > 0.3); g.pose(armL=(-0.12, 0.0, 0.5 + tw), armR=(-0.12, 0, -0.5 - tw), legL=(0, -0.2, 0), legR=(0, 0.2, 0), head=(0.16, 0, 0)); g.face("deadpan", 0.5); squint(g, 0.55); f.up(t, 1, 0.18 * math.sin(t * 2.0)); cam((0.62 - 0.1 * t, -6.7 + 0.5 * t, 1.0), (0.02, 1.9, 1.42), 49, 5.6, (0, 1.9, 1.6))
    return dict(up=up)


def s1():
    e = doorway(0.95, 60); e.location.x = 2.25; g = make_halmi(); g.place((0, 1.9, 0)); lamp("AREA", (-0.9, -1.8, 2.3), 70, (1.0, 0.86, 0.7), (0, 1.9, 1.85), 1.0)
    def up(t): g.pose(head=(0.12, 0, 0)); g.face("deadpan", 0.5); squint(g, lerp(0.75, 0.3, ramp(t, 0.12, 0.4))); cam((0.02, -1.2 + 0.14 * t, 1.86), (0.0, 1.9, 1.9), 62, 8)
    return dict(up=up)


def s2():
    bedroom(70, 210, 40); f = EFan((0, 0, 0), 1.25); lamp("AREA", (-1.4, -3, 2.4), 70, (0.75, 0.85, 1.0), (0, 0, 1.6), 1.2)
    def up(t): k = ramp(t, 0.1, 0.62); f.up(t, 1, lerp(-1.25, 0.0, k) + 0.02 * math.sin(t * 40), 0.08 * k); cam((0.05, -3.5 + 0.35 * t, 1.35), (0, 0, 1.68), 42, 5.6, (0, -0.3, 1.6))
    return dict(up=up)


def s3():
    BG.inputs[0].default_value = (1.0, 0.86, 0.6, 1); BG.inputs[1].default_value = 0.75; box("floor", (30, 30, 0.2), (0, 0, -0.1), mat("yel", (1.0, 0.66, 0.12), 0.9)); box("bk", (30, 0.3, 30), (0, 5, 8), mat("yel", (1.0, 0.66, 0.12), 0.9)); G = []
    for i, (x, y, hc, v, s) in enumerate(((0, -1.0, GREY, (0.05, 0.45, 0.42), 0.76), (-1.25, 0.1, (0.05, 0.04, 0.05), (0.85, 0.15, 0.25), 0.82), (1.25, 0.1, (0.82, 0.82, 0.86), (0.25, 0.25, 0.75), 0.72), (-0.72, 1.35, (0.35, 0.2, 0.14), (0.95, 0.5, 0.1), 0.98), (0.78, 1.35, (0.62, 0.55, 0.75), (0.3, 0.6, 0.2), 0.94))):
        g = make_halmi(hc, s, v, "H" + str(i)); g.place((x, y, 0)); G.append(g)
    lamp("SUN", (0, 0, 9), 2.0, (1, 0.96, 0.88), rot=(0.75, -0.35, 0.2), angle=0.3); lamp("AREA", (-2, -7, 4), 160, (1, 0.95, 0.9), (0, 0, 1.4), 5); t1 = at(2, 3)
    def up(t):
        for i, g in enumerate(G): n = max(0.0, math.sin((t - 0.35) * 7.0)) * (t > 0.35); g.pose(armL=(-1.2, 0, -0.75), armR=(-1.2, 0, 0.75), head=(0.05 + 0.3 * n, 0, 0)); g.face("deadpan", 0.5); squint(g, 0.6)
        cam((0, -7.0 + 0.35 * t, 1.75), (0, 0, 1.3), 38, 8)
    return dict(up=up)


def bedshot(on=True, warm=22, fanx=-1.05):
    """Boy in bed (head only), electric fan next to him."""
    bedroom(135, 210, warm); q = bedding(0.45, 0.6); b = make_boy(); head_only(b); b.place((0.45, 1.55, 0.62 - 1.96), -0.12); f = EFan((fanx, 1.15, 0), 0.92, h=1.45); f.root.rotation_euler = (0, 0, 0.55); return b, f


def s4():
    b, f = bedshot(); L = lamp("AREA", (-0.6, -1, 3), 30, (1.0, 0.9, 0.8), (0.45, 1.3, 0.6), 1)
    def up(t): b.neck.rotation_euler = (-0.45, 0.1, -0.1); b.face("joy", 0.5); [setattr(q, "hide_render", True) for q in b.tears]; flutter(b, t); f.up(t, 1, 0.35 * math.sin(t * 1.6)); cam((0.1, -5.0 + 0.5 * t, 3.0), (0.0, 0.9, 1.05), 40, 5.6)
    return dict(up=up)


def torch(line, near):
    BG.inputs[0].default_value = (0.01, 0.012, 0.03, 1); BG.inputs[1].default_value = 0.6; g = make_halmi(); g.place((0, 0, 0)); lamp("AREA", (0, -1.15, 0.55), 26, (1.0, 0.9, 0.6), (0, -0.2, 2.0), 0.35); lamp("AREA", (1.6, 1.4, 2.8), 34, (0.4, 0.55, 1.0), (0, 0, 1.9), 0.8); lamp("AREA", (-0.6, -4, 2.6), 9, (0.7, 0.8, 1.0), (0, 0, 1.8), 1)
    def up(t): k = say("G", t); g.pose(head=(0.1 - 0.05 * near, 0.06 * near, 0)); g.face("deadpan", 0.5); squint(g, 0.8 - 0.25 * near); talk_mouth(g, k); cam((0.05, (-2.7 if not near else -1.95) + 0.25 * t, 1.62), (0, 0, 1.92 if not near else 1.86), 50, 5.6)
    return dict(up=up)


def s5(): return torch(3, 0)
def s7(): return torch(5, 1)


def s6():
    bedroom(135, 190, 45); bedding(0, 0.6); b = make_boy(); b.place((0, 1.2, -0.62), 0.0); [setattr(o, "hide_render", True) for p in b.hip.values() for o in p.children_recursive]
    def up(t): k = say("N", t); b.pose(armL=(0, 0, 0.1), armR=(-2.7 * ramp(t, 0.02, 0.18), 0, -0.25), head=(-0.05, 0, 0.12 * math.sin(t * 9))); b.face("stare", t); talk_mouth(b, k); cam((0.1, -4.2 + 0.3 * t, 1.9), (0, 1.0, 1.62), 40, 5.6)
    return dict(up=up)


# ---------------- 2. the war ----------------
def s8():
    bedroom(130, 200, 60); b = make_boy(); b.place((0.6, 0.12, 0), -1.0); f = EFan((-0.72, -0.2, 0), 1.0); f.root.rotation_euler = (0, 0, 0.95); t1 = at(6, 4)
    def up(t):
        k = ramp(t, t1 - 0.25, t1); sit_down(b, t=t); b.sh["R"].rotation_euler = (-0.5 - 0.62 * k + 0.12 * ramp(t, t1, t1 + 0.12), 0, -0.35 + 0.3 * k); on = 1 if t > t1 else 0; f.up(t, on, 0, -0.05 * on); b.face("happy" if not on else "joy", 0.5, (-0.5, -0.4)); [setattr(q, "hide_render", True) for q in b.tears]; b.neck.rotation_euler = (0.32 - 0.5 * on, 0, 0.0); flutter(b, t, 1.3 * on)
        cam((0.0, -6.0 + 0.2 * t, 1.75), (0, 0, 1.2), 40, 5.6)
    return dict(up=up)


def silhouette(tip=False):
    e = doorway(2.4, 34); g = make_halmi(); g.place((0, 3.85, 0)); t1 = 0.05
    def up(t):
        k = ramp(t, t1, t1 + 0.35); e.location.x = 2.28 * k
        if tip: s_ = math.sin(t * 9); r_ = ramp(t, 0.26, 0.55); g.place((-0.1 + 0.05 * s_, 4.3 - 2.0 * t, 0)); g.pose(armL=(-0.9 * r_, 0, 0.42 + 0.08 * r_), armR=(-0.9 * r_, 0, -0.42 - 0.08 * r_), legL=(-0.5 * max(0, s_), 0, 0), legR=(-0.5 * max(0, -s_), 0, 0), head=(0.15, 0, 0.1 * s_), body_z=0.06 * abs(s_))
        else: g.pose(armL=(0, 0, 0.42), armR=(0, 0, -0.42), legL=(0, -0.14, 0), legR=(0, 0.14, 0), head=(0.12, 0, 0))
        g.face("deadpan", 0.5); squint(g, 0.55); cam((0.3, -3.6 + (0.5 * t if not tip else 0), 0.55), (0, 2.9, 1.42), 40, 5.6)
    return dict(up=up)


def s9(): return silhouette()
def s26(): return silhouette(True)


def toe(pants=True, wide=False):
    """The most famous move of every Korean grandma: switching the fan off with a toe."""
    bedroom(95, 210, 60); f = EFan((0, 0, 0), 1.0); f.root.rotation_euler = (0, 0, 0); ft = foot(pants, 0.62 if pants else 0.78); ft.rotation_euler = (0.55, 0, math.pi - 0.75); c = CLICK[SHOT]; lamp("AREA", (-1.6, -2.2, 1.6), 24, (1.0, 0.85, 0.7), (-0.2, -0.3, 0.3), 0.7)
    def up(t):
        k = ramp(t, c - 0.3, c); off = t >= c; ft.location = (-0.235 - 0.45 * (1 - k), -0.32 - 0.55 * (1 - k), 0.155 + 0.75 * (1 - k) - 0.03 * off); f.up(t if not off else c, 0 if off else 1); f.spin.rotation_euler.y = c * 21 + 5.0 * (1 - math.exp(-3.0 * max(0, t - c))) if off else t * 21
        if off: bow(f, 0.12 * ramp(t, c, c + 0.3) if not wide else 0.55 * ramp(t, c + 0.15, c + 1.0))
        if wide: cam((0.75, -4.3 + 0.12 * t, 1.25), (0.0, 0, 1.0), 38, 5.6)
        else: cam((0.45, -3.0 + 0.1 * t, 1.05), (-0.32, -0.12, 0.62), 42, 4)
    return dict(up=up)


def s10(): return toe()


def s11():
    bedroom(130, 190, 70); f = EFan((0, -0.5, 0), 1.0); T = mat("tape", (0.62, 0.64, 0.68), 0.35, metal=0.2); r = random.Random(1)
    for i in range(9): o = box("tp", (0.95, 0.16, 0.012), (r.uniform(-0.12, 0.12), -0.78 + r.uniform(-0.08, 0.1), 0.215 + 0.012 * i), T, None, bevel=0.0); o.rotation_euler = (r.uniform(-0.12, 0.12), r.uniform(-0.15, 0.15), r.uniform(-0.9, 0.9))
    b = make_boy(); b.place((1.0, 0.75, 0), -0.4)
    def up(t): sit_down(b, t=t); b.sh["R"].rotation_euler = (-1.35, 0, 0.35); b.face("happy", 0.5, (-0.5, -0.5)); b.neck.rotation_euler = (0.2, 0.12, -0.1); f.up(t, 1); flutter(b, t, 0.4); cam((0.35, -5.6 + 0.3 * t, 1.35), (0.42, -0.2, 1.02), 40, 5.6, (0.4, -0.3, 1))
    return dict(up=up)


def scissors(parent=None):
    e = empty("scis", (0, 0, 0), parent); S = mat("blade", (0.85, 0.88, 0.92), 0.3, emit=0.25); O = mat("shand", (1.0, 0.35, 0.05), 0.4); A = []
    for s in (1, -1): a = empty("sa", (0, 0.01 * s, 0), e); box("bd", (0.13, 0.03, 1.15), (0.045 * s, 0, 0.55), S, a, bevel=0.012); ring("hd", 0.17, (0.13 * s, 0, -0.38), O, a, 0.05); box("hs", (0.07, 0.04, 0.3), (0.05 * s, 0, -0.14), O, a, bevel=0.01).rotation_euler = (0, -0.25 * s, 0); A.append((a, s))
    return e, lambda k: [setattr(a, "rotation_euler", (0, 0.42 * k * s, 0)) for a, s in A]


def s12():
    e = doorway(1.7, 120); e.location.x = 2.28; g = make_halmi(); g.place((-0.1, 1.2, 0)); s_, snip = scissors(g.sh["R"]); s_.location = (0, -0.35, -0.85); s_.rotation_euler = (1.6, 0, 0); lamp("AREA", (-2.0, -2.6, 3.0), 110, (1.0, 0.9, 0.8), (0, 1.2, 1.4), 1.2); GL = [box("gl", (0.02, 0.02, 0.5), (0, 0, 0), WHITE_E) for _ in "ab"]
    def up(t):
        k = ramp(t, 0.0, 0.22); sn = 0.5 + 0.5 * math.cos((t - 0.42) * 15) if 0.42 < t < 1.27 else 1.0; g.pose(armL=(0, 0, 0.35), armR=(-1.55 * k - 0.1, 0, 0.42), head=(0.1, 0, 0), legL=(0, -0.12, 0), legR=(0, 0.12, 0)); snip(sn); g.face("evil" if t > 0.3 else "deadpan", 0.5)
        for o, r in zip(GL, (0, math.pi / 2)): q = math.sin(math.pi * min(1, max(0, (t - 0.2) / 0.22))); o.location = (-0.42, -0.35, 2.05); o.rotation_euler = (0, r + 0.4, 0); o.scale = (1, 1, max(0.01, q))
        cam((0.1, -3.9 + 0.35 * t, 1.55), (-0.08, 1.0, 1.42), 38, 5.6)
    return dict(up=up)


def s13():
    bedroom(135, 210, 45); bedding(0.1, 0.6); b = make_boy(0.98); head_only(b); b.place((0.52, 1.55, 0.62 - 1.96), -0.05); Q = floral("peony", (0.95, 0.32, 0.5), ((1.0, 0.9, 0.92), (1.0, 0.72, 0.3), (0.98, 0.95, 0.75)), 2.3, 0.3); d = sphere("lump", (0.72, 0.72, 0.95), (-0.42, 0.35, 0.55), Q, seg=32); d2 = sphere("lump2", (0.85, 0.95, 0.5), (-0.35, 0.1, 0.45), Q, seg=28); R = [box("re", (0.17, 0.05, 0.08), (0, 0, 0), mat("fled", (1.0, 0.02, 0.02), 0.5, emit=6.0), bevel=0.02) for _ in "ab"]
    def up(t):
        v = 0.02 * math.sin(t * 70); p = 0.28 * math.sin(t * 2.6); d.scale = (0.72 + v, 0.72 - v, 0.95 + v + 0.05 * math.sin(t * 9)); d.location.x = -0.42 + 0.015 * math.sin(t * 61)
        for o, x in zip(R, (1, -1)): a = p + 0.17 * x; o.location = (d.location.x + 0.73 * math.sin(a), 0.35 - 0.7 * math.cos(a), 0.92); o.rotation_euler = (0, -0.42 * x, a)
        b.neck.rotation_euler = (-0.42, 0, 0.0); b.face("neutral", 0.5, (math.sin(t * 3.2), 0.4)); cam((0.0, -4.6 + 0.25 * t, 2.55), (0.02, 0.6, 1.02), 40, 5.6)
    return dict(up=up)


def s14():
    bedroom(140, 190, 70); bedding(0.62, 0.6, False); b = make_boy(); b.place((1.0, 0.75, 0.18), -0.3); f = EFan((0.12, 0.85, 0.2), 0.9, h=1.3); f.root.rotation_euler = (0, 0, -0.1); g = make_halmi(); g.place((-0.98, 0.15, 0), 0.85); t1 = at(9, 3)
    def up(t):
        sit_down(b, t=t); q = ramp(t, 0.1, 0.5); b.neck.rotation_euler = (0.42 * q, 0, 0.1); b.face("sad", 0.5, (-0.5, -0.4 + 0.5 * (t < 0.4))); f.up(0.3, 1, mean=-0.8); bow(f, 0.6 * q); k = ramp(t, t1 - 0.12, t1 + 0.06); g.pose(armR=(0, 0, -0.1), armL=(-1.5 - 0.25 * math.sin(t * 16) * (1 - k), 0, 0.1 - 0.9 * k), head=(0.05, 0, 0.0)); g.face("angry", 0.5, (0.3, 0)); talk_mouth(g, say("G", t)); cam((0.0, -6.3 + 0.2 * t, 2.0), (0.04, 0.4, 1.15), 39, 5.6)
    return dict(up=up)


def police_cap(d):
    e = empty("pcap", (0, -0.05, 0.42), d.head); K = mat("pcap", (0.04, 0.09, 0.3), 0.6); cyl("pc", 0.42, 0.2, (0, 0.05, 0.08), K, e, r2=0.52, seg=28); cyl("pb", 0.43, 0.1, (0, 0.05, 0.0), BLACK, e, seg=28); box("pv", (0.62, 0.3, 0.04), (0, -0.42, -0.04), BLACK, e, bevel=0.02); sphere("pg", (0.08, 0.03, 0.09), (0, -0.44, 0.1), mat("gold", (1.0, 0.7, 0.1), 0.3, metal=0.6), e); return e


def s15():
    bedroom(135, 190, 60); f = EFan((0.78, 0.5, 0), 1.2, h=1.75); f.root.rotation_euler = (0, 0, -0.2); d = Dog("Kong", 1.0); mega(d, d.head, -0.392, 0.2, 0.12, -0.2, 0.85); d.place((-0.3, -0.35, 0)); police_cap(d)
    def up(t): d.pose(t, 0, (0.0, 0, 0.12 * math.sin(t * 5))); d.face("angry", 0.5, (0.8 * math.sin(t * 5), 0)); d.tongue.hide_render = True; f.up(t, 1); cam((0.1, -5.5 + 0.5 * t, 1.15), (0, 0, 1.3), 40, 5.6, (0, -1, 1.3))
    return dict(up=up)


def sausage(parent=None, loc=(0, 0, 0)):
    e = empty("saus", loc, parent); M = mat("saus", (0.75, 0.16, 0.07), 0.25); cyl("sg", 0.13, 0.55, (0, 0, 0), M, e, seg=18); [sphere("se", (0.13,) * 3, (0, 0, z), M, e, seg=16) for z in (0.275, -0.275)]; return e


def s16():
    bedroom(140, 190, 70); f = EFan((0.15, 1.75, 0), 1.0); d = Dog("Kong", 0.8); c = police_cap(d); d.root.scale = (0.8,) * 3; d.place((1.0, 0.55, 0), -1.05); g = make_halmi(); g.place((-0.95, -0.05, 0), 0.85); sg = sausage(g.sh["L"], (0, -0.12, -1.02)); sg.rotation_euler = (1.5, 0, 0)
    def up(t):
        k = math.sin(t * 7); g.pose(armL=(-1.75 + 0.14 * k, 0, -0.1), armR=(0, 0, -0.12), head=(0.12, 0, 0.0)); g.face("happy", 0.5, (0.4, -0.4)); d.pose(t, 1.0, (-0.45 + 0.12 * k, 0, 0.0), (-0.35, -0.35, 0, 0), 0.12 + 0.05 * abs(k), (0.18, 0, 0)); d.mood("happy", 0.5); c.rotation_euler = (0.1, 0.4, 0.2); f.up(min(t, D - 0.22), t < D - 0.22, 0.3 * math.sin(t * 3)); bow(f, 0.5 * ramp(t, D - 0.22, D)); cam((0.0, -6.6 + 0.25 * t, 1.75), (0.05, 0.2, 1.2), 40, 5.6)
    return dict(up=up)


# ---------------- 3. the hottest summer ----------------
def heat(z0=5.4, r=1.35):
    BG.inputs[0].default_value = (0.55, 0.8, 1.0, 1); BG.inputs[1].default_value = 0.8; plane("sky", 60, 50, (0, 30, 12), mat("hsky", (1.0, 0.55, 0.16), 1, emit=0.95)); d = disc(r * 3.2, (0.9, 24, 14.5), (1.0, 0.88, 0.45), 1.5); R = rays(r * 3.5, r * 5.6, 14, (1.0, 0.72, 0.2), 1.25, (0.9, 24.5, 14.5)); setattr(d, "visible_shadow", False); [setattr(o, "visible_shadow", False) for o in R.children_recursive]; lamp("SUN", (0, 0, 9), 3.0, (1, 0.88, 0.65), rot=(0.7, -0.35, 0.2), angle=0.05); lamp("AREA", (-2, -6, 4), 130, (1, 0.9, 0.8), (0, 0, 1.6), 4); return R


def s17():
    heat(); box("road", (40, 40, 0.2), (0, 10, -0.1), mat("road", (0.75, 0.6, 0.42), 0.95)); b = make_boy(); b.place((0, 0, 0), 0.0); e = empty("pop", (0, -0.12, -0.92), b.sh["L"]); e.rotation_euler = (math.pi, 0, 0); cyl("stk", 0.035, 0.7, (0, 0, 0.25), mat("stk", (0.9, 0.7, 0.4), 0.7), e, seg=8); ice = box("ice", (0.36, 0.17, 0.62), (0, 0, 0), mat("ice", (0.35, 0.9, 0.95), 0.25), bevel=0.08, seg=5); pud = sphere("pud", (0.4, 0.3, 0.02), (0, 0, 0.02), mat("ice", (0.35, 0.9, 0.95), 0.25)); D1 = [sphere("sw", (0.035, 0.03, 0.06), (0, 0, 0), TEAR, b.head, seg=10) for _ in range(5)]
    def up(t):
        f_ = max(0.0, t - 0.28); b.pose(armL=(-1.9, 0, -0.15), armR=(0, 0, -0.1), head=(0.05 + 0.25 * ramp(t, 0.3, 0.6), 0, 0)); z = 2.62 - 9.0 * f_ * f_; ice.location = (0.62, -0.95, max(0.06, z)); ice.scale = (1, 1, 1 if z > 0.1 else 0.2); pud.location = (0.62, -0.95, 0.02); pud.hide_render = z > 0.1; b.face("happy" if t < 0.33 else "stare", t, (0.5, 0.3 - 1.2 * ramp(t, 0.3, 0.6)))
        for i, o in enumerate(D1): o.location = (-0.4 + 0.2 * i, -0.47, 0.32 - (t * 0.9 + i * 0.23) % 0.7)
        cam((0.1, -6.2, 1.5), (0.12, 0, 1.75), 40, 6)
    return dict(up=up)


def s18():
    bedroom(90, 0, 0, day=True, wall=(0.95, 0.78, 0.5), ward=False); lamp("AREA", (-1.8, -2.5, 6), 330, (1.0, 0.85, 0.6), (0, 0, 0), 1.2); b = make_boy(); b.root.location = (0.25, -1.75, 0.12); b.root.rotation_euler = (-math.pi / 2 + 0.12, 0, 0); b.body.scale = (1.35, 0.42, 1.0); d = Dog("Kong", 0.8); d.place((-1.2, -1.75, 0), 0.25); d.body.scale = (1.2, 1.1, 0.5); m = sphere("mp", (1.75, 2.2, 0.05), (0.1, -0.8, 0.02), mat("swp", (0.6, 0.85, 1.0), 0.1), seg=30)
    def up(t): b.pose(armL=(0, -0.0, 0), armR=(0, 0, 0)); b.sh["L"].rotation_euler = (0, -1.9, 0); b.sh["R"].rotation_euler = (0, 1.9, 0); b.hip["L"].rotation_euler = (0, -0.35, 0); b.hip["R"].rotation_euler = (0, 0.35, 0); b.face("sad", 0.5, (0, 0)); b.neck.rotation_euler = (0, 0, 0.15 * math.sin(t * 1.5)); d.lie(t, 0, (0.3, 0, 0)); d.mood("happy", 0.5); cam((0.05, -4.2 + 0.1 * t, 6.6), (0.02, -0.65, 0.1), 36, 8)
    return dict(up=up)


def s19():
    bedroom(170, 260, 0, day=True, wall=(0.55, 0.78, 0.72), win=(-1.05, 3.02, 3.0)); bedding(0.1, 0.6); b = make_boy(); b.place((0.1, 1.25, -0.6), 0.0); [setattr(o, "hide_render", True) for p in b.hip.values() for o in p.children_recursive]; f = EFan((-1.15, 1.6, 0), 0.92); f.root.rotation_euler = (0, 0, 0.4); t1 = at(12, 2)
    def up(t): f.up(0, 0); bow(f, 0.12); k = ramp(t, 0.35, 0.65); b.pose(armR=(-2.85 * k + 0.12 * k * math.sin(t * 16), 0, -0.12 * k), armL=(0, 0, 0.1), head=(0, -0.12 * k, 0.0)); b.face("neutral", 0.5, (math.sin(t * 2.4) * 0.6, 0.6)); b.brows[0].location.z = 0.34; cam((0.15, -4.6 + 0.2 * t, 2.0), (0.02, 1.0, 1.5), 40, 5.6)
    return dict(up=up)


def s20():
    bedroom(170, 260, 0, day=True, wall=(0.55, 0.78, 0.72), win=(0.75, 3.02, 3.0), ward=False); bedding(0.45, 0.9); b = make_boy(); b.place((0.45, 1.55, -0.6), 0.0); [setattr(o, "hide_render", True) for p in b.hip.values() for o in p.children_recursive]; pf = paper_fan(None, (-0.72, -0.95, 0.16), 1.05); pf.rotation_euler = (-0.28, 0.35, -0.25); lamp("AREA", (-2.2, -3.6, 2.6), 60, (1, 0.95, 0.88), (-0.9, -1.5, 0.2), 0.8)
    def up(t): k = ramp(t, 0.25, 0.7); b.pose(armL=(-2.9 * k, 0, 0.45 * k), armR=(-2.9 * k, 0, -0.45 * k), head=(-0.15 * k, 0, 0)); b.face("happy", 0.5); cam((-0.55 + 0.1 * t, -4.6, 1.15), (0.02, 0.6, 1.12), 37, 5.6, (-0.5, -0.6, 0.8))
    return dict(up=up)


def breakfast(fill=190):
    bedroom(fill, 230, 0, day=True, wall=(0.98, 0.84, 0.62), win=(-0.95, 3.02, 3.1)); low_table((0, -0.35, 0)); g = make_halmi(); g.place((0, 1.05, 0), 0.0); return g


def spoon(parent, loc=(0, -0.1, -0.95)):
    e = empty("spn", loc, parent); S = mat("steel", (0.8, 0.82, 0.85), 0.2, metal=0.9); cyl("sp", 0.025, 0.55, (0, 0, -0.2), S, e, seg=8); sphere("sb", (0.1, 0.035, 0.14), (0, 0, -0.55), S, e, seg=14); return e


def s21():
    g = breakfast(); g.patches(2); spoon(g.sh["R"]); Z = [text_obj("zz", "Z", 0.3 + 0.12 * i, (0, 0, 0), mat("zz", (0.2, 0.45, 0.95), 0.6)) for i in range(3)]; pf = paper_fan(None, (1.0, 1.35, 0.3), 1.0); pf.rotation_euler = (-0.2, 0.3, 0.1)
    def up(t):
        k = ramp(t, 0.5, 1.15) ** 2; sit_down(g, z=-0.62, t=t); g.sh["R"].rotation_euler = (-1.0, 0, 0.1); g.neck.rotation_euler = (0.1 + 0.25 * abs(math.sin(t * 3)) * (1 - k) + 0.8 * k, 0, 0.0); shut(g)
        for i, z in enumerate(Z): p = (t * 0.8 + i * 0.33) % 1; z.location = (0.55 + 0.35 * p, 0.8, 2.3 + 0.9 * p); z.scale = (0.4 + 0.6 * p,) * 3
        cam((0.0, -5.3 + 0.2 * t, 2.35), (0.02, 0.4, 1.42), 40, 5.6)
    return dict(up=up)


def s22():
    g = breakfast(170); g.patches(3); g.place((0, 0.9, 0), 0.0); t1 = 0.75; lamp("AREA", (-1.2, -3.2, 2.6), 70, (1, 0.93, 0.86), (0, 0.6, 1.5), 1)
    def up(t):
        k = ramp(t, 0.3, t1); sit_down(g, z=-0.5, t=t); g.sh["R"].rotation_euler = (-0.15, 1.25, 0); g.sh["L"].rotation_euler = (-1.35, 0, -0.75 - 0.35 * k); g.patches(3 if t < t1 else 4); g.neck.rotation_euler = (0.12, 0, -0.4); g.face("sad" if t < t1 else "stare" if t < t1 + 0.35 else "neutral", 0.5, (-0.5, -0.2)); cam((-0.35, -3.9 + 0.15 * t, 1.85), (-0.42, 0.6, 1.5), 40, 5.6)
    return dict(up=up)


def s23():
    g = breakfast(170); g.patches(4); lamp("AREA", (-1.0, -3.0, 2.4), 60, (1, 0.93, 0.86), (0, 0.8, 1.5), 1)
    def up(t): sit_down(g, z=-0.5, t=t); g.neck.rotation_euler = (0.04, 0, 0.0); g.face("deadpan", 0.5); talk_mouth(g, say("G", t)); cam((0.02, -2.3 + 0.2 * t, 1.6), (0, 0.9, 1.5), 46, 5.6)
    return dict(up=up)


# ---------------- 4. the night he stayed awake ----------------
def s24():
    b, f = bedshot(); b.face("joy", 0.5); t1 = at(15, 5); lamp("AREA", (0.0, -1.0, 3.0), 34, (0.75, 0.85, 1.0), (0.45, 1.3, 0.6), 1)
    def up(t):
        b.neck.rotation_euler = (-0.42, 0, 0); f.up(t, 1, 0.3 * math.sin(t * 1.4)); flutter(b, t, 0.7); o = ramp(t, t1, t1 + 0.12) - ramp(t, D - 0.3, D - 0.18); wake(b); shut(b, both=o < 0.5)
        if o >= 0.5: b.face("neutral", 0.5, (1.1 * math.sin((t - t1) * 4.5), 0.2)); show(b.eyes[0], False); b.lids[0].hide_render = False; b.brows[1].location.z += 0.04; b.eyes[1].scale = (b.eyes[1].scale[0], b.eyes[1].scale[1], 0.165)
        cam((0.25, -3.6 + 0.3 * t, 2.7), (0.3, 1.1, 1.1), 42, 5.6)
    return dict(up=up)


def s25():
    bedroom(60, 200, 20); box("nt", (2.6, 1.4, 0.9), (0, 0, 0.45), mat("lacq", (0.018, 0.012, 0.014), 0.18), bevel=0.04); e, set_ = clock((0, 0, 0.9), 1.15); set_("1:00"); set_("12:59"); lamp("AREA", (-1.2, -3, 2.6), 34, (0.7, 0.85, 1.0), (0, 0, 1.3), 1)
    def up(t): set_("12:59" if t < 0.16 else "1:00"); e.location.z = 0.9 + 0.05 * max(0, math.sin((t - 0.16) * 30)) * (0.16 < t < 0.3); cam((0.1, -4.4, 1.6), (0, 0, 1.38), 46, 5.6)
    return dict(up=up)


def s27(): return toe(True, True)


def s28():
    bedroom(120, 230, 26, ward=False); b = make_boy(); head_only(b); box("yo", (3.6, 1.7, 0.2), (0, -0.4, 0.1), mat("yo", (0.93, 0.9, 0.95), 0.95), bevel=0.08); box("pil", (1.5, 0.7, 0.34), (-0.5, -0.4, 0.33), mat("pilw", (0.98, 0.96, 0.9), 0.9), bevel=0.14); b.root.rotation_euler = (0, math.pi / 2 - 0.12, 0); b.root.location = (-2.9, -0.45, 0.755); g = make_halmi(); g.place((0.72, 1.35, 0), -0.1); t1 = at(17, 3)
    def up(t):
        g.pose(legL=(0, 0, 0), body_z=0.0); b.face("neutral", 0.5, (0.0, 0.9 * ramp(t, t1 - 0.1, t1 + 0.1))); o = ramp(t, 0.1, 0.25)
        for e in b.eyes: e.scale = (e.scale[0], e.scale[1], lerp(0.02, 0.2, o))
        b.neck.rotation_euler = (0, 0, 0); [shut(b) if t < 0.12 else wake(b)]; cam((0.05 + 0.05 * t, -4.5, 1.05), (0.02, 0.3, 1.08), 34, 8)
    return dict(up=up)


def s29():
    g, b, m = night_scene(); show(g.fan, False); show(g.tucked, True)
    def up(t): k = ramp(t, 0.1, 0.75); g.pose(armL=(-0.75 * k, 0, 0.1), armR=(-0.75 * k, 0, -0.1), legL=(-1.45 * k, 0, 0.3 * k), legR=(-1.45 * k, 0, -0.3 * k), head=(0.25 * math.sin(math.pi * k), 0, 0), body_z=-0.72 * k); g.face("neutral" if k > 0.95 else "sad", 0.5, (0.3, -0.3)); b.neck.rotation_euler = (-0.42, 0, 0); shut(b); cam((0.0, -5.2 + 0.2 * t, 2.7), (0, 0.9, 1.45), 39, 5.6)
    return dict(up=up)


def s30():
    g, b, m = night_scene(); t1 = at(18, 6); lamp("AREA", (-2.4, -1.6, 2.4), 40, (1.0, 0.9, 0.8), (-0.8, 1.0, 1.1), 1)
    def up(t):
        sit_down(g, t=t); a = ramp(t, 0.0, 0.25); k = ramp(t, 0.32, 0.55); out = t > 0.32; show(g.fan, out); show(g.tucked, not out); g.sh["R"].rotation_euler = (-0.75 + 0.5 * a - 1.75 * k, 0, 0.55 * a - 0.8 * k); wave_fan(g, g.fan, (0.1, lerp(2.6, -0.12, k), 0.1)); g.face("neutral" if not out else "happy", 0.5, (0, -0.3 if not out else 0.2)); shut(b); b.neck.rotation_euler = (-0.42, 0, 0); cam((-0.92, -2.9 + 0.2 * t, 1.75), (-0.92, 1.0, 1.36), 40, 5.6)
    return dict(up=up)


def s31():
    g, b, m = night_scene()
    def up(t): sit_down(g, t=t); fanning(g, t); g.face("happy", 0.5, (0.5, -0.5)); g.neck.rotation_euler = (0.12, 0, 0.12); shut(b); b.neck.rotation_euler = (-0.42, 0, 0); flutter(b, t, 0.8); cam((0.05, -5.2 + 0.2 * t, 2.75), (0.02, 0.9, 1.5), 39, 5.6)
    return dict(up=up)


def s32():
    g, b, m = night_scene(); lamp("AREA", (0.2, -1.4, 2.6), 36, (0.85, 0.9, 1.0), (0.75, 1.4, 0.7), 0.8)
    def up(t):
        sit_down(g, t=t); fanning(g, t); b.neck.rotation_euler = (-0.35, 0, -0.1); b.face("sad" if t > 0.9 else "neutral", 0.5, (-0.7, 0.3)); flutter(b, t, 1.0)
        for i, q in enumerate(b.tears): q.hide_render = not (t > 1.1 and i == 0); q.location = (0.28, -0.48, -0.1 - 0.28 * max(0, t - 1.1)); q.scale = (0.04, 0.03, 0.055)
        cam((0.62, -2.35 + 0.25 * t, 2.0), (0.62, 1.4, 1.0), 44, 5.6)
    return dict(up=up)


def hour(txt, moon, nod, sw):
    g, b, m = night_scene(moon); e, set_ = clock((-0.88, -0.75, 0), 0.6); set_(txt); e.rotation_euler = (0, 0, 0.12)
    def up(t):
        sit_down(g, t=t); fanning(g, t + sw, 1.0 - 0.3 * nod, 1.0 - 0.25 * nod); q = nod * (0.5 + 0.5 * math.sin(t * 6 - 1.2)); g.neck.rotation_euler = (0.12 + 0.55 * q, 0, 0.1); g.face("happy" if nod == 0 else "neutral", 0.5, (0.4, -0.5))
        if nod: wake(g); (shut(g) if q > 0.3 else [setattr(o, "scale", (o.scale[0], o.scale[1], 0.09)) for o in g.eyes])
        shut(b); b.neck.rotation_euler = (-0.42, 0, 0); flutter(b, t, 0.8); cam((0.05, -5.2, 2.75), (0.02, 0.9, 1.5), 39, 5.6)
    return dict(up=up)


def s33(): return hour("2:00", (0.62, 0.05), 0, 0)
def s34(): return hour("3:00", (0.0, 0.55), 0.5, 1.3)
def s35(): return hour("4:00", (-0.62, 0.1), 1.0, 2.1)


def years(age, hair, vest, pat):
    g, b, m = night_scene((0.3, 0.35), age, hair, vest, patches=pat)
    if age == 0: c = sphere("paci", (0.13, 0.05, 0.1), (0, -0.47, -0.22), mat("paci", (0.3, 0.75, 1.0), 0.4), b.head); [show(o, False) for o in b.head.children if "_tuft" in o.name or "_hcap" in o.name or "_hback" in o.name]; sphere("onehair", (0.05, 0.05, 0.16), (0, 0, 0.5), BLACK, b.head, seg=10).rotation_euler = (0.4, 0.3, 0)
    def up(t): sit_down(g, t=t); fanning(g, t + age); g.face("happy", 0.5, (0.5, -0.5)); g.neck.rotation_euler = (0.12, 0, 0.12); shut(b); b.neck.rotation_euler = (-0.42, 0, 0); flutter(b, t, 0.7); z = ramp(t, 0.25, 2.1) if age == 0 else 0.0; cam((0.05 + 0.1 * z, -5.2 + z * 0.9, 2.75 - 0.3 * z), (0.02 - 0.04 * z, 0.9 + 0.1 * z, 1.5 - 0.25 * z), 39, 5.6)
    return dict(up=up)


def s36(): return years(10, (0.32, 0.31, 0.35), (0.7, 0.2, 0.2), 1)
def s37(): return years(5, (0.15, 0.14, 0.17), (0.75, 0.5, 0.1), 0)
def s38(): return years(0, (0.03, 0.025, 0.03), (0.3, 0.2, 0.6), 0)


# ---------------- 5. science ----------------
def s39():
    bedroom(190, 230, 0, day=True, wall=(0.98, 0.84, 0.62), win=(-0.95, 3.02, 3.1)); low_table((0, -0.4, 0)); b = make_boy(); b.place((-0.28, 1.0, 0), 0.0); pg = box("pg", (1.05, 0.04, 1.3), (0, 0, 0), WHITE, bevel=0.01); e = empty("pge", (0, 0, 0)); pg.parent = e; text_obj("pt", "SCIENCE", 0.2, (0, -0.03, 0.45), BLACK, parent=e); t1 = at(21, 3); K = mat("chart", (0.9, 0.15, 0.2), 0.6)
    for i, h in enumerate((0.1, 0.1, 0.1, 0.1)): box("br", (0.13, 0.02, h), (-0.3 + 0.2 * i, -0.03, -0.42 + h / 2), K, e)
    box("ax", (0.9, 0.02, 0.02), (0, -0.03, -0.43), BLACK, e); cyl("fi", 0.15, 0.02, (0, -0.03, 0.12), mat("chart2", (0.35, 0.8, 0.82), 0.5), e, rot=(math.pi / 2, 0, 0)); V_ = mat("okg", (0.1, 0.75, 0.25), 0.6); box("ok1", (0.07, 0.025, 0.2), (0.17, -0.05, 0.03), V_, e).rotation_euler = (0, -0.75, 0); box("ok2", (0.07, 0.025, 0.4), (0.31, -0.05, 0.11), V_, e).rotation_euler = (0, 0.6, 0)
    def up(t):
        k = ramp(t, t1 - 0.35, t1); sit_down(b, z=-0.62, t=t); b.sh["L"].rotation_euler = (-1.0 - 0.75 * k, 0, 0.0); b.sh["R"].rotation_euler = (-1.0 - 0.4 * math.sin(t * 8) * k * 0.3, 0, -0.1); e.scale = (0.88,) * 3; e.location = (0.78, -0.1, lerp(0.2, 1.62, k)); e.rotation_euler = (-0.08, 0.05, 0.0); b.face("neutral", t, (0.1, 0.1)); talk_mouth(b, say("N", t) * (t > at(21, 2))); b.neck.rotation_euler = (0, 0, -0.05); cam((0.12, -5.0 + 0.2 * t, 2.1), (0.12, 0.5, 1.5), 40, 5.6)
    return dict(up=up)


def s40():
    g = breakfast(); g.patches(4); sp = spoon(g.sh["R"])
    def up(t): k = 0.5 + 0.5 * math.sin(t * 5); sit_down(g, z=-0.62, t=t); g.sh["R"].rotation_euler = (-1.1 - 0.75 * k, 0, 0.35); g.neck.rotation_euler = (0.12, 0, 0); g.face("neutral", 0.5, (0, -0.4)); talk_mouth(g, say("G", t)); cam((0.05, -4.7 + 0.2 * t, 2.1), (0, 0.5, 1.4), 40, 5.6)
    return dict(up=up)


def s41():
    g = breakfast(); g.patches(4); sp = spoon(g.sh["R"]); lamp("AREA", (-1.0, -3.0, 2.4), 50, (1, 0.93, 0.86), (0, 0.8, 1.5), 1)
    def up(t): k = ramp(t, 0, 0.14); sit_down(g, z=-0.5, t=t); g.sh["R"].rotation_euler = (-1.62, 0, 0.12); sp.rotation_euler = (0, 0, 0); g.neck.rotation_euler = (0.06, 0, 0.05); g.face("deadpan", 0.5); talk_mouth(g, say("G", t)); cam((0.12, -2.6 + 0.5 * k, 1.75), (-0.03, 0.8, 1.46), 40, 5.6, (0, 0.3, 1.5))
    return dict(up=up)


def s42():
    bedroom(180, 230, 0, day=True, wall=(0.98, 0.84, 0.62), win=(-0.95, 3.02, 3.1)); low_table((0, -0.4, 0)); b = make_boy(); b.place((0, 1.0, 0)); [sphere("rc", (0.035, 0.03, 0.022), (0.27 + 0.05 * i, -0.46, -0.16 + 0.04 * (i % 2)), WHITE, b.head, seg=8) for i in range(3)]; lamp("AREA", (-1.0, -3.0, 2.8), 40, (1, 0.93, 0.86), (0, 0.8, 1.8), 1)
    def up(t): sit_down(b, z=-0.62, t=t); b.neck.rotation_euler = (0.06, 0, 0); b.face("neutral", 0.5, (0.9 * (1 if t < 0.3 else 0), 0.0)); talk_mouth(b, say("N", t)); cam((0.0, -3.4 + 0.3 * t, 2.05), (0, 0.9, 1.75), 42, 5.6)
    return dict(up=up)


def s43():
    BG.inputs[0].default_value = (1.0, 0.8, 0.4, 1); BG.inputs[1].default_value = 0.6; plane("bk", 30, 30, (0, 6, 2), mat("gb", (0.95, 0.25, 0.1), 1, emit=0.95)); R = rays(0.6, 14, 18, (1.0, 0.75, 0.12), 1.35, (0, 5.5, 1.7)); g = make_halmi(); g.patches(4); g.place((0, 0, 0)); lamp("AREA", (-1.6, -4, 3), 130, (1, 0.93, 0.85), (0, 0, 1.4), 2)
    def up(t): k = ramp(t, 0.02, 0.2); g.pose(armL=(-1.2, 0, -0.75), armR=(-1.2, 0, 0.75), head=(-0.12 * k + 0.22 * max(0, math.sin((t - 0.5) * 9)) * (t > 0.5), 0, 0)); g.face("happy" if t > 0.4 else "deadpan", 0.5); talk_mouth(g, say("G", t)); R.rotation_euler = (0, t * 0.5, 0); cam((0, -4.4 + 0.3 * t, 1.25), (0, 0, 1.5), 42, 8)
    return dict(up=up)


# ---------------- 6. just in case ----------------
def asleep(fan=True):
    """Grandma asleep on the floor mattress, the electric fan blowing at her."""
    m = bedroom(110, 230, 30, win=(-0.75, 3.02, 3.35), ward=False); bedding(0.75, 0.55); g = make_halmi(s=0.86); head_only(g); g.place((0.75, 1.5, 0.62 - 1.72), -0.08); return g, m


def sill_cat(rz=0.8, loc=(-1.2, 2.82, 2.41), s=0.4):
    """Signature of the channel: the cat who used to be a tiger (story 010) sits somewhere in every later video. Here: on the sill, watching the moon."""
    e, up = cat(loc, s); e.rotation_euler = (0, 0, rz); return lambda t: up(t, (-0.2 + 0.03 * math.sin(t * 1.7), 0, 0.3))


def dream(g, t): shut(g); g.neck.rotation_euler = (-0.42 + 0.03 * math.sin(t * 2.4), 0, 0.0)


def s44():
    g, m = asleep(); kt = sill_cat(); f = EFan((-0.75, 1.15, 0), 0.92, h=1.45); f.root.rotation_euler = (0, 0, 0.55); Z = [text_obj("zz", "Z", 0.26 + 0.1 * i, (0, 0, 0), mat("zz2", (0.75, 0.88, 1.0), 0.6, emit=0.7)) for i in range(3)]
    def up(t):
        dream(g, t); kt(t); f.up(t, 1, 0.3 * math.sin(t * 1.5))
        for i, z in enumerate(Z): p = (t * 0.6 + i * 0.33) % 1; z.location = (1.15 + 0.3 * p, 1.2, 1.35 + 1.0 * p); z.scale = (0.4 + 0.6 * p,) * 3
        cam((0.1, -5.1 + 0.25 * t, 2.8), (0.05, 0.9, 1.3), 40, 5.6)
    return dict(up=up)


def s45():
    g, m = asleep(); kt = sill_cat(); f = EFan((-0.55, -0.6, 0), 1.05, h=1.3); f.root.rotation_euler = (0, 0, 0.35); lamp("AREA", (-2.4, -3.2, 1.2), 40, (1.0, 0.35, 0.3), (-0.5, -0.6, 1.4), 1)
    def up(t): dream(g, t); kt(t); k = ramp(t, 0.55, 1.05); f.up(t, 1, lerp(2.4, -0.25, k), 0.05); cam((-0.2 + 0.1 * t, -4.6 + 0.2 * t, 0.95), (-0.05, 0.3, 1.32), 37, 5.6, (-0.5, -0.8, 1.4))
    return dict(up=up)


def s46():
    b = make_boy(); f = duel(b); pf = paper_fan(b.body, (0.3, -0.36, 1.0), 0.72); pf.rotation_euler = (0, 0.42, 0); t1 = at(26, 0)
    def up(t): tw = 0.05 * math.sin(t * 34) * (t > 0.8); b.pose(armL=(-0.12, 0, 0.5 + tw), armR=(-0.12, 0, -0.5 - tw), legL=(0, -0.2, 0), legR=(0, 0.2, 0), head=(0.14, 0, 0)); b.face("deadpan", 0.5); squint(b, 0.6); f.up(t, 1, 0.18 * math.sin(t * 2)); cam((0.62 - 0.06 * t, -6.9 + 0.3 * t, 1.0), (0.02, 1.9, 1.55), 46, 5.6, (0, 1.9, 1.7))
    return dict(up=up)


def s47():
    e = doorway(0.95, 60); e.location.x = 2.25; b = make_boy(); b.place((0, 1.9, 0)); lamp("AREA", (-0.9, -1.8, 2.7), 75, (1.0, 0.86, 0.7), (0, 1.9, 2.3), 1.0)
    def up(t): b.pose(head=(0.1, 0, 0)); b.face("deadpan", 0.5); squint(b, lerp(0.75, 0.32, ramp(t, 0.1, 0.4))); cam((0.02, -2.0 + 0.14 * t, 2.32), (0.0, 1.9, 2.42), 62, 8)
    return dict(up=up)


def s48():
    r = toe(False, True); kt = sill_cat(loc=(-1.5, 2.82, 2.06)); u = r["up"]
    def up(t): u(t); kt(t)
    return dict(up=up)


def reverse(close=False):
    g, m = asleep(); b = make_boy(); b.place((-1.0, 1.05, 0), 0.62); pf = paper_fan(b.sh["R"], (0, -0.12, -0.95)); b.fan = pf; f = EFan((-1.75, 2.35, 0), 0.8, h=1.3); f.root.rotation_euler = (0, 0, 0.3)
    kt = sill_cat()
    if close: lamp("AREA", (0.2, -1.4, 2.6), 32, (0.95, 0.92, 0.95), (0.75, 1.4, 0.7), 0.8)
    def up(t):
        kt(t); f.up(0, 0); bow(f, 0.8); sit_down(b, t=t); fanning(b, t + 1.0, x=0.12, up=-0.92, tilt=1.36); b.face("happy", 0.5, (0.5, -0.5)); b.neck.rotation_euler = (0.18, 0, 0.12); dream(g, t)
        if close:
            o = ramp(t, 0.3, 0.42) - ramp(t, 1.02, 1.12); wake(g); shut(g, both=o < 0.3, smile=t > 0.35); g.eyes[1].scale = (g.eyes[1].scale[0], g.eyes[1].scale[1], 0.15 * max(0.3, o)); cam((0.62, -2.2 + 0.15 * t, 2.0), (0.66, 1.4, 1.02), 44, 5.6)
        else: cam((0.05, -5.2 + 0.25 * t, 2.75), (0.0, 0.9, 1.55), 39, 5.6)
    return dict(up=up)


def s49(): return reverse()
def s50(): return reverse(True)


def build(s): return globals()[f"s{s}"]()


if __name__ == "__main__":
    run(build, DUR)
