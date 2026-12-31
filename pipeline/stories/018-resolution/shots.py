"""Story 018 - NO SNACKS.  A wordless 15.5 second gag with Gus and Biscuit from story 006: a New Year's resolution against a running stopwatch.  It lasts eleven seconds, and that is a record.
Rewatch details: the dog stands behind him with the chips in the very first picture; the old resolutions on the wall get longer by the year (2, 4, 7, 9 seconds); the last picture is the first one again.
The stopwatch runs in real time from 1.0 s (the beep) to 12.0 s (the crunch): plan.py, hud.json."""
import json, os, sys
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.join(HERE, "..", ".."))
from snack import *  # noqa: F401,F403

P = json.load(open(os.path.join(HERE, "plan.json"))); SC.view_settings.exposure = -0.95
DUR = P["dur"]; D = DUR[SHOT]


# ---------------- small helpers ----------------
def bump(t, a, b): return math.sin(PI * min(max((t - a) / (b - a), 0), 1))
def W(o, p=(0, 0, 0)): bpy.context.view_layer.update(); return o.matrix_world @ V3(p)
def back(t, a, b, k=1.7): u = min(max((t - a) / (b - a), 0), 1) - 1; return 1 + (k + 1) * u ** 3 + k * u * u  # overshoots, then settles
def named(*n): return [o for o in bpy.data.objects if o.name.split(".")[0] in n]
def vis(objs, on): [setattr(o, "hide_render", not on) for o in objs]
def rim(loc=(2.6, 2.4, 3.6), e=170, col=(1.0, 0.82, 0.6), to=(0, 0, 1.6), s=1.2): return lamp("AREA", loc, e, col, to, s)
def legs_x(c, a=-1.45, spread=0.0): [setattr(c.hip[q], "rotation_euler", (a, 0, sg * spread)) for q, sg in (("L", 1), ("R", -1))]
def crossed(c, head=(0, 0, 0), legs=None, z=0.0): c.pose(armL=(-1.08, 0, -0.95), armR=(-0.92, 0, 0.95), legL=legs or (0, 0, 0), legR=legs or (0, 0, 0), head=head, body_z=z)
def cap(c): q = [o for o in c.head.children if o.name.startswith(("Gus_cap", "Gus_brim"))]; z = [o.location.z for o in q]; return lambda k: [setattr(o.location, "z", a + 0.22 * k) for o, a in zip(q, z)]
def crumbs_on(c): return [box("crm", (0.05, 0.03, 0.04), (x, y, z), mat("chipm", (1.0, 0.72, 0.2), 0.6), c.head, bevel=0.01) for x, y, z in ((-0.2, -0.53, -0.1), (0.07, -0.53, -0.05), (0.22, -0.53, -0.13), (-0.09, -0.46, -0.37), (0.1, -0.46, -0.36), (-0.3, -0.46, -0.24), (0.32, -0.46, -0.3), (0.28, -0.46, -0.06))]
def party(d, z=0.66): h = cyl("pty", 0.2, 0.42, (0.02, 0.04, z), mat("ptyh", (0.95, 0.2, 0.55), 0.5, emit=0.1), d, r2=0.02, seg=20); h.rotation_euler = (-0.12, 0.12, 0); [ring("ptr", r, (0, 0, q), mat("ptyr", (1.0, 0.85, 0.15), 0.5, emit=0.15), h, 0.022, rot=(PI2, 0, 0)) for r, q in ((0.16, -0.12), (0.1, 0.02))]; sphere("pto", (0.07,) * 3, (0, 0, 0.22), mat("ptyo", (1, 1, 1), 0.7), h, seg=10); return h


HOLD = dict(loc=(0.28, 0.0, 0.0), rz=-0.1); LENS_A = dict(loc=(0.04, -3.75, 1.86), target=(0.1, 0.2, 1.5), lens=31, fstop=5.0, focus=(0.28, -0.3, 1.9))
def hold(g, sg, u, t):
    """Gus with the new sign in front of him, its plain back to the camera.  u: 0 = the first picture of the film, 1 = the board fills the view, below 0 = still coming up from the floor."""
    d = max(0.0, -u); f = max(0.0, u); e = f * f; g.place((0.28 - 0.18 * e, -0.75 * e, 0), -0.1); a = -0.86 - 0.75 * e + 0.5 * d; g.pose(armL=(a, 0, -0.12), armR=(a, 0, 0.12), head=(0.1 - 0.12 * f + 0.45 * d, 0, 0.06), body_rot=(0.06 + 0.24 * e + 0.32 * d, 0, 0), body_z=-0.1 * d)
    sg.location = (0.24 - 0.14 * e, -0.78 - 1.95 * e, 1.02 + 0.72 * e - 1.35 * d); sg.rotation_euler = (0.12 - 0.3 * e, 0.05 * (1 - f), PI - 0.08); g.face("angry", t, (0, 0))


def lounge2(): lounge(0.5); lamp("AREA", (-1.6, -3.4, 2.4), 46, (1.0, 0.92, 0.84), (0.1, 0, 1.7), 1.0); return named("s1", "s2", "s3", "pf", "pp", "ph", "pb")


def tempt(d, t, loc=(-0.84, 1.05, 0.66), rz=0.36): d.place(loc, rz); dog_sit(d, t, 0.8, (0, 0, -0.12)); d.face("evil", t, (0.4, 0.0))


# ---------------- the shots ----------------
def s0():
    """0.00 the plain board comes at the camera, 0.25 it hits the wall: 2027, NO SNACKS.  1.0 beep."""
    back_ = lounge2(); g = make_gus(); d = make_biscuit(); sg = sign(); b, _, _ = bag(None, (-0.6, 0.3, 1.0), 0.62); b.rotation_euler = (0, 0.1, 0.2); cp = cap(g); Y = 3.8
    N = [note(x, (px, Y, z), w, 0.42, rz, c, 0.235) for x, px, z, w, rz, c in (("2023: 2 SEC", -0.86, 0.8, 1.5, 0.05, (1.0, 0.72, 0.8)), ("2024: 4 SEC", -0.92, 1.25, 1.5, -0.04, (0.7, 0.9, 1.0)), ("2025: 7 SEC", -0.84, 1.7, 1.5, 0.03, (0.78, 1.0, 0.72)), ("2026: 9 SEC", -0.9, 2.15, 1.5, -0.03, (1.0, 0.95, 0.55)))]
    P1, P2 = puffs(12, (0.95, 0.97, 0.95), 3, "pfa"), puffs(12, (0.95, 0.97, 0.95), 5, "pfb"); L = lamp("AREA", (-1.4, -0.6, 3.6), 0, (1.0, 0.95, 0.9), (0.2, 3.6, 2.3), 1.6)
    def up(t):
        A = t < 0.25 - 1e-6; vis(back_, A); show(d.root, A); show(b, A); [show(n, not A) for n in N]; L.data.energy = 0 if A else 130
        if A: tempt(d, t); hold(g, sg, (t + 0.02) / 0.25, t); cam(**LENS_A); P1((0, 0, 0), 0); P2((0, 0, 0), 0); return
        q = t - 0.25; h = math.exp(-9 * q); sg.location = (0.0, Y - 0.05, 3.06); sg.rotation_euler = (0, 0.05 * h * math.cos(q * 40) - 0.025, 0)
        for i, n in enumerate(N): n.rotation_euler = (0.25 * h * abs(math.sin(q * 34 + i)), (0.05, -0.04, 0.03, -0.03)[i], 0)
        g.place((0.74, 2.72, 0), 0.0); k = back(t, 0.42, 0.62); g.pose(armR=(0, 2.62 - 0.02 * math.sin(q * 30) * h, 0), armL=(0, -2.5 * (1 - k) - 0.22, 0), head=(-0.04, 0.05 * math.sin(t * 5), 0.12 - 0.1 * k), body_z=0.04 * bump(t, 0.95, 1.12)); g.face("grin" if t > 0.36 else "angry", t); cp(0.35 * bump(t, 0.25, 0.42))
        P1((-1.62, Y - 0.25, 2.75), q / 0.42, 0.42); P2((1.62, Y - 0.25, 2.8), q / 0.42, 0.42); cam((0.0, -1.62 + 0.12 * q, 2.0), (0.0, 3.8, 2.02), 31, 5.6, (0.4, 3.0, 2.2)); kick(t, 0.25, 0.17, 52)
    return dict(up=up)


def s1():
    """The dog has read it.  It looks at us."""
    lounge(0.5, sofa=False, frames=False); d = make_biscuit(); rim((1.8, 1.4, 2.6), 90, to=(0, 0, 1.1)); lamp("AREA", (-0.9, -2.2, 1.7), 20, (1.0, 0.95, 0.9), (0, 0, 1.2), 0.6); gl = [sphere("gln", v, (0.15, -0.74, -0.1), mat("gln", (1, 1, 1), 1, emit=9.0), d.head, seg=8) for v in ((0.15, 0.01, 0.014), (0.014, 0.01, 0.15))]
    def up(t):
        k = ramp(t, 0.36, 0.52); dog_sit(d, t, 0.0, (-0.3 * (1 - k) + 0.03, -0.1 * (1 - k), 0.62 * (1 - k)))
        if t < 0.44: d.face("deadpan", t, (0.5, 0.75)); ears(d, 0.2)
        else: d.face("evil", t, (0, 0.05)); ears(d, 0.12 + 0.35 * bump(t, 0.5, 0.75))
        s = bump(t, 0.6, 0.84); [show(o, s > 0.05) for o in gl]; [setattr(o, "rotation_euler", (0, t * 3.4, 0)) for o in gl]; gl[0].scale = (0.15 * s + 1e-3, 0.01, 0.014); gl[1].scale = (0.014, 0.01, 0.15 * s + 1e-3); u = ramp(t, 0.44, 1.0); cam((0.0, -2.5 + 0.42 * u, 1.24), (0, 0, 1.13 + 0.03 * u), 33, 3.2, (0, -0.4, 1.25))
    return dict(up=up)


def s2():
    """Arms crossed.  A bag of chips rises beside him."""
    lounge(0.5); g = make_gus(); d = make_biscuit(); b, _, _ = bag(None, (0, 0, 0), 0.72); rim((2.2, 0.4, 3.2), 70, to=(0, 1, 1.5))
    def up(t):
        k = back(t, 0.3, 0.52, 2.4); r = 0.03 * math.sin(t * 60) * (0.62 < t < 1.0); g.place((-0.5, 1.12, 0.05), 0.0); crossed(g, (-0.12 + 0.1 * ramp(t, 0.5, 0.6), 0, -0.05 - 0.08 * ramp(t, 0.6, 0.75)), (-1.45, 0, 0), 0.012 * math.sin(t * 6))
        if t < 0.5: lids(g, t, True)
        else: g.face("stare", t, (0.95 * ramp(t, 0.5, 0.66), -0.12))
        g.sweat(t, ramp(t, 0.7, 1.1)); d.place((0.74, 0.3, -2.4 + 2.76 * k), -0.32); d.pose(t, 0.0, (1.12, 0, -0.12), (-1.15, -1.15, 0.2, 0.2), 0.25, (-1.15, 0, 0)); d.face("evil", t, (-0.6, 0.05)); b.location = (0.56 + r, -0.12, -1.7 + 2.57 * k); b.rotation_euler = (0, -0.08 + r * 1.6, 0.12); cam((0.1, -3.05, 1.66), (0.12, 1.0, 1.36), 31, 4.0, (-0.3, 0.8, 1.7))
    return dict(up=up)


def s3():
    """CRUNCH, right beside his ear."""
    lounge(0.42, sofa=False); g = make_gus(); d = make_biscuit(); c1 = chip(d.head, (0.0, -0.78, -0.17), 1.15); c2 = chip(d.head, (-0.1, -0.74, -0.2), 0.7); cr = crumbs(24, 4, "cra"); cs = crumbs(20, 8, "crc"); cp = cap(g); rim((1.6, 1.6, 2.8), 60, to=(0, 0, 1.9)); lamp("AREA", (-1.1, -2.3, 2.4), 26, (1.0, 0.94, 0.88), (0, 0, 1.95), 0.7); T = (0.33, 0.7, 1.0)
    def up(t):
        n = sum(t >= q for q in T); q = min([t - x for x in T if t >= x] or [9]); h = math.exp(-11 * q) if q < 9 else 0; j = 0.02 * math.sin(t * 75) * (n > 0); g.place((-0.36, 0, 0), 0.0); g.pose(head=(0.02, 0.05 * h, 0.03 - 0.05 * h), body_z=0.05 * h)
        if n == 0: g.face("deadpan", t, (0.25, 0.0))
        else: g.face("stare", t, (0.7 + j * 3, -0.05 + 2 * j))
        cp(1.0 * h); g.sweat(t, 0.25 + 0.3 * n if n else 0); rz = -0.98; hx, hy = 0.6, -0.16; mv = 0.055 * math.sin(t * 34) * (n > 0); d.place((hx - 0.68 * math.sin(rz), hy + 0.68 * math.cos(rz), 0.74 + mv * 0.25), rz); d.pose(t, 0.0, (0.06 + mv, 0, 0.0)); d.face("evil" if n == 0 else ("joy" if q > 0.12 else "evil"), t, (-0.3, 0.1)); ears(d, 0.25 + 0.3 * h)
        c1.hide_render = n >= 1; c2.hide_render = not 1 <= n < 3; m = W(d.head, (0, -0.78, -0.2)); cr(m, t - T[0], 0.55); cs(m, t - T[1], 0.45); u = ramp(t, 0, D); cam((0.1, -2.75 + 0.3 * u, 1.98), (0.14, 0, 1.86), 31, 3.4, (-0.1, -0.35, 1.95)); kick(t, T[0], 0.05, 60); kick(t, T[1], 0.035, 60); kick(t, T[2], 0.035, 60)
    return dict(up=up)


def s4():
    """The closet.  Two eyes.  Then four."""
    W_ = mat("clw", (0.62, 0.42, 0.27), 0.85); box("cf", (4, 4, 0.1), (0, 0, -0.05), W_); box("cb", (4, 0.1, 6), (0, 1.0, 2.5), W_); [box("cs", (0.1, 4, 6), (x * 1.3, 0, 2.5), W_) for x in (1, -1)]; cyl("rod", 0.04, 2.6, (0, 0.55, 3.2), mat("chrm", (0.9, 0.92, 0.95), 0.2, metal=0.7), rot=(0, PI2, 0))
    for i, c in enumerate(((0.85, 0.2, 0.2), (0.95, 0.75, 0.2), (0.25, 0.55, 0.9), (0.35, 0.7, 0.4), (0.8, 0.45, 0.8), (0.95, 0.95, 0.9))): box("ct", (0.34, 0.6, 1.5), (-1.02 + 0.41 * i, 0.55, 2.38), mat("clo" + str(i), c, 0.9), bevel=0.06); box("ch", (0.05, 0.05, 0.2), (-1.02 + 0.41 * i, 0.55, 3.2), mat("chrm", (0.9, 0.92, 0.95), 0.2, metal=0.7))
    g = make_gus(); d = make_biscuit(); dn = donut(d.head, (0.0, -0.86, -0.47), 1.0); GM = GOLDM.node_tree.nodes["Principled BSDF"].inputs["Emission Strength"]; bl = sphere("blb", (0.09, 0.09, 0.12), (0.1, -0.35, 3.0), mat("blb", (1.0, 0.9, 0.65), 1, emit=0.0), seg=14); cyl("bls", 0.012, 2, (0.1, -0.35, 4.1), BLACK); BM = bl.data.materials[0].node_tree.nodes["Principled BSDF"].inputs; BM["Emission Color"].default_value = (1, 0.85, 0.55, 1)
    L = [lamp("POINT", (0.1, -0.5, 2.85), 0, (1.0, 0.86, 0.66), None, 0.12), lamp("AREA", (-0.5, -3.0, 2.0), 0, (1.0, 0.9, 0.78), (0, 0, 1.4), 1.2)]; E0 = (85, 55); EY = EYEW.node_tree.nodes["Principled BSDF"].inputs["Emission Strength"]; IR = [m.node_tree.nodes["Principled BSDF"].inputs["Emission Strength"] for m in bpy.data.materials if m.name.startswith(("iris", "dogiris"))]; ON = 0.98; cp = cap(g); HL = WHITE_E.node_tree.nodes["Principled BSDF"].inputs["Emission Strength"]
    def up(t):
        on = t >= ON; BG.inputs[0].default_value = (0.004, 0.005, 0.012, 1); BG.inputs[1].default_value = 1.0; [setattr(l.data, "energy", e * (1.0 if on and not ON + 0.05 < t < ON + 0.1 else 0.0)) for l, e in zip(L, E0)]; EY.default_value = 0.35 if on else 1.5; [setattr(i, "default_value", 0.35 if on else 2.6) for i in IR]; GM.default_value = 0.12 if on else 0.0; BM["Emission Strength"].default_value = 9.0 if on else 0.0; HL.default_value = 3.0
        k = ramp(t, 0.72, 0.9); g.place((-0.42, 0.0, -0.32), 0.0 if not on else 0.14); d.place((0.44, 0.1, 0.28), -0.1 if not on else -0.16)
        if not on: g.pose(head=(0, 0, 0)); look = (0.0, 0.0) if t < 0.15 else (-0.8, 0.0) if t < 0.36 else (0.9 * k, 0.0); g.face("neutral", 0.5, look); [setattr(e, "scale", (e.scale[0] * 1.12, e.scale[1], e.scale[2] * (0.08 if 0.4 < t < 0.47 else 1.12))) for e in g.eyes]
        else: v = 0.03 * math.sin(t * 70); g.pose(armL=(0, -2.5 + v, 0), armR=(0, 2.5 + v, 0), head=(-0.08, v, 0.1), body_z=0.1 * bump(t, ON, ON + 0.22)); g.face("scream", t, (0.7, 0)); cp(bump(t, ON, ON + 0.25))
        dog_sit(d, t, 0.6 if on else 0.0, (0, 0, 0)); o = back(t, 0.5, 0.6)
        if not on:
            d.face("neutral", 0.5, (-0.75 * ramp(t, 0.62, 0.7) * 0 - 0.0, 0)); [setattr(e, "scale", (e.scale[0], e.scale[1], max(1e-3, e.scale[2] * o))) for e in d.eyes]; [show(e, t >= 0.5) for e in d.eyes]
        else: d.face("joy", t)
        cam((0.0, -3.0, 1.55 + 0.02 * on), (0, 0, 1.38), 31, 4.5, (0, -0.3, 1.5)); kick(t, ON, 0.05, 50)
    return dict(up=up)


def s5():
    """The fridge is not empty."""
    lounge(0.42, sofa=False, frames=False); e, dr = fridge((0.34, 1.9, 0), 2.1, 3.9); g = make_gus(); d = make_biscuit(); d.place((0.34, 2.28, 0.98), -0.12); k_, fl = cake((0.0, 0, 0)); k_.scale = (0.8,) * 3; k_.location = (0.34, 1.6, 0.98); cp = cap(g); L = lamp("AREA", (0.34, 1.9, 3.6), 0, (0.8, 0.93, 1.0), (0.2, 0.6, 1.4), 1.0); L2 = lamp("AREA", (0.0, 0.6, 2.4), 0, (0.85, 0.95, 1.0), (0.34, 2.2, 1.7), 0.8); P1 = puffs(12, (0.93, 0.97, 1.0), 4, "cld2"); party(d.head)
    def up(t):
        o = back(t, 0.12, 0.3, 1.1) if t < 0.82 else 1 - ramp(t, 0.82, 0.9); a = 2.05 * max(0, o); dr.rotation_euler = (0, 0, a); op = min(1, a / 1.2); L.data.energy = 26 * op; L2.data.energy = 14 * op; dog_sit(d, t, 0.9, (0, 0.1 * math.sin(t * 9), 0)); d.face("joy" if t < 0.5 else "evil", t); [setattr(f, "scale", (0.025, 0.025, 0.05 * (1 + 0.25 * math.sin(t * 40 + i)))) for i, f in enumerate(fl)]
        w = ramp(t, 0.92, 1.06); r = bump(t, 0.22, 0.42)
        if t < 0.92: g.place((-0.92 - 0.12 * ramp(t, 0.22, 0.34), 0.42, 0), 2.35 - 0.1 * r); g.pose(armR=(-1.5 + 0.4 * r, 0, 0.25), armL=(-0.5 - 1.6 * ramp(t, 0.2, 0.32), 0, -0.4 * (t < 0.2)), head=(-0.1 * r, 0, -0.1), body_z=0.1 * r); g.face("scream" if t > 0.24 else "happy", t)
        else: g.place((-0.92 + 0.95 * w, 0.42 + 0.2 * w, 0), 2.35 * (1 - w)); g.pose(armL=(0, -1.35 * w, 0), armR=(0, 1.35 * w, 0), head=(0, 0, 0), body_z=0.03 * bump(t, 1.0, 1.15)); g.face("stare", t, (0, 0))
        cp(0.9 * r + 0.3 * bump(t, 1.02, 1.2)); g.sweat(t, w); P1((0.34, 0.95, 0.12), (t - 0.14) / 0.55 if t < 0.82 else 0, 0.5); cam((-0.14, -3.7, 1.95), (-0.1, 1.2, 1.96), 31, 5.0, (0.1, 1.2, 1.9)); kick(t, 0.88, 0.09, 52)
    return dict(up=up)


def s6():
    """Out of the house, down the road.  It has a jingle."""
    outside("day", 420, fall=False, pines=False); SN = precip("snow", 7, 1.2, 12, 260, 9); sn = lambda t: precip_update(SN, t, 1.4, 0.25); tr, cn = truck((0, 0, 0)); d = make_biscuit(); d.root.parent = tr; g = make_gus(); T = [(pine_s((x, y, 0), s), y) for x, y, s in ((-3.6, 0, 1.0), (3.9, 4, 1.15), (-4.4, 8, 1.2), (4.6, 12, 1.1), (-3.8, 16, 1.0), (4.1, 20, 1.1), (-4.9, 24, 1.3))]; H = cottage((-7.4, 24, 0), 4.6, 3.0, 3.2, (0.85, 0.35, 0.3)); H2 = cottage((7.6, 27, 0), 4.6, 3.0, 3.2, (0.35, 0.55, 0.85)); RD = mat("road", (0.55, 0.6, 0.72), 0.9); box("rd", (4.4, 90, 0.02), (0.3, 30, 0.012), RD); DS = [box("rdl", (0.16, 1.6, 0.012), (-0.15, 3.2 * i, 0.03), mat("rdl", (1.0, 0.93, 0.6), 0.8)) for i in range(12)]; P1 = [puffs(9, (0.97, 0.98, 1.0), 7 + i, "snp" + str(i)) for i in range(3)]; lamp("SUN", (0, 0, 10), 2.2, (1.0, 0.95, 0.88), rot=(0.95, -0.2, -0.4), angle=0.1); BG.inputs[1].default_value = 1.75; nt = [tune(c, i) for i, c in enumerate(((1.0, 0.2, 0.45), (1.0, 0.8, 0.1), (0.2, 0.6, 1.0)))]
    def up(t):
        sn(t); v = 9.0
        for o, y in T: o.location.y = (y + v * t) % 28 - 1.5
        for i, o in enumerate(DS): o.location.y = (3.2 * i + v * t) % 38.4 - 3
        y = 6.4 - 3.7 * ramp(t, 0, D * 1.05); b = abs(math.sin(t * 13)); tr.location = (0.98 + 0.12 * math.sin(t * 5), y, 0.07 * b); tr.rotation_euler = (0.0, 0.035 * math.sin(t * 13), 0.05 * math.sin(t * 5)); cn.rotation_euler = (0.06 * math.sin(t * 13 + 1), 0.09 * math.sin(t * 9), 0); d.place((0, 1.05, 0.98), 0.0); d.pose(t, 0.5, (0.02, 0.05 * math.sin(t * 13), 0)); d.face("evil", t, (-0.3, -0.1)); ears(d, 0.9 + 0.35 * math.sin(t * 26)); runn2(g, t); g.place((-0.44 + 0.07 * math.sin(t * 7), 0.1, 0), 0.05 * math.sin(t * 9)); g.face("scream", t, (0.2, 0.1)); g.sweat(t, 1.0)
        for i, p in enumerate(P1): k = (t * 2.2 + i / 3) % 1.0; p((-0.5, 0.5 + 1.1 * k, 0.05), 0.05 + 0.9 * k, 0.45)
        for i, o in enumerate(nt): k = (t * 0.9 + i * 0.33) % 1.0; o.location = (0.98 + (-1.55, 1.3, -1.2)[i] + 0.2 * math.sin(k * 9 + i), y + 0.4, 2.6 + 1.7 * k); o.rotation_euler = (0, 0.3 * math.sin(k * 8), 0); o.scale = (min(1, 4 * k, 5 * (1 - k)) + 1e-3,) * 3
        cam((0.1, -3.85, 1.5 + 0.02 * math.sin(t * 26)), (0.17, 1.5, 1.72), 29, 6.0, (-0.3, 0.3, 1.8))
    return dict(up=up)
def runn2(c, t, sp=1.9, lean=0.24): s = math.sin(t * 9 * sp); c.pose(armL=(s * 1.15, 0, 0.1), armR=(-s * 1.15, 0, -0.1), legL=(-s * 1.0, 0, 0), legR=(s * 1.0, 0, 0), head=(-0.12, 0, 0), body_z=0.11 * abs(math.cos(t * 9 * sp)), body_rot=(lean, 0, 0))


def s7():
    """The top of the world.  Peace.  Delivery."""
    BG.inputs[0].default_value = (0.36, 0.66, 1.0, 1); BG.inputs[1].default_value = 1.55; lamp("SUN", (0, 0, 10), 4.4, (1.0, 0.9, 0.74), rot=(0.85, 0.3, 0.6), angle=0.05); lamp("AREA", (-3, -8, 5), 260, (1.0, 0.94, 0.88), (0, 0, 2.2), 5); clouds(0.2, (-13, 13), (2.5, 22), 46, 3, mat("cl7", (1, 1, 1), 0.95, emit=0.25), 1.25); [rock(q, l, i, mat("mt7", (0.42, 0.45, 0.58), 0.95), 3, 0.25) for i, (q, l) in enumerate((((1.7, 1.4, 2.3), (-0.72, 0.4, -0.95)), ((1.5, 1.2, 1.6), (0.95, 0.9, -1.0)), ((2.6, 2.0, 1.8), (0, 1.6, -1.6))))]
    [rock(q, l, 11 + i, SNOW, 3, 0.18, flat=False) for i, (q, l) in enumerate((((1.05, 0.95, 0.42), (-0.72, 0.2, 1.12)), ((0.95, 0.8, 0.3), (0.95, 0.6, 0.42)), ((0.5, 0.4, 0.3), (-1.55, -0.2, 0.55))))]; [rock((s * 2.2, 1.6, s * 2.6), (x, y, -0.6), 20 + i, mat("mt8", (0.55, 0.63, 0.82), 0.95), 3, 0.3) for i, (x, y, s) in enumerate(((-7, 17, 1.5), (6.5, 19, 1.9), (0.5, 24, 1.6)))]
    g = make_gus(); G = empty("grp"); bu = dish("burger", (0, 0, 0), G, 1.55); vis([o for o in bu.children if o.name.startswith("plate")], False); d = make_biscuit(0.52); d.root.parent = G; ch = dome(1.25, 0.8, 12, parent=G, loc=(0, 0, 3.05)); [cyl("str", 0.012, 1.95, (0.62 * math.cos(a), 0.62 * math.sin(a), 2.12), mat("strg", (0.95, 0.95, 0.95), 0.6), G, seg=6).__setattr__("rotation_euler", (-0.52 * math.sin(a), 0.52 * math.cos(a), 0)) for a in (0.6, 2.2, 3.8, 5.4)]; lamp("AREA", (-1.6, -3.0, 3.2), 60, (1.0, 0.94, 0.86), (-0.6, 0, 2.2), 1.0); P1 = puffs(12, (1, 1, 1), 5, "pf7"); sun = [disc(1.9 * q, (6.0, 40 + i, 10.6), c, e) for i, (q, c, e) in enumerate(((1.0, (1.0, 0.86, 0.3), 2.2), (1.5, (0.62, 0.8, 1.0), 1.0)))]
    def up(t):
        LAND = 0.98; k = min(1.0, max(0, (t - 0.42) / (LAND - 0.42))); z = 5.6 * (1 - k) ** 1.25; q = math.exp(-9 * max(0, t - LAND)) * (t >= LAND); G.location = (0.98, 0.25, 0.68 + z); G.rotation_euler = (0.0, 0.1 * math.sin(t * 5.5) * (t < LAND), 0.0); G.scale = (1 + 0.1 * q, 1 + 0.1 * q, 1 - 0.14 * q); d.place((0, 0.02, 1.95), -0.35); dog_sit(d, t, 0.9, (0, 0, -0.1)); d.face("evil" if t > 0.8 else "joy", t, (-0.5, -0.2))
        o = ramp(t, 1.04, 1.12); fl = 0.03 * math.sin(t * 3.4); g.place((-0.72, 0.1, 0.66 + fl), 0.0); g.pose(armL=(-0.72, 0, 0.42), armR=(-0.72, 0, -0.42), legL=(-1.42, 0, -0.62), legR=(-1.42, 0, 0.62), head=(-0.04 + 0.05 * o, 0, 0.0 + 0.3 * o))
        if t < 1.05: lids(g, t, True)
        else: g.face("stare", t, (0.9 * o, 0.05))
        P1((0.98, 0.0, 0.7), (t - LAND) / 0.6, 0.6); cam((0.05, -5.35 + 0.25 * ramp(t, 0, 1.4), 2.28), (0.08, 0.2, 2.08), 31, 7.0, (-0.5, 0, 2.2)); kick(t, LAND, 0.08, 44)
    return dict(up=up)


def paw(parent=None):
    """The dog's front leg reaching into the picture with a chip.  Origin = the chip."""
    e = empty("paw", (0, 0, 0), parent); C = mat("pwc", (0.88, 0.8, 0.68), 0.75); B = mat("pwl", (0.97, 0.93, 0.86), 0.75); box("pl", (1.5, 0.27, 0.27), (0.98, 0.02, -0.1), C, e, bevel=0.07); box("pp", (0.32, 0.33, 0.32), (0.24, 0.0, -0.08), B, e, bevel=0.09); [box("pt", (0.05, 0.02, 0.1), (0.13, -0.165, 0.0 - 0.09 * i), mat("ptl", (0.6, 0.5, 0.4), 0.8), e, bevel=0.01) for i in range(2)]; c = chip(e, (0, 0, 0), 1.35); c.rotation_euler = (0.15, 0.2, 0.0); return e, c


def face_cu(c1, c2, emit=1.0):
    b = burst(c1, c2, 3.0, 1.95, 28, 9); b.data.materials[0].node_tree.nodes["Principled BSDF"].inputs["Emission Strength"].default_value = emit; b.data.materials[1].node_tree.nodes["Principled BSDF"].inputs["Emission Strength"].default_value = emit; g = make_gus(); g.place((0, 0, 0)); return b, g


def s8():
    """One chip.  Nine and a half seconds, ten, ten and a half."""
    b, g = face_cu((0.16, 0.02, 0.09), (0.3, 0.03, 0.1), 0.9); p, c = paw(); rim((1.7, 1.3, 3.0), 90, (1.0, 0.45, 0.35), (0, 0, 1.95)); lamp("AREA", (-1.2, -2.2, 2.7), 34, (1.0, 0.92, 0.84), (0, 0, 1.95), 0.6); BT = (0.0, 0.42, 0.8, 1.1, 1.32)
    def up(t):
        b.rotation_euler = (0, t * 0.35, 0); q = min([t - x for x in BT if t >= x]); h = math.exp(-8 * q); u = min(1, t / 1.42); w = u ** 1.9; v = 0.006 * math.sin(t * 83) * (0.5 + u); s = 0.012 * math.sin(t * 61) * (0.4 + u); g.pose(head=(0.04 - 0.05 * u, v * 2, v * 3 + 0.05), body_z=s * 0.5); o = ramp(t, 0.62, 1.2); p.location = (0.56 - 0.5 * w, -0.8 + 0.07 * w, 1.56 + 0.13 * w); p.scale = (0.84,) * 3; p.rotation_euler = (0, 0.12 * (1 - w) + 0.02 * math.sin(t * 9), 0)
        g.face("stare", t, (0.85 * (1 - w) + 0.02, -0.62 - 0.25 * w)); g.mouths["open"].hide_render = o < 0.05; g.mouths["flat"].hide_render = o >= 0.05
        g.kids_follow()
        if o >= 0.05: talk_mouth(g, 0.13 + 0.95 * o, z=-0.27)
        g.sweat(t, 1.0); cam((0.02 + v, -2.25 + 0.42 * u - 0.05 * h, 1.93), (0.03, 0, 1.9), 31, 4.0, (0, -0.38, 1.92))
    return dict(up=up)


def s9():
    """11.00"""
    b, g = face_cu((1.0, 0.55, 0.05), (1.0, 0.85, 0.15), 1.35); cr = crumbs(34, 4, "crd"); cs = crumbs(26, 9, "cre"); p, c = paw(); rim((1.7, 1.3, 3.0), 60, (1.0, 0.85, 0.6), (0, 0, 1.95)); cp = cap(g); half = chip(g.head, (0.1, -0.56, -0.27), 1.3, 0.7)
    def up(t):
        b.rotation_euler = (0, t * 1.6, 0); h = math.exp(-10 * t); g.pose(head=(0.1 * h, 0, 0.05)); p.scale = (0.84,) * 3; p.location = (0.34 + 0.6 * t, -0.8, 1.68 - 0.2 * t); c.hide_render = True; half.hide_render = t > 0.13; half.rotation_euler = (0.3, 0.2 + 0.4 * math.sin(t * 50), 0); g.face("joy" if t > 0.12 else "stare", t, (0.0, -0.4)); g.sweat(t, 0); m = W(g.head, (0, -0.52, -0.25)); cr(m, t + 0.02, 0.85); cs(m, t - 0.1, 0.7); cp(1.0 * bump(t, 0.0, 0.25))
        if t <= 0.12: g.mouths["flat"].hide_render = True; g.mouths["open"].hide_render = True; g.kids_follow()
        cam((0.02, -1.78 - 0.18 * (1 - h), 1.93), (0.02, 0, 1.9), 31, 4.0, (0, -0.38, 1.92)); kick(t, 0.0, 0.11, 60)
    return dict(up=up)


def s10():
    """A personal best."""
    lounge(0.5); g = make_gus(); d = make_biscuit(); cf = confetti(); tr = trophy(None, (0, 0, 0), 0.82); crumbs_on(g); party(d.head); party(g.head, 0.68); PM = mat("pod", (1.0, 0.98, 0.94), 0.5); box("pd", (1.35, 0.95, 0.62), (-0.34, 0.0, 0.31), PM, bevel=0.04); box("pd2", (1.4, 1.0, 0.1), (-0.34, 0.0, 0.62), GOLDM, bevel=0.03); text_obj("pdt", "1", 0.5, (-0.34, -0.5, 0.3), mat("sgr", (0.9, 0.04, 0.06), 0.5, emit=0.25), extrude=0.01); box("pe", (1.05, 0.95, 0.34), (0.92, 0.0, 0.17), PM, bevel=0.04); lamp("AREA", (-1.4, -3.2, 3.2), 70, (1.0, 0.94, 0.86), (0, 0, 1.9), 1.0); rim((2.3, 1.4, 3.6), 110)
    def up(t):
        b = abs(math.sin(t * PI * 2 / 1.0)); j = 0.16 * b; g.place((-0.34, 0.0, 0.66 + 0.4 * j), 0.0); k = back(t, 0.05, 0.25); g.pose(armR=(-1.25 * k, 0, 0.1), armL=(0, -0.9 - 0.25 * math.sin(t * 12), 0), head=(-0.08, 0.07 * math.sin(t * 2 * PI), 0.06)); g.face("joy", t); [setattr(q, "hide_render", False) for q in g.tears]; hnd = W(g.sh["R"], (0, 0, -0.98)); tr.location = (hnd.x + 0.0, hnd.y - 0.02, hnd.z - 0.1); tr.rotation_euler = (0, 0.12 * math.sin(t * 2 * PI), 0.2)
        b2 = abs(math.sin(t * PI * 2 + 0.9)); d.place((0.92, 0.05, 0.34 + 0.3 * b2), -0.18); dog_sit(d, t, 1.0, (0, 0.14 * math.sin(t * 7), 0)); [setattr(p, "rotation_euler", (-1.25 + 0.6 * math.sin(t * 25 + i * PI), 0, 0)) for i, p in enumerate(d.legs[:2])]; d.face("joy", t); ears(d, 0.2 + 0.9 * b2); cf(t); cam((0.06, -4.65 + 0.2 * t, 1.95), (0.1, 0.2, 2.16), 31, 6.0, (0, 0, 1.9)); kick(t, 0.0, 0.05, 46)
    return dict(up=up)


def s11():
    """Next year then.  He takes a new board and the film starts again."""
    lounge2(); g = make_gus(); d = make_biscuit(); sg = sign(None); b, _, _ = bag(None, (-0.6, 0.3, 1.0), 0.62); b.rotation_euler = (0, 0.1, 0.2); tr = trophy(None, (0, 0, 0), 0.8); cm = crumbs_on(g); cf = confetti(46, 9, (-1.6, 1.8), (-0.6, 2.4)); OUT, UP = 0.42, 0.95
    def up(t):
        tempt(d, t); cf(1.4 + t); k = ramp(t, OUT, OUT + 0.14); r = ramp(t, 0.55, 0.72); rs = ramp(t, 0.78, UP); u = -(1 - rs); sg.location = (9, 9, 9)
        if t < 0.68: g.place((0.28, 0, 0), -0.1); g.pose(armL=(-0.95 + 0.7 * k, 0, 0.12 - 0.12 * k), armR=(-0.2 - 0.4 * r, 0, 0.0), head=(0.12 + 0.35 * r, 0, 0.0), body_rot=(0.02 + 0.36 * r, 0, 0), body_z=-0.1 * r); g.face("deadpan" if t > 0.2 else "happy", t)
        else: hold(g, sg, u, t)
        q = t - OUT; hnd = W(g.sh["L"], (0, 0, -0.98)); tr.rotation_euler = (0, 0, 0)
        if q < 0: tr.location = (hnd.x - 0.02, hnd.y - 0.06, hnd.z - 0.12)
        else: tr.location = (0.72 + 3.4 * q, -0.45 + 1.2 * q, 1.35 + 3.0 * q - 7 * q * q); tr.rotation_euler = (q * 5, q * 14, 0)
        [setattr(o, "hide_render", t > 1.12) for o in cm]; cam(**LENS_A)
    return dict(up=up)


def build(s):
    r = globals()[f"s{s}"](); flat_all(); return r


if __name__ == "__main__": run(build, DUR)
