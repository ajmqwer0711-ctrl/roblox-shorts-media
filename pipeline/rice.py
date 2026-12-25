"""Kit for story 016 (the rice thief): two brothers in old Korea in the snow, sacks of rice that can carry a face, the coat that wanders from one brother to the other,
a duck with a bell, clay houses whose lit window shows who is at home, a wooden bridge over a frozen stream.  `from rice import *` re-exports seollal and everything below."""
from seollal import *  # noqa: F401,F403
from walt import duck

COATC = (0.86, 0.2, 0.035); CREAMC = (0.95, 0.92, 0.84); SK = mat("skrice", (0.93, 0.84, 0.64), 0.95); SK2 = mat("skseam", (0.66, 0.5, 0.28), 0.95); SKR = mat("skred", (0.78, 0.05, 0.04), 0.8); DARK = mat("shd16", (0.03, 0.035, 0.07), 1.0, emit=0.12, emit_col=(0.05, 0.07, 0.2)); SHW = mat("shw16", (0.05, 0.02, 0.015), 1.0, emit=0.0)


# ---------------- people ----------------
def topknot(c, m):
    h = c.head; box("tk0", (1.04, 0.96, 0.26), (0, 0.02, 0.4), m, h, bevel=0.11, seg=4); box("tkb", (1.05, 0.3, 0.62), (0, 0.34, 0.12), m, h, bevel=0.1, seg=4); cyl("tk1", 0.12, 0.2, (0, 0.02, 0.6), m, h, seg=16); sphere("tk2", (0.17, 0.17, 0.2), (0, 0.02, 0.76), m, h, seg=16); cyl("tk3", 0.135, 0.06, (0, 0.02, 0.62), mat("tkr", (0.75, 0.1, 0.08), 0.6), h, seg=16)
    for x in (1, -1): box("tks", (0.09, 0.5, 0.42), (0.49 * x, 0.06, 0.2), m, h, bevel=0.03)


def shaggy(c, m):
    """The little brother: hair that has never met a comb, white headband with the ends flying."""
    h = c.head; box("sh0", (1.06, 0.98, 0.28), (0, 0.02, 0.42), m, h, bevel=0.12, seg=4); box("shb", (1.06, 0.3, 0.66), (0, 0.35, 0.12), m, h, bevel=0.1, seg=4); W = mat("hbnd", (0.97, 0.97, 0.95), 0.7)
    for i, (x, y, r, l) in enumerate(((-0.34, -0.1, -0.6, 0.3), (-0.12, -0.05, -0.22, 0.4), (0.12, 0.0, 0.18, 0.42), (0.34, -0.08, 0.6, 0.32), (0.0, 0.3, 0.0, 0.34))): o = cyl("shs", 0.14, l, (x, y, 0.62), m, h, r2=0.02, seg=8); o.rotation_euler = (0.1, r, 0)
    box("hb1", (1.09, 1.0, 0.13), (0, 0.01, 0.27), W, h, bevel=0.035)
    for x, r in ((0.6, 0.5), (0.63, 0.95)): o = box("hb2", (0.34, 0.05, 0.12), (x + 0.08, 0.2, 0.22), W, h, bevel=0.02); o.rotation_euler = (0, r, 0.4)


def vest(c, col, fur=(0.97, 0.94, 0.88)):
    V = mat("v" + str(col), col, 0.85); F = mat("vfur", fur, 0.95)
    for x in (1, -1): box("dv", (0.36, 0.585, 0.92), (0.345 * x, 0, 1.5), V, c.body, bevel=0.07); box("dvf", (0.08, 0.05, 0.92), (0.165 * x, -0.297, 1.5), F, c.body, bevel=0.02)
    box("dvb", (1.03, 0.16, 0.92), (0, 0.22, 1.5), V, c.body, bevel=0.06); box("dvl", (1.07, 0.61, 0.09), (0, 0.004, 1.06), F, c.body, bevel=0.03)


def tidy(c):
    for o in c.body.children:
        if o.name.startswith("collar"): o.location.y -= 0.005 if o.location.x > 0 else 0.0
        elif o.name.startswith(("rk", "rt")): o.location.y -= 0.014


def coat(c, k=1.0, long_=0.0):
    """The big brother's padded coat, orange, with two patches.  c.coat(True/False).  long_ = sleeves that reach past the hands (on the wrong brother)."""
    C = mat("coat16", COATC, 0.9); F = mat("coatf", (0.96, 0.9, 0.78), 0.95); S = mat("coats", (0.62, 0.1, 0.02), 0.9); b = c.body
    P = [box("ct", (1.13 * k, 0.68 * k, 1.12), (0, 0, 1.46), C, b, bevel=0.1, seg=4), box("ct", (1.2 * k, 0.74 * k, 0.5), (0, 0, 0.84), C, b, bevel=0.09, seg=4), box("ct", (1.22 * k, 0.76 * k, 0.1), (0, 0, 0.6), F, b, bevel=0.04), box("ct", (0.98 * k, 0.74 * k, 0.17), (0, -0.01, 1.99), F, b, bevel=0.07), box("ct", (0.1, 0.05, 1.25), (0, -0.375 * k, 1.25), F, b, bevel=0.02)]
    P += [box("ct", (1.15 * k, 0.695 * k, 0.03), (0, 0, z), S, b, bevel=0.01) for z in (1.2, 1.5)]
    P += [box("ct", (0.27, 0.03, 0.27), (0.31, -0.37 * k, 0.85), mat("ptch1", (0.06, 0.28, 0.78), 0.9), b, bevel=0.01), box("ct", (0.23, 0.03, 0.25), (-0.32, -0.35 * k, 1.68), mat("ptch2", (0.98, 0.72, 0.08), 0.9), b, bevel=0.01)]; P[-2].rotation_euler = (0, 0.12, 0); P[-1].rotation_euler = (0, -0.1, 0)
    for sd in "LR": z = -0.36 - long_ / 2; P += [box("ct", (0.58 * k, 0.62 * k, 0.86 + long_), (0, 0, z), C, c.sh[sd], bevel=0.08, seg=4), box("ct", (0.61 * k, 0.65 * k, 0.12), (0, 0, z - 0.4 - long_ / 2), F, c.sh[sd], bevel=0.04)]
    c.coat = lambda on=True: [setattr(o, "hide_render", not on) for o in P]; return c


def make_bo(s=0.9):
    c = Char("Bo", CREAMC, (0.62, 0.55, 0.45), s, shaggy, INK, shoes=(0.42, 0.25, 0.12)); hanbok(c, ribbon=(0.98, 0.72, 0.1)); reskin(c, KSKIN); vest(c, (0.03, 0.42, 0.5)); style2(mega(c), (0.34, 0.15, 0.05), lash=False, k=(1.5, 1.3)); tidy(c); K = mat("maskb", (0.03, 0.03, 0.045), 0.7)
    M = [box("msk", (1.012, 0.93, 0.27), (0, 0.004, 0.06), K, c.head, bevel=0.06, seg=3)]; c.mask = lambda on=True: [setattr(o, "hide_render", not on) for o in M]; c.mask(False); return c


def make_gil(s=1.1, coat_=True):
    """The big brother.  One big toe looks out of his left shoe."""
    c = Char("Gil", CREAMC, (0.5, 0.42, 0.36), s, topknot, INK, shoes=(0.3, 0.19, 0.1)); hanbok(c, ribbon=(0.2, 0.3, 0.7)); reskin(c, KSKIN); style2(mega(c), (0.26, 0.11, 0.04), lash=False, k=(1.42, 1.22)); tidy(c); H = mat("Gilhair", INK, 0.55)
    for x in (1, -1): box("mst", (0.19, 0.04, 0.05), (0.105 * x, -0.462, -0.115), H, c.head, bevel=0.015).rotation_euler = (0, 0.32 * x, 0)
    box("bdt", (0.2, 0.06, 0.13), (0, -0.44, -0.4), H, c.head, bevel=0.03); toe(c); coat(c); c.coat(coat_); return c


def toe(c):
    """A hole in the left shoe, a torn white sock, one toe.  c.toe turns; c.barefoot(False) hides it (sitting, it would stand up in the middle of the picture)."""
    h = c.hip["L"]; T = mat("toem", (0.98, 0.62, 0.48), 0.5); H = cyl("hole", 0.165, 0.03, (0.03, -0.3, -0.895), mat("hole", (0.02, 0.01, 0.01), 1), h, seg=20, rot=(PI2, 0, 0)); K = sphere("sock", (0.14, 0.06, 0.125), (0.03, -0.31, -0.895), mat("sockm", (0.96, 0.95, 0.9), 0.95), h, seg=18); c.toe = empty("toe", (0.03, -0.32, -0.9), h)
    sphere("toe", (0.108, 0.085, 0.088), (0, -0.02, -0.004), T, c.toe, seg=20); o = sphere("toe", (0.068, 0.045, 0.022), (0, -0.062, 0.064), mat("nailm", (1.0, 0.9, 0.86), 0.25), c.toe, seg=16); o.rotation_euler = (0.75, 0, 0); c.barefoot = lambda on=True: (show(c.toe, on), show(H, on), show(K, on))


KEEP = ("mw", "mp", "toe", "sock", "iris", "pupil", "hl1", "hl2")
def shade(c):
    """Turns a character (and all it carries) into a shape in the dark.  Eyes and toe stay."""
    for o in c.root.children_recursive:
        if o.type in ("MESH", "CURVE", "FONT") and not o.name.startswith(KEEP) and "_eye" not in o.name and "_hl" not in o.name:
            for i in range(len(o.data.materials)): o.data.materials[i] = DARK
    return c


def make_wife(s=0.98):
    c = Char("Yeon", (0.98, 0.86, 0.5), (0.9, 0.9, 0.9), s, hair_bun, INK, shoes=(0.96, 0.96, 0.96)); hanbok(c, skirt=(0.1, 0.42, 0.24), ribbon=(0.8, 0.1, 0.2)); reskin(c, KSKIN); return style2(mega(c), (0.3, 0.13, 0.05))


def make_baby(parent=None, loc=(0, 0, 0), s=0.5):
    """A head in a bundle.  Origin = middle of the bundle."""
    e = empty("bby", loc, parent); c = Char("Baby", CREAMC, CREAMC, s, hair_cowlick, INK); reskin(c, KSKIN); style2(mega(c), (0.3, 0.13, 0.05), lash=False, k=(1.55, 1.3)); head_only(c); c.root.parent = e; c.root.location = (0, -0.02, -2.0 * s + 0.12); B = mat("bbl", (0.62, 0.86, 0.95), 0.9); B2 = mat("bbl2", (0.42, 0.7, 0.86), 0.9)
    box("bbb", (1.12 * s, 0.98 * s, 1.35 * s), (0, 0.02, -0.5 * s), B, e, bevel=0.42 * s, seg=6); box("bbc", (1.24 * s, 0.4 * s, 1.2 * s), (0, 0.42 * s, 0.75 * s), B, e, bevel=0.18 * s, seg=4); [box("bbd", (0.09 * s, 0.05, 0.95 * s), (0.17 * s * x, -0.46 * s, -0.32 * s), B2, e, bevel=0.02).__setattr__("rotation_euler", (0, 0.42 * x, 0)) for x in (1, -1)]; c.e = e; return c


# ---------------- rice ----------------
def sack(loc=(0, 0, 0), s=1.0, parent=None, face=False, rz=0.0):
    """Standing sack of rice, 1 high (without the knot).  Origin = bottom."""
    e = empty("sack", loc, parent); e.scale = (s,) * 3; e.rotation_euler = (0, 0, rz); box("sk0", (0.92, 0.62, 0.98), (0, 0, 0.49), SK, e, bevel=0.2, seg=5); cyl("sk1", 0.2, 0.14, (0, 0, 1.0), SK, e, r2=0.12, seg=16); cyl("sk2", 0.135, 0.06, (0, 0, 1.07), SKR, e, seg=16); cyl("sk3", 0.1, 0.18, (0, 0, 1.17), SK, e, r2=0.24, seg=12)
    if face is False: text_obj("skt", "RICE", 0.3, (0, -0.318, 0.42), SKR, extrude=0.008, parent=e); [box("skl", (0.62, 0.012, 0.035), (0, -0.312, z), SKR, e) for z in (0.27, 0.66)]
    else:
        for x in (1, -1): sphere("ske", (0.12, 0.04, 0.15), (0.2 * x, -0.31, 0.6), EYEW, e, seg=18); sphere("skp", (0.065, 0.03, 0.085), (0.2 * x - 0.02 * x, -0.345, 0.59), BLACK, e, seg=12); sphere("skh", (0.025, 0.02, 0.03), (0.2 * x + 0.01, -0.37, 0.63), WHITE_E, e, seg=8); sphere("skb", (0.08, 0.02, 0.05), (0.33 * x, -0.31, 0.42), BLUSH, e, seg=12)
        arc_curve("skm", [(-0.1, -0.325, 0.4), (0, -0.33, 0.33), (0.1, -0.325, 0.4)], BLACK, e)
    return e


def pile(n=10, loc=(0, 0, 0), s=0.8, hop=None):
    """Ten sacks: four, three, two, one."""
    P = []; r = random.Random(3)
    for k, m in enumerate((4, 3, 2, 1)):
        for i in range(m):
            if len(P) < n: P.append(sack((loc[0] + (i - (m - 1) / 2) * 0.97 * s, loc[1] + 0.03 * r.uniform(-1, 1), loc[2] + 0.985 * s * k), s, None, False, r.uniform(-0.06, 0.06)))
    return P


def backpack(c, n=3, s=0.86):
    """Sacks on the back, one on top of the other."""
    return [sack((0.03 * (-1) ** i, 0.62 + 0.05 * (i == 1), 0.95 + 0.92 * s * i), s, c.body, False, PI + 0.06 * (-1) ** i) for i in range(n)]
PI = math.pi


def grains(n=150, seed=4, spd=(1.2, 4.2)):
    """Rice thrown into the air at t=0.  up(t, centre)"""
    r = random.Random(seed); M = mat("grain", (1.0, 0.98, 0.9), 0.5, emit=0.45); G = []
    for i in range(n): a = r.uniform(0, math.tau); v = r.uniform(*spd); G.append((sphere("grn", (0.032, 0.032, 0.062), (0, 0, 0), M, seg=6), v * math.cos(a) * 0.75, v * math.sin(a) * 0.45, r.uniform(2.0, 6.2), r.uniform(0, 6)))
    def up(t, c, g=8.0, floor=0.05):
        for o, vx, vy, vz, f in G: z = c[2] + vz * t - g / 2 * t * t; q = max(z, floor); o.location = (c[0] + vx * t, c[1] + vy * t, q); o.rotation_euler = (f + t * 9 * (z > floor), f * 2 + t * 6 * (z > floor), 0); o.hide_render = t < 0
    return up


# ---------------- who is at home: shapes on the paper window ----------------
def shape(kind, parent, loc=(0, 0, 0), s=1.0):
    """Flat dark person seen through paper, from the waist up.  kind: bo gil wife baby duck."""
    e = empty("shp", loc, parent); e.scale = (s, 0.03, s); b = lambda sz, p, r=0.0, bv=0.1: box("shb", sz, p, SHW, e, bevel=bv).__setattr__("rotation_euler", (0, r, 0))
    if kind == "duck": o = sphere("shs", (0.4, 0.3, 0.27), (0, 0, 0.25), SHW, e); sphere("shs", (0.21, 0.2, 0.21), (-0.28, 0, 0.62), SHW, e); b((0.2, 0.2, 0.08), (-0.52, 0, 0.6), 0, 0.03); return e
    b((0.98, 0.5, 0.92), (0, 0, 1.25), 0, 0.25); b((1.0, 0.5, 0.95), (0, 0, 0.42), 0, 0.12)
    if kind in ("bo", "gil"):
        if kind == "bo": [b((0.2, 0.4, 0.42), (x, 0, 1.76), r, 0.08) for x, r in ((-0.36, -0.55), (-0.12, -0.2), (0.14, 0.2), (0.38, 0.6))]
        else: sphere("shs", (0.19, 0.3, 0.21), (0, 0, 1.95), SHW, e); b((0.2, 0.3, 0.3), (0, 0, 1.75), 0, 0.05)
    if kind == "wife": sphere("shs", (0.27, 0.3, 0.25), (0.45, 0, 1.0), SHW, e)
    if kind == "baby": b((0.12, 0.3, 0.3), (0.05, 0, 1.8), 0.3, 0.04)
    return e


def bowl_arm(e, sd=-1):
    """A bowl and the arm that lifts the spoon; returns the arm."""
    cyl("shw", 0.13, 0.2, (0.62 * sd, 0, 0.42), SHW, e, r2=0.27, seg=20); a = empty("sha", (0.42 * sd, 0, 0.72), e); box("shr", (0.2, 0.4, 0.62), (0, 0, -0.28), SHW, a, bevel=0.07); box("shq", (0.07, 0.3, 0.46), (0.12 * sd, 0, -0.62), SHW, a, bevel=0.02); return a


def khouse(loc=(0, 0, 0), s=1.0, who=("bo",), rz=0.0, lit=True, big=False, glow=2.3):
    """Small clay house: straw roof under snow, a paper window on the left, a wooden door on the right.  Returns (house, window empty, shapes)."""
    e = empty("khs", loc); e.scale = (s,) * 3; e.rotation_euler = (0, 0, rz); CL = mat("clay16", (0.62, 0.42, 0.26), 0.95); W = 7.2 if big else 5.4; box("kbs", (W + 0.7, 3.6, 0.3), (0, 1.4, 0.15), mat("kstone", (0.42, 0.42, 0.44), 0.9), e, bevel=0.06); box("kwl", (W, 3.0, 3.5), (0, 1.6, 2.0), CL, e); [cyl("kps", 0.12, 3.5, (x, 0.06, 2.0), WOOD, e, seg=10) for x in (-W / 2, W / 2)]; box("kbm", (W + 0.3, 0.2, 0.2), (0, 0.05, 3.7), WOOD, e, bevel=0.03)
    for sg in (1, -1):
        for w, d, z, m, h in ((W + 1.1, 2.9, 4.42, STRAW, 0.5), (W + 1.2, 2.7, 4.72, SNOW, 0.34)): o = box("krf", (w, d, h), (0, 1.5 - sg * 1.12, z), m, e, bevel=0.15, seg=4); o.rotation_euler = (0.42 * sg, 0, 0)
    ww = 3.9 if big else 2.1; wx = -W / 2 + ww / 2 + 0.55; w = empty("kwn", (wx, 0.05, 1.15), e); G = mat("kpw" + str(lit), (1.0, 0.72, 0.36) if lit else (0.12, 0.14, 0.24), 1, emit=glow if lit else 0.2); plane("kpp", ww, 1.95, (0, -0.02, 0.98), G, parent=w); S_ = []
    for x in (-ww / 2, ww / 2): box("kwf", (0.14, 0.16, 2.1), (x, -0.08, 0.98), WOOD, w, bevel=0.02)
    for z in (0, 1.96): box("kwf", (ww + 0.14, 0.16, 0.14), (0, -0.08, z), WOOD, w, bevel=0.02)
    n = 7 if big else 4
    for i in range(1, n): box("kwl_", (0.035, 0.04, 1.96), (-ww / 2 + ww * i / n, -0.1, 0.98), WOOD, w)
    for i in range(1, 4): box("kwl_", (ww, 0.04, 0.035), (0, -0.1, 0.49 * i), WOOD, w)
    for i, k in enumerate(who): S_.append(shape(k, w, (0, -0.05, 0.05), 0.92))
    dx = W / 2 - 0.95; box("kdr", (1.25, 0.14, 2.5), (dx, 0.05, 1.55), mat("kdoor", (0.36, 0.19, 0.09), 0.8), e, bevel=0.03); [box("kd2", (1.25, 0.05, 0.1), (dx, -0.04, z), WOOD, e) for z in (0.8, 1.55, 2.3)]; sphere("kkn", (0.06,) * 3, (dx - 0.45, -0.08, 1.5), GOLD, e, seg=10)
    J = mat("onggi", (0.24, 0.1, 0.05), 0.25)
    for x, q in ((W / 2 + 0.75, 0.9), (W / 2 + 1.7, 1.15)): sphere("kjr", (0.55 * q, 0.55 * q, 0.68 * q), (x, 0.4, 0.62 * q), J, e); sphere("kjs", (0.42 * q, 0.42 * q, 0.14), (x, 0.4, 1.32 * q), SNOW, e, seg=16)
    return e, w, S_


# ---------------- places ----------------
def snowground(col=None): box("sgr", (120, 120, 0.2), (0, 0, -0.1), col or SNOW)
def pine_s(loc, s=1.0):
    e = pine_k(loc, s, (0.05, 0.16, 0.15)); [cyl("pks", r, 0.5, (0, 0, z), SNOW, e, r2=0.05, seg=9) for z, r in ((2.62, 0.86), (3.5, 0.7), (4.35, 0.5), (5.05, 0.34))]; return e


def outside(kind="night", key=560, moon=(5.0, 14.0), r=2.4, fall=True, pines=True):
    """Snowy valley.  kind: night / dark (before the moon) / dawn / day"""
    if kind in ("night", "dawn"): sky17(kind, moon=moon, r=r)
    elif kind == "dark": BG.inputs[0].default_value = (0.024, 0.036, 0.11, 1); BG.inputs[1].default_value = 1.0
    else: BG.inputs[0].default_value = (0.36, 0.7, 1.0, 1); BG.inputs[1].default_value = 1.15
    snowground(mat("snown", (0.6, 0.68, 0.95), 0.9) if kind in ("night", "dark") else SNOW); C = {"night": (0.13, 0.15, 0.38), "dark": (0.02, 0.028, 0.07), "dawn": (0.5, 0.36, 0.55), "day": (0.62, 0.76, 0.95)}[kind]; ridge(4.2, 3.0, 36, C, 4); ridge(2.0, 1.6, 27, tuple(v * 0.72 for v in C), 9); L = []
    if kind == "night": L += [lamp("AREA", (-5, -10, 7), key, (0.66, 0.76, 1.0), (0, 0, 1.4), 4), lamp("AREA", (6.5, 4, 7), key * 0.6, (0.6, 0.68, 1.0), (0, 0, 1.4), 2.5)]
    elif kind == "dark": L += [lamp("AREA", (-4, -9, 7), key * 0.3, (0.45, 0.6, 1.0), (0, 0, 1.4), 4), lamp("AREA", (5, 5, 7), key * 0.26, (0.5, 0.62, 1.0), (0, 0, 1.4), 3)]
    elif kind == "dawn": L += [lamp("AREA", (-5, -10, 6), key * 0.9, (1.0, 0.82, 0.78), (0, 0, 1.4), 5), lamp("AREA", (5, 8, 6), key, (1.0, 0.55, 0.42), (0, 0, 1.2), 3)]
    else: L += [lamp("SUN", (0, 0, 10), 3.6, (1.0, 0.92, 0.8), rot=(0.8, 0.25, 0.5), angle=0.05), lamp("AREA", (-4, -10, 6), key * 0.6, (1.0, 0.94, 0.88), (0, 0, 1.2), 7)]
    if pines: [pine_s((x, y, 0), s) for x, y, s in ((-7.0, 8.0, 1.5), (7.6, 9.0, 1.8), (-10.5, 13, 2.0), (11.5, 14, 2.1), (3.6, 17, 1.5))]
    S = precip("snow", 6, -5, 5, 200, 9) if fall else None; return (lambda t, sp=1.2: precip_update(S, t, sp, 0.25)) if fall else (lambda t, sp=0: None)


def store(who="bo", kind="day", key=250, warm=150, door=None):
    """Where the rice is kept. Bo: warm clay room. Gil: a wooden barn with garlic and straw. door = 0..1: open doorway at the right with snow outside."""
    bo = who == "bo"; nt = kind == "night"; BG.inputs[0].default_value = (0.05, 0.06, 0.16, 1) if nt else (0.4, 0.45, 0.6, 1); BG.inputs[1].default_value = 0.8; WL = mat("w16" + who, (0.55, 0.34, 0.2) if bo else (0.24, 0.16, 0.13), 0.95); box("floor", (16, 16, 0.2), (0, 0, -0.1), mat("f16" + who, (0.4, 0.24, 0.12) if bo else (0.42, 0.31, 0.16), 0.8))
    y = 2.6
    if door is None: box("wall", (16, 0.3, 9), (0, y, 4), WL)
    else:
        a, b, h = door - 0.95, door + 0.95, 3.3; box("wall", (8 + a, 0.3, 9), ((-8 + a) / 2, y, 4), WL); box("wall", (8 - b, 0.3, 9), ((8 + b) / 2, y, 4), WL); box("wall", (b - a, 0.3, 6), (door, y, h + 3), WL); [box("djm", (0.18, 0.42, h), (x, y - 0.05, h / 2), WOOD, bevel=0.03) for x in (a, b)]; box("djm", (b - a + 0.2, 0.42, 0.2), (door, y - 0.05, h), WOOD, bevel=0.03)
        plane("dsk", 5, 6, (door, y + 5, 2.6), mat("dsk" + kind, (0.12, 0.17, 0.42) if nt else (0.75, 0.86, 1.0), 1, emit=1.0)); box("dsn", (5, 5, 0.16), (door, y + 2.6, -0.02), SNOW); lamp("AREA", (door, y + 1.6, 3.0), 90 if nt else 160, (0.6, 0.72, 1.0) if nt else (0.9, 0.95, 1.0), (door - 0.6, -1, 0.2), 1.6)
    box("bm", (16, 0.4, 0.3), (0, y - 0.25, 4.75), WOOD, bevel=0.03); [box("po", (0.28, 0.36, 9), (x, y - 0.1, 4), WOOD, bevel=0.03) for x in (-3.3, 3.3)]
    if not bo:
        [box("plk", (0.05, 0.05, 9), (x, y - 0.16, 4), mat("plk", (0.12, 0.075, 0.06), 0.9)) for x in [-3.0 + 0.62 * i for i in range(10)] if door is None or abs(x - door) > 1.1]; r = random.Random(5)
        for x in (-2.4, -1.2, 1.1, 2.3): cyl("hs", 0.015, 0.4, (x, y - 0.4, 4.45), STRAW, seg=6); [sphere("hg", (0.12, 0.12, 0.13), (x + 0.09 * (-1) ** k, y - 0.42, 4.2 - 0.15 * k), mat("garl", (0.97, 0.94, 0.86), 0.6), seg=12) for k in range(5)]
        for i in range(26): o = cyl("hay", 0.02, r.uniform(0.3, 0.7), (r.uniform(-2.6, 2.6), r.uniform(-2, 2), 0.02), STRAW, seg=5, rot=(PI2, 0, r.uniform(0, 3))); 
    lamp("AREA", (-3, -6, 4.8), key * (0.55 if nt else 1.0), (0.66, 0.76, 1.0) if nt else (1.0, 0.88, 0.74), (0, 0.3, 1.3), 3); lamp("AREA", (3, -2.5, 4.2), warm * (0.5 if nt else 1), (1.0, 0.7, 0.4), (0, 0.6, 1.0), 1.4); lamp("AREA", (2.6, 1.8, 4.2), 60, (0.7, 0.8, 1.0), (0, 0, 1.6), 1.2)


BW, BH = 3.6, 0.85
def bz(x): return BH * max(0.0, 1 - (abs(x) / BW) ** 2.2) + 0.12
def bridge(rail=True):
    """Humped wooden bridge along x, its middle at 0; frozen stream under it."""
    D = mat("brd", (0.34, 0.19, 0.1), 0.85); D2 = mat("brd2", (0.25, 0.13, 0.07), 0.85); n = 19; box("ice", (3.9, 60, 0.05), (0, 0, 0.02), mat("ice", (0.3, 0.45, 0.72), 0.12, spec=0.8))
    for i in range(n): x = -BW + 2 * BW * (i + 0.5) / n; o = box("bpl", (2 * BW / n * 0.94, 2.3, 0.14), (x, 0, bz(x) - 0.08), (D, D2)[i % 2], bevel=0.02); a = math.atan2(bz(x + 0.1) - bz(x - 0.1), 0.2); o.rotation_euler = (0, -a, 0); q = box("bps", (2 * BW / n * 0.94, 0.5, 0.06), (x, 0.95, bz(x) + 0.0), SNOW, bevel=0.02); q.rotation_euler = (0, -a, 0)
    if rail:
        X = [-3.3, -2.0, -0.7, 0.7, 2.0, 3.3]
        for y in (1.1, -1.1):
            for x in X: cyl("brp", 0.09, 1.1 if y > 0 else 0.5, (x, y, bz(x) + (0.42 if y > 0 else 0.1)), D2, seg=10); sphere("brs", (0.12, 0.12, 0.07), (x, y, bz(x) + (0.99 if y > 0 else 0.37)), SNOW, seg=12)
            for a, b in zip(X, X[1:]): p, q = V3((a, y, bz(a) + (0.8 if y > 0 else 0.25))), V3((b, y, bz(b) + (0.8 if y > 0 else 0.25))); d = q - p; o = cyl("brl", 0.055, d.length, (p + q) / 2, D, seg=8); o.rotation_euler = d.to_track_quat("Z", "Y").to_euler()
    for x, y, s in ((-3.1, 2.2, 0.5), (3.0, 2.6, 0.6), (-2.8, -2.0, 0.35), (2.9, -2.3, 0.4)): rock((s, s, s * 0.7), (x, y, 0.1), int(s * 100)); sphere("rks", (s * 0.8, s * 0.8, s * 0.3), (x, y, 0.1 + s * 0.55), SNOW, seg=14)


def bell(parent=None, loc=(0, 0, 0), s=1.0):
    e = empty("bel", loc, parent); e.scale = (s,) * 3; cyl("be1", 0.3, 0.34, (0, 0, -0.2), GOLD, e, r2=0.15, seg=24); sphere("be2", (0.16, 0.16, 0.12), (0, 0, -0.03), GOLD, e, seg=18); cyl("be3", 0.33, 0.05, (0, 0, -0.38), GOLD, e, seg=24); sphere("be4", (0.08,) * 3, (0, 0, -0.43), BLACK, e, seg=12); return e


def guard(loc=(0, 0, 0), s=1.0, rz=0.0):
    """The duck: white, with a red scarf and a bell.  up(t), sleep(on)"""
    e, u = duck(loc, s, False); e.rotation_euler = (0, 0, rz); b = next(o for o in e.children if o.name.startswith("dbd")); o = cyl("dsc", 0.2, 0.09, (0, -0.24, 0.31), SKR, b, seg=20); o.rotation_euler = (0.25, 0, 0); bell(b, (0, -0.46, 0.26), 0.27); H = [q for q in b.children if q.name.startswith("d5")]; [setattr(q, "scale", (0.05, 0.04, 0.062)) for q in H]
    Z = [box("dlz", (0.1, 0.02, 0.022), (0.12 * x, -0.497, 0.55), BLACK, b, bevel=0.008) for x in (1, -1)]; br = [box("dbr", (0.13, 0.03, 0.035), (0.115 * x, -0.48, 0.66), BLACK, b, bevel=0.01) for x in (1, -1)]; [setattr(q, "rotation_euler", (0, 0.4 * x, 0)) for q, x in zip(br, (1, -1))]
    def sleep(on=True): [setattr(q, "hide_render", not on) for q in Z]; [setattr(q, "hide_render", on) for q in H]; [setattr(q, "hide_render", on) for q in br]
    sleep(False); return e, u, b, sleep


def shoes(parent=None, loc=(0, 0, 0), s=1.0):
    """A pair of new shoes with a ribbon round them."""
    e = empty("nsh", loc, parent); e.scale = (s,) * 3; M = mat("nshm", (0.08, 0.35, 0.8), 0.6); [box("ns1", (0.3, 0.56, 0.2), (0.17 * x, 0, 0.1), M, e, bevel=0.07) for x in (1, -1)]; [box("ns2", (0.24, 0.3, 0.04), (0.17 * x, 0.08, 0.2), mat("nsf", (0.97, 0.94, 0.86), 0.9), e, bevel=0.015) for x in (1, -1)]; box("ns3", (0.72, 0.08, 0.23), (0, -0.02, 0.105), SKR, e, bevel=0.02); [sphere("ns4", (0.1, 0.04, 0.065), (0.09 * x, -0.02, 0.27), SKR, e, seg=12) for x in (1, -1)]; return e
