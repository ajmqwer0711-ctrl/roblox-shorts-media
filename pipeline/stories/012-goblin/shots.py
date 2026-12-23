"""Story 012 - THREE DOLLARS.  Our own turn on the public-domain Korean tale of the goblin who forgets that he has already paid his debt.
Rewatch details: his doorbell hangs at the height of a child; the light on the mountain is on until he gives his door away; the boy grows in shots 2-5;
the lamp burns without a socket; the orange cat from story 010 sits by the cave.  Shots 0/58, 6/57, 13/31, 36/51 mirror each other."""
import json, os, sys
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.join(HERE, "..", ".."))
from dokkaebi import *  # noqa: F401,F403

P = json.load(open(os.path.join(HERE, "plan.json")))
SC.view_settings.exposure = -0.8
DUR = P["dur"]; D = DUR[SHOT]; T0 = P["starts"][SHOT]; PI = math.pi


def say(who, t): i = int(round((T0 + t) * FPS)); return P["env"][who][i] if 0 <= i < len(P["env"][who]) else 0.0
def at(line, word=0): return P["line"][line] + P["words"][line][word][0] - T0
def pose(c, armL=(0, 0, 0.08), armR=(0, 0, -0.08), **k): c.pose(armL=armL, armR=armR, **k)
def fall(t, t0, a, b, dur=0.2): u = min(max((t - t0) / dur, 0), 1); return (lerp(a[0], b[0], u), lerp(a[1], b[1], u), lerp(a[2], b[2], u * u))


# ---------------- sets and staging ----------------
def door_pose(g, look=(0, 0, 0), a=1.15, z=-0.42, x=0.0, y=3.05): g.place((x, y, -0.17), 0); g.lean(a, z, look)
def offer(g, sd="L", p=(0.62, 0.05, 0.8), curl=0.05, up=0.0): x = 1 if sd == "L" else -1; g.reach(sd, (p[0] * x, p[1], p[2] + up), palm=(0, -0.12, 1), fingers=(-0.45 * x, -1, 0.02), pole=(0.6 * x, 0.6, -1), curl=curl, thumb=0.0)
def other_hand(g, sd="R"): x = 1 if sd == "L" else -1; g.reach(sd, (1.75 * x, 1.0, 0.8), palm=(0, 1, 0), fingers=(0.1 * x, -0.2, -1), pole=(x, 0.6, -0.4), curl=0.35)
CAM0 = ((0.35, -5.1, 1.95), (0.0, 0.2, 1.75), 33)


def at_door(sc=0.62, hen=False, jp=(-0.72, -1.2), jr=2.55, warm=300, cave_lit=True, door=1.75, scarf_=False):
    d, L = hall(warm=warm, cave_lit=cave_lit, door=door); g = Goblin(); g.trim(); j = make_jun(sc, scarf_); j.place((*jp, 0), jr); h = None
    if hen: h = chicken((0, 0, 0.5), 0.95, j.head); h[1](0, sit=True)
    return d, g, j, h


def outside(open_=True, key=700, warm=300, moon=None, grass=True):
    moon_sky(moon, n=60); e, d = house((0, 0, 0), open_); box("grd", (80, 60, 0.2), (0, -10, -0.16), mat("ngrass", (0.05, 0.13, 0.1), 0.95)); box("way", (1.9, 14, 0.04), (0, -8.4, -0.05), mat("way", (0.3, 0.29, 0.33), 0.95))
    if grass: tuft_grass(46, (-6, -1.2), (-6, -0.6), 4); tuft_grass(40, (1.2, 6), (-6, -0.6), 5)
    lamp("AREA", (0, 1.9, 2.6), warm, (1.0, 0.68, 0.36), (0, -3, 0.9), 1.5); lamp("AREA", (-5.5, -10, 8), key, (0.66, 0.74, 1.0), (0, -1, 2.2), 4); lamp("AREA", (7, -4, 7.5), key * 0.6, (0.62, 0.5, 1.0), (0, -2, 2.4), 2.5); return e, d


def yard(key=800, cave_lit=True, moon=(9, 40, 19), dark_cave=False):
    """Looking away from the house at the mountain."""
    moon_sky(moon, 2.6, n=70); box("grd", (80, 60, 0.2), (0, 10, -0.1), mat("ngrass", (0.05, 0.13, 0.1), 0.95)); box("way", (1.9, 26, 0.04), (0, 9, 0.01), mat("way", (0.3, 0.29, 0.33), 0.95)); ridge(6.0, 3.0, 34, (0.014, 0.024, 0.06), 2, peak=(-7.5, 13, 7.5)); ridge(3.0, 2.0, 26, (0.007, 0.012, 0.03), 5); tuft_grass(50, (-6, 6), (-1, 8), 6)
    if cave_lit or dark_cave: sphere("cvl", (0.42, 0.05, 0.6), (-6.2, 33.5, 15.0), mat("cvl", (1.0, 0.7, 0.3), 1, emit=6.0) if cave_lit else mat("cvd", (0.06, 0.08, 0.16), 1, emit=0.6), seg=14)
    lamp("AREA", (-3.5, -7, 6), key, (1.0, 0.82, 0.62), (0, 0, 2.6), 3.5); lamp("AREA", (6, 6, 8), key * 0.9, (0.5, 0.64, 1.0), (0, 0, 3), 2.5); lamp("AREA", (-6, 5, 7), key * 0.5, (0.6, 0.5, 1.0), (0, 0, 3), 2.5)


def living(couch_=True, lamp_=True, cdoor=True, club_=False, key=260, amb=0.8, night_=1.0):
    """The living room, looking away from the front door: couch facing us, the goblin's door leaning against the wall."""
    BG.inputs[0].default_value = (0.03, 0.05, 0.14, 1); BG.inputs[1].default_value = amb; W = mat("hwall", WALLIN, 0.95); F = mat("hframe", (0.95, 0.9, 0.8), 0.6); box("floor", (16, 14, 0.2), (0, 0, -0.1), mat("hfloor", (0.5, 0.26, 0.11), 0.4)); box("bw", (16, 0.3, 10), (0, 2.9, 5), W); box("bb", (16, 0.08, 0.26), (0, 2.72, 0.13), F, bevel=0.01)
    for i in range(16): box("fl", (0.02, 12, 0.01), (-6 + 0.8 * i, 0, 0.002), mat("hfl2", (0.3, 0.156, 0.066), 0.6))
    cyl("rug", 2.5, 0.03, (0, -0.6, 0.015), mat("lrug", (0.75, 0.3, 0.26), 0.95), seg=48); cyl("rug2", 1.9, 0.034, (0, -0.6, 0.018), mat("lrug2", (0.93, 0.78, 0.55), 0.95), seg=48); window((-1.9, 2.75, 3.4), 1.7, 1.6)
    for x, z, c in ((-0.35, 3.75, (0.95, 0.6, 0.3)), (0.35, 3.3, (0.4, 0.75, 0.6))): box("pf", (0.56, 0.07, 0.66), (x, 2.72, z), WOOD, bevel=0.015); box("pp", (0.44, 0.05, 0.54), (x, 2.69, z), mat("lp" + str(x), c, 0.7))
    if couch_: couch((-0.35, 0.6, 0))
    if lamp_: goblin_lamp((1.95, 0.7, 0), 0.95, energy=150)
    if cdoor: q = empty("cdq", (0.75, 1.9, 0)); q.rotation_euler = (-0.12, 0, 0); cave_door(q, w=2.7, h=4.5, lit=False)
    if club_: k = club(loc=(-2.35, 1.6, 0.62), s=1.25); k.rotation_euler = (-0.1, 0.16, 0)
    lamp("AREA", (-2.2, -6, 5.2), key, (1.0, 0.82, 0.62), (0, 0.4, 1.2), 3.5); lamp("AREA", (-3, 0.8, 4.6), 70 * night_, (0.5, 0.65, 1.0), (0, 0, 1), 1.5)


def on_couch(c, x=-0.35, y=0.2, t=0.0, z=0.86, **k):
    """Sit c (scale about 0.62) on the couch."""
    s = c.root.scale[0]; c.place((x, y, z - 0.98 * s), k.pop("rz", 0.0)); a = dict(armL=(-0.35, 0, -0.05), armR=(-0.35, 0, 0.05), legL=(-1.45, 0, 0.08), legR=(-1.45, 0, -0.08), body_z=0.012 * math.sin(t * 2.2)); a.update(k); c.pose(**a)


def cave_out(moonlight=700, dark=True, bell=True, cat_=True, warm=0, grass=True, bz=1.18):
    """In front of the cave. Hole centre x=0, wall y=0, bell on the right at the height of a child."""
    BG.inputs[0].default_value = (0.03, 0.05, 0.14, 1); BG.inputs[1].default_value = 0.75; arch_wall(seed=3); box("grd", (60, 40, 0.2), (0, -10, -0.1), mat("mgrass", (0.09, 0.14, 0.12), 0.95)); box("sill", (4.2, 5.0, 0.1), (0, 2.0, -0.02), mat("cfl(0.24, 0.2, 0.24)", (0.24, 0.2, 0.24), 0.95))
    if dark: plane("blk", 9, 9, (0, 3.6, 3), mat("blk", (0.004, 0.005, 0.012), 1))
    for i, (x, y, s) in enumerate(((-3.4, -0.9, 0.95), (-4.4, -2.0, 0.7), (3.9, -0.9, 0.9), (5.0, -2.2, 1.1), (-2.6, -0.5, 0.45), (3.05, -0.45, 0.35))): rock((s, s * 0.8, s * 0.8), (x, y, s * 0.3), i + 3)
    if grass: tuft_grass(36, (-5, -1.9), (-5, -0.7), 4, m=MOSS); tuft_grass(30, (1.9, 5), (-5, -0.7), 5, m=MOSS)
    lamp("AREA", (-7, -9, 11), moonlight, (0.55, 0.68, 1.0), (0, 0, 2), 3); lamp("AREA", (6, -6, 8), moonlight * 0.45, (0.6, 0.52, 1.0), (0, 0, 2), 3); b = None
    if warm: lamp("AREA", (0, 3.0, 3.0), warm, (1.0, 0.65, 0.3), (0, -4, 1), 2)
    if bell: b = doorbell((2.05, -0.62, bz), 0.72)
    if cat_: rock((0.62, 0.5, 0.5), (-2.15, -0.95, 0.12), 12); e, u = cat((-2.15, -1.0, 0.52), 0.55); e.rotation_euler = (0, 0, 0.55); u(0.3, (0, 0, 0.1)); cave_out.cat = u
    return b


def cave_in(cozy=True, moonlight=260, key=340, hole=True, cdoor=None, col=(1.0, 0.78, 0.55), couch_at=(0.2, 1.6, 0), lamp_at=(2.55, 1.5, 0)):
    """Inside the cave; the entrance is on the +y side (y about 6). Returns the door empty (hinge) if cdoor is an angle."""
    BG.inputs[0].default_value = (0.03, 0.05, 0.15, 1); BG.inputs[1].default_value = 0.9 if hole else 0.5; cave_room(hole); d = None
    if hole: ridge(1.5, 2.0, 30, (0.02, 0.035, 0.085), 5); disc(2.0, (3.0, 40, 12.5), (1.0, 0.94, 0.76), 2.2); stars(60, y=(44, 58), x=16, z=(4, 30), seed=9); lamp("AREA", (-1.2, 8.6, 6.4), moonlight, (0.55, 0.68, 1.0), (0, 1.5, 0.5), 1.8)
    if cozy: couch(couch_at); goblin_lamp(lamp_at, 1.35, energy=260); cyl("rug", 2.9, 0.03, (0.2, -0.2, 0.015), mat("crug", (0.62, 0.12, 0.2), 0.95), seg=44); cyl("rug2", 2.2, 0.034, (0.2, -0.2, 0.018), mat("crug2", (0.95, 0.75, 0.4), 0.95), seg=44)
    if cdoor is not None: d = empty("cdh", (-1.45, 5.85, 0)); cave_door(d, w=2.9, h=4.7, bits=False); d.rotation_euler = (0, 0, cdoor)
    lamp("AREA", (-3.2, -4.6, 5.0), key, col, (0, 0.8, 1.6), 2.6); return d


def carry(j, s=0.9, energy=60):
    """The boy holds the burning lamp in front of him."""
    l = goblin_lamp((0, -0.62, 0.72), s, j.body, energy); return l
def carry_arms(j, t=0.0, head=(0, 0, 0), walk=0.0, sp=1.0):
    s_ = math.sin(t * 9 * sp) * walk; j.pose(armL=(-0.95, 0, -0.38), armR=(-0.95, 0, 0.38), legL=(-s_ * 0.55, 0, 0), legR=(s_ * 0.55, 0, 0), head=head, body_z=abs(math.cos(t * 9 * sp)) * 0.05 * walk + 0.008 * math.sin(t * 2.4))


def moth(loc):
    e = empty("moth", loc); W = mat("mothw", (0.95, 0.92, 0.8), 0.8, emit=0.4); w = []
    for x in (1, -1): q = empty("mw_", (0, 0, 0), e); o = sphere("mwg", (0.1, 0.075, 0.008), (0.1 * x, 0, 0), W, q, seg=12); w.append((q, x))
    sphere("mbd", (0.02, 0.06, 0.02), (0, 0, 0), mat("mothb", (0.4, 0.3, 0.2), 0.8), e, seg=8)
    def up(t):
        for q, x in w: q.rotation_euler = (0, -x * 0.9 * math.sin(t * 60), 0)
    return e, up


def notes(g, n=17):
    """Sticky notes all over him; the one on his forehead is the only one that matters."""
    r = random.Random(6); C = [(1.0, 0.85, 0.15), (1.0, 0.5, 0.65), (0.45, 0.85, 1.0), (0.6, 0.95, 0.45)]; K = mat("ink", (0.12, 0.1, 0.25), 0.7)
    def one(p, loc, rot, c, s=0.3, txt=None):
        e = empty("note", loc, p); e.rotation_euler = rot; box("nt", (s, 0.012, s), (0, 0, 0), mat("nt" + str(c), c, 0.8, emit=0.12), e, bevel=0.004); a = 0
        if txt: text_obj("ntx", txt, s * 0.36, (0, -0.012, 0), K, extrude=0.004, parent=e)
        else: [box("nl", (s * r.uniform(0.4, 0.75), 0.006, s * 0.07), (-0.02, -0.009, s * (0.24 - 0.2 * k)), K, e) for k in range(3)]
        return e
    b = g.c.body
    for i, (x, z) in enumerate(((-0.55, 1.85), (0.5, 1.75), (-0.42, 1.45), (0.62, 1.35), (0.02, 1.22), (-0.6, 1.12), (0.36, 1.06), (0.1, 0.72), (-0.3, 0.6))): one(b, (x, -0.5 if abs(x) > 0.2 else -0.52, z), (0, r.uniform(-0.3, 0.3), 0), C[i % 4])
    for sd in "LR": one(g.el[sd], (0, -0.24, -0.3), (0, r.uniform(-0.3, 0.3), 0), C[r.randrange(4)], 0.26); one(g.sh[sd], (0, -0.29, -0.35), (0, r.uniform(-0.3, 0.3), 0), C[r.randrange(4)], 0.26)
    one(g.head, (-0.36, -0.47, -0.3), (0, 0.2, 0), C[1], 0.17); one(g.head, (0.38, -0.47, -0.2), (0, -0.25, 0), C[2], 0.16); return one(g.head, (0.0, -0.585, 0.4), (-0.12, 0.05, 0), C[0], 0.36, "9:00")


# ---------------- 1. three dollars ----------------
def dropping(g, j, t, C, times, rest_off=((-0.13, -0.15, -0.28), (0.12, -0.15, -0.26), (0.0, -0.15, -0.46))):
    """The boy counts coins into the open left hand of the goblin."""
    bpy.context.view_layer.update(); h = j.sh["R"].matrix_world @ V3((0, -0.05, -1.02))
    for c, t0, o in zip(C, times, rest_off):
        p = g.palm_point("L", o); q = fall(t, t0, h, p, 0.17); c.location = q; c.rotation_euler = (0.08, 0.1, 1.0 + t0 * 3) if t > t0 + 0.17 else (t * 14, 0, 1); show(c, t > t0 - 0.02)


def s0():
    d, g, j, _ = at_door(); C = [coin(r=0.17) for _ in range(3)]; tt = (0.12, 0.62, at(0, 4) + 0.02)
    def up(t):
        q = [ramp(t, x + 0.12, x + 0.2) * (1 - ramp(t, x + 0.2, x + 0.45)) for x in tt]; b = 0.012 * math.sin(t * 2.4); door_pose(g, (0.1, 0.03 * math.sin(t * 2), 0), z=-0.42 + b); offer(g, up=-0.05 * max(q) + b); other_hand(g); n = sum(t > x + 0.15 for x in tt); g.face("happy" if n < 3 else "joy", 0.5 + t, (-0.35, -0.75)); g.ear(0.6)
        w = max(ramp(t, x - 0.16, x - 0.02) * (1 - ramp(t, x + 0.05, x + 0.25)) for x in tt); pose(j, armR=(-1.62 - 0.1 * w, 0, 0.1), armL=(0, 0, 0.1), head=(-0.25, 0, -0.1)); j.face("neutral", t); dropping(g, j, t, C, tt); p = CAM0; cam((p[0][0], p[0][1] + 0.35 * t / D, p[0][2]), p[1], p[2], 5.6, (0, 0.4, 2.2))
    return dict(up=up)


def s1():
    d, g, j, _ = at_door(jp=(-0.62, -1.55), jr=2.9); C = coins3(g, "L", 0.1); bead = sphere("swt", (0.06, 0.05, 0.09), (0, 0, 0), TEAR, g.head, seg=14); a = at(1, 1)
    def up(t):
        k = ramp(t, 0.05, 0.42); door_pose(g, (0.05, 0.12 * k, -0.42 * k), a=1.1); g.reach("L", vlerp((0.62, 0.05, 0.95), (1.35, 1.25, 1.55), ramp(t, 0.22, 0.6)), palm=(-0.3, 0, 1), fingers=(-0.6, -0.6, 0.3), pole=(1, 0.6, -0.6), curl=0.05 + 0.95 * ramp(t, 0.0, 0.2)); other_hand(g)
        g.face("neutral", 0.6, (0.95 * k, 0.35 * k)); g.c.mouths["flat"].hide_render = k > 0.4
        if k > 0.4: talk_mouth(g.c, 0.2, -0.458, -0.29)
        g.ear(-0.2); bead.location = (-0.4, -0.45, 0.28 - 0.25 * ramp(t, 0.5, 1.3)); pose(j, head=(-0.35, 0.18 * ramp(t, 0.4, 0.7), 0)); j.face("neutral", t); cam((0.25, -3.9 + 0.12 * t, 2.0), (0.02, 0.3, 2.25), 36, 5.6, (0, 0.4, 2.4))
    return dict(up=up)


def night(kind, sc):
    d, g, j, _ = at_door(sc); C = coins3(g, "L", 0.1); W = precip("rain" if kind == "rain" else "snow", 2.6, 0.35, 4.0, 420 if kind == "rain" else 260, 5.0) if kind in ("rain", "snow") else None; S = mat("snowl", (0.95, 0.97, 1.0), 0.8, emit=0.25); fly = []; r = random.Random(3)
    if kind == "snow":
        for x in (0.21, -0.21): sphere("sb", (0.17, 0.09, 0.06), (x, -0.5, 0.33), S, g.head, seg=14)
        sphere("sn", (0.1, 0.1, 0.06), (0, -0.56, 0.03), S, g.head, seg=14); box("drift", (3.6, 1.0, 0.3), (0, 1.0, 0.0), S, bevel=0.12); j.scarf.hide_render = False; show(j.scarf, True)
    if kind == "petal":
        for i in range(34): fly.append((sphere("ptl", (0.07, 0.05, 0.012), (0, 0, 0), mat("petal", (1.0, 0.55, 0.72), 0.7, emit=0.35), seg=8), r.uniform(-1.6, 1.6), r.uniform(-0.6, 2.2), r.uniform(0, 4.5), r.uniform(0, 6)))
    if kind == "two":
        e, f = cupcake((-0.12, -0.13, -0.42), g.hand["L"].e); e.scale = (1.05,) * 3; e.rotation_euler = (PI / 2, 0, 0); show(C[2], False); show(C[0], False); [setattr(o, "hide_render", True) for o in e.children if o.name.startswith(("cc_candle", "cc_flame"))]; FL = mat("flame2", (1.0, 0.62, 0.15), 0.5, emit=5.0)
        for x in (0.07, -0.07): cyl("cd", 0.018, 0.16, (x, 0, 0.31), mat("candle2", (0.5, 0.8, 1), 0.4), e); sphere("fl", (0.026, 0.026, 0.05), (x, 0, 0.43), FL, e, seg=10)
        cyl("pty", 0.26, 0.6, (0, 0, 0.78), mat("party", (0.95, 0.2, 0.4), 0.6), j.head, r2=0.02, seg=20); sphere("ptb", (0.09, 0.09, 0.09), (0, 0, 1.08), mat("partyb", (1.0, 0.85, 0.2), 0.5), j.head, seg=12)
    def up(t):
        b = 0.012 * math.sin(t * 5); door_pose(g, (0.06, 0.05 * math.sin(t * 6), 0), z=-0.42 + b); offer(g, up=0.12 * (1 - ramp(t, 0, 0.14)) + b); other_hand(g); g.face("happy" if kind != "two" else "joy", 0.5, (-0.25, -0.6)); pose(j, armR=(-1.5, 0, 0.1), head=(-0.3, 0, 0)); j.face("happy", 0.5)
        if W: precip_update(W, t + 2, 9 if kind == "rain" else 1.6, 0.3)
        for o, x, y, z, p in fly: q = (z - 0.9 * t) % 4.5; o.location = (x + 0.3 * math.sin(p + t * 3), y, q); o.rotation_euler = (p + 3 * t, p * 2 + 2 * t, 0)
        cam((CAM0[0][0], CAM0[0][1] + 0.25, CAM0[0][2]), CAM0[1], CAM0[2], 5.6, (0, 0.4, 2.2)); kick(t, 0.0, 0.03)
    return dict(up=up)


def s2(): return night("rain", 0.54)
def s3(): return night("snow", 0.57)
def s4(): return night("petal", 0.595)
def s5(): return night("two", 0.62)


def s6():
    d, g, j, _ = at_door(jp=(-1.9, -2.2)); C = coins3(g, "L", 0.105); show(j.root, False)
    def up(t):
        k = say("G", t); b = 0.01 * math.sin(t * 2.4); e = at(3, 3) + 0.5; door_pose(g, (0.05 - 0.06 * k, 0.05 * math.sin(t * 2.2), 0), a=1.12, z=-0.42 + b); offer(g, p=(0.55, -0.35, 1.0 + 0.03 * math.sin(t * 2.4))); other_hand(g); g.face("happy" if t < e else "joy", 0.5 + t, (0.1, -0.35), k if t < e else None); g.ear(0.8); cam((0.25, -3.75 + 0.35 * ramp(t, 0, D), 1.66), (0.02, 0.3, 1.98), 34, 4.5, (0, 0.35, 2.4))
    return dict(up=up)


def s7():
    e, d = outside(); g = Goblin(); j = make_jun(); j.place((0.55, -0.25, 0.1), 0.1); r = random.Random(1); tl = [box("tile", (0.42, 0.5, 0.09), (0, 0, 0), mat("rooft", (0.52, 0.16, 0.12), 0.7), bevel=0.03) for _ in range(3)]; hit = at(4, 4) + 0.12
    def up(t):
        k = ramp(t, 0.1, hit); g.place((-1.55, -1.75, 0), lerp(0.9, 0.22, k)); g.lean(lerp(1.05, 0.0, k), lerp(-0.4, 0.0, k), (-0.05, 0, 0.35 * (1 - k))); g.rest(); g.face("happy" if t < hit else "shock", 0.5 + t, (0.2, 0.1 if t < hit else 0.8)); g.ear(0.4 if t < hit else -0.6); pose(j, armR=(-2.6 + 0.3 * math.sin(t * 9), 0, -0.2), head=(-0.5 * k, 0, 0.35 * k)); j.face("happy" if t < hit else "shock", t)
        for i, o in enumerate(tl): u = max(0, t - hit - 0.03 * i); show(o, u > 0); o.location = (-2.3 + 0.7 * i, -2.0 - 1.2 * u, 5.3 - 6.5 * u * u); o.rotation_euler = (9 * u + i, 3 * u, i)
        cam((1.3, -13.2, 1.3), (-0.55, -0.6, 3.15), 38, 11); kick(t, hit, 0.12)
    return dict(up=up)


def s8():
    e, d = outside(); g = Goblin(); j = make_jun(); j.place((0.35, -0.55, 0.1), 0.0); tn = at(4, 7)
    def up(t):
        k = ramp(t, tn - 0.05, tn + 0.3); x = lerp(-0.7, -2.5, min(1, t / tn)) if t < tn + 0.1 else -2.5 + 3.4 * ramp(t, tn + 0.2, D + 0.6); g.place((x, -3.3, 0), lerp(-PI / 2 + 0.25, PI / 2 - 0.25, k)); g.walk(t if t < tn else t + 0.2, 1.5, (0, 0, 0)); g.face("happy" if t < tn - 0.08 or t > tn + 0.45 else "shock", 0.5); g.ear(0.5)
        pose(j, armR=(0, 0, -0.1) if t < tn + 0.35 else (-2.4, 0, -0.1), armL=(0, 0, 0.1) if t < tn + 0.35 else (-2.4, 0, 0.1), head=(-0.15, 0, -0.5 * (1 - k))); j.face("neutral" if t < tn + 0.3 else "deadpan", t); cam((-0.9, -14.2, 2.3), (-1.0, -1.0, 2.75), 40, 11)
    return dict(up=up)


def s9():
    d, g, j, _ = at_door(jp=(0.0, -1.5), jr=0.35); show(g.root, True); C = [coin(r=0.12) for _ in range(3)]
    def up(t):
        door_pose(g, (0.1, 0, 0)); g.reach("R", (-0.75, -0.75, 1.95), palm=(0.25, 0.1, -1), fingers=(0.8, -0.6, -0.2), pole=(-1, 0.4, 0.3), curl=0.4 - 0.4 * ramp(t, 0.05, 0.2)); other_hand(g, "L"); g.face("happy", 0.5, (0, -0.9)); pose(j, armL=(-1.35, 0, -0.42), armR=(-1.35, 0, 0.42), head=(0.3, 0, 0)); j.face("happy", 0.5, (0, -0.8)); bpy.context.view_layer.update(); b = j.body.matrix_world @ V3((0, -0.98, 1.78))
        for i, c in enumerate(C): t0 = 0.04 + 0.1 * i; a = b + V3((-0.12 + 0.12 * i, 0, 0.85)); q = b + V3((-0.13 + 0.13 * i, 0.02 * i, 0.02)); c.location = fall(t, t0, a, q, 0.16); c.rotation_euler = (t * 13 + i, 0, 0) if t < t0 + 0.16 else (0.1, 0.1 * i, 0); show(c, t > t0 - 0.02)
        cam((1.05, -3.9, 1.75), (-0.05, -1.7, 1.45), 42, 5.6, tuple(b))
    return dict(up=up)


def s10():
    b = cave_out(900, warm=420, dark=False, cat_=True); plane("in", 8, 8, (0, 4.4, 3), mat("cin", (1.0, 0.62, 0.3), 1, emit=0.9)); d = empty("cdh", (-1.42, -0.12, 0)); cave_door(d, bits=False); g = Goblin(1.55); g.trim()
    def up(t): g.place((0.2, lerp(0.7, 2.6, ramp(t, 0, 0.5)), 0), PI); g.walk(t, 1.3, a=0.3); d.rotation_euler = (0, 0, lerp(1.45, 0.0, ramp(t, 0.12, 0.62))); kick(t, 0.62, 0.04); cam((0.7, -11.5, 2.6), (0.3, 0, 2.75), 40, 11)
    return dict(up=up)


def s11():
    cave_in(hole=False, key=300); g = Goblin(); e, u = chicken((0, 0, 0), 0.8); tw = at(5, 9)
    def up(t):
        k = ramp(t, tw - 0.1, tw + 0.12); g.place((0.2, 0.95, -0.55), 0); g.lean(-0.12 + 0.2 * k, 0.05 * k, (0.02, 0.12 * math.sin(t * 2) * (1 - k), 0), (-1.45, -1.45)); g.face("grin" if t < tw - 0.1 else "scream", 0.5 + t, (0, 0)); g.ear(0.2 + 0.8 * k)
        for sd, x in (("L", 1), ("R", -1)): g.reach(sd, vlerp((0.2 + 0.85 * x, -0.55, 1.75), (0.2 + 1.3 * x, 0.35, 4.55), k), palm=vlerp((0, 0, -1), (-x, -0.1, 0), k), fingers=vlerp((-0.6 * x, -1, 0), (0, 0, 1), k), pole=(x, 0.4, -0.7), curl=0.2)
        e.location = (0.2, -0.75 - 0.9 * k, 1.62 + 0.5 * math.sin(PI * min(1, k)) - 0.7 * k); u(t, 0, (0, 0, 0.5 * math.sin(t * 3)), k, sit=k < 0.1); cam((0.1, -8.4 + 0.5 * k, 2.7), (0.35, 0.8, 2.35), 38, 8); kick(t, tw, 0.05)
    return dict(up=up)


def s12():
    yard(moon=None); g = Goblin(); n = notes(g)
    def up(t):
        g.place((0, 0, 0), 0.12); g.lean(0.05, 0, (-0.05, 0.16 * math.sin(t * 4), 0.2 * math.sin(t * 5))); g.rest(); g.reach("R", (-1.15, -0.35, 5.1 + 0.08 * math.sin(t * 22)), palm=(1, 0, 0.1), fingers=(0.25, 0, 1), pole=(-1, 0.3, -0.5), curl=0.45); g.face("neutral", 0.5, (0.7 * math.sin(t * 5 + 0.5), 0.75)); g.ear(-0.35, 0.1 * math.sin(t * 11)); cam((-0.5, -8.6 + 0.5 * t, 3.5), (-0.05, 0, 3.72), 44, 8)
    return dict(up=up)


def clock_shot(before, after, tc=None, knocks=(), stuff=True):
    """The red clock in front, the boy behind it."""
    living(stuff, stuff, stuff, stuff, 230); T = mat("tbl", (0.42, 0.2, 0.09), 0.4); box("tb", (3.4, 1.1, 0.12), (0, -4.35, 1.0), T, bevel=0.03); e, st = clock((0, -4.3, 1.06), 0.8); st(before); st(after); j = make_jun(); cp = empty("cup", (0.95, -4.25, 1.06)); cyl("cu", 0.13, 0.3, (0, 0, 0.15), mat("cupb", (0.3, 0.75, 0.9), 0.4), cp, seg=20)
    for i, c in enumerate(((1.0, 0.8, 0.1), (0.9, 0.2, 0.2), (0.3, 0.7, 0.3))): p = cyl("pen", 0.022, 0.5, (0.04 * (i - 1), 0, 0.33), mat("pen" + str(i), c, 0.5), cp, seg=8); p.rotation_euler = (0, 0.18 * (i - 1), 0)
    def tick(t):
        if tc is not None: st(before if t < tc else after)
        s = sum(math.exp(-13 * (t - q)) for q in knocks if t >= q); e.location = (0, -4.3, 1.06 + 0.13 * s * abs(math.sin(t * 40))); e.rotation_euler = (0, 0.09 * s * math.sin(t * 47), 0.05 * s); cp.location.z = 1.06 + 0.12 * s * abs(math.sin(t * 36 + 1)); cam((0.12, -8.2 + 0.25 * t, 2.05), (0.02, -4.0, 1.62), 44, 4.0, (0, -4.6, 1.4))
        for q in knocks: kick(t, q, 0.045)
    return j, tick, e


def s13():
    k = at(6, 4) + 0.34; K = (k, k + 0.24, k + 0.48); j, tick, e = clock_shot("8:59", "9:00", at(6, 3), K, False); bk = box("bk", (0.62, 0.05, 0.44), (0, -0.62, 1.42), mat("bkc", (0.2, 0.65, 0.5), 0.7), j.body, bevel=0.02); pil = box("cush", (1.0, 0.9, 0.86), (0, 1.3, 0.43), mat("cush", (0.95, 0.5, 0.2), 0.9), bevel=0.12)
    def up(t):
        u = ramp(t, k, k + 0.22); bk.hide_render = u > 0.5; on_couch(j, 0, 1.15, t, 0.9, armL=(-0.9, 0, -0.1), armR=(lerp(-0.9, -1.5, u), 0, lerp(0.1, -0.5, u)), head=(0.4 * (1 - u), 0, 0)); j.face("neutral" if u < 0.5 else "deadpan", 0.4, (0, -0.6 * (1 - u))); tick(t)
    return dict(up=up)


def s14():
    d, g, j, _ = at_door(jp=(-0.42, -2.15), jr=0.18); C = [coin(r=0.12) for _ in range(3)]; B = empty("tbr", (0.17, -0.5, -0.24), j.head); B.rotation_euler = (0, 0, 0.35); cyl("tb1", 0.028, 0.62, (0, -0.28, 0), mat("tbr", (0.2, 0.75, 0.9), 0.4), B, rot=(PI / 2, 0, 0), seg=10); [sphere("fm", (0.05, 0.04, 0.045), (x, -0.475, z), mat("foam", (0.97, 1.0, 1.0), 0.6), j.head, seg=10) for x, z in ((0.1, -0.27), (0.02, -0.3), (-0.06, -0.28))]; S = mat("snowl", (0.95, 0.97, 1.0), 0.8, emit=0.25)
    for x in (0.21, -0.21): sphere("sb", (0.17, 0.09, 0.06), (x, -0.5, 0.33), S, g.head, seg=14)
    W = precip("snow", 2.6, 0.35, 4.0, 240, 5.0); dr = at(7, 2)
    def up(t):
        k = say("G", t); e = at(7, 3) + 0.5; door_pose(g, (0.05 - 0.05 * k, 0.05 * math.sin(t * 2.2), 0), x=0.12); g.reach("R", (-0.2, -0.75, 1.75), palm=(0.2, -0.2, -1), fingers=(0.6, -0.8, -0.1), pole=(-1, 0.4, 0.2), curl=0.5 - 0.5 * ramp(t, dr - 0.1, dr + 0.1)); other_hand(g, "L"); g.face("happy" if t < e else "joy", 0.5 + t, (-0.4, -0.5), k if t < e else None)
        pose(j, armL=(0, -1.32, 0), armR=(-1.55 + 0.12 * math.sin(t * 16), 0, 0.62), head=(0, 0.05, 0)); j.face("deadpan", 0.3); bpy.context.view_layer.update(); b = j.sh["L"].matrix_world @ V3((0.27, 0, -0.78)); B.location.x = 0.17 + 0.03 * math.sin(t * 16)
        if k > 0.15 and t < e: talk_mouth(j, 0.7 * k)
        for i, c in enumerate(C): t0 = dr + 0.09 * i; c.location = fall(t, t0, b + V3((0, 0, 0.7)), b + V3((0.02 * i, 0, 0.03 + 0.03 * i)), 0.16); c.rotation_euler = (t * 13, 0, 0) if t < t0 + 0.16 else (0.05, 0.05, i); show(c, t > t0 - 0.02)
        precip_update(W, t + 2, 1.6, 0.3); cam((0.25, -5.6 + 0.2 * t, 1.85), (0.12, -0.6, 1.72), 37, 6.3, (-0.2, -1.6, 1.6))
    return dict(up=up)


# ---------------- 2. everything he has ----------------
def s15():
    e, d = outside(warm=300, key=500); lamp("AREA", (7, -3.4, 4), 420, (1.0, 0.86, 0.7), (0, -1.3, 1.8), 2.5); g = Goblin(); j = make_jun(); j.place((0.1, -0.5, 0.12), 0.35); C = [coin(r=0.1) for _ in range(3)]
    def up(t):
        g.place((-0.15, -4.75, 0), PI); g.lean(1.02, -0.4, (0.02, 0.03 * math.sin(t * 3), -0.25)); g.rest(); g.face("happy", 0.5, (-0.3, -0.35)); g.ear(0.7); a = ramp(t, 0.1, 0.4); pose(j, armL=(lerp(-0.9, -2.5, a), 0, 0.1), armR=(-1.2, 0, 0.15), head=(-0.3, 0, 0.1)); j.face("neutral", 0.5, (0.2, 0.55)); bpy.context.view_layer.update(); b = j.sh["R"].matrix_world @ V3((0, 0.27, -0.86))
        if t > 0.3: talk_mouth(j, 0.45)
        for i, c in enumerate(C): c.location = b + V3((0.07 * (i - 1), 0, 0.03 + 0.015 * i)); c.rotation_euler = (0.1, 0, i)
        cam((6.0, -4.0, 1.75), (0.0, -1.25, 1.85), 40, 6.3, (0, -0.8, 1.7))
    return dict(up=up)


def s16():
    e, d = outside(warm=160); j = make_jun(); j.place((0.1, -0.15, 0.12), -0.08); C = [coin(r=0.11) for _ in range(3)]
    def up(t):
        k = ramp(t, 0.1, 0.4); pose(j, armR=(lerp(-2.5, -1.25, k), 0, 0.3 * k), armL=(-1.35, 0, -0.35), head=(lerp(-0.3, 0.28, k), 0, 0)); j.face("neutral" if k < 0.6 else "happy", 0.5, (lerp(-0.35, 0.1, k), lerp(0.5, -0.9, k))); bpy.context.view_layer.update(); b = j.sh["L"].matrix_world @ V3((0, 0.27, -0.86))
        if k < 0.4: talk_mouth(j, 0.45)
        for i, c in enumerate(C): c.location = b + V3((0.08 * (i - 1), 0, 0.03 + 0.015 * i)); c.rotation_euler = (0.35, 0, i)
        cam((0.5, -3.0 + 0.3 * t, 1.75), (0.08, -0.15, 1.36), 42, 4, (0.1, -0.5, 1.5))
    return dict(up=up)


def s17():
    living(False, False, False, False, 200); T = mat("tbl", (0.42, 0.2, 0.09), 0.4); box("tb", (5, 2.2, 0.14), (0, -3.2, 1.0), T, bevel=0.03); e, cs = money_jar((0, -3.7, 1.07), 0.95, 0.92); j = make_jun(); j.place((0.3, -2.45, 1.2), 0.0); c = coin(r=0.11); k = at(8, 14) - 0.02; lamp("AREA", (2.5, -6.5, 3.5), 60, (1, 0.8, 0.6), (0, -3.7, 1.7), 1.5)
    def up(t):
        u = ramp(t, k + 0.05, k + 0.25); pose(j, armR=(-1.25, 0, 0.3), armL=(-0.5, 0, -0.1), head=(0.32, 0, 0)); j.face("happy" if t < k + 0.1 else "joy", 0.5, (-0.3, -0.45)); bpy.context.view_layer.update(); h = j.sh["R"].matrix_world @ V3((0, -0.1, -1.0)); c.location = fall(t, k - 0.2, h, (0.12, -3.75, 2.2), 0.2); c.rotation_euler = (t * 12, 0, 0) if t < k else (0.3, 0.1, 0); cam((-0.3, -8.0 + 0.5 * t / D, 2.45), (0.08, -3.5, 2.22), 42, 6.3, (0, -4.0, 1.9))
    return dict(up=up)


def s18():
    d, g, j, _ = at_door(); m, mu = moth((0, 0, 0)); k = at(9, 3)
    def up(t):
        door_pose(g, (0.16, 0.05 * math.sin(t * 2), 0)); sh_ = 0.06 * math.sin(t * 34) * ramp(t, k, k + 0.1) * (1 - ramp(t, k + 0.35, k + 0.45)); offer(g, p=(0.6, -0.05, 0.95 + sh_), curl=0.75 * (1 - ramp(t, 0.02, 0.2)) + 0.03); other_hand(g); g.face("neutral" if t < k + 0.3 else "sad", 0.5, (-0.1, -0.95)); g.ear(-0.5); pose(j, armR=(-1.5, 0, 0.1), head=(-0.05, 0, 0)); j.face("neutral", 0.5); p = g.palm_point("L"); u = max(0, t - 0.3); m.location = (p.x + 0.25 * math.sin(u * 7) - 0.5 * u, p.y - 0.25 * u, p.z + 0.08 + 1.1 * u); m.rotation_euler = (0.4, 0, 3 * u); mu(t); cam((0.35, -4.7, 1.95), (0.0, 0.2, 1.75), 34, 5.6, (0, 0.2, 1.6))
    return dict(up=up)


def s19():
    d, g, j, _ = at_door(jp=(-0.85, -1.5), jr=2.75); e, u = chicken((0, 0, 0), 0.95)
    def up(t):
        k = say("G", t); en = at(10, 4) + 0.35; r = 1 - ramp(t, 0, 0.25); door_pose(g, (0.05 - 0.05 * k, 0.04 * math.sin(t * 2.2), 0)); g.reach("L", (0.72, 0.0 + 0.8 * r, 0.72), palm=(0, -0.05, 1), fingers=(-0.5, -1, 0), pole=(1, 0.6, -1), curl=0.02, thumb=0); other_hand(g); g.face("happy" if t < en else "joy", 0.5 + t, (-0.2, -0.45), k if t < en else None); p = g.palm_point("L", (0, -0.12, -0.36)); e.location = p; e.rotation_euler = (0, 0, 0.12)
        w = 0.55 * math.sin(max(0, t - 0.5) * 9) * (1 - ramp(t, 1.25, 1.35)); u(t, 0, (0, 0.35 * ramp(t, en, en + 0.12), w), 0.8 * ramp(t, en - 0.02, en + 0.05) * (1 - ramp(t, en + 0.25, en + 0.35)), (0, 0)); pose(j, armR=(-0.2, 0, 0), head=(-0.18, 0, -0.1)); j.face("stare", t); cam((0.35, -4.7 + 0.5 * ramp(t, 0.2, D), 1.9), (0.02, 0.0, 1.72), 35, 5.6, (0, -0.4, 1.7))
    return dict(up=up)


def pile(n):
    """What already stands in the hall: 1 lamp, 2 left half of the couch."""
    if n >= 1: goblin_lamp((1.42, -2.35, 0), 0.78, energy=45)
    if n >= 2: half_couch(-1, (-0.55, -3.1, 0), s=0.0001)


def s20():
    d, g, j, h = at_door(hen=True, warm=130); l = goblin_lamp((0, 0, 0), 0.72, energy=90)
    def up(t): r = 1 - ramp(t, 0.0, 0.3); door_pose(g, (0.05, 0.05 * math.sin(t * 3), 0)); offer(g, p=(0.66, 0.0 + 0.7 * r, 0.72), curl=0.05); other_hand(g); g.face("happy", 0.5, (-0.25, -0.35)); l.location = g.palm_point("L", (0, -0.12, -0.34)); pose(j, armR=(-0.9 * ramp(t, 0.4, 0.8), 0, 0.1), head=(-0.18, 0, 0)); j.face("happy", 0.5); h[1](t, 0, (0, 0, -0.4 + 0.5 * math.sin(t * 6)), sit=True); cam(*CAM0[:2], CAM0[2], 5.6, (0, 0.2, 1.8)); kick(t, 0.02, 0.05)
    return dict(up=up)


def sofa_night(sg):
    d, g, j, h = at_door(hen=True, warm=170, jp=(-0.86, -1.75), jr=2.6); goblin_lamp((1.28, -2.2, 0), 0.62, energy=30); c = half_couch(sg, (0, 0, 0), s=0.82)
    if sg < 0: half_couch(1, (-1.95, -0.62, 0), s=0.8).rotation_euler = (0, 0, 0.35)
    def up(t):
        u = ramp(t, 0.02, 0.36); door_pose(g, (0.12, 0, 0), y=3.5, z=-0.3); c.location = (-0.55 * sg, lerp(2.0, 0.1, u), 0.28 + 0.03 * math.sin(t * 9)); c.rotation_euler = (0, 0.1 * sg, 0)
        for sd, x in (("L", 1), ("R", -1)): g.reach(sd, (1.0 * x - 0.02, c.location.y + 0.45, 1.15), palm=(-x, 0, 0), fingers=(0, -1, 0.2), pole=(x, 0.6, -0.4), curl=0.15)
        g.face("grin" if sg > 0 else "joy", 0.5, (-0.1, -0.5)); pose(j, armR=(0, 0, 0), head=(-0.15, 0, 0), body_rot=(-0.1 * ramp(t, 0.2, 0.4), 0, 0)); j.face("stare", t); h[1](t, 0, (0, 0, 0.6 * sg), 0.6 * ramp(t, 0.2, 0.3) * (1 - ramp(t, 0.6, 0.8)), sit=True); cam(*CAM0[:2], CAM0[2], 5.6, (0, 0.2, 1.8)); kick(t, 0.34, 0.09)
    return dict(up=up)


def s21(): return sofa_night(1)
def s22(): return sofa_night(-1)


def s23():
    d, g, j, h = at_door(hen=True, warm=200, jp=(-0.72, -1.95), jr=2.75, cave_lit=False); goblin_lamp((1.28, -2.2, 0), 0.62, energy=30); half_couch(1, (-1.95, -0.62, 0), s=0.8).rotation_euler = (0, 0, 0.35); q = empty("cdq", (-1.2, 0.5, 0)); cave_door(q, w=2.5, h=4.1); k = at(11, 13) - 0.1
    def up(t):
        u = ramp(t, k - 0.05, k + 0.22); d.rotation_euler = (0, 0, 1.75 * u); door_pose(g, (0.1, 0, 0), y=4.2); f = ramp(t, k + 0.35, k + 0.55)
        for sd, x in (("L", 1), ("R", -1)): g.reach(sd, (0.98 * x, 0.95, 1.75 + 0.35 * x), palm=(-0.2 * x, 1, 0), fingers=(-x, -0.2, 0.1), pole=(x, 0.6, -0.4), curl=lerp(0.0, 0.35, f))
        g.face("happy", 0.5); pose(j, armR=(-1.3 * (1 - ramp(t, k, k + 0.2)), 0, 0), head=(-0.3 * u, 0, 0), body_rot=(-0.08 * u, 0, 0)); j.face("stare", t); h[1](t, 0, (0, 0, -0.3), 0, sit=True); cam(*CAM0[:2], CAM0[2], 5.6, (0, 0.2, 1.8)); kick(t, k + 0.24, 0.05)
    return dict(up=up)


def s24():
    e, d = outside(warm=220); j = make_jun(); j.place((0.0, -0.35, 0.12), 0.12); h = chicken((0, 0, 0.5), 0.95, j.head); q = empty("cdq", (0.62, -1.15, 0.0)); cave_door(q, w=2.5, h=4.1); q.rotation_euler = (0, 0, -0.62)
    def up(t):
        k = say("N", t); pose(j, armL=(-1.35, 0, -0.2), head=(-0.42, 0.1, -0.12)); j.face("neutral", 0.5, (-0.15, 0.75))
        for b in j.brows: b.location.z += 0.05
        talk_mouth(j, k); h[1](t, 0, (-0.35, 0.25, -0.3), sit=True); cam((-1.0, -4.9 + 0.2 * t, 1.85), (0.3, -0.3, 1.66), 40, 5, (0, -0.6, 1.5))
    return dict(up=up)


def s25():
    yard(cave_lit=False, dark_cave=True, moon=None); g = Goblin(); q = empty("cdq", (0.55, -0.55, 0)); cave_door(q, w=2.5, h=4.1); q.rotation_euler = (0, 0, 0.15); bead = sphere("swt", (0.055, 0.05, 0.085), (0, 0, 0), TEAR, g.head, seg=14); k0 = at(13, 0)
    def up(t):
        k = say("G", t); a = ramp(t, 0.1, 0.35); g.place((-0.55, 0.6, 0), 0.0); g.lean(0.12, 0, (0.2 - 0.05 * a, 0.08 * a, -0.4 * a)); g.rest(); g.reach("L", (1.15, 0.0, 3.75), palm=(0, 1, 0), fingers=(0.2, -0.2, -1), pole=(1, 0.5, 0.2), curl=0.4); g.face("neutral" if t < k0 + 0.6 else "sad", 0.62, (0.9 * a, 0.25 * a), k); g.ear(-0.9 * ramp(t, 0.0, 0.5)); bead.location = (-0.42, -0.44, 0.3 - 0.3 * ramp(t, 0.5, 1.6)); cam((-0.65, -6.6 + 0.35 * t, 2.7), (-0.4, 0, 3.9), 38, 8, (-0.4, -0.7, 4.3))
    return dict(up=up)


def back_of_couch(lamp_=True, hen=True):
    c = couch((0, -2.55, 0), PI); goblin_lamp((1.62, -2.3, 0), 0.72, energy=40) if lamp_ else None; j = make_jun(); h = chicken((1.0, -3.0, 1.6), 0.55); h[0].rotation_euler = (0, 0, PI); return j, h


def s26():
    d, L = hall(cave_lit=False, door=1.5, warm=230); j, h = back_of_couch(); m = make_nurse()
    def up(t):
        m.place((0.22, -0.35 + 0.4 * ramp(t, 0.9, D), 0), 0.02); m.idle(t, 1.0, head=(0.12, 0.06, 0), arms=((0, 0, 0.05), (-2.6, 0, -0.2 + 0.25 * math.sin(t * 11)))); m.face("happy", t); on_couch(j, -0.8, -2.4, t, 0.86, rz=PI, armL=(-2.7 + 0.25 * math.sin(t * 11), 0, -0.1), head=(-0.05, 0, -0.2)); h[1](t, 0, (0, 0, 0.3 * math.sin(t * 3)), sit=False); cam((0.15, -7.4, 2.75), (0.02, 0.0, 1.85), 37, 6.3, (0, -0.3, 2.2))
    return dict(up=up)


def s27():
    living(True, True, True, False, 280); j = make_jun(); h = chicken((0, 0, 0.5), 0.95, j.head); m = make_nurse(); w = at(14, 9)
    def up(t):
        k = ramp(t, w + 0.05, w + 0.22); on_couch(j, -0.95, 0.15, t, 0.86, armL=(-0.4, 0, -0.05), armR=(-0.4, 0, 0.05), head=(0, 0, 0.1)); j.face("grin", 0.5); m.place((0.62, 1.15, 0), 0.1); m.idle(t, 0.6, head=(0.18 * (1 - k), 0.1 * (1 - k), -0.55 * (1 - k))); m.face("deadpan", 0.3, (-0.5 * (1 - k), -0.2 * (1 - k))); h[1](t, 0, (0, 0.0, lerp(0.55, 0.0, k)), 0, (0, 0), sit=True); cam((0.1, -6.3 + 0.2 * t, 2.3), (0.05, 0.6, 1.85), 38, 6.3, (0, 0.4, 2.1))
    return dict(up=up)


def s28():
    d, g, j, h = at_door(hen=True, cave_lit=False, jp=(-0.86, -1.7)); c = club(s=1.15)
    def up(t):
        r = 1 - ramp(t, 0, 0.35); door_pose(g, (0.16, 0, 0)); g.reach("L", (0.72, 0.1 + 0.6 * r, 0.85), palm=(0, -0.05, 1), fingers=(-0.6, -1, 0), pole=(1, 0.6, -1), curl=0.35); g.reach("R", (-0.55, 0.45 + 0.6 * r, 0.95), palm=(0, -0.05, 1), fingers=(0.6, -1, 0), pole=(-1, 0.6, -1), curl=0.35); c.location = (0.55, -0.55 + 0.6 * r, 1.14); c.rotation_euler = (0.1, -1.35, -0.32); g.face("sad", 0.5, (-0.1, -0.9)); g.ear(-0.6); pose(j, armR=(-0.8 * ramp(t, 0.5, 0.8), 0, 0.1), head=(-0.1, 0, 0)); j.face("shock", 0.5); h[1](t, 0, (0, 0, -0.35), sit=True); cam(*CAM0[:2], CAM0[2], 5.6, (0, 0.2, 1.6))
    return dict(up=up)


def s29():
    e, d = outside(warm=320, key=500); lamp("AREA", (6, -1.2, 4.4), 420, (1.0, 0.86, 0.7), (0, -2.6, 1.8), 2.5); g = Goblin(); j = make_jun(); c = club(s=1.25); k = at(15, 11) + 0.12
    def up(t):  # he holds on to it one second too long
        tug = 0.09 * math.sin(max(0, t - 0.25) * 11) * (t < k); r = ramp(t, k, k + 0.16); g.place((-0.35, -5.95, 0), PI); g.lean(0.86, -0.36, (0.16, 0, -0.62)); g.face("sad", 0.5 + t, (0.0, -0.9)); g.ear(-0.8); g.rest(); y0 = -1.65 + tug + 0.3 * r; c.location = (0.0, y0, 1.14); c.rotation_euler = (1.5, 0, 0)
        g.reach("L", (-0.62, -3.6 + tug * (1 - r), 1.06), palm=(0.35, 0.1, 1), fingers=(1, 0.2, 0), pole=(-0.7, 0.5, -1), curl=lerp(0.6, 0.0, r)); g.reach("R", (0.72, -4.2, 0.75), palm=(-0.6, -1, 0.1), fingers=(0, 0.1, -1), pole=(0.8, 0.5, -0.6), curl=0.3)
        j.place((0.0, -0.97 + 0.24 * r, 0.12), 0); pose(j, armL=(-1.4, 0, -0.32), armR=(-1.4, 0, 0.32), head=(-0.1, 0, 0.5), body_rot=(-0.16 - 1.2 * tug - 0.25 * r, 0, 0)); j.face("neutral" if t < k else "shock", 0.5, (0, 0.3)); cam((6.1, -1.25, 1.9), (-0.1, -2.2, 1.75), 27.5, 8, (0, -2.6, 1.8))
    return dict(up=up)


def s30():
    yard(cave_lit=False, dark_cave=True, key=420, moon=(6.0, 40, 16)); g = Goblin(); j = make_jun(); j.place((-0.62, -4.5, 0), PI); c = club(loc=(0.05, -4.45, 0.42), s=1.0)
    def up(t): g.place((0.3, 6.5 + 1.9 * t, 0), PI + 0.03); g.walk(t, 0.75, (0.42, 0, 0), a=0.28); g.ear(-1); pose(j, armR=(-0.75, 0, 0.25), head=(-0.05, 0, 0)); j.face("neutral", 0.5); cam((0.55, -9.4, 2.15), (0.1, 0, 2.3), 42, 8, (0.3, 2, 2.5))
    return dict(up=up)


# ---------------- 3. nine o'clock ----------------
def s31():
    j, tick, e = clock_shot("8:59", "9:00", at(16, 3)); h = chicken((0.45, 0.15, 0.62), 0.6)
    def up(t): on_couch(j, -0.65, 0.15, t, 0.86, armR=(-1.45, 0, -0.1), armL=(-0.4, 0, -0.05), head=(-0.06, 0, 0)); j.face("happy", 0.5); h[1](t, 0, (0, 0, 0.2 * math.sin(t * 3))); tick(t)
    return dict(up=up)


def s32():
    d, L = hall(cave_lit=False, door=0.0, warm=170); j, h = back_of_couch()
    def up(t): on_couch(j, -0.6, -2.4, t, 0.86, rz=PI, head=(0, 0.14 * ramp(t, 0.35, 0.8), 0)); h[1](t, 0, (0, 0.2 * ramp(t, 0.45, 0.85), 0.0)); cam((0.12, -7.3 + 0.35 * t, 2.6), (0.0, 0.0, 1.85), 37, 8, (0, -1.0, 2.0))
    return dict(up=up)


def s33():
    j, tick, e = clock_shot("10:00", "10:00"); h = chicken((0.45, 0.15, 0.62), 0.6)
    def up(t): on_couch(j, -0.6, 0.15, t, 0.86, armR=(-0.4, 0, 0.05), head=(0.12, -0.22, 0)); j.face("sad", 0.5, (0, -0.2)); h[1](t, 0, (0.5 + 0.1 * math.sin(t * 2), 0, 0), shut_=True); tick(t)
    return dict(up=up)


def s34():
    j, tick, e = clock_shot("11:00", "11:00"); h = chicken((-1.15, 0.15, 0.62), 0.6)
    def up(t): k = ramp(t, 0.15, 0.7); j.place((1.15, 1.02, 0), PI - 0.75 * (1 - k)); pose(j, armR=(-1.35 * k, 0, 0.1), head=(-0.32 * k, 0, 0)); j.face("sad", 0.5); h[1](t, 0, (0, 0, -0.9)); tick(t); cam((0.75, -8.0, 2.55), (0.72, 0, 1.82), 40, 4.5, (0.9, 0.6, 1.5))
    return dict(up=up)


def s35():
    living(True, False, True, True, 150); j = make_jun(scarf_=True); l = goblin_lamp((0.35, -1.5, 0.0), 0.56, energy=80); h = chicken((-1.05, -1.3, 0), 0.6); h[0].rotation_euler = (0, 0, 0.5)
    def up(t):
        k = ramp(t, 0.1, 0.5); j.place((0.35, -0.9, 0), 0.0); b = 0.5 * (1 - k); l.location = (0.35, -1.36 + 0.06 * k, lerp(0.0, 0.62, k)); pose(j, armL=(-0.95 + 0.35 * (1 - k), 0, -0.38), armR=(-0.95 + 0.35 * (1 - k), 0, 0.38), body_rot=(b, 0, 0), head=(-b * 0.5, 0, 0)); j.face("neutral", 0.5, (0, -0.4 + 0.5 * k))
        for q, s_ in zip(j.brows, (1, -1)): q.rotation_euler = (0, -0.22 * s_, 0)
        h[1](t, 0, (-0.2, 0, 0.3)); cam((-0.4, -6.0 + 0.4 * t, 1.75), (0.1, -0.9, 1.42), 42, 5, (0.35, -1.2, 1.5))
    return dict(up=up)


def slope(x): return 0.42 * x + 0.35 * noise.noise(V3((x * 0.35, 2.2, 0))) + 0.12 * noise.noise(V3((x * 1.1, 7.0, 0)))


def crest(cam_=((0, -26, 3.2), (0, 0, 2.6), 50)):
    """Black mountain edge in front of an enormous moon."""
    BG.inputs[0].default_value = (0.03, 0.05, 0.16, 1); BG.inputs[1].default_value = 1.0; disc(7.6, (0.4, 30, 6.4), (1.0, 0.92, 0.7), 1.5, seg=96); [disc(7.6 * q, (0.4, 31 + i, 6.4), c, 0.9) for i, (q, c) in enumerate(((1.13, (0.13, 0.16, 0.34)), (1.32, (0.08, 0.11, 0.26)), (1.6, (0.05, 0.075, 0.2))))]; stars(70, y=(44, 58), x=26, z=(6, 44), seed=8); vs, fs = [], []; n = 90
    for i in range(n + 1): x = -14 + 28 * i / n; vs += [(x, -2, -14), (x, -2, slope(x) - 0.25), (x, 0.0, slope(x)), (x, 2, slope(x) - 0.3)]
    for i in range(n): a = 4 * i; fs += [(a, a + 4, a + 5, a + 1), (a + 1, a + 5, a + 6, a + 2), (a + 2, a + 6, a + 7, a + 3)]
    me = bpy.data.meshes.new("crest"); me.from_pydata(vs, [], fs); me.materials.append(mat("crest", (0.02, 0.028, 0.06), 1)); link(bpy.data.objects.new("crest", me)); [pine((x, 0.9, slope(x) - 0.4), s, False) for x, s in ((-4.6, 0.9), (-5.9, 1.3), (5.4, 1.1))]; ridge(-2.5, 2.4, 24, (0.045, 0.06, 0.15), 3)


def s36():
    crest(); j = make_jun(0.62, True); l = carry(j, 0.95, 90); e, u = chicken((0, 0, 0), 0.6)
    def up(t):
        x = lerp(-1.35, 0.35, t / D); j.place((x, 0.2, slope(x)), PI / 2 - 0.25); carry_arms(j, t, (-0.12, 0, 0), 1.0, 1.0); j.body.rotation_euler = (0.14, 0, 0); j.face("neutral", 0.5); e.location = (x - 1.25, 0.2, slope(x - 1.25)); e.rotation_euler = (0, 0, PI / 2 - 0.2); u(t, 1.4); cam((0.0, -13.5 + 0.8 * t, 1.7), (0.0, 0, 2.05), 44, 11, (0, 0, 1.6))
    return dict(up=up)


def s37():
    b = cave_out(300, warm=0); H = hinges(-1.35, -0.38); j = make_jun(0.62, True); l = carry(j, 0.95, 110); e, u = chicken((0, 0, 0), 0.6)
    def up(t):
        k = min(1, t / 0.9); y = lerp(-3.9, -2.9, k); j.place((0.35, y, 0), PI + 0.12); carry_arms(j, t, (-0.3, 0, 0), 1 - ramp(t, 0.75, 0.95)); j.face("shock", 0.5); e.location = (-0.75, y - 0.7, 0); e.rotation_euler = (0, 0, PI - 0.2); u(t, 1.2 if t < 0.85 else 0, (-0.3, 0, 0)); H[1].rotation_euler = (0, 0.35 + 0.14 * math.sin(t * 5), 0.1); cave_out.cat(t, (0, 0, 0.35)); cam((0.25, -10.2, 2.7), (0.0, 0, 2.45), 40, 8, (0, -1, 2.4))
    return dict(up=up)


def bare(kind):
    """Marks where his things used to stand, in the light of the boy's lamp."""
    BG.inputs[0].default_value = (0.03, 0.045, 0.12, 1); BG.inputs[1].default_value = 0.55; F = mat("bfl", (0.27, 0.23, 0.27), 0.95); box("cfl", (20, 20, 0.2), (0, 0, -0.1), F); arch = rock((9, 1.6, 6), (0, 6.0, 1.5), 4, sub=4, k=0.3); r = random.Random(7); PL = mat("pale", (0.72, 0.63, 0.62), 0.95); l = lamp("POINT", (0, 0, 2), 330, (1.0, 0.64, 0.3), size=0.35)
    if kind == "lamp":
        rock((1.25, 1.0, 0.8), (0, 1.4, 0.3), 9, sub=4, k=0.1); cyl("slab", 1.15, 0.2, (0, 1.4, 1.22), mat("slab", (0.33, 0.29, 0.33), 0.9), seg=9); cyl("ringm", 0.5, 0.02, (0, 1.4, 1.325), mat("ringm", (0.8, 0.72, 0.7), 0.9), seg=40); cyl("ringc", 0.4, 0.024, (0, 1.4, 1.327), mat("slab2", (0.62, 0.55, 0.55), 0.9), seg=40); nail = cyl("nail", 0.05, 0.4, (0.95, 4.6, 3.0), IRON, rot=(PI / 2 - 0.3, 0, 0), seg=10)
    else:
        box("mark", (3.1, 1.25, 0.012), (0, 1.5, 0.007), PL, bevel=0.004); [cyl("dent", 0.11, 0.014, (x, y, 0.012), mat("dent", (0.1, 0.08, 0.1), 0.9), seg=16) for x in (-1.2, -0.2, 0.2, 1.2) for y in (1.05, 1.92)]; [sphere("stf", (0.09, 0.08, 0.07), (r.uniform(-0.4, 0.4), r.uniform(0.9, 2.0), 0.05), mat("stuff", (0.98, 0.95, 0.88), 0.95), seg=10) for _ in range(6)]; ft = sphere("fea", (0.05, 0.16, 0.012), (0.95, 0.75, 0.03), mat("henw", (1.0, 0.97, 0.92), 0.8), seg=10); ft.rotation_euler = (0, 0, 0.7)
    lamp("AREA", (-4, -4, 7), 90, (0.5, 0.62, 1.0), (0, 1.4, 0), 3); return l


def s38():
    l = bare("lamp")
    def up(t): l.location = (lerp(-1.7, -1.0, t / D), -0.6, 2.7); cam((0.1, -2.1, 3.9), (0, 1.4, 1.2), 42, 5.6)
    return dict(up=up)


def s39():
    l = bare("couch"); j = make_jun(0.62, True); lm = carry(j, 0.95, 60)
    def up(t): x = lerp(-1.75, -1.25, t / D); l.location = (x + 0.75, -0.2, 1.9); j.place((x, -0.25, 0), PI - 0.6); carry_arms(j, t, (0.28, 0, 0), 0.6); j.face("sad", 0.5); cam((0.35, -6.4, 4.4), (-0.12, 1.0, 0.65), 40, 8)
    return dict(up=up)


def s40():
    b = cave_out(240, cat_=False); hinges(-1.35, -0.38); j = make_jun(0.62, True); l = carry(j, 0.95, 85); k = at(21, 2)
    def up(t): u = ramp(t, 0.1, 0.75); x = lerp(-0.1, 0.95, u); j.place((x, -1.75, 0), lerp(PI - 0.2, PI - 1.0, u)); carry_arms(j, t, (-0.02, 0, 0), 1 - ramp(t, 0.6, 0.75)); j.face("neutral", 0.5); b[1](0, 0.12 * math.sin(t * 4), 1.0 + 0.3 * math.sin(t * 3)); cam((0.55, -6.4 + 0.9 * ramp(t, 0.2, D), 1.75), (1.5, -0.6, 1.42), 44, 5.6, (2.05, -0.7, 1.2))
    return dict(up=up)


def bell_close(key=60):
    BG.inputs[0].default_value = (0.03, 0.05, 0.14, 1); BG.inputs[1].default_value = 0.6; arch_wall(w=0.01, h=0.01, W=9, H=7, bump=0.25, seed=5, rim=False); b = doorbell((0, -0.5, 2.0), 1.0); lamp("AREA", (-1.6, -3.2, 2.2), key, (1.0, 0.66, 0.34), (0, -0.4, 2.0), 0.7); lamp("AREA", (2.5, -3.0, 5.0), 60, (0.5, 0.65, 1.0), (0, 0, 2.0), 1.5); return b


def s41():
    e, u = bell_close(); k = at(22, 4)
    def up(t): a = ramp(t, k - 0.35, k + 0.12); w = math.exp(-2.2 * max(0, t - k)) if t > k else 1; u(0, 0.2 * math.sin(t * 5.2) * w * 0.7, lerp(2.7, 0, a) + 0.28 * math.sin((t - k) * 6.5) * math.exp(-2.4 * max(0, t - k)) * (t > k)); z = ramp(t, 0.1, D); cam((lerp(-0.25, 0.12, z), lerp(-4.6, -3.0, z), lerp(2.05, 2.0, z)), (lerp(0.1, 0.22, z), -0.5, lerp(1.98, 2.0, z)), 48, 5.6, (0.25, -0.7, 2.0))
    return dict(up=up)


def s42():
    BG.inputs[0].default_value = (0.03, 0.05, 0.14, 1); BG.inputs[1].default_value = 0.7; ridge(2.0, 2.5, 26, (0.03, 0.045, 0.11), 4); stars(50, y=(30, 40), x=14, z=(0, 22), seed=3); j = make_jun(0.62, True); j.place((0, 0, 0), 0.22); l = carry(j, 0.95, 0); lamp("AREA", (0.0, -1.7, 0.8), 34, (1.0, 0.62, 0.28), (0, 0, 1.5), 0.5); lamp("AREA", (-3, 2.5, 4), 160, (0.5, 0.65, 1.0), (0, 0, 1.4), 1.5); k = at(23, 1)
    def up(t):
        a = ramp(t, k, k + 0.35); carry_arms(j, t, (0.02 + 0.1 * a, 0.1 * a, 0)); j.face("neutral" if a < 0.4 else "sad", 0.5, (0.35, lerp(0.05, -0.25, a)))
        if a >= 0.4 and t > k + 0.75: j.tears[0].hide_render = False; j.tears[0].location.z = -0.05 - 0.28 * ramp(t, k + 0.75, k + 1.3)
        cam((0.35, -3.15 + 0.4 * t / D, 1.62), (0.0, 0, 1.5), 50, 4, (0, -0.3, 1.5))
    return dict(up=up)


def s43():
    e, u = bell_close(); j = make_jun(0.62, True); k = at(24, 2) + 0.04; R = mat("bellr", (1.0, 0.6, 0.12), 0.4, emit=2.5); l = lamp("POINT", (0, -1.0, 1.9), 0, (1.0, 0.7, 0.3), size=0.2); P = [V3((-1.1, -1.5, 0.75))]
    def press(a, b): pose(j, armR=(lerp(-0.7, -1.5, a) + 0.25 * b, 0, lerp(-0.1, 0.1, a)), head=(-0.05, 0, 0.12))
    j.place(P[0], PI - 0.8); press(1, 0); bpy.context.view_layer.update(); P[0] = P[0] + V3((-0.02, -0.66, 1.87)) - j.sh["R"].matrix_world @ V3((0, 0, -1.0))
    def up(t):
        a = ramp(t, 0.02, k); b = ramp(t, k + 0.16, k + 0.4); q = (1 - a) + 0.45 * b; j.place(P[0] + V3((-0.3 * q, -0.26 * q, 0)), PI - 0.8); press(a, b); j.face("neutral" if t < k + 0.2 else "shock", 0.5, (0.3, 0)); p = ramp(t, k - 0.04, k) * (1 - b); u(p, 0.15 * math.sin(t * 5), 0.12 * math.sin(t * 6)); l.data.energy = 26 * max(0, math.sin((t - k) * 9)) * (t > k); cam((0.95, -4.5, 2.2), (-0.32, -0.7, 1.95), 44, 5.6, (-0.1, -0.7, 1.9))
    return dict(up=up)


# ---------------- 4. for me? ----------------
def alone(g, t, a=0.35, look=(0.35, 0, 0), y=0.6, rz=PI): g.place((0.0, y, -0.78), rz); g.lean(a, 0.0, look, (-1.5, -1.5))


def s44():
    cave_in(False, 420, 330, col=(0.5, 0.62, 1.0)); g = Goblin(); j = make_jun(0.62, True); l = carry(j, 0.95, 150); j.place((0.55, 6.3, 0), 0.05); carry_arms(j); j.face("neutral", 0.5); lamp("AREA", (0.6, 5.2, 2.0), 420, (1.0, 0.62, 0.3), (-1.5, 0, 2.6), 0.8); k = 0.3
    def up(t):
        e = ramp(t, k, k + 0.12); h = ramp(t, k + 0.55, D - 0.1); g.place((-1.35, 0.4, -0.78), 0.3); g.lean(0.42 - 0.2 * e, 0, (lerp(0.42, 0.0, e), 0, 1.0 * h), (-1.5, -1.5)); [g.reach(sd, (-1.1 + 0.75 * x, -1.0, 1.15), palm=(-x, 0.4, 0), fingers=(-x, -0.5, -0.3), pole=(x, 0.6, -0.6), curl=0.35) for sd, x in (("L", 1), ("R", -1))]
        if e < 0.5: g.face("sad", 0.5, (0, -0.9))
        else: g.face("shock", 0.5, (0.9 * ramp(t, k + 0.35, k + 0.6), 0.1))
        g.ear(lerp(-1.0, 1.1, e)); cam((0.75, -6.6, 2.35), (-0.25, 1.0, 2.35), 36, 6.3, (-1.2, -0.4, 2.6))
    return dict(up=up)


def s45():
    cave_in(False, 0, 40, hole=False, col=(0.5, 0.62, 1.0)); g = Goblin(); lamp("AREA", (0.6, -4.2, 1.0), 190, (1.0, 0.62, 0.3), (0, 0, 2.6), 0.9); lamp("AREA", (-3.5, 3.0, 5), 160, (0.5, 0.65, 1.0), (0, 0, 2.5), 1.5); k = at(25, 3)
    def up(t):
        m = say("G", t); a = ramp(t, k - 0.35, k); g.place((0, 0.4, -0.78), 0.0); g.lean(0.22 + 0.05 * t, 0, (-0.12 + 0.06 * a, 0.12 * math.sin(t * 1.6), 0), (-1.5, -1.5)); g.reach("L", (0.8, -1.0, 0.95), palm=(-0.5, 0.3, 0.6), fingers=(-0.6, -0.8, 0), pole=(1, 0.6, -0.6), curl=0.4); g.reach("R", vlerp((-0.8, -1.0, 0.95), (-0.62, -1.02, 1.72), a), palm=(0.1, 1, 0), fingers=(1, 0, 0.12), pole=(-1, 0.4, -0.6), curl=0.12)
        g.face("shock", 0.5, (0.05, -0.45), m); g.ear(1.0); cam((0.15, -5.6 + 0.5 * t / D, 1.95), (0.0, 0, 2.72), 42, 4.5, (0, -0.8, 2.8))
    return dict(up=up)


def s46():
    cave_in(False, 120, 60, hole=False, col=(0.5, 0.62, 1.0)); g = Goblin(); j = make_jun(0.62, True); l = carry(j, 0.95, 90); lamp("AREA", (0.3, -3.6, 1.6), 130, (1.0, 0.62, 0.3), (0, 0, 2.3), 0.9); lamp("AREA", (-3.5, 3.0, 5), 170, (0.5, 0.65, 1.0), (0, 0, 2.5), 1.5); k = at(26, 5)
    def up(t):
        m = say("G", t); a = ramp(t, k - 0.35, k + 0.1); g.place((0.1, 0.8, -0.78), 0.0); g.lean(0.3 + 0.1 * a, 0, (0.12 + 0.14 * ramp(t, k + 0.4, D), 0.1 * a, 0), (-1.5, -1.5)); g.face("sad", 0.5 + t * 0.2, (-0.3, -0.75), m); g.ear(lerp(0.4, -1.0, ramp(t, 0.1, 0.7)))
        for sd, x in (("L", 1), ("R", -1)): g.reach(sd, vlerp((0.1 + 0.55 * x, -1.0, 1.0), (0.1 + 0.95 * x, -1.15, 1.2), a), palm=(-0.15 * x, -0.35, 1), fingers=(-0.15 * x, -1, 0.1), pole=(x, 0.6, -0.8), curl=lerp(0.6, 0.02, a))
        j.place((-0.85, -2.75, 0), PI - 0.28); carry_arms(j, t, (-0.25, 0, 0)); j.face("sad", 0.5); cam((0.55, -7.4, 2.1), (0.0, 0, 2.05), 40, 5.6, (0, -0.6, 2.4))
    return dict(up=up)


def s47():
    cave_in(False, 260, 40, col=(0.5, 0.62, 1.0)); j = make_jun(0.62, True); l = carry(j, 0.95, 0); lamp("AREA", (0.05, 1.0, 0.75), 40, (1.0, 0.62, 0.28), (0, 3.0, 1.5), 0.5); lamp("AREA", (-2.2, 0.0, 3.4), 60, (1.0, 0.75, 0.5), (0, 3, 1.3), 1.0)
    def up(t):
        k = say("N", t); j.place((0, 3.0, 0), 0.1); carry_arms(j, t, (-0.2 + 0.03 * math.sin(t * 5), 0.06, 0)); j.face("sad", 0.5, (0.05, 0.55), None) if False else j.face("sad", 0.5, (0.05, 0.55)); talk_mouth(j, k); j.tears[1].hide_render = t < 1.2; j.tears[1].location.z = -0.05 - 0.3 * ramp(t, 1.2, 1.9); cam((0.45, -0.75 + 0.3 * t / D, 2.3), (0.0, 3.0, 1.36), 44, 4.5, (0, 2.7, 1.5))
    return dict(up=up)


def s48():
    r = s45_like(); g = r
    def up(t):
        m = say("G", t); k = at(28, 0); g.place((0, 0.4, -0.78), 0.12); g.lean(0.34, 0, (0.1 + 0.16 * ramp(t, 0.0, 0.5) - 0.12 * ramp(t, k + 0.45, k + 0.9), -0.06, 0.12), (-1.5, -1.5)); [g.reach(sd, (0.62 * x, -1.15, 0.85), palm=(-x, 0.3, 0.2), fingers=(-x, -0.4, -0.1), pole=(x, 0.6, -0.6), curl=0.35) for sd, x in (("L", 1), ("R", -1))]; a = ramp(t, k + 0.5, k + 0.8); g.face("sad" if a < 0.5 else "happy", 0.5, (-0.25, lerp(-0.95, -0.35, a)), m)
        for b, s_ in zip(g.c.brows, (1, -1)): b.rotation_euler = (0, 0.36 * s_, 0)
        g.ear(-0.75); g.c.tears[0].hide_render = t < k + 0.7; g.c.tears[0].location.z = -0.05 - 0.25 * ramp(t, k + 0.7, D); cam((0.35, -5.2 + 0.35 * t / D, 2.0), (0.0, 0, 2.68), 46, 4.5, (0, -0.8, 2.7))
    return dict(up=up)


def s45_like():
    cave_in(False, 0, 40, hole=False, col=(0.5, 0.62, 1.0)); g = Goblin(); lamp("AREA", (0.6, -4.2, 1.0), 170, (1.0, 0.62, 0.3), (0, 0, 2.6), 0.9); lamp("AREA", (-3.5, 3.0, 5), 170, (0.5, 0.65, 1.0), (0, 0, 2.5), 1.5); return g


def together():
    cave_in(False, 330, 70, col=(0.5, 0.62, 1.0)); g = Goblin(); j = make_jun(0.62, True); l = goblin_lamp((0.55, -0.35, 0), 0.6, energy=190); lamp("AREA", (1.8, -5.5, 3.0), 110, (1.0, 0.72, 0.45), (0, 0.6, 1.6), 1.6); return g, j, l


def s49():
    g, j, l = together(); g.place((-1.15, 1.6, -0.78), 0.95); j.place((1.35, 0.3, 0), -1.05)
    def up(t): g.lean(0.4, 0, (0.22, 0, 0.1), (-1.5, -1.5)); g.rest(); g.face("sad", 0.5, (0.1, -0.7)); g.ear(-0.7); pose(j, head=(-0.3, 0, 0)); j.face("sad", 0.5, (0, 0.5)); cam((0.45, -9.2 + 0.3 * t, 2.5), (0.05, 1.4, 2.35), 40, 8, (0, 0.8, 1.8))
    return dict(up=up)


def s50():
    g, j, l = together(); e, u = chicken((0, 0, 0), 0.6); a0 = at(29, 7); l.location = (1.75, 0.35, 0)
    def up(t):
        k = ramp(t, 0.15, 1.05); hug = ramp(t, 0.95, 1.35); s = ramp(t, a0 + 0.1, a0 + 0.75); g.place((-0.35, 1.7, -0.78), 0.45); g.lean(0.32 + 0.1 * s, 0, (0.24 + 0.1 * s, -0.12 * s, 0.05), (-1.5, -1.5)); p = vlerp((1.7, -0.6, 0), (0.55, 0.12, 0), k); j.place(p, lerp(-1.3, -2.25, k)); s_ = math.sin(t * 10) * (1 - k) * ramp(t, 0.1, 0.3); j.pose(armL=(-1.5 * hug, 0, -0.1), armR=(-1.5 * hug, 0, 0.1), legL=(-0.5 * s_, 0, 0), legR=(0.5 * s_, 0, 0), head=(0.12 * hug, 0.3 * hug, 0), body_rot=(0.1 * hug, 0, 0)); j.face("sad" if hug < 0.5 else "joy", 0.5)
        g.rest(); g.reach("L", vlerp((1.45, 0.25, 0.75), (1.25, -0.42, 1.12), s), palm=vlerp((-0.2, 0, 1), (-0.7, 0.75, 0.1), s), fingers=vlerp((0.3, -1, 0), (-0.75, -0.55, 0.05), s), pole=(1, 0.3, -0.7), curl=0.12); g.reach("R", (-1.55, -0.1, 0.55), palm=(0, 0, -1), fingers=(0.3, -1, 0), pole=(-1, 0.6, -0.4), curl=0.2); g.face("shock" if 0.95 < t < a0 else ("sad" if t < a0 else "joy"), 0.5 + 0.35 * t, (0.35, -0.8)); g.ear(lerp(-0.7, 0.6, ramp(t, 1.0, 1.3)))
        x = lerp(2.6, 1.35, ramp(t, 1.4, 2.9)); e.location = (x, -0.95, 0); e.rotation_euler = (0, 0, -1.35); u(t, 1.0 if 1.4 < t < 2.9 else 0, (0, 0, 0)); z = ramp(t, 0, D); cam((lerp(1.0, 0.75, z), lerp(-8.4, -6.2, z), lerp(2.3, 2.2, z)), (0.02, 1.2, lerp(2.15, 2.05, z)), 40, 5.6, (0.1, 0.4, 2.0))
    return dict(up=up)


# ---------------- 5. a reason ----------------
def s51():
    crest(); lamp("AREA", (-6, -14, 7), 900, (0.6, 0.68, 1.0), (0, 0, 2.5), 5); g = Goblin(1.5); j = make_jun(0.62, True); l = carry(j, 0.95, 90); b = g.c.body; q = empty("cdq", (-0.75, 0.75, 0.95), b); cave_door(q, w=1.5, h=2.4, bits=False); half_couch(1, (0.15, 0.1, 2.2), g.sh["L"], 0.001); c = couch((0, 0, 0), 0); c.parent = b; c.location = (0, 0.55, 3.2); c.scale = (0.62,) * 3; c.rotation_euler = (0.12, 0.1, 0); k = club(s=0.9)
    def up(t):
        x = lerp(-0.1, 1.15, t / D); g.place((x - 1.5, 0.2, slope(x - 1.5) - 0.05), PI / 2 - 0.35); g.walk(t, 1.1, (0.1, 0, 0), a=0.22); g.face("joy", 0.5); g.ear(0.6); j.place((x + 0.75, 0.2, slope(x + 0.75)), PI / 2 - 0.3); carry_arms(j, t, (-0.1, 0, 0), 1.0); j.face("joy", 0.5); g.reach("R", (x - 1.0, -0.75, slope(x - 1) + 1.75), palm=(0, 1, 0), fingers=(1, 0, -0.2), pole=(0, 1, -0.8), curl=0.75); k.location = (x - 0.6, -0.95, slope(x - 1) + 1.75); k.rotation_euler = (0, 0.75, 0); cam((0.0, -15.5, 2.0), (0.0, 0, 2.75), 40, 11, (0, 0, 2))
    return dict(up=up)


def s52():
    BG.inputs[0].default_value = (0.03, 0.05, 0.16, 1); BG.inputs[1].default_value = 1.0; disc(4.6, (-3.2, 40, 9.5), (1.0, 0.92, 0.7), 1.6, seg=80); disc(6.2, (-3.2, 41, 9.5), (0.09, 0.12, 0.28), 0.9, seg=80); stars(50, y=(44, 58), x=20, z=(4, 34), seed=8); box("grd", (60, 40, 0.2), (0, 10, -0.1), mat("mgrass", (0.09, 0.14, 0.12), 0.95)); box("way", (40, 2.2, 0.04), (0, 0, 0.0), mat("way2", (0.36, 0.31, 0.3), 0.95)); E = empty("env"); r = random.Random(4)
    for i in range(16): o = rock((r.uniform(0.15, 0.4),) * 3, (-9 + 1.3 * i, r.choice((-1.35, 1.6, 2.4)), 0.05), i, sub=2, parent=E)
    for i in range(7): p = pine((-10 + 3.4 * i, 5 + (i * 7) % 4, 0), 1.2 + 0.2 * (i % 3), False); p.parent = E
    e, u = chicken((0, 0, 0.02), 1.0); g = Goblin(1.5); lamp("AREA", (-3, -6, 4.5), 330, (0.8, 0.82, 1.0), (0, 0, 0.8), 2.5); lamp("AREA", (4, 3, 5), 300, (0.5, 0.65, 1.0), (0, 0, 1), 2); k = at(30, 5)
    def up(t): a = ramp(t, k - 0.05, k + 0.15); E.location.x = -1.7 * t; e.rotation_euler = (0, 0, PI / 2 - 0.35); u(t, 1.35, (0, 0, -0.95 * a), 0, (0, 0)); g.place((4.4 + 0.3 * t, 0.9, 0), PI / 2 - 0.1); g.walk(t, 1.2, a=0.15); cam((0.35, -4.6, 0.85), (0.22, 0, 1.12), 42, 5, (0, -0.2, 1.0))
    return dict(up=up)


def road():
    moon_sky((5.5, 40, 17), 3.4, n=80); box("grd", (90, 60, 0.2), (0, 14, -0.12), mat("ngrass", (0.05, 0.13, 0.1), 0.95)); box("rd", (90, 4.6, 0.06), (0, 0.2, -0.01), mat("road", (0.17, 0.17, 0.23), 0.9)); E = empty("env"); r = random.Random(4); ridge(5.0, 4.0, 34, (0.03, 0.05, 0.125), 2, peak=(-6, 9, 7)); sphere("cvl", (0.4, 0.05, 0.55), (-5.2, 33.5, 11.0), mat("cvl", (1.0, 0.7, 0.3), 1, emit=6.0), seg=14)
    for i in range(24): box("ln", (0.9, 0.12, 0.01), (-30 + 2.4 * i, 0.9, 0.025), mat("rdl", (0.85, 0.82, 0.7), 0.8), E)
    for i in range(18): x = -30 + 3.2 * i; [setattr(cyl("post", 0.07, 0.9, (x, 2.9, 0.4), mat("postm", (0.8, 0.78, 0.72), 0.8), E, seg=8), "name", "post")]; box("rail", (3.2, 0.05, 0.1), (x + 1.6, 2.9, 0.65), mat("postm", (0.8, 0.78, 0.72), 0.8), E)
    for i in range(9): p = pine((-26 + 6.1 * i, 7 + (i * 5) % 5, 0), 1.3 + 0.25 * (i % 3), False); p.parent = E
    lamp("AREA", (-6, -9, 7), 900, (0.78, 0.82, 1.0), (0, 0, 2.2), 4); lamp("AREA", (6, 5, 8), 700, (0.6, 0.55, 1.0), (0, 0, 2.6), 3); return E


def ride(both=True):
    E = road(); e, wh, ped = tandem(); j = make_jun(0.62, True); g = Goblin() if both else None; h = chicken((0, 0, 0.12), 0.62, bpy.data.objects[e["bsk"]]); h[0].rotation_euler = (0, 0, -PI / 2)
    def up(t):
        v = 4.6; E.location.x = v * t; b = 0.03 * abs(math.sin(t * 7)); e.location.z = b
        for w, q in wh: w.rotation_euler = (0, -v * t / q, 0)
        a = -t * 6.5
        for p in ped: p.rotation_euler = (0, a, 0)
        j.place((-0.86, 0, 1.74 - 0.62 + b), -PI / 2); s_ = math.sin(t * 6.5); j.pose(armL=(-1.32, 0, -0.1), armR=(-1.32, 0, 0.1), legL=(-0.95 + 0.35 * s_, 0, 0), legR=(-0.95 - 0.35 * s_, 0, 0), head=(0, 0, 0.5), body_rot=(0.08, 0, 0)); j.face("joy", 0.5); j.scarf.children[1].rotation_euler = (-1.9 + 0.25 * math.sin(t * 17), 0.15 * math.sin(t * 13), 0); h[1](t, 0, (0, 0, 0.9), 0.35, sit=True)
        if g: g.place((1.28, 0, 2.18 - 0.95 * 1.75 + b), -PI / 2); g.lean(0.2, 0, (-0.05, 0.08 * math.sin(t * 4), 0.45), (-1.15 + 0.3 * s_, -1.15 - 0.3 * s_)); g.reach("L", (-0.05, -0.72, 2.72), palm=(0, 0, -1), fingers=(-1, 0, -0.2), pole=(0.6, 0.2, -1), curl=0.6); g.reach("R", (-0.05, 0.72, 2.72), palm=(0, 0, -1), fingers=(-1, 0, -0.2), pole=(-0.6, 0.2, -1), curl=0.6); g.face("joy", 0.5); g.ear(-0.5, 0.12 * math.sin(t * 15))
    return up


def s53():
    U = ride(False)
    def up(t): U(t); cam((-3.9, -4.3, 2.35), (-1.15, 0, 2.3), 47, 4.5, (-1.1, -0.2, 2.5))
    return dict(up=up)


def s54():
    U = ride(True); k = at(31, 6)
    def up(t): U(t); a = ramp(t, 0.0, k + 0.2); cam((lerp(-6.4, -8.4, a), lerp(-7.4, -10.6, a), 2.3), (lerp(-0.6, 0.1, a), 0, lerp(2.7, 2.95, a)), 42, 8, (0, 0, 2.6)); kick(t, 0.02, 0.03)
    return dict(up=up)


def s55():
    cave_in(True, 200, 330, hole=False); g = Goblin(); j = make_jun(); C = [coin(r=0.13) for _ in range(3)]; t1 = at(32, 3); tt = [t1, t1 + 0.22, t1 + 0.44]; h = chicken((-1.9, -0.3, 0), 0.6); h[0].rotation_euler = (0, 0, 0.8); lamp("AREA", (-1.6, -5.5, 3.6), 120, (1.0, 0.8, 0.6), (-0.5, -1.4, 1.2), 1.5)
    def up(t):
        g.place((0.25, 1.05, -0.55), -0.12); g.lean(0.36, 0, (0.24, 0.1 * ramp(t, 1.4, 1.7), -0.16), (-1.45, -1.45)); g.rest(); g.face("neutral", 0.5, (-0.45, -0.8)); g.ear(0.4 if t < 1.4 else 0.0, 0.0); g.reach("R", (-1.75, 0.0, 1.35), palm=(0, 0, -1), fingers=(0.2, -1, 0), pole=(-1, 0.6, -0.4), curl=0.2)
        for b in g.c.brows[:1]: b.location.z += 0.07
        j.place((-0.95, -1.75, 0), 0.72); pose(j, armL=(-1.25, 0, -0.42), armR=(-1.25, 0, 0.42), head=(-0.1, 0, 0.25 * ramp(t, 0, 0.4) - 0.5 * ramp(t, 1.7, 2.0))); j.face("happy" if t < 1.6 else "grin", 0.5, (0.3, 0.35 if t < 1.6 else 0)); bpy.context.view_layer.update(); b = j.body.matrix_world @ V3((0, -0.98, 1.72))
        g.reach("L", (b.x + 0.5, b.y + 0.62, b.z + 0.86), palm=(-0.3, -0.2, -0.9), fingers=(-0.75, -0.65, 0.05), pole=(1, 0.3, 0.3), curl=0.5 - 0.42 * ramp(t, tt[0] - 0.15, tt[0]))
        for i, (c, t0) in enumerate(zip(C, tt)): c.location = fall(t, t0, b + V3((0.05 * i, 0.05, 0.72)), b + V3((-0.12 + 0.12 * i, 0, 0.03 + 0.01 * i)), 0.17); c.rotation_euler = (t * 13, 0, 0) if t < t0 + 0.17 else (0.08, 0.05, i); show(c, t > t0 - 0.02)
        h[1](t, 0, (0, 0, 0.2 * math.sin(t * 3))); cam((0.35, -7.7 + 0.3 * t / D, 2.3), (-0.15, 0.0, 1.98), 40, 6.3, (-0.4, -1.6, 1.6))
    return dict(up=up)


def s56():
    cave_in(True, 0, 330, hole=False); g = Goblin(); T = rock((0.95, 0.8, 0.95), (-2.2, 0.4, 0.4), 7, sub=4, k=0.12); e, st = clock((-2.2, 0.05, 1.28), 0.75); st("9:00"); h = chicken((1.75, -0.4, 0), 0.6); h[0].rotation_euler = (0, 0, 0.3); k = 0.22
    def up(t): a = ramp(t, k, k + 0.14); g.place((0.2, 1.0, -0.55 + 0.45 * math.sin(PI * min(1, max(0, (t - k) / 0.32)))), 0); g.lean(0.12, 0, (0.05, 0, 0), (-1.45, -1.45)); g.rest(); g.face("neutral" if t < k + 0.05 else "joy", 0.5, (-0.6, 0)); g.ear(lerp(0.0, 1.2, a)); [g.reach(sd, vlerp((0.2 + 0.85 * x, -0.5, 1.6), (0.2 + 1.35 * x, -0.55, 3.0), a), palm=(-0.3 * x, -1, 0), fingers=(0.25 * x, 0, 1), pole=(x, 0.4, -0.8), curl=0.1) for sd, x in (("L", 1), ("R", -1))]; h[1](t, 0, (0, 0, 0.6 * a), 0.9 * a * (1 - ramp(t, 0.6, 0.8))); cam((-0.25, -8.6 + 0.4 * a, 2.6), (-0.15, 0.8, 2.3), 38, 8); kick(t, k + 0.32, 0.06)
    return dict(up=up)


def s57():
    d = cave_in(False, 420, 300, cdoor=0.0); j = make_jun(); j.place((0.0, 5.75, 0), 0.0); C = [coin(r=0.13) for _ in range(3)]; lamp("AREA", (0.5, 1.2, 3.6), 210, (1.0, 0.78, 0.5), (0, 5.8, 1.2), 1.0)
    def up(t):
        k = say("N", t); e = at(33, 3) + 0.45; d.rotation_euler = (0, 0, -1.75 * ramp(t, 0.02, 0.3)); pose(j, armR=(-1.5, 0, 0.12), armL=(0.25, 0, 0.12), head=(-0.32, 0.05 * math.sin(t * 3), 0)); j.face("happy" if t < e else "joy", 0.5, (0, 0.6)); talk_mouth(j, k) if t < e else None; bpy.context.view_layer.update(); b = j.sh["R"].matrix_world @ V3((0, 0.27, -0.86))
        for i, c in enumerate(C): c.location = b + V3((-0.1 + 0.1 * i, 0.02 * i, 0.035 + 0.02 * i)); c.rotation_euler = (0.25, 0, i)
        z = ramp(t, 0.1, D); cam((0.25, lerp(-1.9, -0.2, z), lerp(3.3, 2.75, z)), (0.0, 5.7, lerp(1.95, 1.55, z)), 40, 5.6, (0, 5.5, 1.4))
    return dict(up=up)


def s58():
    b = cave_out(420, warm=380, dark=False, cat_=False, bell=True); plane("in", 8, 8, (0, 5.2, 3), mat("cin", (1.0, 0.62, 0.3), 1, emit=0.8)); g = Goblin(); g.trim(); j = make_jun(); j.place((-0.72, -1.2, 0), 2.55); C = [coin(r=0.17) for _ in range(3)]; lamp("AREA", (-0.6, -5.2, 5.0), 210, (1.0, 0.8, 0.58), (0, 1, 1.7), 3.0)
    def up(t):
        k = ramp(t, 0.0, 0.55); w = 0.012 * math.sin((t - D) * 2.4); door_pose(g, (0.1, 0.03 * math.sin((t - D) * 2), 0), a=lerp(0.75, 1.15, k), z=-0.42 + w); offer(g, up=0.5 * (1 - k) + w); other_hand(g); g.face("joy" if t < D - 0.3 else "happy", 0.5 + t, (-0.35, -0.75)); g.ear(0.9); pose(j, armR=(lerp(-0.6, -1.62, ramp(t, 0.5, 0.95)), 0, 0.1), armL=(0, 0, 0.1), head=(-0.25, 0, -0.1)); j.face("happy", t); bpy.context.view_layer.update(); h = j.sh["R"].matrix_world @ V3((0, -0.05, -1.02))
        for i, c in enumerate(C): c.location = h + V3((0.05 * (i - 1), 0.0, 0.05 * i)); c.rotation_euler = (0.3, 0, i); show(c, True)
        cam(*CAM0[:2], CAM0[2], 5.6, (0, 0.4, 2.2))
    return dict(up=up)


def build(s): return globals()[f"s{s}"]()


if __name__ == "__main__": run(build, DUR)
