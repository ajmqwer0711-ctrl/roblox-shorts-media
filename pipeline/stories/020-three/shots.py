"""Story 020 - MOM COUNTS TO THREE.  A grown man, his dog, his tiny mother.  One.  Two.  Two and a half.  Nobody knows what happens at three, and she does not know either; then HER mother starts counting.
Rewatch details: the red sock left under the sofa in 2 is the one that flies in 8 (it is the goose's sock from 019, the goose sweeps in 5); the photo on the news desk in 6 is the reader's own mother;
the mountain in 3 is made of the things that lie about in 0.  In 15 the smallest mother stands where Mom stood in 0, with her own small number."""
import json, os, sys
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.join(HERE, "..", ".."))
from mama import *  # noqa: F401,F403

P = json.load(open(os.path.join(HERE, "plan.json"))); SC.view_settings.exposure = -0.9
DUR = P["dur"]; D = DUR[SHOT]; T0 = P["starts"][SHOT]


# ---------------- small helpers ----------------
def say(who, t): i = int(round((T0 + t) * FPS)); return P["env"][who][i] if 0 <= i < len(P["env"][who]) else 0.0
def at(line, word=0): return P["line"][line] + P["words"][line][word][0] - T0
def bump(t, a, b): return math.sin(PI * min(max((t - a) / (b - a), 0), 1))
def back(t, a, b, k=1.7): u = min(max((t - a) / (b - a), 0), 1) - 1; return 1 + (k + 1) * u ** 3 + k * u * u
def W(o, p=(0, 0, 0)): bpy.context.view_layer.update(); return (o.root if hasattr(o, "root") else o).matrix_world @ V3(p)
def vis(objs, on): [setattr(o, "hide_render", not on) for o in objs]
def fill(loc=(-1.4, -3, 2.4), e=40, col=(1.0, 0.92, 0.84), to=(0, 0, 1.2), s=0.9): return lamp("AREA", loc, e, col, to, s)
def rim(loc=(2.6, 2.4, 3.6), e=170, col=(1.0, 0.82, 0.6), to=(0, 0, 1.6), s=1.2): return lamp("AREA", loc, e, col, to, s)
def cap(c): q = [o for o in c.head.children if o.name.startswith(("Gus_cap", "Gus_brim"))]; z = [o.location.z for o in q]; return lambda k: [setattr(o.location, "z", a + 0.22 * k) for o, a in zip(q, z)]


def count(m, k=1.0, n=1, side="R", t=0.0, head=(0, 0, 0), other=0.0):
    """The pose: one arm straight up, one finger out, the other hand on the hip."""
    sg = 1 if side == "R" else -1; up = (-2.95 * k, 0.12 * sg * k, 0); hip = (0.35, 0.55 * sg, 0); a = {"armR": up, "armL": hip} if side == "R" else {"armL": up, "armR": hip}; m.finger(side, n); m.pose(head=head, body_z=0.008 * math.sin(t * 3), **a)


SK = 0.44; MOM0 = ((0.36, -0.45, 0), -0.55); CAM0 = dict(loc=(-0.02, -3.8, 1.52), target=(0.06, 0.5, 1.3), lens=31, fstop=5.0, focus=(0.36, -0.6, 1.0)); NUM0 = ((0.7, 0.95, 0), 2.45, -0.1)  # where Mom, the camera and the number stand in the first picture; 15 echoes it
def ceiling(): box("ceil", (14, 12, 0.2), (0, 0.5, 4.45), mat("ceil", (0.93, 0.95, 0.92), 0.9)); cyl("plm", 0.03, 0.5, (0, 0.9, 4.15), BLACK, seg=8); cyl("pls", 0.42, 0.3, (0, 0.9, 3.85), mat("pls", (1.0, 0.75, 0.2), 0.6, emit=0.3), r2=0.2, seg=28)
def kneel(c, loc, rz=0.0, **k): c.place((loc[0], loc[1], loc[2] - 0.72 * c.root.scale[0]), rz); c.pose(legL=(1.5, 0, 0), legR=(1.5, 0, 0), **k)


# ---------------- the shots ----------------
def s0():
    """ONE."""
    lounge(0.5); ms = Mess(); g = make_gus(); d = make_biscuit(); m = make_mama(SK); n = numeral("1", NUM0[1]); HIT = 0.125; b, _, _ = bag(None, (0, 0, 0), 0.62); c1 = chip(g.head, (0.06, -0.62, -0.24), 0.6); c1.rotation_euler = (0.9, 0, 0.3); c2 = chip(d.head, (0.0, -0.76, -0.27), 0.6); c2.rotation_euler = (0.9, 0, -0.2); fill((0.2, -2.6, 2.0), 22, (1, 0.95, 0.9), (0.4, -0.4, 1.0), 0.7); rim((2.2, 0.8, 3.4), 70, to=(0.4, 0, 1.0))
    def up(t):
        q = t - HIT; h = math.exp(-9 * max(0, q)) * (q >= 0); n.location = (NUM0[0][0], NUM0[0][1], 26 * q * q if q < 0 else 0.0); n.rotation_euler = (0, 0.03 * h * math.cos(q * 45), NUM0[2]); ms.up(q); hop = 0.16 * bump(q, 0, 0.3) * (q >= 0)
        g.place((-0.55, 1.22, 0.05 + hop), 0.2); g.pose(armL=(-0.95, 0, -0.45), armR=(-1.35, 0, 0.5), legL=(-1.42, 0, 0.12), legR=(-1.42, 0, -0.12), head=(0.04 - 0.08 * h, 0, 0.1)); g.face("stare", t, (0.8, -0.35)); g.sweat(t, 0.6 * ramp(t, 0.3, 0.7)); b.location = (-0.2, 0.62, 1.12 + hop); b.rotation_euler = (-0.1, 0.05, 0.1)
        d.place((-0.92, -0.08, 0.8 * hop), 0.85); dog_sit(d, t, 0.0, (0.05, 0, 0.05)); d.face("stare", t, (0.7, -0.1)); ears(d, 0.2 + 2.5 * hop); m.place(*MOM0); count(m, 1.0, 1, "L", t); m.face("angry", t, (0, 0)); k = say("M", t); k >= 0.12 and talk_mouth(m, k); cam(**CAM0); kick(t, HIT, 0.1, 50)
    return dict(up=up)


def s1():
    """Two chips fall."""
    lounge(0.45); g = make_gus(); d = make_biscuit(); c1 = chip(g.head, (0.05, -0.63, -0.3), 0.85); c2 = chip(d.head, (0.0, -0.8, -0.34), 0.85); rim((2.0, 0.6, 3.6), 70, to=(0, 1.2, 1.9)); fill((-0.8, -1.8, 2.5), 22, to=(0, 1.2, 1.9)); F = 0.36
    def up(t):
        q = max(0, t - F); o = ramp(t, F - 0.03, F + 0.06); j = 0.01 * math.sin(t * 60) * o; g.place((-0.44, 1.2, 0.05), 0.06); g.pose(armL=(-0.8, 0, -0.3), armR=(-0.8, 0, 0.3), legL=(-1.42, 0, 0), legR=(-1.42, 0, 0), head=(0.02, j, -0.04)); g.face("stare", t, (0.25, -0.45)); talk_mouth(g, 0.2 + 0.55 * o, z=-0.26); g.sweat(t, ramp(t, 0.25, 0.6))
        d.place((0.5, 1.28, 0.62), -0.1); dog_sit(d, t, 0.0, (0.03, j, 0.05)); d.face("stare", t, (-0.05, -0.45)); ears(d, 0.12)
        for c, l, r, w in ((c1, (0.05, -0.6, -0.36), (0.4, 0.12, 0.1), 5), (c2, (0.0, -0.78, -0.4), (0.4, -0.12, -0.1), -6)): c.location = (l[0], l[1] - 0.25 * q, l[2] - 6.2 * q * q); c.rotation_euler = (r[0] + w * q, r[1] + 3 * q, r[2])
        cam((-0.02, -1.72 + 0.12 * t, 1.92), (-0.02, 1.2, 1.76), 31, 4.0, (0, 0.8, 1.9))
    return dict(up=up)


def s2():
    """The dog cleans the floor.  And the ceiling."""
    lounge(0.5); ceiling(); lamp("AREA", (-1.3, -3.2, 3.2), 150, (1.0, 0.95, 0.88), (0, 1.5, 2.0), 1.6); lamp("AREA", (0.2, -2.6, 0.9), 60, (1.0, 0.96, 0.9), (0, 1.5, 3.8), 1.6); ms = Mess(1.0, 7, True); G = empty("vd"); v, sw = vacuum(G, (0, -0.55, 0)); d = make_biscuit(0.62); d.root.parent = G; P1 = [puffs(8, (0.92, 0.9, 0.86), 3 + i, "vp" + str(i)) for i in range(4)]; TF = 0.52; TC = 0.64
    def up(t):
        fl = t < TF + 0.06; k = t / TF if fl else (t - TC) / 0.5; x = lerp(-2.3, 2.5, k) if fl else lerp(2.5, -2.3, k); G.location = (x, 0.2, 0.0) if fl else (x, 0.35, 4.35); G.rotation_euler = (0, 0, PI2) if fl else (math.pi, 0, PI2); a = math.sin(t * 50); d.place((0, 0.42, 0.0), 0.0); d.pose(t, 0.0, (1.05, 0.05 * a, 0), (-1.2, -1.2, 0.25 + 0.75 * a, 0.25 - 0.75 * a), 0.25, (-1.05, 0, 0)); d.face("scream", t, (0, 0)); ears(d, 1.6 + 0.2 * a); v.rotation_euler = (0.05 * a, 0, 0)
        for o, l, r, kk, w in ms.I: u = min(1, max(0, (x - l[0] + 0.1) / 0.5)) if fl else 1; o.scale = (max(1e-3, 1 - u),) * 3; o.location = (l[0] + 0.5 * u, lerp(l[1], 0.2, u), l[2] + 0.1 * u)
        for i, p in enumerate(P1): u = (t * 5 + i / 4) % 1.0; p((x - (0.7 + 0.9 * u) * (1 if fl else -1), 0.2, 0.15 if fl else 4.2), 0.05 + 0.9 * u, 0.42)
        cam((0.0, -4.25, 2.2), (0, 0.6, 2.2), 31, 6.0, (0, 0.2, 2.0)); kick(t, 0.0, 0.03, 70); kick(t, TC, 0.03, 70)
    return dict(up=up)


def s3():
    """Everything he owns goes into one wardrobe."""
    lounge(0.5, sofa=False, frames=False); e, R, L = wardrobe((0.05, 2.3, 0), 2.15, 3.4, 1.3); H = empty("hill"); g = make_gus(); rim((2.3, -0.4, 3.6), 80, to=(0, 1.2, 1.6)); SL = 0.5; cp = cap(g); inside = empty("ins", (0.05, 2.05, 0.1))
    for i, (x, z, r) in enumerate(((0, 0.75, 0.75), (-0.45, 1.25, 0.6), (0.45, 1.3, 0.6), (0, 1.75, 0.6), (0.05, 2.2, 0.42))): rags(H, (x, 0, z - 0.25), 10, r, i + 1, 0.7, 0.3)
    pizza(H, (-0.35, -0.42, 1.35), 0.4, 0.7).rotation_euler = (0.9, 0.3, 0.4); plates(H, (0.15, -0.1, 2.55), 6); can(H, (0.6, -0.4, 1.6), 0); can(H, (-0.7, -0.35, 1.0), 1); o = empty("bl5", (0.35, -0.5, 1.0), H); sphere("bl0", (0.2,) * 3, (0, 0, 0), mat("bll", (0.95, 0.42, 0.08), 0.7), o); bag(H, (-0.1, -0.55, 0.95), 0.5)[0].rotation_euler = (0.2, 0.3, 0)
    S_ = [rags(inside, (0, -0.35, z), 6, 0.3, i + 3, 0.4, 0.2) for i, z in enumerate((0.3, 0.9, 1.5, 2.1, 2.6))]; P1 = puffs(16, (0.95, 0.93, 0.9), 5, "wpf"); sl = Loft("slv", [(0, 0, 0), (0.0, -0.25, -0.02), (0.02, -0.42, -0.12), (0.03, -0.5, -0.3)], (0.1, 0.1, 0.09, 0.085), [(0, mat("clth2", CLOTHES[2], 0.95))], None); sl.o.location = (0.05, 1.72, 2.72)
    def up(t):
        a = t < SL; q = max(0, t - SL); show(H, a); show(inside, not a); show(sl.o, not a); br = abs(math.sin(q * 15)) * math.exp(-0.5 * q)
        if a:
            u = ramp(t, 0.0, 0.32); w = ramp(t, 0.3, SL); H.location = (lerp(-2.7, 0.05, u), lerp(0.55, 2.2, w), 0.05 + 0.1 * abs(math.sin(t * 32))); H.scale = (1 - 0.15 * w,) * 3; runn(g, t, 2.6); g.place((lerp(-2.7, 0.05, u), lerp(0.62, 1.2, w), 0), PI2 * 0.8 * (1 - w) + math.pi * w); g.face("stare", t); [setattr(p.rotation_euler, "z", sg * 2.0) for p, sg in ((R, 1), (L, -1))]
        else:
            o = (0.05 + 0.17 * br) * ramp(q, 0.05, 0.12); R.rotation_euler.z = o; L.rotation_euler.z = -o * 0.8; v = 0.02 * math.sin(t * 70); g.place((0.05 + v * 0.4, 1.17 - 0.2 * br, 0.0), v); g.pose(armL=(0, -1.38 + v, 0), armR=(0, 1.38 + v, 0), legL=(-0.34 - 0.1 * br, 0, 0.08), legR=(-0.34 - 0.1 * br, 0, -0.08), head=(-0.05 + 0.1 * br, v, 0), body_rot=(-0.12, 0, 0)); g.face("scream" if q < 0.16 else "stare", t, (0.0, 0.1)); g.sweat(t, 1.0); cp(0.8 * bump(q, 0, 0.22))
        P1((0.05, 1.3, 1.3), q / 0.42 if not a else 0, 1.5); cam((0.05, -3.35, 1.85), (0.05, 1.5, 1.85), 31, 6.0, (0, 1.0, 1.9)); kick(t, SL, 0.1, 50)
    return dict(up=up)
def runn(c, t, sp=2.2, lean=0.2): s = math.sin(t * 9 * sp); c.pose(armL=(-1.4, 0, -0.2), armR=(-1.4, 0, 0.2), legL=(-s, 0, 0), legR=(s, 0, 0), body_z=0.08 * abs(math.cos(t * 9 * sp)), body_rot=(lean, 0, 0))


def shadow(s=1.5, loc=(-0.7, 3.62, 0), fing="R"):
    """Her shadow on the wall: a flat dark copy of her, its eyes glow."""
    m = make_mama(s); K = mat("shdw", (0.004, 0.006, 0.016), 1.0, spec=0.0); G = mat("shde", (1.0, 0.25, 0.08), 1, emit=5.0); m.face("angry", 0.5); m.place(loc, 0.0); m.root.scale = (s, 0.012, s)
    for o in m.root.children_recursive:
        if o.type in ("MESH", "CURVE"): e = o.name.startswith("mw") or o.name.startswith("ma"); o.data = o.data.copy(); o.data.materials.clear(); o.data.materials.append(G if o.name.startswith("mw") else K)
    return m


def s4():
    """TWO.  The sky goes dark."""
    lounge(0.02, sofa=False, frames=False); BG.inputs[0].default_value = (0.02, 0.03, 0.08, 1); BG.inputs[1].default_value = 0.45; vis([o for o in bpy.data.objects if o.name.startswith("dayglass")], False); m = make_mama(SK); n = numeral("2", 1.6, col=(0.95, 0.02, 0.03), emit=0.8); sh = shadow(); WL = lamp("AREA", (-0.5, 1.5, 0.25), 330, (1.0, 0.5, 0.26), (-0.5, 3.85, 3.0), 1.6); lamp("SPOT", (0.25, -1.5, 0.1), 130, (1.0, 0.72, 0.5), (0.1, 0.0, 0.95), 0.08).data.spot_size = 0.9; FL = lamp("AREA", (2.7, -0.4, 5.6), 0, (0.75, 0.85, 1.0), (0, 0.6, 1.2), 1.2); lamp("AREA", (-1.6, -2.6, 2.6), 24, (0.6, 0.7, 1.0), (0, 0, 1.0), 1.2); h = at(1) - 0.02; W2 = [o for o in bpy.data.objects if o.name.startswith("winglass")]; WM = W2[0].data.materials[0].node_tree.nodes["Principled BSDF"].inputs["Emission Strength"]
    def up(t):
        q = t - h; f = 1.0 if 0.0 <= q < 0.06 or 0.13 <= q < 0.2 else 0.25 * math.exp(-7 * (q - 0.2)) if q >= 0.2 else 0.0; FL.data.energy = 800 * f; WM.default_value = 1.2 + 14 * f; WL.data.energy = 330 * (1 + 0.12 * math.sin(t * 37)) * (0.35 + 0.65 * (q >= 0)); n.location = (0.7, 0.95, 40 * q * q if q < 0 else 0.0); n.rotation_euler = (0, 0, -0.12); u = ramp(t, 0, D)
        m.place((0.12, 0.0, 0), -0.1); count(m, 1.0, 2, "R", t, (-0.06, 0, 0.0)); m.face("angry", t, (0, -0.1)); k = say("M", t); k >= 0.12 and talk_mouth(m, k); g = 1.0 + 0.1 * u + 0.05 * bump(q, 0, 0.2) * (q > 0); sh.root.scale = (1.5 * g, 0.012, 1.5 * g); count(sh, 1.0, 2, "R", t); cam((0.0, -2.9 + 0.35 * u, 0.42), (0.02, 1.2, 1.72), 25, 6.0, (0.1, -0.2, 1.0)); kick(t, h, 0.13, 46)
    return dict(up=up)


def moonface(loc, r=2.4):
    """The moon has eyes, too."""
    e = empty("mnf", loc); e.scale = (r,) * 3; sphere("mn0", (1, 0.3, 1), (0, 0, 0), mat("mnm", (1.0, 0.93, 0.7), 1, emit=1.5), e, seg=40); [sphere("mn1", (0.13 * q, 0.03, 0.13 * q), (x, -0.27, z), mat("mnc", (0.95, 0.85, 0.58), 1, emit=1.2), e, seg=18) for x, z, q in ((-0.62, 0.42, 1.0), (0.6, -0.55, 1.3), (-0.45, -0.62, 0.8))]; E = []
    for x in (0.3, -0.3): sphere("mn2", (0.23, 0.05, 0.28), (x, -0.3, 0.12), mat("mnw", (1, 1, 1), 1, emit=2.6), e, seg=24); E.append(sphere("mn3", (0.09, 0.04, 0.11), (x, -0.36, 0.12), mat("mnk", (0.01, 0.01, 0.02), 1), e, seg=18))
    mo = sphere("mn4", (0.09, 0.03, 0.07), (0, -0.32, -0.3), mat("mnk", (0.01, 0.01, 0.02), 1), e, seg=18); return e, E, mo


def s5():
    """The whole street has heard it."""
    sky17("night", moon=None); snowground(mat("snown", (0.6, 0.68, 0.95), 0.9)); lamp("AREA", (-5, -9, 7), 420, (0.66, 0.76, 1.0), (0, 1, 1.4), 4); lamp("AREA", (6, 3, 7), 260, (0.6, 0.68, 1.0), (0, 2, 1.4), 2.5); lamp("AREA", (-1.4, -3.4, 3.4), 170, (1.0, 0.86, 0.7), (0.1, 1.6, 1.0), 1.4); HS = (((-2.15, 6.0, 0.0), 3.5, 2.5, (0.72, 0.36, 0.32)), ((2.1, 6.6, 0.0), 3.8, 2.9, (0.32, 0.45, 0.68)), ((-4.6, 12.0, 1.6), 4.0, 2.8, (0.8, 0.62, 0.36)), ((-0.1, 12.5, 1.6), 4.0, 2.6, (0.42, 0.56, 0.48)), ((4.6, 12.0, 1.6), 4.2, 3.0, (0.66, 0.5, 0.66)), ((-2.6, 19.0, 3.8), 4.2, 2.8, (0.72, 0.36, 0.32)), ((2.6, 19.0, 3.8), 4.4, 3.0, (0.32, 0.45, 0.68))); WN = []; box("hil", (90, 7, 6), (0, 13.5, -1.42), SNOW); box("hil", (90, 7, 6), (0, 20.5, 0.78), SNOW)
    for i, (l, w, h, c) in enumerate(HS):
        cottage(l, w, h, 3.2, c, (0, 0)); M = mat(f"wl{i}", (1.0, 0.72, 0.32), 1, emit=0.0); [plane("wlp", w * 0.22, 0.86, (l[0] + x * w * 0.24, l[1] - 1.69, l[2] + h * 0.52), M) for x in (1, -1)]; WN.append((M.node_tree.nodes["Principled BSDF"].inputs, 0.12 + 0.075 * i, lamp("AREA", (l[0], l[1] - 2.1, l[2] + 1.4), 0, (1.0, 0.72, 0.35), (l[0], l[1] - 6, 0), 1.4) if i < 2 else None))
    C = [make_sleeper(i, s) for i, s in ((0, 0.62), (1, 0.6), (2, 0.55))]; B = [broom(c.body, (0, -0.62, 1.45), 1.35) for c in C]; AT = ((-1.0, 1.5, 0.35), (1.08, 1.9, -0.4), (0.12, 3.6, 0.1)); go = Goose(0.62); gb = broom(go.h, (0.0, -0.36, -0.02), 0.8); mo, E, mm = moonface((2.7, 40, 19.2), 3.3); dust = [puffs(9, (0.9, 0.94, 1.0), 5 + i, "sdp" + str(i)) for i in range(3)]
    def up(t):
        for I, a, l in WN: o = t >= a; I["Emission Strength"].default_value = (2.4 + 2.0 * math.exp(-14 * (t - a))) if o else 0.25; I["Base Color"].default_value = (1.0, 0.72, 0.32, 1) if o else (0.05, 0.07, 0.2, 1); I["Emission Color"].default_value = I["Base Color"].default_value[:]; l and setattr(l.data, "energy", 130 * o)
        for i, (c, b, (x, y, rz)) in enumerate(zip(C, B, AT)): s = math.sin(t * 30 + i * 2); k = ramp(t, 0.12 + 0.1 * i, 0.3 + 0.1 * i); c.place((x + 0.12 * s, y + 2.2 * (1 - k), 0), rz + 0.28 * s); c.pose(armL=(-0.95, 0, -0.5), armR=(-0.95, 0, 0.5), legL=(0.2 * s, 0, 0), legR=(-0.2 * s, 0, 0), body_rot=(0.16, 0, 0), body_z=0.05 * abs(s)); c.face("stare", t, (0, -0.2)); b.rotation_euler = (0.25, 0.5 * s, 0); u = (t * 6 + i / 3) % 1; dust[i]((x + 0.5 * math.copysign(u, s), y - 0.75, 0.05), 0.05 + 0.9 * u, 0.32)
        s = math.sin(t * 24); go.root.location = (-0.05 + 0.3 * t, -0.75, 0); go.root.rotation_euler = (0, 0, 0.35 + 0.25 * s); go.up(t, lid=0.5, step=1.6, head=(0.1 * s, -0.5, 0.86), look=(0.1, 0, 0.45 * s)); gb.rotation_euler = (0.0, PI2 - 0.42 + 0.2 * s, 0)
        k = ramp(t, 0.92, 1.28); lk = ramp(t, 0.62, 0.72); mo.location.z = 19.2 - 9.5 * k; [setattr(e, "location", (x - 0.09 * lk, -0.36, 0.12 - 0.12 * lk)) for e, x in zip(E, (0.3, -0.3))]; mm.scale = (0.09 + 0.04 * lk, 0.03, 0.07 + 0.09 * lk); cam((0.0, -4.7 + 0.25 * t, 1.75), (0.05, 5.0, 2.65), 27, 8.0, (0, 1.5, 1.2))
    return dict(up=up)


def s6():
    """BREAKING NEWS.  He has a mother, too."""
    BG.inputs[0].default_value = (0.012, 0.03, 0.1, 1); BG.inputs[1].default_value = 1.0; N = mat("stb", (0.02, 0.07, 0.3), 0.6); box("st0", (12, 0.2, 9), (0, 3.4, 3), N); box("st1", (12, 12, 0.1), (0, 0, -0.05), mat("stfl", (0.03, 0.06, 0.18), 0.25)); [box("st2", (0.12, 0.1, 8), (x, 3.2, 3), mat("stl2", (0.1, 0.55, 1.0), 1, emit=2.2)) for x in (-1.75, 1.75)]; RD_ = mat("brk", (0.85, 0.01, 0.03), 0.5, emit=0.35); W_ = mat("brw", (1, 1, 1), 0.6, emit=0.5); box("dk0", (3.6, 0.95, 1.18), (0, 0.1, 0.59), mat("dsk", (0.05, 0.1, 0.34), 0.4), bevel=0.04); box("dk1", (3.8, 1.1, 0.1), (0, 0.1, 1.22), mat("dskt", (0.75, 0.82, 0.95), 0.25), bevel=0.03)
    box("lt0", (2.62, 0.07, 0.42), (0, -0.46, 0.95), RD_, bevel=0.02); text_obj("lt1", "BREAKING NEWS", 0.33, (0, -0.51, 0.95), W_, extrude=0.008).data.offset = 0.004; box("lt2", (2.62, 0.07, 0.46), (0, -0.46, 0.5), W_, bevel=0.02); text_obj("lt3", "SHE SAID TWO", 0.36, (0, -0.51, 0.5), mat("ltk", (0.02, 0.02, 0.05), 0.7), extrude=0.008).data.offset = 0.006
    box("sc0", (2.5, 0.14, 2.0), (0, 2.9, 3.6), mat("scf", (0.8, 0.86, 0.95), 0.3, metal=0.4), bevel=0.05); box("sc1", (2.3, 0.1, 1.8), (0, 2.84, 3.6), mat("scr", (0.5, 0.01, 0.03), 0.9, emit=0.5)); mm = make_mama(0.62); mm.place((-0.42, 2.45, 2.62), 0.0); mm.pose(armL=(-2.95, -0.1, 0), armR=(0.3, 0.5, 0)); mm.finger("L", 2); mm.face("angry", 0.5); numeral("2", 1.25, None, (0.72, 2.7, 2.98)); vis([o for o in mm.root.children_recursive if "_leg" in o.name or "_shoe" in o.name], False)
    a = make_anchor(0.8); ph = empty("pho", (0.98, -0.12, 1.27)); box("ph0", (0.5, 0.05, 0.56), (0, 0, 0.28), GOLDM, ph, bevel=0.02); box("ph1", (0.42, 0.03, 0.48), (0, -0.02, 0.28), mat("phb", (0.55, 0.8, 0.95), 0.7), ph); hd = empty("phh", (0, -0.03, 0.26), ph); box("ph2", (0.2, 0.05, 0.19), (0, 0, 0), SKIN, hd, bevel=0.05); box("ph3", (0.22, 0.06, 0.07), (0, 0, 0.1), mat("Mama0hair", (0.34, 0.2, 0.13), 0.55), hd, bevel=0.02); [cyl("ph4", 0.032, 0.075, (x, -0.02, 0.14), mat("curlr", (0.05, 0.62, 0.95), 0.45), hd, rot=(0, PI2, 0), seg=12) for x in (-0.075, 0, 0.075)]; [ring("ph5", 0.045, (x, -0.035, 0.01), BLACK, hd, 0.008) for x in (0.05, -0.05)]; box("ph6", (0.3, 0.04, 0.1), (0, 0, -0.15), mat("mamapink", DRESS[0], 0.8), hd, bevel=0.02)
    pp = [box("ppr", (0.42, 0.012, 0.54), (0, 0, 0), WHITE_) for _ in range(5)]; lamp("AREA", (-1.6, -3.6, 3.4), 330, (1, 0.96, 0.92), (0, 0.8, 1.9), 1.2); lamp("AREA", (2.4, 2.2, 4.2), 160, (0.4, 0.65, 1.0), (0, 0.6, 2.0), 1.2); hand = empty("hnd", (0, 0, 0)); box("hn0", (0.36, 0.38, 0.5), (0, 0, 0), SKIN, hand, bevel=0.06); box("hn1", (0.38, 0.4, 0.5), (0, 0, -0.45), mat("Anchortop", (0.035, 0.06, 0.17), 0.6), hand, bevel=0.05)
    def up(t):
        k = ramp(t, 0.5, 0.74); a.place((-0.1, 1.05, 0.24 - 2.1 * k), 0.0); v = 0.03 * math.sin(t * 62); a.pose(armL=(-0.95 + v - 1.7 * k, 0, -0.35 * (1 - k)), armR=(-0.95 - v - 1.7 * k, 0, 0.35 * (1 - k)), head=(0.02, 0, v)); a.face("stare" if t > 0.12 else "neutral", 0.5, (0, 0.05)); t < 0.4 and talk_mouth(a, 0.45 + 0.4 * math.sin(t * 40))
        for i, p in enumerate(pp): q = max(0, t - 0.5); p.location = (-0.1 + (i - 2) * (0.012 + 0.75 * q), 0.34 - 0.02 * i - 0.3 * q, 1.58 + v + (3.4 - 0.3 * i) * q - 5.5 * q * q); p.rotation_euler = (-0.35 + q * (3 + i), q * (i - 2) * 2, 0.05 * i + q * i)
        h = ramp(t, 0.86, 1.0) * (1 - ramp(t, 1.24, 1.4)); f = ramp(t, 1.02, 1.1); hand.location = (0.98 - 0.05 * f, 0.55 - 0.12 * f, 0.72 + 1.16 * h - 0.32 * f * (h > 0.5)); hand.rotation_euler = (0.55 * f, 0, 0); ph.rotation_euler = (PI2 * f, 0, 0); cam((0.0, -4.55 + 0.15 * t, 1.95), (0, 0.9, 2.05), 31, 7.0, (0, 0.4, 1.9)); kick(t, 1.1, 0.03, 60)
    return dict(up=up)


def s7():
    """TWO... AND A HALF."""
    b = burst((0.1, 0.0, 0.03), (0.2, 0.01, 0.05), 2.0, 1.15, 28, 7); [setattr(m.node_tree.nodes["Principled BSDF"].inputs["Emission Strength"], "default_value", 0.8) for m in b.data.materials]; m = make_mama(1.0); L_ = lenses(m); K = dict(col=(0.95, 0.0, 0.03), edge=(1, 1, 1), emit=0.7); g2 = numeral("2", 0.29, m.head, (-0.23, -0.545, -0.085), **K); gh = numeral("½", 0.215, m.head, (0.232, -0.545, -0.05), **K); lamp("AREA", (-1.6, -2.6, 1.6), 60, (1.0, 0.62, 0.5), (0, 0, 2.4), 0.9); lamp("AREA", (1.8, 1.0, 4.4), 130, (1.0, 0.35, 0.3), (0, 0, 2.5), 1.0); lamp("AREA", (0.4, -2.8, 4.2), 45, (1, 0.95, 0.9), (0, 0, 2.4), 1.2); A = at(2) - 0.02; B_ = at(2, 3) - 0.03; gl = [sphere("gln", v, (0, -0.6, 0), mat("gln", (1, 1, 1), 1, emit=9.0), m.head, seg=8) for v in ((0.4, 0.01, 0.02), (0.02, 0.01, 0.4))]
    def up(t):
        b.rotation_euler = (0, 0.25 * t, 0); m.place((0, 0, 0), 0.0); k = say("M", t); m.pose(head=(0.06 - 0.05 * ramp(t, 0, 0.3), 0, 0.02)); m.face("angry", t, (0, 0)); k >= 0.12 and talk_mouth(m, k)
        for o, g, a in ((L_[1], g2, A), (L_[0], gh, B_)): u = back(t, a, a + 0.12, 2.2) if t >= a else 0; o.scale = (0.225 * max(1e-3, u),  0.012, 0.225 * max(1e-3, u)); o.hide_render = t < a; g.scale = (max(1e-3, u),) * 3; show(g, t >= a)
        q = min([t - a for a in (A, B_) if t >= a] or [9]); x = 0.32 if t >= B_ else -0.14; s = max(0, 1 - q / 0.22); [setattr(o, "location", (x, -0.62, 0.18)) for o in gl]; [show(o, s > 0.05) for o in gl]; gl[0].scale = (0.42 * s + 1e-3, 0.01, 0.02); gl[1].scale = (0.02, 0.01, 0.42 * s + 1e-3); cam((0.0, -2.2 + 0.2 * ramp(t, 0, D), 2.42), (0, 0, 2.42), 31, 5.6, (0, -0.5, 2.5)); kick(t, A, 0.03, 60); kick(t, B_, 0.05, 60)
    return dict(up=up)


def smile(c): [setattr(m, "hide_render", True) for m in c.mouths.values()]; c.mouths["smile"].hide_render = False


def s8():
    """The last sock, very slowly."""
    lounge(0.5, sofa=False); g = make_gus(); d = make_biscuit(); hm = hamper((0.46, -0.95, 0), 0.82); K = Sock(None, (0, 0, 0), 0.95, "hang"); fill((-1.2, -3.0, 2.6), 60, (1, 0.95, 0.9), (0, 0, 1.4), 1.0); rim((2.4, 1.6, 3.4), 130, to=(0, 0, 1.4)); DR = [sphere("sdr", (0.03, 0.03, 0.045), (0, 0, 0), TEAR, seg=12) for _ in range(9)]; r = random.Random(5); DP = [(r.uniform(-0.95, 0.75), r.uniform(-0.9, 0.2), r.uniform(1.0, 2.3)) for _ in DR]; cp = cap(g)
    def up(t):
        u = t / D; g.place((-0.46, 1.75 - 0.42 * u, 0.86 + 0.16 * math.sin(u * 2.4)), 0.06); g.pose(armL=(-2.75, 0, -0.12), armR=(-2.95, 0, 0.1), legL=(0.35 + 0.2 * u, 0, 0), legR=(0.1 - 0.2 * u, 0, 0), head=(-1.12, 0, 0.04), body_rot=(1.24 + 0.08 * u, 0, 0)); g.face("scream", 0.5, (0.35, 0.5 - 0.9 * u)); g.sweat(t * 0.12, 1.0); cp(0.55)
        d.place((0.8, 1.2 - 0.42 * u, 0.42 + 0.22 * math.sin(0.4 + u * 1.9)), -0.16); d.pose(t * 0.1, 0.0, (-0.1, 0, 0.1), (-1.35, -1.15, 1.25, 1.05), 0, (-0.12, 0, 0)); d.face("scream", 0.5, (-0.2, 0.4 - 0.8 * u)); ears(d, 1.7)
        K.e.location = (-0.12 + 0.46 * u, -0.86 - 0.06 * u, 2.98 - 1.36 * u ** 1.2); K.e.rotation_euler = (0.2, 0.7 - 1.5 * u, 0.3 + 0.5 * u); K.flop(0.16 * math.sin(3 * u), 0.05, 0.12 * math.cos(4 * u))
        for o, (x, y, z) in zip(DR, DP): o.location = (x, y - 0.1 * u, z + 0.1 * u - 0.12 * u * u)
        cam((-0.02 + 0.06 * u, -3.45 + 0.25 * u, 1.42), (0.02, 0.2, 1.42), 31, 7.0, (0, -0.5, 1.5))
    return dict(up=up)


def s9():
    """It lands.  Everything shines."""
    lounge(0.62, sofa=False); g = make_gus(); d = make_biscuit(); hm = hamper((0.2, -0.55, 0), 1.0); K = Sock(None, (0, 0, 0), 0.95, "hang"); G = gleam(11, 5, (-1.2, 1.2), (-0.6, 1.5), (0.6, 2.7), 0.26); L_ = 0.17; fill((0.4, -3.0, 2.8), 50, (1, 0.97, 0.92), (0.1, 0, 0.8), 1.0)
    def up(t):
        q = t - L_; h = math.exp(-10 * max(0, q)) * math.cos(q * 40) * (q >= 0); hm.scale = (1 + 0.1 * h, 1 + 0.1 * h, 1 - 0.14 * h); K.e.location = (0.22, -0.72, 0.98 + 7.0 * max(0, -q) - 0.03 * h); K.e.rotation_euler = (0.15, 0.25 + 2.0 * max(0, -q), 0.1); K.flop(-0.05, -0.22, 0.1 + 0.06 * h); G(q - 0.08); o = ramp(t, 0.34, 0.5)
        g.place((-0.78, 2.1, 0.32), 0.14); g.pose(armL=(-2.7, 0, 0.3), armR=(-2.9, 0, -0.1), head=(-1.42 + 0.12 * o, 0, 0.1), body_rot=(1.42, 0, 0)); g.face("stare" if t < 0.42 else "joy", t, (0.5, -0.2)); g.sweat(t, 1.0); d.place((1.02, 0.95, 0), -0.4); d.lie(t, 0.0, (0.12 - 0.12 * o, 0, 0.1)); d.face("stare" if t < 0.42 else "joy", t, (-0.4, -0.2)); ears(d, 0.3 + 0.9 * bump(t, L_, 0.42)); cam((0.05, -3.5, 1.42), (0.08, 0.2, 0.98), 31, 6.0, (0.1, -0.5, 0.9)); kick(t, L_, 0.04, 50)
    return dict(up=up)


def s10():
    """Good boy."""
    lounge(0.58, sofa=False); g = make_gus(); m = make_mama(SK); d = make_biscuit(0.8); G = gleam(8, 8, (-1.2, 1.2), (0.6, 2.6), (1.3, 3.0), 0.2); fill((0.2, -2.8, 2.4), 34, (1, 0.96, 0.9), (0, 0, 1.2), 0.9); rim((2.2, 1.0, 3.2), 60, to=(0, 0, 1.2)); A = at(3)
    def up(t):
        G(t + 0.3); p = bump(t, 0.12, 0.34) + bump(t, 0.42, 0.62) + bump(t, 0.7, 0.9); v = 0.012 * math.sin(t * 66); kneel(g, (-0.46, 0.3, 0), 0.5, armL=(-0.25, 0, 0), armR=(-0.25, 0, 0), head=(0.1 + 0.05 * p, v, 0.12)); g.face("stare", t, (0.5, -0.35)); smile(g); g.sweat(t, 1.0)
        m.place((0.3, -0.12, 0.09), -0.82); m.pose(armR=(-2.3 + 0.3 * p, 0, 0.32), armL=(0.3, -0.5, 0), head=(-0.18, 0, -0.05), body_z=0.03 * p); m.finger("R", 0); m.face("happy", t); k = say("M", t); k >= 0.12 and talk_mouth(m, k); d.place((0.92, 0.62, 0), -0.55); dog_sit(d, t, 0.8, (0, 0.05 * math.sin(t * 14), 0)); d.face("happy", t, (-0.5, 0)); d.tongue.hide_render = False; cam((0.08, -2.9 + 0.1 * t, 1.36), (0.08, 0.2, 1.08), 31, 4.5, (0, -0.2, 1.2))
    return dict(up=up)


def s11():
    """Mom... what happens at three?"""
    lounge(0.5, sofa=False); g = make_gus(); m = make_mama(SK); d = make_biscuit(0.8); fill((-0.6, -2.4, 2.2), 26, (1, 0.95, 0.88), (0, 0, 1.2), 0.8); rim((2.2, 1.0, 3.2), 70, to=(0, 0, 1.2)); A = at(4)
    def up(t):
        lk = -0.9 if t < 0.16 else 0.95 if t < 0.34 else 0.55; k = say("G", t); w = ramp(t, 0.3, 0.44); kneel(g, (-0.52 + 0.06 * w, 0.32, 0), 0.5, armR=(-0.3 - 0.75 * w, 0, 0.55 * w), armL=(-0.3 - 0.75 * w, 0, -0.55 * w), head=(0.12 + 0.06 * w, 0.14 * w, 0.14 * w), body_rot=(0.05 + 0.08 * w, 0, 0)); g.face("stare", t, (lk, -0.3)); k >= 0.12 and talk_mouth(g, k * 0.8, z=-0.27); g.sweat(t, 0.8)
        m.place((0.47, -0.02, 0), -0.42); m.pose(armR=(0.1, 0.12, 0), armL=(0.35, -0.55, 0), head=(-0.08, 0.06 * w, -0.2)); m.finger("R", 0); o = t > A + 1.05; m.face("neutral" if not o else "stare", 0.5, (-0.4, 0.3) if not o else (0, 0.1)); u = back(t, 0.5, 0.72, 1.4); d.place((1.02 - 0.08 * u, 0.7, 0), -0.5); dog_sit(d, t, 0.0, (0.05, 0.16 * u, 0)); d.face("neutral", 0.5, (-0.6, 0.0)); ears(d, 0.55 + 0.5 * u); cam((0.05, -2.35 + 0.05 * t, 1.36), (0.05, 0.3, 1.15), 31, 4.0, (0.1, -0.1, 1.2))
    return dict(up=up)


def s12():
    """She looks left.  She looks right.  I have no idea."""
    lounge(0.45, sofa=False); m = make_mama(SK); g = make_gus(); d = make_biscuit(0.7); fill((-0.7, -2.2, 1.9), 18, (1, 0.95, 0.88), (0, 0, 1.1), 0.7); rim((1.9, 1.2, 2.6), 60, to=(0, 0, 1.1)); A = at(5); E = A + P["len"][5]
    def up(t):
        l = ramp(t, 0.08, 0.2) * (1 - ramp(t, 0.36, 0.5)); r = ramp(t, 0.36, 0.5) * (1 - ramp(t, 0.68, 0.8)); w = ramp(t, 0.68, 0.84); b = t > E + 0.12; k = say("W", t); m.place((0.0, -0.18 * w, 0), 0.0); m.pose(armR=(-1.95 * w, 0, 0.36 * w), armL=(0.1, -0.1, 0), head=(0.04 + 0.05 * w, -0.05 * w, -0.62 * l + 0.62 * r + 0.1 * w), body_rot=(0.12 * w, 0, 0)); m.finger("R", 0)
        if b: m.face("deadpan", 0.5)
        else: m.face("stare" if w > 0.5 else "neutral", 0.5, ((-0.8 * l + 0.8 * r), 0.0)); k >= 0.12 and talk_mouth(m, k * 0.75)
        s = ramp(t, 0.72, 0.95); g.place((-0.74 + 0.1 * s, 0.42, -0.72), 0.62); g.pose(legL=(1.5, 0, 0), legR=(1.5, 0, 0), armL=(-0.2, 0, 0), armR=(-0.2, 0, 0), head=(0.12, 0.12, 0.1)); g.face("stare", t, (0.75, -0.3)) if not b else g.face("deadpan", 0.5); g.sweat(t, 0.6); d.place((0.8 - 0.1 * s, 0.75, 0.0), -0.62); dog_sit(d, t, 0.0, (0.08, -0.1, 0)); d.face("stare" if not b else "deadpan", 0.5, (-0.7, -0.2)); ears(d, 0.6); cam((0.0, -1.95 + 0.22 * ramp(t, 0.6, 1.5), 1.22), (0, 0.2, 1.1), 31, 3.8, (0, -0.2, 1.1))
    return dict(up=up)


def held(g, m, d, G=(0, 0, 0), t=0.0, up=0.0):
    """Everybody in Gus' arms: the dog on his right arm, his mother on the left one."""
    v = 0.012 * math.sin(t * 70); g.place(G, 0.0); g.pose(armL=(-1.35, 0, 0.22), armR=(-1.35, 0, -0.22), head=(0.12, v, 0), body_z=v); g.face("scream", t, (0, -0.4)); g.sweat(t, 1.0); scared(m, (G[0] + 0.6, G[1] - 0.42, G[2] + 0.84 + v), t, 0.0); d.place((G[0] - 0.62, G[1] - 0.42, G[2] + 0.98 + v), 0.1); dog_sit(d, t, 0.0, (0.2, 2 * v, 0.1)); d.face("stare", t, (0.3, -0.5)); ears(d, 1.5 + 6 * v)
def scared(m, loc, t, rz=0.0, look=(0, -0.45), arms=True):
    """Knees up, hands at the cheeks."""
    v = 0.02 * math.sin(t * 74 + 9 * loc[2]); m.finger("R", 0); m.place(loc, rz); m.pose(armL=(-2.55, 0, -0.45 + v), armR=(-2.55, 0, 0.45 + v), legL=(-1.5, 0, 0.1), legR=(-1.5, 0, -0.1), head=(0.12, v, 0)); m.face("scream", t, look)
def arc(a, b, u, h): u = min(1, max(0, u)); return tuple(lerp(p, q, u) + (h * 4 * u * (1 - u) if i == 2 else 0) for i, (p, q) in enumerate(zip(a, b)))


def s13():
    """One.  That was not her."""
    lounge(0.5, sofa=False); m = make_mama(SK); a = make_mama(SK / 2, 1); g = make_gus(); d = make_biscuit(0.7); n = numeral("1", 1.15); fill((0.6, -2.6, 2.2), 30, (1, 0.95, 0.88), (0.3, 0.6, 0.9), 0.8); rim((2.4, 0.6, 3.0), 90, to=(0.4, 1.0, 0.8)); H = at(6) - 0.01; J = H + 0.4; A0 = (0.74, 1.1, 0); M0 = (0.42, 0.0, 0); M1 = (0.02, 0.0, 0.2)
    def up(t):
        q = t - H; z = ramp(t, J + 0.1, D); a.place(A0, -0.45); count(a, 1.0, 1, "L", t); a.face("angry", t, (0, 0)); k = say("A", t); k >= 0.12 and talk_mouth(a, k); n.location = (0.96, 1.7, 40 * q * q if q < 0 else 0.0); n.rotation_euler = (0, 0, -0.1); j = (t - J) / 0.2; G = (-0.7, 0.42, -0.576 + 0.2 * ramp(t, J, J + 0.16)); v = 0.012 * math.sin(t * 70)
        if j < 0:
            e = ramp(t, H + 0.1, H + 0.2); m.place(M0, 0.0); m.finger("R", 0); m.pose(armR=(-0.1, 0.1, 0), armL=(-0.1, -0.1, 0), head=(0.02, 0, 0), body_z=0.1 * bump(t, H + 0.08, H + 0.26)); m.face("deadpan" if e < 0.5 else "stare", 0.5, (0.75 * ramp(t, H + 0.24, H + 0.34), 0))
        else: scared(m, arc(M0, M1, j, 0.45), t, 0.35 * min(1, j), (0.6, -0.1))
        c = ramp(t, J + 0.05, J + 0.2); g.place(G, 0.3); g.pose(legL=(1.5, 0, 0), legR=(1.5, 0, 0), armL=(-0.2 - 1.1 * c, 0, -0.1), armR=(-0.2 - 0.9 * c, 0, 0.5 * c), head=(0.06, v * c, 0.1), body_z=0.08 * bump(t, H + 0.08, H + 0.26)); g.face("deadpan" if t < H + 0.1 else "stare" if j < 1 else "scream", t, (0.8, -0.2)); g.sweat(t, 0.5 + c); d.place((-0.98, 1.25, 0.08 * bump(t, H + 0.08, H + 0.26)), 0.5); dog_sit(d, t, 0.0, (0, v, 0)); d.face("deadpan" if t < H + 0.1 else "stare", t, (0.7, 0)); ears(d, 0.4 + 1.2 * c)
        cam((0.12 - 0.16 * z, -2.55 - 0.3 * z, 1.28 - 0.04 * z), (0.08 - 0.05 * z, 0.6, 1.02 - 0.02 * z), 31, 6.0, (0.2, 0.2, 1.0)); kick(t, H, 0.04, 55)
    return dict(up=up)


def s14():
    """One.  That was not her, either."""
    lounge(0.5, sofa=False, frames=False); a = make_mama(SK / 2, 1); b = make_mama(SK / 4, 2); n1 = numeral("1", 1.15); n = numeral("1", 0.6); fill((-0.5, -1.6, 1.3), 9, (1, 0.95, 0.88), (0, 0, 0.5), 0.5); rim((1.3, 1.0, 1.6), 30, to=(0, 0, 0.5), s=0.7); H = at(7) - 0.01; J = H + 0.4; B0 = (0.03, 0.62, 0); PF = puffs(9, (0.95, 0.96, 0.95), 4, "p14")
    def up(t):
        q = t - H; j = (t - J) / 0.22; n1.location = (0.14, 1.9, 7.0 * ramp(t, 0.02, 0.2)); b.place(B0, -0.45); count(b, 1.0, 1, "L", t); b.face("angry", t, (0, 0)); k = say("B", t); k >= 0.12 and talk_mouth(b, k); n.location = (0.15, 0.95, 40 * q * q if q < 0 else 0.0); n.rotation_euler = (0, 0, -0.1); e = ramp(t, H + 0.1, H + 0.2)
        if j < 0: a.place((0, 0, 0), -0.4 * (1 - e)); count(a, 1.0 - 0.6 * e, 1, "L", t); a.pose(armL=(-2.95 + 1.2 * e, -0.12, 0), armR=(0.35 * (1 - e), 0.55 * (1 - e), 0), head=(0, 0, 0), body_z=0.12 * bump(t, H + 0.08, H + 0.26)); a.face("angry" if e < 0.5 else "stare", 0.5, (0.75 * ramp(t, H + 0.24, H + 0.34), 0))
        else: scared(a, arc((0, 0, 0), (-0.95, 0.1, 1.05), j, 0.3), t, 0.3, (0.6, -0.3)); a.root.rotation_euler = (0, -0.5 * min(1, j), 0.3)
        PF((0, -0.05, 0.03), max(0, j) / 1.3, 0.13); z = ramp(t, J + 0.12, D); cam((0.02 + 0.03 * z, -1.15 + 0.62 * z, 0.52 - 0.22 * z), (0.03 + 0.05 * z, 0.4 + 0.2 * z, 0.42 - 0.16 * z), 31, 7.0, (0, 0.1, 0.4)); kick(t, H, 0.015, 60)
    return dict(up=up)


def s15():
    """One.  The smallest of them all.  The picture is the first one again."""
    lounge(0.55, sofa=False); g = make_gus(); d = make_biscuit(0.7); M = [make_mama(SK / 2 ** i, i) for i in range(4)]; m, a, b, c = M; n = numeral("1", 0.32); fill((0.2, -2.6, 2.6), 60, (1, 0.96, 0.9), (0, 1.0, 1.6), 1.0); lamp("AREA", (0.7, -2.0, 0.9), 2.2, (1, 0.95, 0.9), (0.2, -0.9, 0.1), 0.3); rim((2.6, 0.2, 3.6), 90, to=(0, 1.0, 1.6)); H = at(8) - 0.01; J = H + 0.34; G = (-0.16, 1.05, 0); B0 = (0.2, -1.12, 0); C0 = (0.21, -0.9, 0)
    def up(t):
        q = t - H; j = (t - J) / 0.3; held(g, m, d, G, t); mz = 0.84; hop = 0.05 * bump(t, H, H + 0.2); scared(a, (G[0] + 0.6, G[1] - 0.4, mz + 1.36 - 0.2), t + 0.3, 0.0); top = (G[0] + 0.6, G[1] - 0.42, mz + 1.36 - 0.2 + 0.68 - 0.1); e = ramp(t, H + 0.08, H + 0.16); c.place(C0, -0.55); count(c, 1.0, 1, "L", t); c.face("angry", t, (0, 0)); k = say("C", t); k >= 0.12 and talk_mouth(c, k); n.location = (0.26, -0.71, 30 * q * q if q < 0 else 0.0); n.rotation_euler = (0, 0, -0.1)
        if j < 0: b.place(B0, -0.45 * (1 - e)); count(b, 1.0 - 0.5 * e, 1, "L", t); b.face("angry" if e < 0.5 else "stare", 0.5, (0.7 * ramp(t, H + 0.18, H + 0.26), 0)); b.body.location.z = 0.12 * bump(t, H + 0.06, H + 0.24)
        else: scared(b, arc(B0, top, j, 0.7), t + 0.6, 0.0); b.root.rotation_euler = (0, 6.283 * min(1, j), 0)
        cam((0.04, -2.3 - 0.06 * t, 0.36), (0.0, 1.0, 1.36), 26, 13.0, (0.16, -0.3, 0.3)); kick(t, H, 0.008, 60)
    return dict(up=up)


def build(s):
    r = globals()[f"s{s}"](); flat_all(); return r


if __name__ == "__main__": run(build, DUR)
