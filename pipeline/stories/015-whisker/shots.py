"""Story 015 - TEN STEPS.  Our own turn on the public-domain Korean tale of the tiger's whisker, told by the boy who thinks he is on the menu.
The clearing and the yard are staged alike on purpose: she sits in front facing us, eyes closed, and whoever is behind her comes closer.  Mirrors: 11/48 (the bowl at
his door), 20/58, 24/59, 25-27/61-63 (nine, eight, seven: the boy does exactly what the tiger did), 0/68.
Rewatch details: the wind takes a little more of his line every time we see it; the hen follows him everywhere from shot 13 on; the pot handles are ears;
the orange cat of story 010 sleeps on the healer's shelf; the blue bowl is always the same one."""
import json, os, sys
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.join(HERE, "..", ".."))
from whisker import *  # noqa: F401,F403

P = json.load(open(os.path.join(HERE, "plan.json"))); SC.view_settings.exposure = -0.8
DUR = P["dur"]; D = DUR[SHOT]; T0 = P["starts"][SHOT]; PI = math.pi


def say(who, t): i = int(round((T0 + t) * FPS)); return P["env"][who][i] if 0 <= i < len(P["env"][who]) else 0.0
def at(line, word=0): return P["line"][line] + P["words"][line][word][0] - T0
def pose(c, armL=(0, 0, 0.08), armR=(0, 0, -0.08), **k): c.pose(armL=armL, armR=armR, **k)
def bump(t, a, b): return math.sin(PI * min(max((t - a) / (b - a), 0), 1))
def W(o, p): bpy.context.view_layer.update(); return o.matrix_world @ V3(p)


# ---------------- staging ----------------
SX, OX = -0.55, 0.75  # she sits left of the middle, the other one comes from the right
FRONT = ((0.1, -8.7, 2.15), (0.1, 0, 1.5), 36); HIGH = ((0.2, -12.2, 8.6), (0.1, -0.1, 0.5), 36); NOSE = 2.6
def front(t=0.0, push=0.0, f=9, focus=None): cam((FRONT[0][0], FRONT[0][1] + push * t, FRONT[0][2]), FRONT[1], FRONT[2], f, focus or (SX, LINE_Y, 1.4))
def high(t=0.0, push=0.0): cam((HIGH[0][0], HIGH[0][1] + push * t, HIGH[0][2] - 0.5 * push * t), HIGH[1], HIGH[2], 11, (0, -0.5, 0.5))
def sitter(): m = make_seya(); m.sit_(True); return m
def calm(m, t, x=SX, **k): seat(m, (x, LINE_Y, 0), k.pop("rz", 0.04), t, **k); lids(m, t)


def ladle(c, sd="R"):
    """His sword."""
    e = empty("ldl", (0, -0.02, -0.82), c.sh[sd]); cyl("ld1", 0.045, 1.15, (0, 0, -0.42), WOOD, e, seg=10); sphere("ld2", (0.21, 0.21, 0.16), (0, -0.05, -1.05), BRASS, e, seg=18); sphere("ld3", (0.165, 0.1, 0.14), (0, -0.17, -1.05), mat("ldin", (0.25, 0.13, 0.02), 0.6), e, seg=14); box("ldh", (0.3, 0.3, 0.2), (0, -0.02, 0.0), KSKIN, e, bevel=0.07); return e


def hold_sheet(c, name, draw, w=1.3, h=1.4, px=(860, 930), z=2.0):
    """Both hands on the upper edge of one of his drawings."""
    s = c.root.scale[0]; e = sheet(name, draw, w / s, h / s, c.body, (0, -0.98, z - h / s / 2), px); [box("fgr", (0.3, 0.16, 0.24), (0.66 * x, -0.02, h / s / 2 - 0.04), KSKIN, e, bevel=0.07) for x in (1, -1)]; return e
def sheet_arms(c, t, head=(0, 0, 0), k=1.0, **a): pose(c, armL=(-1.5 * k, 0, 0.05), armR=(-1.5 * k, 0, -0.05), head=head, body_z=0.01 * math.sin(t * 3), **a)


def carry(m, kind="meat", steam=False, p=(0, -0.98, 1.02)): return bowl(p, kind, m.body, 1.05, steam)
ARMS = dict(armL=(-0.98, 0, -0.42), armR=(-0.98, 0, 0.42))


def bush(parent, loc=(0, 0, 0), s=1.0, seed=1, hole=True):
    """Leaves round a face."""
    e = empty("bush", loc, parent); e.scale = (s,) * 3; r = random.Random(seed); M = [mat("lfn" + str(i), c, 0.95) for i, c in enumerate(((0.05, 0.2, 0.08), (0.07, 0.27, 0.1), (0.03, 0.14, 0.07)))]
    for i in range(20): a = i * math.tau / 20 + r.uniform(-0.1, 0.1); q = r.uniform(0.7, 0.95); sphere("bsh", (r.uniform(0.26, 0.42),) * 3, (q * math.cos(a), r.uniform(-0.25, 0.3), q * math.sin(a)), M[i % 3], e, seg=10)
    for i in range(12): sphere("bsh", (r.uniform(0.4, 0.6),) * 3, (r.uniform(-0.6, 0.6), 0.45, r.uniform(-0.7, 0.6)), M[i % 3], e, seg=10)
    return e


def hideout(pot_=True, front_rock=True, warm=26):
    """Where he watches from: moonlight, a boulder, grass."""
    moon_sky((-4.6, 40, 11), 2.4, n=80); ridge(4.0, 2.8, 34, (0.018, 0.03, 0.075), 4); ground((0.075, 0.12, 0.095)); lamp("AREA", (-3.5, -6, 5), 330, (0.62, 0.74, 1.0), (0, 0.6, 1.3), 2.6); lamp("AREA", (4.5, 2, 5), 260, (0.5, 0.62, 1.0), (0, 0.6, 1.4), 1.8)
    if warm: lamp("AREA", (1.6, -2.4, 0.5), warm, (1.0, 0.66, 0.34), (0, 0.6, 1.4), 0.9)
    if front_rock: rock((1.55, 0.7, 0.9), (0, 0, 0.12), 7); rock((0.65, 0.5, 0.5), (1.3, -0.35, 0.08), 9); rock((0.5, 0.4, 0.36), (-1.35, -0.3, 0.05), 13)
    tuft_grass(22, (-3, -1.1), (-1.2, 2.5), 4, m=MOSS); tuft_grass(22, (1.1, 3), (-1.2, 2.5), 5, m=MOSS); pine_k((-3.4, 6.5, 0), 1.3); pine_k((3.8, 8.0, 0), 1.5); return make_dol(pot_=pot_)


# ---------------- 1. his theory ----------------
def s0():
    clearing(lan=0, key=520); m = sitter(); B = Beast(); bowl((0.95, -2.2, 0), "meat", s=1.15, steam=False); lamp("AREA", (-1.6, -6.4, 3.2), 120, (1.0, 0.8, 0.6), (0, LINE_Y, 1.0), 1.2); t1 = at(0, 5)
    def up(t):
        calm(m, t, -0.62); k = ramp(t, 0.35, t1 - 0.12); q = ramp(t, t1 - 0.2, t1 + 0.12); y = lerp(2.4, -1.7, k); B.place((lerp(0.35, 0.82, k), y + NOSE, 0), 0.0); w = k if k < 0.99 else 0.0; B.stand(t, 0.8 * (0 < w < 0.99), 1.5, (lerp(-0.05, 0.34, q), 0, -0.12 * k)); B.look("glow" if t < 0.55 else "slit", t, (-0.5, -0.5), 0.25 + 0.75 * bump(t, t1 - 0.15, D + 0.2) if t > t1 - 0.15 else None); B.ear(0.1)
        cam((0.12, -8.9 + 0.35 * t, 2.2), (0.12, 0, 1.62), 36, 8, (-0.3, -2.4, 1.6))
    return dict(up=up)


def s1():
    d = hideout()
    def up(t):
        k = ramp(t, -0.05, 0.2); d.place((0, 0.95, lerp(-1.1, -0.5, k)), 0); pose(d, head=(0.04, 0, 0.16 * math.sin(max(0, t - 0.3) * 5)), body_z=0.03 * math.sin(max(0, 0.45 - t) * 30) * k); d.face("neutral", 0.5, (0.2 * math.sin(max(0, t - 0.3) * 5), 0)); t > 0.42 and squint(d, 0.42); cam((0, -2.75 + 0.35 * ramp(t, 0.35, D), 1.42), (0, 0.6, 1.26), 42, 5.6, (0, 0.65, 1.2))
    return dict(up=up)


def paper_set(): d = hideout(True, False, 0); lamp("AREA", (0.6, -5.2, 2.6), 120, (1.0, 0.84, 0.64), (0, -0.6, 1.1), 1.8); d.place((0, 0, 0), 0); return d
PCAM = ((0.0, -4.55, 1.18), (0, -0.3, 1.14), 42)


def s2():
    d = paper_set(); hold_sheet(d, "first", draw_first)
    def up(t):
        k = elastic(t, 0.0, 0.5, 1.0, 0.4); sheet_arms(d, t, (0.12, 0, 0)); d.root.location.z = -0.9 * (1 - min(1.05, k)); d.face("neutral", 0.5, (0.1, -0.35)); cam(PCAM[0], PCAM[1], PCAM[2], 6.3, (0, -0.65, 1.1))
    return dict(up=up)


def s3():
    d = paper_set(); hold_sheet(d, "first", draw_first); e = hold_sheet(d, "then", draw_then); z = e.location.z; tm = at(2, 9)
    def up(t):
        k = ramp(t, 0.0, 0.16); h = bump(t, tm - 0.05, tm + 0.35); e.location = (0, -1.06, z + 2.3 * (1 - k)); e.rotation_euler = (0, 0.045 * h * math.sin(t * 60), 0); sheet_arms(d, t, (0.14 - 0.2 * h, 0, 0)); d.face("neutral" if t < tm - 0.06 else "scream", 0.5, (0, -0.4)); cam((0, PCAM[0][1] + 0.5 * ramp(t, tm - 0.08, tm + 0.08), PCAM[0][2]), PCAM[1], PCAM[2], 6.3, (0, -0.65, 1.1)); kick(t, tm, 0.03)
    return dict(up=up)


# ---------------- 2. spring, three rules ----------------
def spring(gate_y=2.6, sg=1):
    sky_day(); ridge(5.0, 2.6, 30 * sg, (0.2, 0.42, 0.4), 3); ground(DIRT); wall_gate(gate_y); blossom((-3.3, gate_y + 1.9 * sg, 0), 1.45, 2); blossom((3.7, gate_y + 2.8 * sg, 0), 1.25, 5)


def s4():
    spring(); f = make_baba(); m = make_seya(); d = make_dol(pot_=False); ladle(d); pt = petals(30, 2, (-3, 3.5), (-3, 3), (0, 6)); d.place((-0.6, -2.0, 0), PI + 0.25)
    def up(t):
        y = lerp(3.7, 0.4, min(1, t / (D + 0.25))); f.place((-0.35, y + 0.2, 0), 0.08); f.walk(t, 0.85); f.face("happy", t); m.place((1.0, y, 0), -0.12); stride(m, t, 0.95); m.face("happy", t, (-0.5, -0.3)); pt(t); pose(d, armL=(0, 0.0, 0.55), armR=(-0.25, 0, -0.2), head=(-0.12, 0, 0)); cam((0.35, -7.3 + 0.15 * t, 1.75), (0.1, 1.2, 1.72), 36, 9, (0.2, y, 1.8))
    return dict(up=up)


def s5():
    yard("day", line=None); d = make_dol(pot_=False); d.place((0, -3.0, 0.62), 0); box("crate15", (0.95, 0.7, 0.62), (0, -2.95, 0.31), WOOD, bevel=0.03); e = hold_sheet(d, "rules", draw_rules, 1.36, 1.86, (860, 1180), 2.03); hh = 1.86 / 0.66; z = e.location.z; pt = petals(16, 7, (-2.5, 3), (-4, -1), (0, 5))
    def up(t):
        k = min(1.06, elastic(t, 0.02, 0.06, 1.0, 0.42)); e.scale = (1, 1, k); e.location.z = z + hh / 2 * (1 - k); sheet_arms(d, t, (0.05, 0, 0)); d.face("angry", 0.5, (0, -0.1)); pt(t); cam((0, -8.3, 1.0), (0, -3.0, 0.9), 40, 7, (0, -3.65, 1.3))
    return dict(up=up)


def pair(x=0.0):
    """The two of them in the yard, spring, before the house."""
    yard("day", line=None); d = make_dol(pot_=False); L = ladle(d); m = make_seya(); return d, m, L


def s6():
    d, m, L = pair(); u = at(4, 3) - 0.14
    def up(t):
        k = ramp(t, u - 0.1, u + 0.02); m.place((0.66, -2.6, 0), -0.4); pose(m, armL=(-0.35, 0, -0.1), armR=(-0.35, 0, 0.1), head=(0.12 - 0.16 * k, 0, 0), body_rot=(0.2 - 0.16 * k, 0, 0)); m.face("happy" if t < u else "shock", 0.5, (-0.4, -0.5)); talk_mouth(m, 0.8 * abs(math.sin(t * 15))) if t < u - 0.04 else None
        if t >= u: [setattr(o, "hide_render", True) for o in m.mouths.values()]; m.mouths["flat"].hide_render = False; m.kids_follow()
        d.place((-0.4, -3.0, 0), 0.95); pose(d, armL=(0, 0, 0.45), armR=(lerp(-0.4, -2.22, k), 0, lerp(-0.1, 0.7, k)), head=(-0.3, 0, -0.1)); d.face("angry", 0.5, (0.4, 0.5)); cam((0.0, -7.7, 1.75), (0.1, -2.7, 1.48), 40, 7, (0, -2.9, 1.6)); kick(t, u, 0.03)
    return dict(up=up)


def s7():
    d, m, L = pair()
    def up(t):
        k = ramp(t, 0.12, 0.34); m.place((0.1, -2.6, 0), 0); pose(m, armL=(-2.35 * k, 0, -0.62 * k), armR=(-2.35 * k, 0, 0.62 * k), head=(0.05 + 0.05 * bump(t, 0.3, 0.6), 0, 0)); m.face("shock" if t < 0.2 else "happy", 0.5); d.place((-0.95, -3.3, 0), 1.2); pose(d, armR=(-1.9, 0, 0), armL=(0, 0, 0.4), head=(-0.35, 0, 0)); d.face("angry", 0.5, (0.4, 0.5)); cam((0.0, -6.1, 1.95), (0.02, -2.6, 1.98), 42, 6, (0.1, -3.0, 2.1))
    return dict(up=up)


def s8():
    yard("day", line=None); L = dirt_line(k=1.0); d = make_dol(pot_=False); ladle(d); m = make_seya(); footprints(10, 3.5); e, hu = chicken((-1.9, 1.2, 0), 0.62); e.rotation_euler = (0, 0, 0.5); pt = petals(18, 9, (-3, 4), (-3, 4), (0, 6)); ta = at(4, 12)
    def up(t):
        k = min(1, max(0, (t - 0.05) / (ta - 0.12))); x = lerp(-2.3, 2.25, k); [setattr(o, "hide_render", o.location.x > x - 0.1) for o in L]; s = math.sin(t * 30)
        if k < 1: d.place((x + 0.35, LINE_Y + 0.62, 0), PI / 2 - 0.35); pose(d, armR=(-0.75, 0, 0.35), armL=(0.5, 0, 0.3), legL=(0.6 * s, 0, 0), legR=(-0.6 * s, 0, 0), body_rot=(0.35, 0, 0), body_z=0.05 * abs(s)); d.face("neutral", 0.5)
        else: d.place((2.1, LINE_Y + 0.75, 0), -0.75); pose(d, armR=(-1.75, 0, 0), armL=(0, 0, 0.6), head=(-0.2, 0, 0)); d.face("angry", 0.5, (-0.3, 0.3))
        h = bump(t, 0.35, 0.75); m.place((-0.15, LINE_Y - 0.62 - 0.35 * ramp(t, 0.35, 0.7), 0.35 * h), PI); pose(m, armL=(-0.5 * h, 0, 0.1), armR=(-0.5 * h, 0, -0.1), head=(0.1, 0, 0)); m.face("happy", 0.5); hu(t, 0, (0.4 * bump(t * 1.7 % 1, 0, 0.5), 0, 0)); pt(t); high(t, 0.25)
    return dict(up=up)


def s9():
    spring(-8.0, -1); m = make_seya(); dirt_line(k=1.0); pt = petals(20, 3, (-3, 3), (-6, -1.5), (0, 5)); lamp("AREA", (2.5, 4, 4), 260, (1.0, 0.92, 0.82), (0, -3.2, 1.5), 3)
    def up(t):
        n = bump(t, 0.12, 0.42) + 0.6 * bump(t, 0.45, 0.72); m.place((0, LINE_Y - 0.62, 0), PI); pose(m, armL=(-0.5, 0, -0.35), armR=(-0.5, 0, 0.35), head=(0.05 + 0.32 * n, 0, 0)); lids(m, t); pt(t); cam((0.25, 1.5, 1.95), (0, -3.2, 1.42), 36, 8, (0, -3.0, 1.8))
    return dict(up=up)


def s10():
    yard("day", line=None); d = make_dol(pot_=False); d.place((0, 3.0, 0), 0); ladle(d); e, hu = chicken((0.95, 2.75, 0), 0.78); tk = at(5, 6); te = at(5, 9)
    def up(t):
        k = ramp(t, 0.1, 0.5); z = ramp(t, te - 0.1, te + 0.03); pose(d, armL=(-0.9, 0, -0.75), armR=(-0.9, 0, 0.75), head=(0.08, 0, 0)); d.face("neutral", 0.5, (0, -0.1)); squint(d, lerp(1.0, 0.36, k)); hu(t, 0, (0, 0.0, lerp(-0.8, 0.05, ramp(t, 0.35, 0.5))), 0, (0, 0), te - 0.05 < t < te + 0.12)
        a, b = V3((0.32, -1.5, 1.55)), V3((0.12, 0.35, 1.68)); u, v = V3((0.32, 3.0, 1.32)), V3((0.12, 3.0, 1.62)); p, q = a.lerp(b, z), u.lerp(v, z); cam(tuple(p + V3((0, 0.12 * t, 0))), tuple(q), 40, 6, (0, 2.7, 1.6)); kick(t, te, 0.03)
    return dict(up=up)


# ---------------- 3. the blue bowl ----------------
BX, BY = 0.86, 3.86  # where the bowl stands on the porch, in front of the panel that slides
DOORCAM = ((-2.7, -1.7, 2.2), (0.62, 4.0, 1.42), 36)


def dol_shadow(parent=None, loc=(0, 0, 0), s=0.9, ears=True):
    """Flat shadow of the boy: with the pot on it is a round head with two ears."""
    if ears: return pot_shadow(parent, loc, s)
    S = mat("shd15", (0.02, 0.016, 0.03), 1.0, emit=0.02); e = empty("psh", loc, parent); e.scale = (s, 0.02, s); box("s1", (0.98, 0.4, 0.98), (0, 0, 0.05), S, e, bevel=0.2, seg=4); cyl("s7", 0.1, 0.42, (0.1, 0, 0.7), S, e, r2=0.012, seg=8, rot=(0, 0.45, 0)); box("s5", (1.05, 0.4, 1.6), (0, 0, -1.15), S, e, bevel=0.15); [box("s6", (0.4, 0.4, 1.2), (0.7 * x, 0, -0.95), S, e, bevel=0.12) for x in (1, -1)]; return e


def at_my_door(ears, line=0.8):
    """Shots 11 and 48: she leaves the bowl; his shadow is on the paper door."""
    h = yard("night", 1.5, line, moon=(-9, 40, 17)); m = make_seya(); c, _ = carry(m, "soup"); b, bu = bowl((BX, BY, 0.5), "soup", s=1.05); sh = dol_shadow(None, (BX + 0.1, 4.93, 1.85), 0.82, ears); lamp("AREA", (-3.4, 0.2, 3.2), 90, (0.8, 0.85, 1.0), (0.3, 3.2, 1.2), 1.4)
    def step(t, t0, away=True):
        k = ramp(t, t0 - 0.5, t0); q = ramp(t, t0 + 0.25, t0 + 1.7) if away else 0.0; show(c, t < t0); show(b, t >= t0); bu(t); w = q * (1 - q) * 4; m.place((lerp(1.72, 2.35, q), lerp(2.72, 1.5, q), 0.02 * abs(math.sin(t * 11)) * w), PI + 0.62 - 0.1 * q)
        pose(m, armL=(-0.98 + 0.3 * k * (t < t0), 0, -0.42 + 0.35 * q), armR=(-0.98 + 0.3 * k * (t < t0), 0, 0.42 - 0.35 * q), head=(0.15 - 0.1 * q, 0, 0.45), body_rot=(0.62 * k * (1 - ramp(t, t0 + 0.05, t0 + 0.4)), 0, 0)); m.skirt.rotation_euler = (0.07 * math.sin(t * 11) * w, 0, 0); m.face("happy", 0.5)
    return h, m, sh, step


def s11():
    h, m, sh, step = at_my_door(False, 0.95)
    def up(t): step(t, 0.62); k = ramp(t, 0.9, 1.5); sh.location = (BX + lerp(1.9, 0.12, k), 4.93, 1.85 + 0.03 * abs(math.sin(t * 12)) * (0 < k < 1)); sh.rotation_euler = (0, 0.12 * math.sin(t * 2), 0); show(sh, t > 0.9); cam((DOORCAM[0][0] + 0.12 * t, DOORCAM[0][1] + 0.1 * t, DOORCAM[0][2]), DOORCAM[1], DOORCAM[2], 9, (0.7, 3.8, 1.2))
    return dict(up=up)


def s12():
    h = yard("night", 1.5, None); b, bu = bowl((BX, BY, 0.5), "soup", s=1.05); d = make_dol(pot_=False); lamp("AREA", (0.2, 1.4, 2.2), 26, (1.0, 0.86, 0.7), (1.2, 4.4, 1.0), 0.5); to = 0.22
    def up(t):
        k = 0.3 * ramp(t, to, to + 0.2); h.door(k, 160); d.place((1.43, 5.45, -0.16), -0.05); pose(d, head=(0.18, 0, 0)); d.face("neutral", 0.5, (-0.5 if t < 0.95 else 0.35, -0.7 if t < 0.95 else -0.05)); squint(d, 0.5); bu(t + 1); cam((0.62 + 0.05 * t, 1.15 + 0.22 * t, 1.18), (1.06, 4.2, 1.13), 40, 7, (BX, BY, 0.8))
    return dict(up=up)


def s13():
    yard("day", line=None); d = make_dol(pot_=False); ladle(d); b, bu = bowl((0, -2.6, 0), "soup", s=1.05); e, hu = chicken((1.25, -2.45, 0), 0.8); e.rotation_euler = (0, 0, -PI / 2 + 0.55); tc = at(7, 6)
    def up(t):
        k = ramp(t, 0.1, 0.75); s = math.sin(t * 20) * (0 < k < 1); b.location.x = lerp(-0.35, 0.3, k); d.place((b.location.x - 1.42, -2.55, 0), PI / 2 - 0.35); pose(d, armR=(-1.12, 0, 0.32), armL=(0.2, 0, 0.5), legL=(0.3 * s, 0, 0), legR=(-0.3 * s, 0, 0), body_rot=(-0.1, 0, 0), head=(0.0, 0, -0.75)); d.face("neutral", 0.5, (0.6, -0.2)); squint(d, 0.6); bu(t + 2); hu(t, 0, (0.75 * ramp(t, tc - 0.05, tc + 0.15), 0.35 * bump(t, 0.3, 0.75), 0), 0); cam((-0.14, -7.5, 1.4), (-0.16, -2.5, 0.92), 34, 8, (0, -2.6, 0.9))
    return dict(up=up)


def s14():
    yard("day", line=None); d = make_dol(pot_=False); ladle(d); B_ = [bowl((1.18, -2.2, 0.3 * i), "none", s=0.95, steam=False)[0] for i in range(4)]; e, hu = chicken((0.1, -2.7, 0), 0.8); tt = [0.0, 0.22, 0.44, 0.66]; S = [0.8, 1.08, 1.45, 1.95]
    def up(t):
        i = sum(t >= x for x in tt) - 1; s = elastic(t, tt[i], S[max(0, i - 1)] if i else 0.8, S[i], 0.3); e.scale = (s,) * 3; [show(o, k <= i) for k, o in enumerate(B_)]; hu(t, 0, (0.55 * abs(math.sin(t * 12)), 0, 0), 0.8 * bump(t, tt[i], tt[i] + 0.25) if i else 0); d.place((-1.2, -1.9, 0), 0.55); pose(d, head=(-0.08 * i, 0, 0), armR=(-0.2, 0, -0.1)); d.face("neutral" if i < 2 else "shock", 0.5, (0.6, -0.4 + 0.3 * i)); cam((0.0, -9.6, 1.6), (0.0, -2.6, 1.42), 38, 9, (0, -2.7, 1.2))
    return dict(up=up)


def s15():
    yard("day", line=None); d = make_dol(pot_=False); ladle(d); e, hu = chicken((0.75, -1.2, 0), 3.5); pf = puffs(12, (0.72, 0.6, 0.45), 3); tb = at(7, 10)
    def up(t):
        k = max(0.0, 1 - t / 0.13); e.location.z = 1.6 * k; w = 0.05 * math.exp(-9 * max(0, t - 0.13)) * math.sin(45 * max(0, t - 0.13)); e.scale = (3.5 * (1 + w), 3.5 * (1 + w), 3.5 * (1 - 1.4 * w)); hu(t, 0, (0.62 * ramp(t, 0.25, 0.5), 0, -0.42 * ramp(t, 0.25, 0.5)), 0, (-0.6, -0.8)); pf((0.85, -1.9, 0), (t - 0.12) / 0.5, 1.05); d.place((-1.15, -3.2, 0.12 * bump(t, 0.13, 0.36)), PI - 0.75); pose(d, head=(-0.62, 0, -0.2), armL=(0.2, 0, 0.3), armR=(0.2, 0, -0.3), body_rot=(-0.12, 0, 0)); d.face("shock", 0.5, (-0.5, 0.6)); cam((-0.1, -11.6, 0.95), (0.05, -1.5, 2.55), 36, 9, (0, -2.4, 2.0)); kick(t, 0.13, 0.09)
    return dict(up=up)


# ---------------- 4. up the mountain ----------------
def big_jar(loc, s=1.0):
    e = empty("bj", loc); e.scale = (s,) * 3; J = mat("onggi", (0.24, 0.1, 0.05), 0.25); sphere("bj1", (0.8, 0.8, 0.72), (0, 0, 0.66), J, e); cyl("bj2", 0.6, 0.16, (0, 0, 1.27), J, e, seg=32); cyl("bj3", 0.54, 0.02, (0, 0, 1.355), mat("bjin", (0.02, 0.01, 0.01), 1), e, seg=28); return e


def s16():
    yard("night", 1.5, 0.75, warm=60, moon=(6, 40, 17)); m = make_seya(); carry(m, "meat"); big_jar((-1.0, -4.1, 0)); d = make_dol(pot_=False); [setattr(o, "hide_render", True) for p in d.hip.values() for o in p.children_recursive]; J = mat("onggi", (0.24, 0.1, 0.05), 0.25); cyl("lid", 0.98, 0.12, (0, 0.02, 0.66), J, d.head, r2=0.9, seg=30); sphere("lidk", (0.2, 0.2, 0.14), (0, 0.02, 0.8), J, d.head, seg=16); lamp("AREA", (-2.4, -7.5, 2.8), 70, (0.9, 0.9, 1.0), (-0.6, -4, 1.3), 1.0); lamp("AREA", (2.6, -6.0, 2.6), 110, (0.86, 0.9, 1.0), (0.4, -1.9, 1.8), 1.2)
    def up(t):
        x = lerp(-0.4, 0.72, t / D); s = abs(math.sin(t * 8)); g = 0.7 * math.sin(t * 5.2); m.place((x, -1.9, 0.09 * s), PI / 2 - 0.62); pose(m, head=(0.05, 0, -0.35 + g), body_rot=(0.14, 0, 0), **ARMS); m.skirt.rotation_euler = (0.1 * math.sin(t * 8), 0, 0); m.face("neutral", 0.5, (0.6 * g, 0)); k = ramp(t, 0.3, 0.55); d.place((-1.0, -4.1, lerp(-1.02, -0.3, k)), 0.35); pose(d, head=(0, 0, 0.45 * ramp(t, 0.5, D))); d.face("neutral", 0.5, (0.7, 0.2)); squint(d, 0.62); cam((0.05, -9.6, 1.85), (0.12, -2.4, 1.5), 38, 8, (0, -3.2, 1.5))
    return dict(up=up)


SL = 0.3
def path(up_=True, moon=(5.8, 40, 13.5)):
    """The mountain path seen from the side. up_: rises to the right."""
    moon_sky(moon, 4.2, n=90, glow=1.8); ridge(5.0, 3.0, 36, (0.018, 0.03, 0.075), 6); g = 1 if up_ else -1; o = box("slope", (60, 14, 6), (0, 4.0, 0), mat("kground2", (0.12, 0.18, 0.14), 0.95)); o.rotation_euler = (0, -SL * g, 0); o.location = (0, 4.0, -3.0 / math.cos(SL)); lamp("AREA", (-3, -9, 5), 780, (0.66, 0.76, 1.0), (0, 0, 1.2), 3.5); lamp("AREA", (6, 5, 8), 420, (0.5, 0.62, 1.0), (0, 0, 1.2), 2.5); r = random.Random(3)
    for i in range(26): x, y = r.uniform(-7, 7), r.choice((r.uniform(1.6, 6), r.uniform(-2.8, -1.4))); rock((r.uniform(0.12, 0.4),) * 3, (x, y, slope(x, g)), i, None, 2)
    for x, y, s in ((-4.6, 5.5, 1.3), (4.4, 6.5, 1.1), (0.3, 8.0, 1.5)): pine_k((x, y, slope(x, g) - 0.4), s)
    return g
def slope(x, g=1): return math.tan(SL) * x * g


def trail(d, e, hu, t, x, g=1, gap=2.35):
    """Two followers in very good disguise."""
    h = abs(math.sin(t * 9)); xb, xh = x - gap, x - gap * 2; d.place((xb, 0, slope(xb, g) + 0.12 * h - 0.05), g * 0 + 0.75); s = math.sin(t * 9); pose(d, legL=(0.4 * s, 0, 0), legR=(-0.4 * s, 0, 0), head=(0, 0, 0.1)); d.face("neutral", 0.5, (0.7, 0.1)); squint(d, 0.6); h2 = abs(math.sin(t * 7 + 1)); e.location = (xh, 0.4, slope(xh, g) + 0.1 * h2); e.rotation_euler = (0, 0, 0.9); hu(t, 0.6, (0, 0, 0), 0, (0.5, 0))


def s17():
    g = path(); m = make_seya(); carry(m, "meat"); L = lantern_ko(None, (0, 0, 0), 120, 0.62); d = make_dol(0.66, False); bush(d.neck, (0, 0.0, 0.42), 1.02, 2); e, hu = chicken((0, 0, 0), 1.75); bush(e, (0, -0.32, 1.42), 0.42, 5)
    def up(t):
        x = lerp(1.35, 2.15, t / D); m.place((x, 0, slope(x) + 0.05 * abs(math.sin(t * 8))), PI / 2 - 0.3); pose(m, body_rot=(0.12, 0, 0), head=(-0.1, 0, 0), **ARMS); m.skirt.rotation_euler = (0.1 * math.sin(t * 8), 0, 0); m.face("neutral", 0.5, (0.4, 0.2)); L.location = (x + 0.95, -0.35, slope(x) + 1.05 + 0.04 * math.sin(t * 8)); trail(d, e, hu, t, x - 0.15, 1, 1.95); cam((-0.28 + 0.25 * t, -10.4, 1.7), (-0.28 + 0.25 * t, 0, 1.3), 38, 9, (0.3, 0, 1.4))
    return dict(up=up)


BOWL = (OX, 3.3)
def s18():
    clearing(gap=False, lan=0, key=0, grass=False); [pine_k((x, y, 0), s) for x, y, s in ((-3.6, -7, 1.3), (3.2, -8.5, 1.5), (0.4, -13, 1.9), (-6.5, -11, 1.8), (6.5, -12, 1.8))]; rock((0.6, 0.5, 0.45), (-1.9, 1.0, 0.1), 5); m = make_seya(); c, _ = carry(m, "meat"); b, _ = bowl((0, 3.0, 0), "meat", s=1.05, steam=False); lamp("AREA", (-3, 8, 5), 420, (0.62, 0.74, 1.0), (0, 2, 1), 2.6); lamp("AREA", (4, -3, 6), 420, (0.5, 0.62, 1.0), (0, 2, 1.4), 2.5); lamp("AREA", (1.5, 5.5, 1.6), 40, (1.0, 0.72, 0.42), (0, 2.4, 1.0), 0.8); tp = at(9, 3)
    def up(t):
        k = ramp(t, tp - 0.45, tp); q = ramp(t, tp + 0.12, tp + 0.4); show(c, False); b.location = (0, lerp(2.8, 3.0, k), 0.97 * (1 - k)); m.place((0, 1.85, 0), PI); pose(m, armL=(-0.98 + 0.1 * k, 0, -0.42 + 0.3 * q), armR=(-0.98 + 0.1 * k, 0, 0.42 - 0.3 * q), head=(-0.55 * k + 0.35 * q, 0, 0), body_rot=(0.95 * k - 0.6 * q, 0, 0), body_z=-0.25 * k); m.face("neutral", 0.5, (0, -0.4 + 0.9 * q)); cam((-0.25, 7.0 - 0.2 * t, 0.82), (0.0, 1.8, 1.05), 36, 7, (0, 2.6, 0.9)); kick(t, tp, 0.015)
    return dict(up=up)


def place_night(n=0, lan=130, prints=10, moon=None, foods="meat"):
    """The clearing with the bowl on its spot. n: which night (moves the moon)."""
    clearing(moon=moon or ((6.5, 40, 15), (1.5, 40, 18.5), (-4.5, 40, 16), (-7.5, 40, 12.5))[n % 4], lan=0); L = lantern_ko(None, (OX + 0.85, BOWL[1] - 0.2, 0.42), lan, 0.72); b, _ = bowl((BOWL[0], BOWL[1], 0), foods, s=1.1, steam=False)
    if prints: footprints(prints, BOWL[1] - 0.25, -STEP * 0.96, SX * 0.5, mat("fpn", (0.03, 0.045, 0.04), 1))
    return b


def s19():
    place_night(0, prints=0); m = make_seya(); F = footprints(10, BOWL[1] - 0.6, -STEP * 0.92, SX, mat("fpn", (0.03, 0.045, 0.04), 1))
    def up(t):
        k = min(1, t / (D - 0.08)); y = lerp(2.3, LINE_Y, k); n = k * 10; s = math.sin(n * PI); m.place((lerp(0.35, SX, k), y, 0.07 * abs(s)), PI); pose(m, armL=(-0.35, 0, 0.35), armR=(-0.35, 0, -0.35), head=(0.05, 0, 0)); m.skirt.rotation_euler = (0.12 * s, 0, 0); m.face("neutral", 0.5); [setattr(o, "hide_render", o.location.y < y + 0.35) for o in F]; front(t, 0.0, 9, (0, y, 1.2))
    return dict(up=up)


def sit_down(m, t, t0, x=SX):
    """She turns to us, folds up and closes her eyes."""
    r = PI * (1 - ramp(t, t0 - 0.32, t0)); k = ramp(t, t0 - 0.04, t0 + 0.2)
    if k < 0.7: m.sit_(False); m.place((x, LINE_Y, -0.88 * k), r); pose(m, armL=(-0.62 * k, 0, 0.35 - 0.6 * k), armR=(-0.62 * k, 0, -0.35 + 0.6 * k), head=(0.05, 0, 0)); m.face("neutral", 0.5)
    else:
        m.sit_(True); seat(m, (x, LINE_Y, 0), 0.04, t); u = elastic(t, t0 + 0.13, 1.18, 1.0, 0.4); m.dome.scale = (1.28 * u, 1.2 * u, 0.5 / u)
        if t < t0 + 0.42: m.face("neutral", 0.5)
        else: lids(m, t)


def s20():
    place_night(0); m = make_seya()
    def up(t): sit_down(m, t, 0.42); front(t + 1.5)
    return dict(up=up)


def s21():
    place_night(0, lan=60); m = sitter(); B = Beast(); B.place((1.25, 5.4 + NOSE, 0), 0.05); tl = at(10, 5)
    def up(t): calm(m, t, head=(0.03 * math.sin(t * 2), 0, 0)); B.stand(t, 0, 1, (0.0, 0, 0)); B.look("glow", 0.5); show(B.root, False); [(setattr(o, "hide_render", t < tl - 0.1), setattr(o, "scale", (0.19, 0.05, 0.2 * max(0.05, ramp(t, tl - 0.1, tl + 0.12)) * (0.1 if tl + 0.5 < t < tl + 0.6 else 1)))) for o in B.glow]; cam((-0.02, -7.2 + 0.28 * t, 1.75), (-0.12, -2.7, 1.5), 42, 4.0, (SX, LINE_Y - 0.4, 1.45))
    return dict(up=up)


def hops(n=9, c=(0, 0), r=1.6, seed=5):
    """Pebbles that jump when something heavy lands or purrs."""
    q = random.Random(seed); S = [(rock((q.uniform(0.05, 0.1),) * 3, (c[0] + q.uniform(-r, r), c[1] + q.uniform(-r, r) * 0.6, 0.04), i, None, 1), q.uniform(0.6, 1.2), q.uniform(0, 6)) for i in range(n)]
    def up(t, t0=None, purr=0.0):
        for o, h, f in S:
            u = (t - t0) if t0 is not None and t >= t0 else 9; o.location.z = 0.04 + (max(0, 1.7 * h * u - 4.9 * u * u) if u < 0.5 else 0) + purr * 0.07 * h * abs(math.sin(t * 27 + f))
    return up


def s22():
    place_night(0, lan=90, prints=0); B = Beast(); H = hops(10, (OX - 0.2, 2.6), 1.3); pf = puffs(9, (0.3, 0.33, 0.36), 4); tl = 0.3; b = [o for o in bpy.data.objects if o.name.startswith("bowl")][-1]; lamp("AREA", (-1.2, 0.6, 1.4), 26, (0.8, 0.86, 1.0), (OX, 3.8, 0.4), 0.7)
    def up(t):
        k = ramp(t, tl - 0.2, tl); B.place((OX - 0.98, 4.75 + 0.5 * (1 - k), 0.95 * (1 - k)), 0); B.stand(0.2, 0); B.leg["FR"].rotation_euler.x = 0.5; B.look("glow", 0.5); H(t, tl); pf((OX - 1.25, 3.7, 0), (t - tl) / 0.45, 0.4); u = t - tl; b.location.z = max(0, 0.9 * u - 4.9 * u * u) if u > 0 else 0; cam((0.6, 0.7, 0.42), (0.52, 3.6, 0.56), 37, 6, (0.0, 3.5, 0.4)); kick(t, tl, 0.06)
    return dict(up=up)


def s23():
    place_night(0, lan=170, prints=0, moon=(2.2, 40, 20.5)); B = Beast(); lamp("AREA", (-1.8, -0.8, 1.2), 60, (0.7, 0.8, 1.0), (OX, 4, 2.2), 1.2)
    def up(t):
        k = ramp(t, -0.1, 0.45); q = ramp(t, 0.7, 1.05); B.place((0.62, lerp(8.8, 6.35, k), 0), 0); B.stand(t, 1.0 if k < 1 else 0, 1.2, (0.1 + 0.42 * bump(t, 0.4, 0.95), 0, 0.0)); B.look("slit", 0.5, (0.0, -0.8) if t < 0.85 else (-0.6, -0.3)); B.ear(0.1, 0.25 * bump(t, 0.75, 0.95)); cam((0.3, -1.5 + 0.2 * t, 0.55), (0.5, 4.2, 2.0), 32, 8, (0.6, 4.0, 2.0)); kick(t, 0.05, 0.02)
    return dict(up=up)


# ---------------- 5. nine, eight, seven ----------------
def s24():
    b = place_night(1); m = sitter(); B = Beast(); tc = at(12, 4); K0 = tuple(BG.inputs[0].default_value)[:3]; LG = [(o, o.data.energy) for o in bpy.data.objects if o.type == "LIGHT"]; H = hops(8, (OX, 2.2), 1.4); n = 2; per = (tc - 0.1) / n
    def up(t):
        u = t / per; d = 0.5 - 0.5 * math.cos(2 * PI * u) if t < tc - 0.1 else 0.0; calm(m, t); y = BOWL[1] + 0.15 if t < tc - 0.1 else lerp(BOWL[1] + 0.15, 2.45, ramp(t, tc - 0.08, tc + 0.16)); vis = d < 0.55; B.place((OX - 0.1, y + NOSE, 0), 0); B.stand(t, 0.9 * (tc - 0.08 < t < tc + 0.16), 1.4, (0.4 if t < tc - 0.1 else 0.1, 0, 0)); B.look("slit", 0.5, (-0.5, -0.4)); show(B.root, vis); show(m.root, vis)
        if vis: B.look("slit", 0.5, (-0.5, -0.4)); m.sit_(True); calm(m, t); m.scarf_ = None
        BG.inputs[0].default_value = (*vlerp(K0, (0.5, 0.66, 0.9), d), 1); [setattr(o.data, "energy", e * (1 + 1.6 * d)) for o, e in LG]; H(t, tc + 0.12); high(t); kick(t, tc + 0.12, 0.05)
    return dict(up=up)


def nights(n, moon):
    b = place_night(n, lan=70, moon=moon); m = sitter(); B = Beast(); return m, B, hops(8, (OX, 0.8), 1.5, n + 5)
NINE, EIGHT, SEVEN = 2.1, 1.0, -0.1  # how far his nose is from us (y)


def s25():
    m, B, H = nights(1, (4.8, 40, 17))
    def up(t): calm(m, t); k = elastic(t, 0.0, 0.5, 0.0, 0.35); B.place((OX, NINE + k + NOSE, 0), 0.06); B.stand(t, 0, 1, (0.16, 0, 0.0), 1.5); B.ear(0.75); B.look("slit", 0.5, (-0.5, -0.4)); H(t, 0.05); front(t, 0.25)
    return dict(up=up)


def s26():
    m, B, H = nights(2, (-0.5, 40, 18))
    def up(t): calm(m, t); B.place((OX + 0.1, EIGHT + 1.96, 0), 0.0); B.sit(t, (-0.12, 0, 1.0)); B.ear(0.0, 0.2 * bump(t, 0.2, 0.4)); B.look("calm", 0.5, (0.9, 0.8)); H(t, 0.05); front(t, 0.25)
    return dict(up=up)


def s27():
    m, B, H = nights(3, (-5.5, 40, 15))
    def up(t): calm(m, t); B.place((OX + 0.05, SEVEN + NOSE - 0.22 * ramp(t, 0.35, 0.8), 0), 0.05); B.lie(t, (0.42, 0, 0)); B.ear(0.35, 0.15 * math.sin(t * 9)); B.look("wide", 0.5, (-0.7, 0.3)); H(t, 0.05); front(t, 0.25)
    return dict(up=up)


def s28():
    BG.inputs[0].default_value = (0.05, 0.07, 0.17, 1); BG.inputs[1].default_value = 0.8; box("flr", (12, 0.2, 14), (0, 1.35, 1.5), mat("ondol", (0.5, 0.29, 0.1), 0.35)); [box("fls", (12, 0.02, 0.02), (0, 1.245, -3 + 0.9 * i), mat("ondol2", (0.36, 0.2, 0.07), 0.5)) for i in range(11)]; F = floral("quilt15", (0.05, 0.14, 0.5), ((1.0, 0.75, 0.2), (0.95, 0.3, 0.4), (0.9, 0.9, 0.95)), 2.6, 0.24); box("yo", (2.75, 0.24, 3.9), (0.05, 1.12, 0.75), mat("yo", (0.8, 0.12, 0.16), 0.9), bevel=0.1, seg=4)
    for x, c in ((-0.55, (0.98, 0.94, 0.84)), (0.72, (0.98, 0.94, 0.84))): box("plw", (1.02, 0.34, 0.62), (x, 0.9, 1.68), mat("plw", c, 0.9), bevel=0.14, seg=5); [cyl("ple", 0.17, 0.04, (x + 0.52 * k, 0.9, 1.68), mat("ple", (0.85, 0.1, 0.2), 0.8), seg=20, rot=(0, PI2, 0)) for k in (1, -1)]
    d = make_dol(0.66, True); d.place((-0.55, 0.52, 0.0), 0); e, hu = chicken((0.72, 0.6, 0.12), 1.12); hb, _ = bowl((0, 0.04, 0.68), "none", [o for o in e.children_recursive if o.name.startswith("hh")][0], 0.6, False); hb.rotation_euler = (PI, 0, 0); box("quilt", (2.62, 0.62, 2.6), (0.05, 0.22, 0.02), F, bevel=0.22, seg=5); box("qedge", (2.6, 0.66, 0.3), (0.05, 0.215, 1.2), mat("qedge", (0.97, 0.95, 0.9), 0.9), bevel=0.13, seg=4); [box("hnd", (0.29, 0.3, 0.3), (-0.55 + 0.42 * x, -0.12, 1.32), KSKIN, bevel=0.08) for x in (1, -1)]
    e2 = empty("ldq", (0.08, -0.3, 0.72)); cyl("ld1", 0.03, 0.95, (0, 0, 0), WOOD, e2, seg=10); sphere("ld2", (0.15, 0.1, 0.15), (0, -0.02, 0.55), BRASS, e2, seg=18); e2.rotation_euler = (0, -0.35, 0); lamp("AREA", (-3.2, -4.2, 4.6), 260, (0.62, 0.75, 1.0), (0, 0.4, 1.2), 1.6); lamp("AREA", (2.6, -4.6, 0.6), 110, (1.0, 0.72, 0.46), (0, 0.4, 1.2), 1.6); tp = at(13, 5)
    def up(t):
        g = math.sin(t * 3.1); z = 0.0; pose(d, head=(0, 0, 0.12 * g)); d.face("neutral", 0.5, (0.75 * (1 if g > 0 else -1), 0)); b = bump(t, tp, tp + 0.3); d.pot.location.z = 0.4 - 0.09 * b; s = 1.0 + 0.012 * math.sin(t * 3); hu(t, 0, (0.0, 0.0, 0.1 * g), 0, (0.9 * (1 if g > 0 else -1), 0.1), False); e.scale = (1.12 * s,) * 3; cam((0.05, -5.6 + 0.12 * t, 1.38), (0.05, 0.4, 1.3), 40, 8, (-0.3, 0.2, 1.5))
    return dict(up=up)


# ---------------- 6. three, two, one ----------------
def near(t, push=0.15): cam((0.05, -7.9 + push * t, 2.0), (0.05, -1.5, 1.68), 38, 8, (SX, LINE_Y, 1.5))
def close_night(moon): place_night(0, prints=0, moon=moon); m = sitter(); B = Beast(); lamp("AREA", (-1.8, -6.6, 3.0), 60, (1.0, 0.82, 0.62), (0, LINE_Y, 1.2), 1.2); return m, B


def s29():
    m, B = close_night((5.0, 40, 15.5))
    def up(t): calm(m, t); B.place((0.62, -0.75 + NOSE + 0.35 * max(0, 1 - t / 0.2), 0), 0.05); B.stand(t, 0, 1, (0.18 + 0.04 * math.sin(t * 13), 0, -0.05), 0.6); B.ear(0.2); B.look("wide", 0.5, (-0.7, -0.5)); near(t)
    return dict(up=up)


def s30():
    m, B = close_night((0.0, 40, 16.5))
    def up(t): j = 0.02 * math.sin(t * 40) * (t > 0.25); calm(m, t, head=(0.02, 0.06, 0.0)); m.root.location.x += j * 0.4; B.place((0.7, -1.75 + NOSE, 0), 0.08); B.stand(t, 0, 1, (0.34 + 0.05 * math.sin(t * 15), 0.0, -0.32), 1.4); B.ear(0.1); B.look("wide", 0.5, (-0.8, -0.3)); near(t)
    return dict(up=up)


def s31():
    m, B = close_night((-5.0, 40, 14.5)); tn = 0.2; sw = sphere("swt", (0.05, 0.035, 0.08), (0, 0, 0), TEAR, seg=12)
    def up(t):
        k = ramp(t, 0.0, tn); sq = bump(t, tn - 0.04, tn + 0.35); calm(m, t, head=(0, -0.2 * k + 0.02 * math.sin(t * 50) * k, 0)); B.place((0.72 - 0.06 * k, -2.25 + NOSE, 0), 0.12); B.stand(t, 0, 1, (0.5, 0, -0.62), 2.0); B.ear(-0.1); B.look("happy" if t > tn + 0.15 else "wide", 0.5, (-0.8, 0)); p = W(m.head, (-0.38, -0.47, 0.3 - 0.35 * max(0, t - 0.25))); sw.location = p; show(sw, t > 0.25); near(t, 0.4)
    return dict(up=up)


# ---------------- 7. her lap, one whisker ----------------
LAP = (2.18, LINE_Y - 0.6); LX = -0.92
def lap(moon=(4.5, 40, 16), warm=95):
    place_night(0, prints=0, moon=moon); m = sitter(); B = Beast(); lamp("AREA", (-2.4, -6.8, 4.4), warm, (1.0, 0.84, 0.66), (0, LINE_Y, 1.0), 1.6); return m, B, hops(10, (0, -4.0), 1.5, 8)
def on_lap(B, t, k=1.0, purr=1.0, head=(0.16, -0.12, 1.12)):
    B.place((LAP[0], LAP[1], 0.55 * (1 - k)), -PI / 2 + 0.1); B.lie(t, (lerp(-0.25, head[0], k), head[1], head[2])); B.ear(0.25 - 0.1 * math.sin(t * 3))
    if purr: B.purr(t, purr)
LCAM = ((0.15, -8.4, 3.9), (0.12, -2.95, 1.0), 38)


def s32():
    m, B, H = lap(); tf = at(15, 3) + 0.16
    def up(t):
        k = ramp(t, 0.02, tf); p = ramp(t, tf + 0.15, tf + 0.4); sq = bump(t, tf, tf + 0.3); on_lap(B, t, k, p); B.look("calm" if t < tf - 0.1 else "sleep", 0.5, (-0.2, 0.2)); seat(m, (LX, LINE_Y, -0.06 * sq), 0.2, t, (0.12 * p, 0, 0.12 * p), (-0.75, 0, -0.1), (-0.75, 0, 0.1)); m.face("shock" if tf - 0.05 < t < tf + 0.75 else "happy" if t > tf else "neutral", 0.5, (0.25, -0.7)); H(t, tf, p); cam(LCAM[0], LCAM[1], LCAM[2], 9, (0, -3.2, 1.2)); kick(t, tf, 0.07); CAM.location.x += 0.006 * p * math.sin(t * 131)
    return dict(up=up)


def s33():
    m, B, H = lap(); lamp("AREA", (-2.6, -5.6, 2.4), 40, (0.86, 0.92, 1.0), (-1.4, -3.2, 1.9), 0.8); g, op = scissors(None, (0, 0, 0), 0.72); st = [box("glt", (0.025, 0.01, l), (0, 0, 0), mat("glint", (1, 1, 1), 0.5, emit=14), bevel=0) for l in (0.62, 0.42)]; ts = at(16, 5)
    def up(t):
        k = ramp(t, 0.45, 0.95); o = elastic(t, ts, 0.05, 0.42, 0.45) if t > ts else 0.05; on_lap(B, t, 1, 0.6); B.look("sleep"); seat(m, (LX, LINE_Y, 0), 0.1, t, (0.1, 0, 0.18 * k), (-0.7, 0, -0.1), (lerp(-0.4, -1.95, k), 0, 0.02)); m.face("neutral", 0.5, (-0.6 * k, 0.1 * k - 0.4 * (1 - k))); q = W(m.sh["R"], (0, -0.12, -0.86)); g.location = q + V3((-0.05, -0.1, 0.42)); g.rotation_euler = (0.1, 0.12, 0.3); op(o); show(g, k > 0.05); f = bump(t, ts + 0.02, ts + 0.4); c = g.location + V3((-0.22, -0.12, 0.55))
        for i, b in enumerate(st): b.location = c; b.rotation_euler = (0, PI2 * i + t * 2, 0); b.scale = (f + 0.001,) * 3; show(b, f > 0.02)
        H(t, None, 0.5); cam((-0.75, -7.5 + 0.12 * t, 3.2), (-0.92, -2.9, 1.52), 36, 8, (-1.0, -3.1, 1.7))
    return dict(up=up)


def s34():
    d = hideout()
    def up(t): j = 0.012 * math.sin(t * 70); d.place((j, 0.95, -0.12), 0); pose(d, armL=(-1.42, 0, -0.32), armR=(-1.42, 0, 0.32), head=(0.1, 0, 0)); d.helmet(True); [setattr(o, "hide_render", False) for o in d.crown]; d.pot.location = (0, -0.66, -0.8); d.pot.rotation_euler = (-1.2 + 0.05 * math.sin(t * 40), 0, 0); d.face("stare", t); [setattr(o, "hide_render", True) for o in d.mouths.values()]; d.mouths["grin"].hide_render = False; d.kids_follow(); cam((0, -2.5 + 0.3 * t, 1.62), (0, 0.6, 1.42), 42, 5.6, (0, 0.5, 1.45))
    return dict(up=up)


def s35():
    m, B, H = lap(); g, op = scissors(None, (0, 0, 0), 0.62); seat(m, (SX, LINE_Y, 0), 0.04, 0); tc = 0.3; w2 = big_whisker(None, (0, 0, 0), 0.95, 0.017)
    def up(t):
        on_lap(B, 0.4, 1, 0.0); R = B.head; c = W(R, (0.8, -2.95, 0.42)); q = W(R, (0.56, -0.5, -0.04)); p = W(R, (0.86, -0.9, -0.2)); k = ramp(t, tc - 0.12, tc); g.location = p + V3((0.0, -0.05, -0.36 - 0.5 * (1 - ramp(t, 0.0, 0.16)) - 0.7 * ramp(t, tc + 0.18, tc + 0.4))); g.rotation_euler = (0.0, 0.1, 0.0); op(lerp(0.42, 0.0, k) if t < tc + 0.12 else 0.2); show(B.one, t < tc); show(w2, t >= tc); u = max(0, t - tc); w2.location = W(R, (0.72, -0.9, -0.2)) + V3((0.03 * u, -0.05 * u, 0.12 * u)); w2.rotation_euler = (0, PI2 - 0.2 - 1.2 * u, 0.9); B.look("one" if tc + 0.12 < t < tc + 0.5 else "sleep", 0.5, (0.2, -0.2)); m.root.location.z = -9; cam(tuple(c), tuple(q), 40, 6, tuple(W(R, (0.3, -0.7, -0.1)))); kick(t, tc, 0.02)
    return dict(up=up)


def s36():
    m, B, H = lap((-13.4, 40, 17.4), 60); w = big_whisker(None, (0, 0, 0), 1.05, 0.022); L = lamp("POINT", (0, 0, 0), 16, (1.0, 0.96, 0.8), size=0.2)
    def up(t):
        k = ramp(t, 0.0, 0.4); on_lap(B, t, 1, 0.5); B.look("sleep"); seat(m, (LX, LINE_Y, 0), 0.1, t, (-0.3 * k, 0, 0.22 * k), (-0.7, 0, -0.1), (lerp(-1.6, -2.75, k), 0, -0.22)); m.face("happy", 0.5, (-0.45, 0.75)); p = W(m.sh["R"], (0, -0.12, -0.92)); w.location = p + V3((-0.02, -0.1, 0.5)); w.rotation_euler = (0.1, -0.16 + 0.05 * math.sin(t * 4), 0); L.location = p + V3((0, -0.35, 0.6)); H(t, None, 0.4); cam((0.05, -8.3 + 0.12 * t, 1.55), (-0.56, -2.7, 1.98), 35, 8, (-0.8, -3, 1.9))
    return dict(up=up)


# ---------------- 8. at the wall ----------------
def s37():
    g = path(False, (-5.5, 40, 13)); m = make_seya(); w = big_whisker(None, (0, 0, 0), 0.95, 0.022); L = lamp("POINT", (0, 0, 0), 30, (1.0, 0.96, 0.8), size=0.3); d = make_dol(0.66, True); bush(d.neck, (0, 0.05, 0.3), 0.98, 2); e, hu = chicken((0, 0, 0), 1.75); bush(e, (0, -0.32, 1.42), 0.42, 5)
    def up(t):
        x = lerp(0.9, 2.0, t / D); s = math.sin(t * 17); m.place((x, 0, slope(x, -1) + 0.16 * abs(s)), PI / 2 - 0.35); pose(m, armL=(-0.9 * s, 0, 0.35), armR=(-2.6, 0, -0.1), head=(-0.1, 0, 0), body_rot=(0.26, 0, 0)); m.skirt.rotation_euler = (0.25 * s, 0.1 * s, 0); m.face("grin", 0.5); p = W(m.sh["R"], (0, -0.1, -0.92)); w.location = p + V3((0, -0.05, 0.42)); w.rotation_euler = (0, -0.3 + 0.1 * s, 0); L.location = p + V3((0, -0.4, 0.5)); trail(d, e, hu, t * 1.7, x - 0.25, -1, 1.95); cam((0.0 + 0.45 * t, -11.6, 2.0), (0.0 + 0.45 * t, 0, 1.45), 36, 9, (0.3, 0, 1.4))
    return dict(up=up)


WX, WZ = 1.0, 2.3
def outside(win=True, lan=True, blue=None, tree=True):
    """The wall behind the healer's hut. Returns nothing; the wall is at y=1.2."""
    moon_sky(None, n=60); ground((0.09, 0.12, 0.1)); CL = mat("clayo", (0.5, 0.37, 0.24), 0.95); box("ow", (16, 0.3, 4.2), (0, 1.35, 2.1), CL); r = random.Random(2); o = box("eave", (16, 2.4, 0.3), (0, 0.9, 4.35), STRAW, bevel=0.12); o.rotation_euler = (0.32, 0, 0)
    for i in range(22): rock((r.uniform(0.18, 0.34), 0.1, r.uniform(0.14, 0.22)), (-5 + 0.48 * i, 1.2, r.uniform(0.1, 0.5)), i, mat("kstone", (0.42, 0.42, 0.44), 0.9), 2)
    for x in (-2.6, 2.75): box("opo", (0.24, 0.2, 4.2), (x, 1.15, 2.1), WOOD, bevel=0.02)
    if win:
        G = mat("winw", (1.0, 0.72, 0.4), 0.9, emit=1.7, emit_col=(1.0, 0.62, 0.28)); plane("ww", 1.15, 1.05, (WX, 1.17, WZ), G)
        for a in (-0.6, 0.6): box("w1", (0.1, 0.1, 1.2), (WX + a, 1.14, WZ), WOOD, bevel=0.015)
        for z in (-0.55, 0.55): box("w2", (1.3, 0.1, 0.1), (WX, 1.14, WZ + z), WOOD, bevel=0.015)
        for a in (-0.29, 0, 0.29): box("w3", (0.03, 0.05, 1.05), (WX + a, 1.14, WZ), WOOD)
        for z in (-0.26, 0, 0.26): box("w4", (1.15, 0.05, 0.03), (WX, 1.14, WZ + z), WOOD)
        lamp("AREA", (WX, 0.95, WZ), 30, (1.0, 0.66, 0.34), (WX - 0.8, -1.2, 0.9), 0.9)
    for i in range(14): cyl("fwd", 0.13, 0.7, (-2.15 + 0.27 * (i % 5) + 0.13 * ((i // 5) % 2), 0.85, 0.14 + 0.235 * (i // 5)), mat("kbark", (0.24, 0.14, 0.09), 0.95), seg=10, rot=(PI2, 0, 0)) if i % 5 < 4 else None
    lamp("AREA", (-4, -7, 6), 420, (0.62, 0.74, 1.0), (0, 0.5, 1.4), 3); lamp("AREA", (3.5, -5, 4), 150, (0.7, 0.76, 1.0), (0, 0.5, 1.4), 2)
    if lan: lantern_ko(None, (-0.95, -0.55, 0.34), 26, 0.55)


def listen(d, t, x=-0.12, head=(0, 0.0, 0), rz=0.95, z=0.0): d.place((x, 0.52, z), rz); pose(d, armL=(-1.6, 0, 0.25), armR=(-0.3, 0, -0.15), head=(head[0], head[1] + 0.16, head[2]), body_rot=(0, 0.06, 0))


def s38():
    outside(); d = make_dol(); ladle(d); tk = 0.32; R_ = [ring("wv", 0.2, (0, 0, 0), mat("wave", (1, 1, 1), 0.5, emit=2.0), None, 0.012) for _ in "abc"]
    def up(t):
        k = ramp(t, tk - 0.2, tk); listen(d, t, -0.12 - 0.35 * (1 - k)); d.root.location.y -= 0.32 * (1 - k); d.face("neutral", 0.5, (0.6, 0.35)); u = t - tk
        for i, r in enumerate(R_): q = u - 0.09 * i; show(r, 0 < q < 0.45); r.location = (0.1, 0.35, 1.98); a = 0.25 + 1.5 * max(0, q); r.scale = (a, a, a)
        cam((0.18, -5.3 + 0.12 * t, 1.6), (0.32, 0.8, 1.42), 38, 7, (0, 0.5, 1.6)); kick(t, tk, 0.03)
    return dict(up=up)


# ---------------- 9. the healer ----------------
HL, SY = (-0.98, 1.15, 0), (1.02, 1.0, 0)
def two(t=0, whisk=True):
    f, w = healer_room(); h = make_healer(); m = make_seya(); W_ = big_whisker(None, (0, 0, 0), 0.8, 0.016) if whisk else None; return f, h, m, W_
def low(c, loc, rz, drop=0.62, **k): s = c.root.scale[0]; c.place((loc[0], loc[1], loc[2] - drop * s), rz); pose(c, **k)


def s39():
    f, h, m, w = two(); show(h.root, False); L = lamp("POINT", (0, 0, 0), 14, (1.0, 0.96, 0.8), size=0.2)
    def up(t):
        f(t); k = elastic(t, 0.0, 0.0, 1.0, 0.35); m.place((0.1, lerp(1.9, 0.0, min(1, k)), 0), 0); pose(m, armL=(-0.6, 0, -0.2), armR=(-2.9, 0, -0.1), head=(-0.06, 0, 0), body_z=0.05 * abs(math.sin(t * 10))); m.face("grin", 0.5); talk_mouth(m, say("M", t)); p = W(m.sh["R"], (0, -0.1, -0.92)); w.location = p + V3((0, -0.05, 0.36)); w.rotation_euler = (0, -0.2 + 0.1 * math.sin(t * 12), 0); L.location = p + V3((0, -0.4, 0.3)); cam((0.0, -5.6, 2.1), (-0.05, 0.2, 2.05), 38, 6, (0.1, -0.2, 2.2))
    return dict(up=up)
ROOM = ((0.0, -5.7, 1.95), (0.02, 0.9, 1.28), 38)


def s40():
    f, h, m, w = two(); tg = at(19, 4) + 0.1
    def up(t):
        f(t); k = ramp(t, tg - 0.25, tg); low(h, HL, 0.72, 0.55, armL=(-1.0, 0, -0.3), armR=(lerp(-0.5, -1.15, k), 0, 0.2), head=(0.05, 0.0, 0.1)); h.face("neutral" if t < tg else "shock", 0.5, (0.4, -0.2)); low(m, SY, -0.72, 0.6, armL=(-0.7, 0, 0), armR=(-1.25, 0, 0.35), body_rot=(0.22, 0, 0), head=(-0.05, 0, 0)); m.face("happy", 0.5, (-0.4, -0.1)); talk_mouth(m, say("M", t)); a = W(m.sh["R"], (0, -0.12, -0.95)); b = W(h.sh["L"], (0, -0.16, -0.95)); w.location = a.lerp(b, k) + V3((0, -0.05, 0.3)); w.rotation_euler = (0, 0.25 - 0.4 * k, 0); cam((ROOM[0][0], ROOM[0][1] + 0.1 * t, ROOM[0][2]), ROOM[1], ROOM[2], 8, (0, 1.0, 1.5))
    return dict(up=up)


def face_m(t, kind, look=(0, 0), k=0.0, head=(0, 0, 0), **a): return None


def seya_close(): f, w = healer_room(fire=110); m = make_seya(); lamp("AREA", (-0.9, -1.2, 1.0), 14, (1.0, 0.62, 0.3), (0.3, 0.6, 1.6), 0.7); return f, m
MCAM = ((-0.35, -3.05, 1.72), (0.26, 0.9, 1.6), 42)


def s41():
    f, m = seya_close(); tm = at(19, 12); T = [sphere("ter", (0.05, 0.03, 0.045), (0, 0, 0), TEAR, seg=12) for _ in "ab"]
    def up(t):
        f(t); low(m, (0.35, 0.9, 0), -0.32, 0.6, armL=(-1.5, 0, -0.62), armR=(-1.5, 0, 0.62), head=(-0.02 + 0.05 * math.sin(t * 5), 0.1 * ramp(t, tm - 0.3, tm), 0), body_z=0.02 * math.sin(t * 9)); m.face("happy" if t < tm - 0.1 else "sad", 0.5, (-0.3, 0.1)); talk_mouth(m, say("M", t)); q = ramp(t, tm - 0.1, tm + 0.3)
        for o, x in zip(T, (0.21, -0.21)): o.location = W(m.head, (x + 0.03, -0.47, -0.09)); o.scale = (0.06 * q + 0.001, 0.03, 0.04 * q + 0.001); show(o, q > 0.03)
        cam((MCAM[0][0], MCAM[0][1] + 0.12 * t, MCAM[0][2]), MCAM[1], MCAM[2], 4.5, (0.3, 0.5, 1.65))
    return dict(up=up)


BOYCAM = ((0.12, -3.1, 1.66), (0.18, 0.6, 1.56), 42)
def s42():
    outside(); d = make_dol(); ladle(d); tw = at(20, 1)
    def up(t): k = ramp(t, tw - 0.08, tw + 0.14); listen(d, t, -0.05, (0.02, 0.0, -0.75 * k), 0.95 - 0.1 * k); d.face("neutral" if t > 0.3 else "shock", 0.5, (0.3 * (1 - k), 0.1)); [setattr(b, "location", (b.location.x, b.location.y, b.location.z + (0.07 if i == 0 else -0.02) * k)) for i, b in enumerate(d.brows)]; cam((BOYCAM[0][0], BOYCAM[0][1] + 0.1 * t, BOYCAM[0][2]), BOYCAM[1], BOYCAM[2], 5.6, (0, 0.2, 1.65))
    return dict(up=up)


def heart(parent=None, loc=(0, 0, 0), s=0.2, col=(1.0, 0.16, 0.3)):
    n = 40; vs = [(0, -0.35, -0.1), (0, 0.35, -0.1)]; P_ = [(16 * math.sin(a) ** 3 / 16, (13 * math.cos(a) - 5 * math.cos(2 * a) - 2 * math.cos(3 * a) - math.cos(4 * a)) / 16) for a in [i * math.tau / n for i in range(n)]]; vs += [(x, 0, z) for x, z in P_]; fs = [(0, 2 + i, 2 + (i + 1) % n) for i in range(n)] + [(1, 2 + (i + 1) % n, 2 + i) for i in range(n)]
    me = bpy.data.meshes.new("heart"); me.from_pydata(vs, [], fs); me.materials.append(mat("heart15", col, 0.4, emit=0.7)); o = bpy.data.objects.new("heart", me); o.location = loc; o.scale = (s,) * 3; return link(o, parent)


def s43():
    outside(win=False, lan=False); B = Beast(1.12); H_ = [heart(s=0.16) for _ in range(5)]; lantern_ko(None, (1.5, 0.2, 0.42), 70, 0.7); lamp("AREA", (-1.4, -4.6, 2.2), 90, (1.0, 0.84, 0.64), (0, -1, 1.8), 1.4); b, _ = bowl((-1.05, -2.0, 0), "none", s=1.05, steam=False)
    def up(t):
        B.place((0.12, 0.55, 0), 0.0); B.sit(t, (-0.05, 0.2 * math.sin(t * 5), 0.0)); B.ear(0, 0.12 * math.sin(t * 9)); B.look("happy", 0.5, k=0.3 + 0.2 * abs(math.sin(t * 9))); B.tail(t, 0.25, 11, 1.2)
        for i, h in enumerate(H_): u = (t * 0.8 + i * 0.2) % 1.0; h.location = (0.12 + (-1) ** i * (0.75 + 0.12 * i), -1.1, 2.4 + 1.5 * u); q = 0.17 * math.sin(PI * u); h.scale = (q + 0.001,) * 3; h.rotation_euler = (0, 0.3 * math.sin(t * 5 + i), 0)
        cam((0.05, -7.6 + 0.12 * t, 1.75), (0.05, 0, 1.95), 38, 8, (0.1, -1.2, 2.2))
    return dict(up=up)


HCAM = ((0.5, -2.9, 1.52), (-0.36, 0.95, 1.38), 42)
def healer_close(warm=16): f, w = healer_room(fire=110); h = make_healer(); lamp("AREA", (0.9, -1.2, 0.9), warm, (1.0, 0.62, 0.3), (-0.4, 0.6, 1.5), 0.7); return f, h


def s44():
    f, h = healer_close(); w = big_whisker(None, (0, 0, 0), 0.72, 0.014); tl = at(21, 0) + 0.05
    def up(t):
        f(t); k = ramp(t, tl + 0.15, tl + 0.45); low(h, (-0.42, 1.0, 0), 0.3, 0.55, armL=(-1.75, 0, -0.32), armR=(-0.6, 0, 0.2), head=(0.12 - 0.12 * k, 0.12 * (1 - k), 0.16 * (1 - k))); h.face("neutral", 0.5, (0.5 * (1 - k) + 0.3 * k, -0.1)); [setattr(e, "scale", (e.scale[0] * (1.25 if (i == 0) and k < 0.5 else 1), e.scale[1], e.scale[2] * (1.25 if i == 0 and k < 0.5 else 0.8 if k < 0.5 else 1))) for i, e in enumerate(h.eyes)]; talk_mouth(h, say("H", t)); w.location = W(h.sh["L"], (0, -0.14, -0.95)) + V3((0, -0.05, 0.3)); w.rotation_euler = (0, 0.12 + 0.04 * math.sin(t * 3), 0); cam((HCAM[0][0], HCAM[0][1] + 0.08 * t, HCAM[0][2]), HCAM[1], HCAM[2], 5, (-0.4, 0.6, 1.45))
    return dict(up=up)


def s45():
    f, m = seya_close(); ts = at(22, 2)
    def up(t):
        f(t); k = ramp(t, ts - 0.1, ts + 0.15); low(m, (0.35, 0.9, 0), -0.32, 0.6, armL=(lerp(-0.6, -1.7, k), 0, lerp(-0.4, 0.45, k)), armR=(lerp(-0.6, -1.7, k), 0, lerp(0.4, -0.45, k)), head=(0.02, 0.0, 0.05 * math.sin(t * 3)), body_z=0.01 * math.sin(t * 6)); m.face("happy", 0.5, (-0.3, 0)); talk_mouth(m, say("M", t)); cam((MCAM[0][0], MCAM[0][1] + 0.08 * t, MCAM[0][2]), MCAM[1], MCAM[2], 4.5, (0.3, 0.5, 1.65))
    return dict(up=up)


def s46():
    outside(); d = make_dol(); ladle(d); tk = at(22, 7)
    def up(t): k = ramp(t, tk - 0.1, tk + 0.25); listen(d, t, -0.05, (0.0, 0, -0.55 * k), 0.95 - 0.12 * k); d.face("neutral" if t < tk else "shock", 0.5, (0.6 - 0.5 * k, 0.3 - 0.35 * k)); [setattr(o, "hide_render", True) for o in d.mouths.values()]; d.mouths["flat"].hide_render = False; d.kids_follow(); cam((BOYCAM[0][0], BOYCAM[0][1] + 0.15 * t, BOYCAM[0][2]), BOYCAM[1], BOYCAM[2], 5.6, (0, 0.2, 1.65))
    return dict(up=up)


def s47():
    BG.inputs[0].default_value = (0.03, 0.04, 0.1, 1); BG.inputs[1].default_value = 0.8; box("rw", (8, 0.2, 8), (0, 0.2, 1), mat("clayh", (0.42, 0.28, 0.17), 0.95)); e = sheet("rules", draw_rules, 1.36, 1.86, None, (0, 0.06, 1.4), (860, 1180)); e.rotation_euler = (0, 0.03, 0); [sphere("pin", (0.045,) * 3, (0.6 * x, 0.03, 2.27), GOLD, seg=12) for x in (1, -1)]; lamp("AREA", (-1.8, -2.6, 2.6), 60, (1.0, 0.76, 0.5), (0, 0, 1.4), 0.8); lamp("AREA", (2, -3, 1), 24, (0.6, 0.72, 1.0), (0, 0, 1.4), 1.5); tk = at(22, 9)
    def up(t): k = ramp(t, tk - 0.2, tk + 0.12); z = lerp(1.97, 1.37, k); cam((0.12, -1.95 + 0.12 * t, z + 0.02), (0.0, 0.06, z), 40, 8, (0, 0.05, z))
    return dict(up=up)


def s48():
    h, m, sh, step = at_my_door(True, 0.55); th = at(22, 16)
    def up(t): step(t, at(22, 15) + 0.16); k = ramp(t, 0.35, th - 0.05); s = lerp(0.72, 0.98, k); sh.scale = (s, 0.02, s); sh.location = (BX + lerp(0.62, 0.02, k), 4.93, lerp(1.72, 2.12, k)); sh.rotation_euler = (0, 0.1 * math.sin(t * 3), 0); cam((DOORCAM[0][0] + 0.2 * t, DOORCAM[0][1] + 0.22 * t, DOORCAM[0][2]), DOORCAM[1], DOORCAM[2], 9, (0.7, 3.8, 1.2))
    return dict(up=up)


def s49():
    outside(); d = make_dol(); ladle(d); to = at(23, 0)
    def up(t): k = ramp(t, 0.0, D); d.place((0.05, 0.45, 0), 0.12); pose(d, armL=(0.1, 0, 0.12), armR=(0.1, 0, -0.12), head=(0.05, 0, 0)); d.pot.rotation_euler = (0.1, 0.06 + 0.16 * ramp(t, to, to + 0.3), 0); d.face("stare" if t < to - 0.1 else "shock", 0.5); cam((0.05, -3.3 + 1.05 * k, 1.68), (0.05, 0.4, 1.68), 42, 4.0, (0.05, 0.1, 1.68))
    return dict(up=up)


def s50():
    outside(win=False, lan=False, tree=False); d = make_dol(); L = lantern_ko(None, (-1.25, -2.3, 0.36), 60, 0.6); A = dol_shadow(None, (0.62, 1.17, 2.35), 1.42, True); B_ = dol_shadow(None, (0.62, 1.165, 2.35), 1.42, False); tf = 1.5; tl = tf + 0.34; q = pot(None, (0, 0, 0), 0.98 * 0.66); show(q, False); H = lamp("AREA", (-1.2, -3.2, 0.5), 40, (1.0, 0.72, 0.42), (0, 0.4, 1.5), 0.6)
    def up(t):
        a = ramp(t, 0.35, 0.8); b = ramp(t, 1.15, 1.45); d.place((-0.62, -0.4, 0), 0.15 + 0.3 * a * (1 - b)); tl_ = 0.35 * ramp(t, tf - 0.35, tf); pose(d, armL=(0.05, 0, 0.1), armR=(0.05, 0, -0.1), head=(-0.12 * a * (1 - b) + 0.22 * b, tl_ * 0.4, 0.6 * a * (1 - b))); d.face("shock" if t < 1.2 else "sad", 0.5, (0.7 * a * (1 - b), 0.4 * a * (1 - b) - 0.3 * b)); d.pot.rotation_euler = (0.1 + tl_ * 1.4, 0.2, 0); d.helmet(t < tf); f = t >= tf; show(q, f); u = max(0, t - tf)
        if f:
            z = max(0.36, 2.0 - 0.5 * 28 * u * u); r = max(0, t - tl); q.location = (-0.62 - 0.9 * u, -0.85 - 0.75 * u, z - 0.02 + 0.22 * abs(math.sin(r * 11)) * math.exp(-6 * r)); q.rotation_euler = (1.2 + 5 * min(u, 0.3), 0.4 * math.sin(r * 14) * math.exp(-3 * r), 0.6)
        w = 0.02 * math.sin(t * 6); show(A, not f); show(B_, f); A.location.z = B_.location.z = 2.35 + w; A.rotation_euler = (0, 0.1 * tl_, 0); cam((0.0, -6.6 + 0.12 * t, 1.75), (0.05, 0.6, 1.72), 38, 9, (-0.4, 0, 1.6)); kick(t, tl, 0.04)
    return dict(up=up)


def s51():
    f, h, m, w = two(); tb = at(25, 0) + 0.04; FL = [sphere("blu", (0.2, 0.18, 0.5), (0.1, 0.5, 0.3), mat("bluef", (0.06, 0.22, 1.0), 0.6, emit=5.0), seg=14) for _ in range(5)]; L = lamp("POINT", (0.1, 0.2, 1.0), 0, (0.2, 0.42, 1.0), size=0.4)
    def up(t):
        f(t); u = t - tb; k = ramp(t, tb, tb + 0.16); low(h, HL, 0.6, 0.55, armL=(-1.25, 0, -0.35), armR=(-0.4, 0, 0.1), head=(0.15, 0, 0.0)); h.face("neutral", 0.5, (0.3, -0.5)); low(m, (SY[0] - 0.12 * k, SY[1], 0), -0.8, 0.6, armL=(lerp(-0.6, -1.7, k), 0, 0), armR=(lerp(-0.6, -1.7, k), 0, 0.2), body_rot=(0.12 + 0.35 * k, 0, 0), head=(-0.2 * k, 0, 0)); m.face("shock", 0.5, (-0.4, -0.6)); talk_mouth(m, say("M", t)); a = W(h.sh["L"], (0, -0.16, -0.95)); w.location = V3((lerp(a.x, 0.1, min(1, t / tb)), 0.5, lerp(a.z, 0.4, min(1, (t / tb) ** 2)))); w.rotation_euler = (0, 0.6 + 2 * t, 0); show(w, t < tb); g = bump(t, tb, tb + 0.6)
        for i, o in enumerate(FL): show(o, g > 0.02); q = g * (0.8 + 0.3 * math.sin(t * 19 + i * 2)); o.location = (0.1 + 0.2 * math.cos(i * 1.3), 0.5 + 0.1 * math.sin(i * 1.3), 0.3 + 0.5 * q); o.scale = (0.2 * q + 0.001, 0.16 * q + 0.001, 0.75 * q + 0.001)
        L.data.energy = 330 * g; cam(ROOM[0], ROOM[1], ROOM[2], 8, (0, 1.0, 1.5)); kick(t, tb, 0.04)
    return dict(up=up)


def s52():
    outside(lan=False); d = make_dol(pot_=False); L = lamp("AREA", (WX, 0.9, WZ), 0, (0.35, 0.55, 1.0), (0, -0.6, 1.4), 0.8); T = [sphere("ter", (0.05, 0.03, 0.045), (0, 0, 0), TEAR, seg=12) for _ in "abcd"]; ts = at(25, 5); G = next(m for m in bpy.data.materials if m.name.startswith("winw")); E_ = G.node_tree.nodes["Principled BSDF"]; lamp("AREA", (-1.0, -3.0, 0.8), 26, (1.0, 0.8, 0.6), (0, 0.3, 1.6), 0.7)
    def up(t):
        g = max(0, 1 - t / 0.7); L.data.energy = 14 + 150 * g; L.data.color = vlerp((1.0, 0.82, 0.62), (0.35, 0.55, 1.0), g); E_.inputs["Emission Color"].default_value = (*vlerp((1.0, 0.62, 0.28), (0.3, 0.5, 1.0), g), 1); k = ramp(t, ts, ts + 0.35); d.place((0.05, 0.42, 0), 0.25 * (1 - k)); pose(d, armL=(0.05, 0, 0.08), armR=(0.05, 0, -0.08), head=(-0.04, 0, 0.35 * (1 - k))); d.face("shock" if t < ts + 0.1 else "sad", 0.5, (0.4 * (1 - k), 0.25)); q = ramp(t, ts + 0.12, ts + 0.5); r = ramp(t, ts + 0.45, ts + 1.1)
        for i, o in enumerate(T): x = 0.21 if i % 2 else -0.21; dn = r if i > 1 else 0; o.location = W(d.head, (x * 1.05, -0.475, -0.08 - 0.3 * dn)); v = q if i < 2 else ramp(t, ts + 0.42, ts + 0.5); o.scale = (0.055 * v + 0.001, 0.03, 0.04 * v + 0.001); show(o, v > 0.03)
        cam((0.05, -2.75 + 0.18 * t, 1.66), (0.05, 0.4, 1.63), 42, 4.0, (0.05, 0.1, 1.66))
    return dict(up=up)


def s53():
    f, h = healer_close(34)
    def up(t): f(t); low(h, (-0.42, 1.0, 0), 0.3, 0.55, armL=(-0.7, 0, -0.45), armR=(-0.7, 0, 0.45), head=(0.02 + 0.06 * bump(t, 0.9, 1.3), 0, 0)); h.face("happy", 0.5, (0.35, 0)); talk_mouth(h, say("H", t)); cam((HCAM[0][0], HCAM[0][1] + 0.1 * t, HCAM[0][2]), HCAM[1], HCAM[2], 5, (-0.4, 0.6, 1.45))
    return dict(up=up)


def s54():
    f, m = seya_close(); tb = at(26, 10); T = [sphere("ter", (0.05, 0.03, 0.045), (0, 0, 0), TEAR, seg=12) for _ in "abcd"]
    def up(t):
        f(t); k = ramp(t, tb - 0.1, tb + 0.5); low(m, (0.35, 0.9, 0), -0.3, 0.6, armL=(-0.8, 0, -0.5), armR=(-0.8, 0, 0.5), head=(0.1 - 0.1 * k, 0, 0.0)); m.face("sad" if t < tb + 0.1 else "happy", 0.5, (-0.3 * (1 - k), -0.25 + 0.3 * k)); q = ramp(t, 0.5, 1.2); r = ramp(t, 1.0, 2.0)
        for i, o in enumerate(T): x = 0.21 if i % 2 else -0.21; dn = r if i > 1 else 0; o.location = W(m.head, (x * 1.05, -0.475, -0.09 - 0.32 * dn)); v = q if i < 2 else ramp(t, 0.95, 1.05); o.scale = (0.06 * v + 0.001, 0.03, 0.045 * v + 0.001); show(o, v > 0.03)
        cam((MCAM[0][0], MCAM[0][1] + 0.16 * t, MCAM[0][2]), MCAM[1], MCAM[2], 4.0, (0.3, 0.5, 1.65))
    return dict(up=up)


# ---------------- 10. I opened my door ----------------
def evening(line=0.42, door=1.0, energy=420, moon=(6.5, 40, 17), warm=0):
    h = yard("night", 1.5, line, warm=warm, moon=moon); h.door(door, energy); return h


def s55():
    h = evening(None, 0.0); b, bu = bowl((BX, BY, 0.5), "soup", s=1.05); d = make_dol(pot_=False); to = at(27, 3); lamp("AREA", (0.4, 0.4, 2.2), 60, (1.0, 0.86, 0.7), (BX, 4.6, 1.4), 0.9); lamp("AREA", (BX, 5.9, 2.6), 60, (1.0, 0.72, 0.42), (BX, 4.8, 1.2), 0.9)
    def up(t):
        k = ramp(t, to - 0.1, to + 0.38); h.door(k, 420); d.place((BX, 6.15 - 0.9 * ramp(t, to - 0.05, to + 0.4) - 0.32 * ramp(t, to + 0.4, to + 0.8), 0.53), 0); pose(d, armL=(0.05, 0, 0.12), armR=(lerp(-1.3, 0.05, ramp(t, to + 0.2, to + 0.5)), 0, lerp(-0.5, -0.12, k)), head=(0.3 * ramp(t, to + 0.45, to + 0.75), 0, 0)); d.face("neutral" if t < to + 0.9 else "sad", 0.5, (0, -0.75 * ramp(t, to + 0.4, to + 0.7))); bu(t); cam((BX - 0.25, -2.6 + 0.4 * t, 1.35), (BX - 0.02, 4.6, 1.62), 38, 8, (BX, 4.4, 1.5))
    return dict(up=up)


def on_porch(warm=70):
    h = evening(None, 1.0, 260); d = make_dol(pot_=False); d.root.location = (BX, 3.72, 0.5 - 0.98 * 0.66); lamp("AREA", (-0.6, 0.6, 2.4), warm, (1.0, 0.84, 0.66), (BX, 3.4, 1.3), 0.9); b, bu = bowl((0, -0.88, 1.12), "soup", d.body, 1.35, steam=False); st = empty("chop", (0, -0.1, -0.86), d.sh["R"]); [cyl("chp", 0.022, 1.0, (0.05 * x, 0, -0.32), mat("chopm", (0.75, 0.6, 0.3), 0.5), st, seg=6) for x in (1, -1)]; box("chh", (0.3, 0.3, 0.2), (0, 0.04, 0), KSKIN, st, bevel=0.07); du = sphere("dmp", (0.17, 0.15, 0.13), (0, 0, -0.86), mat("dump", (1.0, 0.96, 0.86), 0.5), st, seg=16); return h, d, b, bu, st, du
def porch_sit(d, t, armR=(-1.5, 0, 0.35), head=(0.1, 0, 0), **k): d.root.rotation_euler = (0, 0, 0); pose(d, armL=(-1.05, 0, -0.42), armR=armR, legL=(-1.42, 0, 0.1), legR=(-1.42, 0, -0.1), head=head, body_z=k.pop("z", 0.0), **k)
PORCH = ((BX - 0.12, -0.35, 1.72), (BX, 3.6, 1.4), 40)


def s56():
    h, d, b, bu, st, du = on_porch(); tb = 0.52; tw = at(28, 1); bit = 0.0
    def up(t):
        k = ramp(t, 0.12, tb); ch = 0.03 * math.sin(t * 24) * (t > tb + 0.05); porch_sit(d, t, (lerp(-1.8, -2.2, k) + 0.2 * ramp(t, tb + 0.25, tb + 0.6), 0, 0.42), (0.16 - 0.1 * k + ch, 0, 0)); st.scale = (1, 1, 0.8); st.rotation_euler = (lerp(0.8, 1.05, k), 0, 0.2); q = 0.55 if t > tb else 1.0; du.scale = (0.17 * q, 0.15 * q, 0.16 * q); bu(t); d.face("neutral" if t < tb else "shock" if t > tw + 0.35 else "neutral", 0.5, (0, -0.55 if t < tb else 0.05)); squint(d, 0.62) if t < tw + 0.1 else None
        if tb - 0.14 < t < tb: talk_mouth(d, 0.7)
        cam((PORCH[0][0], PORCH[0][1] + 0.15 * t, PORCH[0][2]), PORCH[1], PORCH[2], 5.6, (BX, 3.3, 1.5))
    return dict(up=up)


def s57():
    h, d, b, bu, st, du = on_porch(); ck = [sphere("chk", (0.2, 0.16, 0.19), (0.34 * x, -0.4, -0.19), KSKIN, d.head, seg=18) for x in (1, -1)]; tg = at(28, 7); FY = [sphere("fly", (0.07, 0.06, 0.05), (0, 0, 0), mat("dump", (1.0, 0.96, 0.86), 0.5), seg=10) for _ in range(5)]; T = [sphere("ter", (0.05, 0.03, 0.05), (0, 0, 0), TEAR, d.head, seg=12) for _ in "abcd"]; q0 = tuple(b.location)
    def up(t):
        g = ramp(t, tg - 0.12, tg + 0.12); s = math.sin(t * 26); porch_sit(d, t, (lerp(-2.03 + 0.17 * s, -1.95, g), 0, 0.42), (0.02 + 0.05 * s * (1 - g) - 0.38 * g, 0, 0.0), z=0.03 * abs(s) * (1 - g)); d.sh["L"].rotation_euler = (lerp(-1.05, -1.95, g), 0, -0.42); st.scale = (1, 1, 0.8); st.rotation_euler = (1.0, 0, 0.2); show(st, g < 0.03); b.location = tuple(V3(q0).lerp(V3((0, -1.02, 2.3)), g)); b.rotation_euler = (-1.15 * g, 0, 0); bu(t); d.face("grin", 0.5)
        for i, o in enumerate(ck): u = 0.5 + 0.5 * math.sin(t * 13 + i * PI); o.scale = (0.17 + 0.06 * u, 0.14 + 0.05 * u, 0.16 + 0.05 * u)
        for i, o in enumerate(T): u = (t * 1.1 + i * 0.25) % 1.0; o.location = ((0.24 if i % 2 else -0.24), -0.475, -0.02 - 0.36 * u); o.scale = (0.045, 0.03, 0.055 * (1 - 0.4 * u))
        for i, o in enumerate(FY): u = (t * 1.7 + i * 0.2) % 1.0; show(o, g < 0.4); o.location = (BX + (i - 2) * 0.22 * (0.4 + u), 3.05 - 0.25 * u, 1.35 + 1.5 * u - 1.9 * u * u)
        cam((PORCH[0][0], PORCH[0][1] + 0.55 + 0.1 * t, PORCH[0][2]), (BX, 3.6, 1.5), PORCH[2], 5.6, (BX, 3.3, 1.5))
    return dict(up=up)


# ---------------- 11. nine, eight, seven, again ----------------
def s58():
    h = evening(0.42); m = make_seya(); d = make_dol(pot_=False)
    def up(t): sit_down(m, t, 0.42); d.place((BX, 4.6, 0.53), 0); pose(d, armL=(-0.6, 0, -0.3), armR=(-0.6, 0, 0.3)); d.face("neutral", 0.5); front(t + 1.5)
    return dict(up=up)


def s59():
    h = evening(0.42, 1.0, 620, warm=60); m = sitter(); d = make_dol(pot_=False); footprints(10, BOWL[1] - 0.25, -STEP * 0.96, SX * 0.5); e, hu = chicken((-2.55, 2.5, 0), 2.1); e.rotation_euler = (0, 0, 0.7); b, bu = bowl((BX + 0.75, 3.9, 0.5), "none", s=1.05, steam=False)
    def up(t): calm(m, t); d.place((BX - 0.05, 4.1, 0.5), 0.12); pose(d, armL=(0, 0, 0.1), armR=(0, 0, -0.1), head=(0.12, 0, 0)); d.face("neutral", 0.5, (-0.3, -0.6)); hu(t, 0, (0.1, 0, 0), 0, (0, 0), True, True); high(t, 0.35)
    return dict(up=up)


def s60():
    h = evening(None, 1.0, 420); d = make_dol(pot_=False); lamp("AREA", (-0.9, 1.0, 1.3), 34, (1.0, 0.86, 0.7), (BX, 3.2, 0.4), 0.7); tu = at(30, 2); d.torso.parent.name = "dolbody"; [setattr(o.data.materials, "__len__", None) if False else None for o in ()]; WS = mat("sock15", (0.97, 0.96, 0.93), 0.85)
    for p in d.hip.values():
        for o in p.children:
            if "_shoe" in o.name: o.data.materials[0] = WS
    pf = puffs(7, (0.45, 0.38, 0.32), 4)
    def up(t):
        k = ramp(t, tu - 0.12, tu + 0.16); q = ramp(t, tu + 0.34, tu + 0.62); y = lerp(3.62, 3.1, k) - 0.62 * q; z = lerp(0.5, 0.24, k) - 0.24 * q + 0.12 * bump(t, tu - 0.12, tu + 0.16) + 0.1 * bump(t, tu + 0.34, tu + 0.62); d.place((BX, y, z), 0); sg = bump(t, tu - 0.12, tu + 0.16); sh = bump(t, tu + 0.34, tu + 0.62); pose(d, armL=(0, 0, 0.25 * sg + 0.1), armR=(0, 0, -0.25 * sg - 0.1), legL=(-0.75 * sg, 0, 0), legR=(-0.75 * sh, 0, 0)); d.face("neutral", 0.5, (0, -0.4)); pf((BX, 2.45, 0), (t - tu - 0.6) / 0.5, 0.45); cam((BX - 0.7, -2.1, 0.95), (BX, 3.0, 1.12), 38, 6, (BX, 2.9, 0.8)); kick(t, tu + 0.62, 0.012)
    return dict(up=up)


def yard_nights(moon=(6.5, 40, 17)): h = evening(0.42, 1.0, 420, moon); m = sitter(); d = make_dol(pot_=False); b, _ = bowl((BX + 0.65, BY, 0.5), "none", s=1.05, steam=False); return m, d
KX = 0.98  # the boy is thinner than a tiger: a little further out so that she does not hide him


def s61():
    m, d = yard_nights()
    def up(t): calm(m, t); k = elastic(t, 0.0, 0.5, 0.0, 0.35); d.place((KX, NINE + k, -0.2), -0.12); pose(d, armL=(-0.85, 0, 0.5), armR=(-0.85, 0, -0.5), legL=(-0.75, 0, 0.35), legR=(-0.75, 0, -0.35), head=(-0.22, 0, 0), body_rot=(0.42, 0, 0)); d.face("neutral", 0.5, (-0.5, -0.1)); squint(d, 0.5); front(t, 0.25)
    return dict(up=up)


def s62():
    m, d = yard_nights()
    def up(t): calm(m, t); s = d.root.scale[0]; d.place((KX + 0.08, EIGHT, 0.06 - 0.98 * s + 0.12), 0.0); pose(d, armL=(-0.62, 0, 0.1), armR=(-0.62, 0, -0.1), legL=(-1.45, 0, 0.45), legR=(-1.45, 0, -0.45), head=(-0.16, 0.0, 0.95)); d.face("neutral", 0.5, (0.8, 0.8)); [setattr(o, "hide_render", True) for o in d.mouths.values()]; o = d.mouths["open"]; o.hide_render = False; o.scale = (0.045, 0.02, 0.05); d.kids_follow(); front(t, 0.25)
    return dict(up=up)


def s63():
    m, d = yard_nights(); tr = at(30, 6) + 0.52
    def up(t):
        calm(m, t); k = ramp(t, tr, tr + 0.28); s = d.root.scale[0]; d.place((KX + 0.12, SEVEN - 0.12 * ramp(t, 0.3, 0.7) - 0.5 * k, lerp(0.4, 0.0, k)), -0.05); q = 1 - k; pose(d, armL=(-2.9 * q + 0.7 * k, 0, 0.25), armR=(-2.9 * q - 0.7 * k, 0, -0.25), legL=(0.2 * q - 0.6 * k, 0, 0.1), legR=(0.2 * q + 0.6 * k, 0, -0.1), head=(-1.25 * q - 0.1 * k, 0, 0), body_rot=(1.36 * q + 0.35 * k, 0, 0), body_z=-1.18 * q); d.face("neutral" if t < tr else "sad", 0.5, (-0.5, 0.35)); [setattr(e, "scale", (e.scale[0] * 1.12, e.scale[1], e.scale[2] * 1.12)) for e in d.eyes]; front(t, 0.25)
    return dict(up=up)


HUG = (SX + 0.93, LINE_Y + 0.06)
def hug(m, d, t, k=1.0, rock_=0.0):
    r = 0.05 * math.sin(t * 2.6) * rock_; seat(m, (SX, LINE_Y, 0), 0.12 + r * 0.5, t, (0.02, 0.16 * k, 0.12 * k), (-0.5 * k - 0.62 * (1 - k), 0, 0.35 * k), (-1.2 * k - 0.62 * (1 - k), 0, 0.72)); d.place((HUG[0], HUG[1], -0.02), -0.5 + r); pose(d, armL=(-1.02, 0, -0.66), armR=(-1.5, 0, 0.2), head=(0.0, -0.26 * k, 0.12), body_rot=(0.12, 0, 0))


def s64():
    h = evening(0.42, 1.0, 520); m = sitter(); d = make_dol(pot_=False); th = 0.62; lamp("AREA", (-1.8, -7.2, 3.2), 70, (1.0, 0.84, 0.66), (0, LINE_Y, 1.2), 1.4); pf = puffs(9, (0.45, 0.38, 0.32), 4)
    def up(t):
        k = min(1, max(0, t / th)); k = k * k * (3 - 2 * k) if k < 1 else 1
        if t < th: calm(m, t); s = math.sin(t * 26); d.place((lerp(KX, HUG[0], k), lerp(0.6, HUG[1], k), 0.1 * abs(s)), lerp(0.05, -0.42, k)); pose(d, armL=(-1.5, 0, 0.55 * (1 - k)), armR=(-1.5, 0, -0.55 * (1 - k)), legL=(0.9 * s, 0, 0), legR=(-0.9 * s, 0, 0), head=(-0.15, 0, 0), body_rot=(0.3, 0, 0)); d.face("cry", 0.5)
        else: u = t - th; hug(m, d, t); m.root.location.y -= 0.16 * math.exp(-6 * u) * math.cos(16 * u); d.root.location.y -= 0.16 * math.exp(-6 * u) * math.cos(16 * u); m.face("shock" if u < 0.5 else "sad", 0.5, (0.5 * ramp(u, 0.2, 0.45), 0)); d.face("grin", 0.5); [setattr(o, "hide_render", True) for o in d.mouths.values()]; d.mouths["smile"].hide_render = False; d.kids_follow()
        pf((HUG[0], HUG[1], 0), (t - th) / 0.5, 0.7); g = ramp(t, th - 0.1, th + 0.2); a, b = V3((0.05, -8.7, 2.1)), V3((-0.12, -6.9, 1.85)); cam(tuple(a.lerp(b, g)), tuple(V3((0.1, 0, 1.55)).lerp(V3((-0.2, -2.6, 1.5)), g)), 38, 7, (SX, LINE_Y, 1.4)); kick(t, th, 0.05)
    return dict(up=up)


def s65():
    h = evening(None, 1.0, 420); m = sitter(); d = make_dol(pot_=False); lamp("AREA", (-1.8, -6.2, 2.8), 60, (1.0, 0.82, 0.62), (-0.2, LINE_Y, 1.4), 1.2); T = [sphere("ter", (0.05, 0.03, 0.045), (0, 0, 0), TEAR, seg=12) for _ in "abcd"]; tt = at(31, 3)
    def up(t):
        hug(m, d, t, 1, 0.7); sn = bump(t, 0.12, 0.42); d.neck.rotation_euler.x += 0.12 * sn; lids(m, t); lids(d, t); q = ramp(t, 0.1, 0.5); r = (t * 0.6) % 1.0
        for i, o in enumerate(T): x = 0.21 if i % 2 else -0.21; dn = r if i > 1 else 0; o.location = W(m.head, (x * 1.05, -0.47, -0.06 - 0.34 * dn)); v = q * (1 - 0.7 * dn); o.scale = (0.055 * v + 0.001, 0.03, 0.045 * v + 0.001); show(o, v > 0.03)
        cam((-0.02, -6.75 + 0.14 * t, 1.78), (-0.13, -2.6, 1.5), 42, 5, (-0.2, LINE_Y - 0.3, 1.5))
    return dict(up=up)


# ---------------- 12. ten steps ----------------
def gate_night(line=0.3):
    """Looking from the house at the gate, by night."""
    moon_sky((-6.5, 40, 19), 2.3, n=80); ridge(5.0, 3.0, 34, (0.018, 0.03, 0.075), 6, peak=(5, 8, 8)); ground((0.2, 0.15, 0.13)); wall_gate(4.4); lamp("AREA", (-4, -9, 6), 380, (1.0, 0.8, 0.58), (0, 1, 1.4), 3); lamp("AREA", (6, 1, 7), 420, (0.55, 0.64, 1.0), (0, 2, 1.4), 2.5); lantern_ko(None, (-1.45, 3.7, 2.75), 110, 0.7); blossom((-3.6, 6.6, 0), 1.4, 2)
    if line: dirt_line(k=line)


def big_hen(loc, rz=0.0, s=2.15): e, hu = chicken(loc, s); e.rotation_euler = (0, 0, rz); return e, hu
def jaw_bowl(B): b, _ = bowl((0, -0.98, -0.56), "none", B.head, 0.92 / B.s * 1.05, False); return b


def s66():
    gate_night(None); B = Beast(); b = jaw_bowl(B); e, hu = big_hen((-1.45, 2.9, 0), 0.35, 1.9); lamp("AREA", (1.6, -1.6, 1.0), 40, (1.0, 0.78, 0.5), (0.4, 3, 2), 0.8)
    def up(t): k = ramp(t, -0.1, 0.3); B.place((0.5, 5.2 - 0.6 * k, 0), 0); B.sit(t, (0.0, 0.28 * ramp(t, 0.35, 0.55), 0.0)); B.ear(0, 0.15 * bump(t, 0.35, 0.6)); B.look("wide", 0.5, (0, 0)); hu(t, 0, (0, 0.0, 0.0), 0, (0.4, 0)); cam((0.08, -3.9 + 0.2 * t, 1.75), (0.06, 3.5, 1.95), 36, 9, (0.4, 3, 2))
    return dict(up=up)


def s67():
    h = evening(0.3, 1.0, 420); d = make_dol(pot_=False); L = ladle(d); m = make_seya(); lamp("AREA", (-1.6, -8.2, 2.6), 90, (1.0, 0.86, 0.68), (0, -3.4, 1.2), 1.3); tj = 0.05
    def up(t): k = ramp(t, 0.0, 0.16); m.place((0.42, -2.2, 0), -0.1); pose(m, armL=(-1.2, 0, -0.5), armR=(-1.2, 0, 0.5)); m.face("shock" if t < 0.45 else "happy", 0.5, (-0.3, -0.3)); d.place((lerp(-1.4, -0.1, k), -3.7, 0.22 * bump(t, 0.0, 0.2)), 0); pose(d, armL=(0, -1.35 * k, 0.0), armR=(lerp(-0.4, -1.42, k), 0, 0.12), legL=(0, -0.2 * k, 0), legR=(0, 0.2 * k, 0), head=(0.05, 0, 0)); d.face("angry", 0.5); talk_mouth(d, 1.2 * say("N", t)); cam((0.0, -7.7, 1.55), (0.0, -3.4, 1.3), 38, 7, (0, -3.9, 1.3)); kick(t, 0.2, 0.03)
    return dict(up=up)


def s68():
    gate_night(0.3); m = sitter(); d = make_dol(pot_=False); B = Beast(); jaw_bowl(B); e, hu = big_hen((-1.95, 3.0, 0), 0.4, 2.0); ts = 0.34; tn = at(33, 0); H = hops(8, (OX, 0.8), 1.4); lamp("AREA", (-1.7, -7.4, 3.0), 60, (1.0, 0.84, 0.66), (0, LINE_Y, 1.2), 1.4)
    def up(t):
        calm(m, t, -0.62); s = d.root.scale[0]; d.place((0.52, LINE_Y - 0.1, 0.05 - 0.98 * s + 0.12), -0.06); pose(d, armL=(-0.62, 0, -0.35), armR=(-0.62, 0, 0.35), legL=(-1.45, 0, 0.4), legR=(-1.45, 0, -0.4), head=(0.0, 0, 0.0), body_z=0.012 * math.sin(t * 2.1 + 1)); a = tn - 0.22 < t < tn + 0.95; shut(d, both=not a, smile=True)
        if a: d.eyes[1].scale = (d.eyes[1].scale[0], d.eyes[1].scale[1], d.eyes[1].scale[2] * 0.7)
        talk_mouth(d, 1.2 * say("N", t)) if t > tn - 0.05 else None; k = ramp(t, ts - 0.16, ts); y = lerp(2.75, 2.05, k); B.place((OX + 0.25, y + 1.96, 0), 0.0); B.sit(t, (0.02, 0.25 * ramp(t, tn + 0.2, tn + 0.5), -0.05)); B.body.location.z += 0.16 * bump(t, ts - 0.2, ts); B.look("wide" if t < tn + 0.75 else "happy", 0.5, (-0.2, -0.2)); B.ear(0, 0.12 * bump(t, tn, tn + 0.3)); H(t, ts); hu(t, 0, (0.05, 0, 0), 0, (0.5, -0.4)); cam((0.08, -8.9 + 0.28 * t, 2.15), (0.08, 0, 1.55), 36, 9, (0, LINE_Y, 1.3)); kick(t, ts, 0.035)
    return dict(up=up)


def build(s):
    r = globals()[f"s{s}"](); flat_all(); return r


if __name__ == "__main__": run(build, DUR)
