"""Story 013 - THE MAN IN THE HOOD (stray puppy, part 3), told by Walt himself.
Things to find on a second look: the boy walks away behind Walt's back in shot 23; Walt lives with one sock for twelve years (6, 31, 56, 63);
Ruby's photo stands on the mantel all the time; half a sandwich (part 1) comes back in 42; shots 7/53, 5/62, 6/63 and 0/64 mirror each other."""
import json, os, sys
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.join(HERE, "..", ".."))
from walt import *  # noqa: F401,F403
import lib3d as L3

P = json.load(open(os.path.join(HERE, "plan.json")))
SC.view_settings.exposure = EXPO = -0.8
DUR = P["dur"]; D = DUR[SHOT]; T0 = P["starts"][SHOT]; PI = math.pi


def say(who, t): i = int(round((T0 + t) * FPS)); return P["env"][who][i] if 0 <= i < len(P["env"][who]) else 0.0
def at(line, word=0): return P["line"][line] + P["words"][line][word][0] - T0
def pose(c, armL=(0, 0, 0.08), armR=(0, 0, -0.08), **k): c.pose(armL=armL, armR=armR, **k)
def W(o, p): bpy.context.view_layer.update(); return (o.root if hasattr(o, "root") else o).matrix_world @ V3(p)
def dirw(o, v): return (o.root if hasattr(o, "root") else o).matrix_world.to_3x3().normalized() @ V3(v)
def bump(t, a, b): return math.sin(PI * min(max((t - a) / (b - a), 0), 1))
def pop(t, t0, d=0.16, k=0.35): u = (t - t0) / d; return 0.001 if u <= 0 else (1.0 if u >= 1 else 1 + k * math.sin(PI * u) * (1 - u) - (1 - u) ** 3)
def step(t, times): return sum(t >= x for x in times)


def stick(o, a, b, l=1.0):
    """Turn a unit cylinder into the line a-b."""
    a, b = V3(a), V3(b); d = b - a; o.location = (a + b) / 2; o.rotation_mode = "QUATERNION"; o.rotation_quaternion = d.to_track_quat("Z", "Y"); o.scale = (1, 1, d.length / l)


def finger(h):
    """Pointing hand."""
    h.curl(0.95, 0.85); a, b = h.f[3 if h.sg > 0 else 0]; a.rotation_euler = b.rotation_euler = (0, 0, 0)


# ---------------- staging ----------------
def alley(key=90, warm=0, n=700, boxat=(0.05, 1.75), day=False, wet=True, rain=True, ymin=-0.9):
    set_street(not day, wet); R = precip("rain", 4.0, ymin, 3.9, n) if rain else None
    if boxat: cardboard_box("sh", (*boxat, 0.22)); blanket("bl", (boxat[0], boxat[1] - 0.1, 0.31))
    lamp("AREA", (3.4, -5, 5), key, (0.55, 0.68, 1.0), (0, 1, 1.0), 3)
    if warm: lamp("AREA", (-1.3, -1.0, 2.1), warm, (1.0, 0.72, 0.4), (0, 1.2, 0.8), 0.5)
    return R


def pup(loc=(0.0, 1.42, 0.35), rz=0.1, s=0.42, big=1.5, name="Pup"): d = make_max(s, name, big=big); d.place(loc, rz); return d


def seat(g, t=0.0, look=(0.2, 0, 0), a=0.1, z=0.0): g.sit((0, 0.6, z), 0, 0.75, a, look); g.rest()


def needles(col=(0.95, 0.75, 0.3)):
    M = mat("ndl", col, 0.3, metal=0.3); N = [cyl("nd", 0.02, 1.0, (0, 0, 0), M, seg=10) for _ in range(2)]; K = [sphere("ndk", (0.04,) * 3, (0, 0, 0), M, seg=10) for _ in range(2)]; return N, K


def knitting(g, N, t, sp=1.0, c=(0, -0.62, 1.4), open_=0.0):
    """Both hands round two tiny needles that click; c = where the needles cross."""
    s = math.sin(t * 24 * sp) if sp else 0.0; c = V3(c)
    for sd, x, q in (("L", 1, s), ("R", -1, -s)):
        p = (c.x + (0.3 + 0.12 * open_) * x, c.y + 0.27, c.z - 0.1 + 0.03 * q); g.reach(sd, p, palm=(-x, -0.25, 0.1), fingers=(-0.35 * x, -1, 0.1), pole=(x, 0.3, -0.8), curl=0.8, thumb=0.5)
    for i, x in enumerate((1, -1)): a = V3((c.x + 0.25 * x, c.y - 0.05, c.z - 0.07 + 0.03 * s * x)); b = V3((c.x - 0.13 * x, c.y - 0.02 * x, c.z + 0.2 - 0.05 * s * x)); stick(N[0][i], a, b); N[1][i].location = a


SEG = ((0.0, 0.03, 0), (0.03, 0.1, 1), (0.1, 0.17, 0), (0.17, 0.24, 1), (0.24, 0.31, 0), (0.31, 0.38, 1), (0.38, 1.0, 0))
def piece(w=0.36):
    """The knitting below the needles; up(point, shown): 'shown' = how much of the last 38 cm (three white stripes) is finished."""
    R, Q = K_PLAIN(), mat("sock3", (0.97, 0.96, 0.93), 0.9); O = [(box("kp", (w, 0.08, 1.0), (0, 0, 0), Q if q else R, bevel=0.0), a, b) for a, b, q in SEG]
    def up(c, shown, l=0.62):
        h = 0.38 - shown
        for o, a, b in O:
            a, b = max(a, h), min(b, h + l); show(o, b - a > 0.004)
            if b - a > 0.004: o.location = (c[0], c[1] - 0.02, c[2] - ((a + b) / 2 - h)); o.scale = (1, 1, b - a)
    return up


def snowland(key=4.2, pines=True):
    BG.inputs[0].default_value = (0.5, 0.72, 1.0, 1); BG.inputs[1].default_value = 0.8; box("sg", (120, 120, 0.2), (0, 30, -0.1), SNOWM); r = random.Random(4)
    for i in range(9): sphere("sh", (r.uniform(6, 11), 4, r.uniform(2, 4.5)), (-26 + 6.5 * i, 40, -0.5), SNOWM, seg=20)
    if pines:
        for x, y, h in ((-4.2, 8, 3.6), (-2.6, 11, 4.2), (3.4, 9, 4.0), (5.0, 12, 4.6), (0.6, 15, 4.4)): tree(x, y, h, (0.12, 0.34, 0.24), True)
    lamp("SUN", (0, 0, 10), key, (1.0, 0.92, 0.8), rot=(0.75, 0.3, 0.4), angle=0.05); lamp("AREA", (-3, -9, 6), 330, (0.9, 0.93, 1.0), (0, 0, 1.0), 8)


def tree(x, y, h=4.0, col=(0.12, 0.34, 0.24), snow=False):
    """Fir."""
    cyl("tt", 0.12 * h / 4, 0.8, (x, y, 0.4), WOOD, seg=10); G = mat("fir" + str(col), col, 0.95)
    for i in range(3): z = 0.75 + h * 0.24 * i; r = h * (0.3 - 0.07 * i); cyl("tc", r, h * 0.38, (x, y, z + h * 0.19), G, r2=0.03, seg=14); cyl("ts", r * 0.62, h * 0.2, (x, y, z + h * 0.285), SNOWM, r2=0.03, seg=14) if snow else None


def loft(day=False, warm=170, cool=330):
    """The small room of Ruby and Leo: pale blue wall, a window full of snow, one candle."""
    BG.inputs[0].default_value = (0.06, 0.08, 0.16, 1); BG.inputs[1].default_value = 0.7; wood_floor((0.3, 0.24, 0.24)); box("lw", (16, 0.3, 10), (0, 2.6, 5), mat("loftw", (0.34, 0.46, 0.62), 0.95)); box("lw2", (16, 0.08, 0.2), (0, 2.42, 0.1), mat("winf", (0.9, 0.86, 0.78), 0.5)); window((0.85, 2.43, 2.35), 1.35, 1.5); [box("lwb", a, b, mat("winf", (0.9, 0.86, 0.78), 0.5)) for a, b in (((0.06, 0.1, 1.5), (0.85, 2.4, 2.35)), ((1.35, 0.1, 0.06), (0.85, 2.4, 2.35)))]
    box("bedf", (2.0, 1.2, 0.35), (-1.6, 1.7, 0.3), WOOD, bevel=0.04); box("bedm", (1.9, 1.15, 0.22), (-1.6, 1.68, 0.56), mat("bedm", (0.85, 0.85, 0.9), 0.95), bevel=0.08); box("bedq", (1.3, 1.2, 0.12), (-1.3, 1.66, 0.7), mat("bedq", (0.7, 0.45, 0.3), 0.95), bevel=0.05)
    lamp("AREA", (-2.4, -5, 4.6), warm, (1.0, 0.8, 0.6), (0, 0, 1.2), 2.6); lamp("AREA", (2.6, 0.9, 3.4), cool, (0.6, 0.75, 1.0), (0, 0, 1.2), 1.4); return flakes()


def hold_end(g, sd, T, p, palm, fingers, pole, curl=0.55): g.reach(sd, p, palm=palm, fingers=fingers, pole=pole, curl=curl, thumb=0.4)


def lift_lantern(g, e, sd, p, t=0.0, curl=0.85):
    """Local point p (his own space) for the wrist; the lantern hangs from the fist."""
    x = 1 if sd == "L" else -1; g.reach(sd, W(g, p), palm=dirw(g, (-x, 0.1, 0)), fingers=dirw(g, (-0.1 * x, -1, -0.1)), pole=(x, 0.5, -1), curl=curl); hold_lantern(g, e, sd, sway=0.12 * math.sin(t * 6))


# ---------------- 1. the scarf ----------------
def s0():
    R = alley(110, ymin=0.15); d = pup((0.0, 1.45, 0.35), 0.0); show(d.st, False); T = empty("T", (0.03, 0.93, 0.86)); scarf_end(T, 0.33, 0.82); h = Arm3(-1, s=0.86); lamp("AREA", (-0.95, -0.6, 1.8), 46, (1.0, 0.7, 0.38), (0, 0.5, 0.75), 0.35); lamp("AREA", (0.9, 0.2, 2.2), 20, (0.6, 0.75, 1.0), (0, 0.6, 0.7), 0.5)
    def up(t):
        k = ramp(t, -0.12, 0.42); w = 0.02 * math.sin(t * 3.2); T.rotation_euler = (lerp(-0.55, -1.32, k), 0, 0.05 + w); e = T.matrix_basis @ V3((0, 0, -0.6)); h.put((e.x + 0.1, e.y - 0.3, e.z - 0.17), (0, -0.15, 1), (-0.18, 1, 0.06), (0.42, -1, -0.5), 0.03, 0.15)
        d.look("neutral", 0.5, (0.1 * math.sin(t * 3), 0.5)); d.pose(t, 0.4, (-0.42, 0.1 * ramp(t, 0.5, 0.9), 0), body_z=-0.05, shiver=0.5); precip_update(R, t + 1); cam((0.1, -1.5 + 0.12 * t, 1.86), (0.03, 0.72, 0.8), 38, 5.6, (0, 0.35, 0.75))
    return dict(up=up)


def s1():
    R = alley(90, 34); d = pup(); sn = at(1, 3) - 0.12; dr = [sphere("dr", (0.018,) * 3, (0, 0, 0), TEAR, seg=8) for _ in range(12)]; q = random.Random(2); V = [(q.uniform(-0.8, 0.8), q.uniform(-2.6, -1.4), q.uniform(0.2, 1.4)) for _ in dr]
    def up(t):
        a = ramp(t, sn - 0.35, sn - 0.03); b = ramp(t, sn - 0.03, sn + 0.05) * (1 - ramp(t, sn + 0.12, sn + 0.35)); k = t < sn - 0.2 or t > sn + 0.25; d.look("neutral" if t < sn else "happy", 0.5, (0, 0.25)) if k else d.look("joy", 0.5); d.pose(t, 0.8 if t > sn else 0.2, (-0.12 - 0.3 * a * (1 - ramp(t, sn - 0.03, sn + 0.05)) + 0.5 * b, 0.22 * ramp(t, sn + 0.3, sn + 0.5), 0), body_z=-0.05 - 0.03 * b, shiver=0.6); d.st.rotation_euler = (-0.5 * b, 0, 0)
        for o, v in zip(dr, V): u = t - sn; show(o, 0 < u < 0.4); o.location = (0.05 + v[0] * u, 0.72 + v[1] * u, 0.92 + v[2] * u - 3 * u * u)
        precip_update(R, t + 2); cam((0.18, -0.75, 1.13), (0.02, 1.0, 0.93), 40, 5.6, (0, 0.85, 1.0)); kick(t, sn, 0.02)
    return dict(up=up)


def s2():
    f, _ = den(photo=False, chair=False); armchair((0, 0.75, 0)); g = Walt("young", False, "socks"); r = make_ruby(6, False); N = needles(); K = piece(); b = ball((-1.0, -0.35, 0.26), 0.26); s_, put = strand("th", [(0, 0, 0)] * 4)
    def up(t):
        f(t); seat(g, t, (0.26, 0, 0.06 * math.sin(t * 2))); c = (0, -0.62, 1.32); knitting(g, N, t, 1.0, c); K(c, 0.0, 0.5 + 0.05 * t); g.face("happy", 0.5, (0, -0.8)); put([(-0.2, -0.65, 1.25), (-0.55, -0.75, 0.7), (-0.8, -0.6, 0.12), (-0.95, -0.4, 0.4)]); b.rotation_euler = (0, t * 2.5, 0); h = abs(math.sin(t * 9)); r.place((1.12, -0.42, 0), -0.75); pose(r, armL=(-1.2 - 0.25 * h, 0, -0.2), armR=(-1.2 - 0.25 * h, 0, 0.2), head=(-0.22, 0.05 * math.sin(t * 9), 0), body_z=0.12 * h); r.face("grin" if t > 0.75 else "happy", 0.5, (0, 0.4)); [setattr(p, "rotation_euler", (0, 0.25 * h * x, 0)) for p, x in zip(r.pig, (1, -1))]
        cam((0.55, -5.4 + 0.15 * t, 1.75), (0.27, 0.1, 1.33), 38, 8, (0.2, -0.2, 1.3))
    return dict(up=up)


def s3():
    meadow(); M = duck((0, 0, 0), 1.0, False); B = [duck((0, 0, 0), 0.62) for _ in range(3)]; r = make_ruby(6, False); X = [-1.42, -0.66, -0.16, 0.34]
    def up(t):
        o = 0.3 - 0.6 * t
        for i, (e, u) in enumerate([M] + B): e.location = (X[i] + o, 0, 0); e.rotation_euler = (0, 0, -PI / 2 + 0.25); u(t, i * 0.9)
        s = math.sin(t * 13 + 3.6); r.place((1.0 + o, 0.05, 0), -1.1); w = 0.25 * abs(math.cos(t * 13)); pose(r, armL=(0.25, -0.95 - w, 0), armR=(0.25, 0.95 + w, 0), legL=(0.45 * s, 0, 0), legR=(-0.45 * s, 0, 0), head=(-0.1, -0.12 * s, 0.35), body_rot=(0.0, 0.17 * s, 0), body_z=0.04 * abs(s)); r.face("happy", 0.5); cam((-0.1 + o * 0.85, -6.7, 1.05), (-0.12 + o * 0.85, 0, 0.72), 38, 11)
    return dict(up=up)


def s4():
    snowland(); r = make_ruby(6, False); r.root.location = (0.5, -2.0, 0.98); r.root.rotation_euler = (PI, 0, 0.35); sphere("dr", (0.7, 0.6, 0.45), (0.5, -1.95, 0.06), SNOWM); [sphere("dr2", (0.26, 0.22, 0.18), (0.5 + 0.6 * math.cos(a), -2.05 + 0.42 * math.sin(a), 0.04), SNOWM, seg=14) for a in (3.4, 4.2, 5.4, 6.1)]; g = Walt("young", False, "shoes"); S = precip("snow", 4, -3, 6, 260)
    def up(t):
        s = math.sin(t * 24); r.pose(legL=(0.5 * s, 0, 0.1), legR=(-0.5 * s, 0, -0.1)); g.place((-0.55, 0.9, 0), PI - 0.75 + 0.5 * math.sin(t * 5)); g.lean(0.02, 0, (0.05, 0, 0.3 * math.sin(t * 5))); g.rest(); g.reach("R", W(g, (-0.42, -0.62, 2.55)), palm=(0, 0, -1), fingers=dirw(g, (0.9, -0.3, 0.15)), pole=(-1, 0, 0), curl=0.05); g.face("neutral", 0.5); precip_update(S, t); cam((0.1, -6.4, 1.7), (0.05, 0, 1.5), 40, 9, (0.4, -1.6, 0.8))
    return dict(up=up)


def out_of_red(age, feet, photo=False):
    """Shots 5 and 62: the thread ends; he looks at the end, then down."""
    f, _ = den(photo=photo, chair=False); armchair((0, 0.75, 0)); g = Walt(age, False, feet); N = needles(); K = piece(); s_, put = strand("th", [(0, 0, 0)] * 5, r=0.016); return f, g, N, K, put


def s5():
    f, g, N, K, put = out_of_red("young", "socks"); e = at(3, 2) + 0.06
    def up(t):
        f(t); k = ramp(t, e - 0.04, e + 0.12); q = ramp(t, D - 0.3, D - 0.08); seat(g, t, (0.12 + 0.3 * q, 0, -0.14 * k * (1 - q))); c = V3((0, -0.62, 1.36 + 0.06 * k)); knitting(g, N, t, 1.2 if t < e else 0.0, c); K(c, 0.0, 0.6); a = c + V3((-0.15, -0.06, 0.05)); w = math.exp(-4 * max(0, t - e)) * math.sin((t - e) * 26) if t > e else 0.0
        S = [a, a + V3((-0.25, -0.1, -0.3)), a + V3((-0.42, -0.08, -0.62)), a + V3((-0.5, 0, -0.95)), a + V3((-0.6, 0.1, -1.6))]; F = [a, a + V3((-0.2, -0.08, 0.16)), a + V3((-0.42, -0.08, 0.2 + 0.05 * w)), a + V3((-0.55, -0.06, 0.05 + 0.12 * w)), a + V3((-0.58 + 0.1 * w, -0.05, -0.12 + 0.16 * w))]; put([V3(vlerp(x, y, k)) for x, y in zip(S, F)])
        g.face("happy" if t < e else "stare" if t < D - 0.3 else "neutral", 0.5, (0, -0.8) if t < e or t > D - 0.3 else (-0.7, -0.35)); cam((0.0, -3.75, 1.85), (0, 0.2, 1.66), 40, 5.6, (0, -0.2, 1.8))
    return dict(up=up)


def feet_shot(age, first, photo=False):
    """Shots 6 and 63: soles towards us, the knitting behind them."""
    f, _ = den(photo=photo, chair=False, fire=0.8); armchair((0, 0.75, 0)); g = Walt(age, False, first); N = needles(); K = piece(0.42); return f, g, N, K


def unravel(g, sd="R", m=None):
    """White sock over the bare foot; up(k): 0 = whole sock, 1 = gone. Returns (up, world point where the thread leaves)."""
    p = g.c.hip[sd]; e = empty("unr", (0, 0.24, -0.85), p); o = box("us", (0.5, 0.6, 0.38), (0, -0.3, 0), m or mat("sock3", (0.97, 0.96, 0.93), 0.9), e, bevel=0.06)
    def up(k): e.scale = (1, max(0.001, 1 - k), 1); show(o, k < 0.97); bpy.context.view_layer.update(); return e.matrix_world @ V3((0.18 * math.sin(k * 60), -0.6, -0.12))
    return up


def s6():
    f, g, N, K = feet_shot("young", "left"); U = unravel(g); s_, put = strand("th", [(0, 0, 0)] * 4, mat("sock3", (0.97, 0.96, 0.93), 0.9), 0.016); tt = [at(3, 7) - 0.05, at(3, 8), at(3, 9)]
    def up(t):
        f(t); k = min(1, max(0, (t - 0.12) / (tt[2] + 0.1 - 0.12))); seat(g, t, (0.3, 0, 0)); c = (0, -0.62, 1.55); knitting(g, N, t, 1.6 if t < tt[2] + 0.15 else 0, c); n = 0.38 * k; K(c, n, 0.72); p = U(k); a = V3((-0.16, -0.66, 1.6)); j = 0.05 * math.sin(t * 40); put([a, a + V3((-0.3, -0.18, 0.02)), V3((-0.62 + j, -0.75, 1.1)), p]); show(s_, k < 0.985)
        for i, o in enumerate(g.toes.get("R", [])): o.scale = (o.scale[0], o.scale[1], (0.062 if i else 0.08) * (1 + (0.5 * math.sin(t * 22 + i) if t > tt[2] else 0)))
        g.face("neutral" if t < tt[2] + 0.1 else "happy", 0.5, (0, -0.9)); cam((0.0, -4.75, 1.35), (0, 0, 1.12), 40, 6, (0, -0.6, 1.0))
    return dict(up=up)


# ---------------- 2. wear this, I'll find you ----------------
WRAP = ((0.0, -4.05, 1.42), (0.0, 0, 1.33), 40)
def wrap(t, S, big, kid, k):
    """Same staging for Walt/Ruby (7) and Ruby/Leo (53): the kid's scarf is pulled snug and the striped end is lifted."""
    q = 1 + 0.35 * (1 - ramp(t, 0.1, 0.5)); kid.sc.scale = (q, q, 1); kid.st.rotation_euler = (-0.75 * k, 0, 0)


def s7():
    f, _ = den(photo=False); g = Walt("young", False, "left"); r = make_ruby(6, True); lk = at(4, 7)
    def up(t):
        f(t); k = ramp(t, lk - 0.1, lk + 0.12); wrap(t, None, g, r, k); m = say("W", t) if t > at(4, 3) - 0.05 else 0; g.kneel((-0.6, 0.1, -0.1), 0.72, 0.06, (0.24, 0, -0.05)); g.rest(); n = bump(t, 0.25, 0.55); r.place((0.42, -0.22, 0), -0.72); pose(r, head=(-0.2 + 0.12 * n, 0, 0.1), body_z=-0.05 * n); r.face("neutral" if t < at(4, 9) - 0.55 else "happy", 0.5, (-0.2, 0.5))
        e = W(r.sc, (0.26, -0.5, -0.1)); g.reach("R", (-0.1, -0.62, lerp(0.5, 0.66, k)), palm=(0.05, -0.12, 1), fingers=(1, 0.12, 0.06), pole=(-0.6, 0.2, -1), curl=0.16, thumb=0.1); g.reach("L", W(r.sc, (-0.5, 0.35, 0.0)) + V3((-0.2, 0.05, 0.02)), palm=(0.4, -0.8, 0), fingers=(1, 0.2, 0), pole=(1, 0.5, -1), curl=0.3); g.face("happy", 0.5, (0.45, -0.35), m); cam(*WRAP, 5.6, (0, -0.1, 1.4))
    return dict(up=up)


def s8():
    meadow(); M = mat("bark3", (0.36, 0.2, 0.1), 0.95); cyl("trk", 0.075, 2.5, (0.62, 0, 1.25), M, r2=0.05, seg=14); [sphere("lf", (a, a * 0.9, a * 0.85), (0.62 + x, 0.05, z), mat("leaf3", (0.22, 0.56, 0.16), 0.9), seg=18) for x, z, a in ((0, 2.75, 0.42), (-0.32, 2.55, 0.3), (0.33, 2.6, 0.3))]; r = make_ruby(6, True); g = Walt("young", False, "shoes"); T2 = empty("st2", (-0.3, 0.05, -0.05), r.sc); scarf_end(T2, 0.42, 1.15, False); r.st.location = (0.3, 0.05, -0.05); a = at(4, 10)
    def up(t):
        w = 0.14 * math.sin(t * 9); r.st.rotation_euler = (0, -1.42 - w, 0.1); T2.rotation_euler = (0, 1.42 + 0.14 * math.sin(t * 9 + 1), -0.1); h = 0.02 * abs(math.sin(t * 16)); r.place((0.62, 0.42, h), 0); pose(r, armL=(-2.35, 0, -0.62), armR=(-2.35, 0, 0.62), head=(0.05, 0, 0)); r.face("grin", 0.5)
        k = ramp(t, a - 0.12, a + 0.1); s = math.sin(t * 9); g.place((-0.98 + 0.25 * t, -0.3, 0), 0.45); g.lean(-0.03, 0.03 * abs(s), (0.0, 0, lerp(-0.75, -0.35, k)), (-0.4 * max(0, s), -0.4 * max(0, -s))); g.rest(); g.reach("R", W(g, (-0.34, -0.6, 1.66)), palm=dirw(g, (0.3, 1, 0)), fingers=dirw(g, (0.5, 0, 1)), pole=(-1, -0.2, -1), curl=0.8); finger(g.hand["R"]); g.face("neutral" if k < 0.5 else "happy", 0.5, (-0.6, 0.6) if k < 0.5 else (0.1, 0)); cam((-0.05, -6.1, 1.5), (-0.05, 0, 1.55), 38, 9, (0, 0, 1.4))
    return dict(up=up)


def nook(wall=TERRA, y=1.3, key=430, col=(1.0, 0.84, 0.64), amb=0.7):
    """A plain piece of the living room."""
    BG.inputs[0].default_value = (0.05, 0.05, 0.09, 1); BG.inputs[1].default_value = amb; wood_floor(); box("nw", (16, 0.3, 10), (0, y + 0.15, 5), mat("terra", TERRA, 0.95) if wall == TERRA else mat("nw" + str(wall), wall, 0.95)); box("nb", (16, 0.1, 0.9), (0, y - 0.03, 0.45), mat("wains", (0.27, 0.14, 0.07), 0.6)); box("nbr", (16, 0.14, 0.08), (0, y - 0.05, 0.92), mat("wains2", (0.36, 0.2, 0.1), 0.6)); lamp("AREA", (-2.6, -5.5, 4.8), key, col, (0, 0, 1.4), 3.0); lamp("AREA", (3.6, -2, 4.5), key * 0.35, (0.6, 0.7, 1.0), (0, 0, 1.4), 2.0)


def s9():
    nook(); W_ = mat("winf", (0.9, 0.86, 0.78), 0.5); box("post", (0.5, 0.16, 6), (0.98, 1.18, 3), W_, bevel=0.02); I = mat("ink3", (0.15, 0.12, 0.3), 0.7); g = Walt("mid", False, "left"); tt = [0.0, 0.17, 0.34, 0.5]; S = [0.52, 0.66, 0.8, 0.94]; C = []
    for i, s in enumerate(S): c = make_ruby(6 if i < 2 else 20, False); c.root.scale = (s,) * 3; C.append(c); q = empty("mk", (0.98, 1.09, 2.97 * s)); box("ml", (0.34, 0.012, 0.025), (0, 0, 0), I, q); text_obj("mt", ("6", "10", "15", "20")[i], 0.17, (0.0, -0.012, -0.12), I, extrude=0.003, parent=q); C[-1].mk = q
    def up(t):
        n = step(t, tt) - 1; z = 2.97 * S[max(n, 0)]
        for i, c in enumerate(C):
            show(c.root, i == n); show(c.mk, i <= n)
            if i == n: u = pop(t, tt[i] - 0.04, 0.14, 0.5); c.root.scale = (S[i] * (2 - min(1.0, u)) ** 0.5, S[i], S[i] * lerp(0.86, 1.0, u)); c.place((0.42, 0.55, 0), 0.05); pose(c, head=(-0.05, 0, -0.1)); c.face("grin" if i < 2 else "happy", 0.5)
        g.place((-0.62, 0.35, 0), 0.5); g.lean(0, 0, (-0.12 + 0.1 * (3 - n), 0, 0)); g.rest(); g.reach("L", (0.02, 0.3, z + 0.2), palm=(0, 0, -1), fingers=(1, 0.15, 0), pole=(1, 0, -0.6), curl=0.05); g.face("happy" if n < 3 else "shock", 0.5, (0.5, -0.5 + 0.4 * n)); cam((0.12, -4.9, 1.95), (0.1, 0.4, 1.78), 38, 6, (0.2, 0.3, 1.9))
    return dict(up=up)


def cross_arms(g):
    g.reach("L", W(g, (0.3, -0.42, 1.54)), palm=dirw(g, (0, 1, 0)), fingers=dirw(g, (-1, -0.05, 0.08)), pole=(1, 0.1, -1.2), curl=0.22); g.reach("R", W(g, (-0.3, -0.62, 1.34)), palm=dirw(g, (0, 1, 0)), fingers=dirw(g, (1, -0.02, 0.1)), pole=(-1, 0.1, -1.2), curl=0.22)


def s10():
    f, _ = den(photo=False); g = Walt("mid", False, "left"); r = make_ruby(20, True); a = at(5, 6) - 0.1
    def up(t):
        f(t); k = ramp(t, a, a + 0.1) * (1 - ramp(t, a + 0.36, a + 0.46)); h = 0.03 * bump(t, a + 0.36, a + 0.6); g.place((-0.74, 0, h), -0.5); g.lean(-0.03, 0, (-0.14 * (1 - k), 0, -0.25 + 1.25 * k)); g.rest(); cross_arms(g); g.face("angry", 0.5, (0.5 * k, 0)); r.place((0.72, 0, h), 0.5); r.pose(armL=(-1.28, 0, -0.85), armR=(-1.12, 0, 0.85), head=(-0.14 * (1 - k), 0, 0.25 - 1.25 * k), body_rot=(-0.03, 0, 0)); r.face("angry", 0.5, (-0.5 * k, 0)); cam((0, -5.7, 2.2), (0, 0, 1.98), 40, 7, (0, -0.4, 2.3)); kick(t, a + 0.4, 0.02)
    return dict(up=up)


def s11():
    f, _ = den(photo=False); g = Walt("mid", False, "left")
    def up(t):
        f(t); k = ramp(t, 0.0, 0.16); m = say("W", t); g.place((-0.62, 0, 0), 0.4); g.lean(0.1 * k, 0, (0, 0, 0.1)); g.rest(); g.reach("L", W(g, vlerp((0.6, -0.5, 1.4), (1.32, -0.62, 2.0), k)), palm=(0, 0.2, -1), fingers=(1, -0.12, 0.05), pole=(0.3, 0.6, -1)); finger(g.hand["L"]); g.face("angry", 0.5, (0.8, 0), max(0.35, m) * 1.1); cam((0.1, -4.5, 2.35), (0.1, 0, 2.12), 38, 5.6, (-0.4, -0.4, 2.4)); kick(t, 0.12, 0.05)
    return dict(up=up)


def suitcase(parent=None, loc=(0, 0, 0)):
    e = empty("suit", loc, parent); B = mat("suitc", (0.5, 0.24, 0.09), 0.6); box("su", (0.26, 0.85, 0.62), (0, 0, 0), B, e, bevel=0.05); [box("sus", (0.28, 0.08, 0.64), (0, y, 0), GOLD, e, bevel=0.01) for y in (0.25, -0.25)]; box("suh", (0.06, 0.26, 0.07), (0, 0, 0.36), IRON, e, bevel=0.02); return e


def s12():
    d, L = entry(1.75, warm=330, cool=420); g = Walt("mid", False, "left"); r = make_ruby(20, True); c = suitcase(); S = precip("snow", 2.4, 0.6, 7, 330); sl = at(6, 6) - 0.02
    def up(t):
        y = 0.9 + 1.15 * t; r.place((0.12, y, -0.02 if y < 1.7 else -0.15), PI - 0.1); r.walk(t, 1.0); r.st.rotation_euler = (2.1 + 0.25 * math.sin(t * 13), 0.2, 0); r.sh["R"].rotation_euler = (0.05, 0, 0); p = W(r, (-0.76, 0.0, 0.62)); c.location = p; c.rotation_euler = (0.06 * math.sin(t * 9), 0, PI - 0.1); k = min(1, max(0, (t - sl + 0.16) / 0.16)); d.rotation_euler = (0, 0, 1.75 * (1 - k * k)); q = ramp(t, sl + 0.12, sl + 0.5); g.place((-0.86, -1.75, 0), PI - 0.25); g.lean(0.02, 0, (0.25 * q, 0, 0)); g.rest(); a = V3(W(g, (-1.3, -0.6, 1.95))); b = V3(W(g, (-0.95, -0.2, 1.05))); g.reach("R", vlerp(a, b, q), palm=(0, 0.2, -1), fingers=vlerp((0.75, 1, 0.05), (0.2, 0.4, -1), q), pole=(-0.4, 0.6, -1)); finger(g.hand["R"]) if q < 0.4 else None; precip_update(S, t + 3, 1.8, 0.5); cam((0.35, -6.2, 2.05), (0.05, 0, 1.75), 38, 9, (0, 0.5, 1.8)); kick(t, sl, 0.09)
    return dict(up=up)


def s13():
    d, L = entry(0.0, warm=330, cool=520, prints=15); g = Walt("mid", False, "left"); S = precip("snow", 2.4, 0.6, 8, 380)
    def up(t):
        k = ramp(t, 0.0, 0.3); m = ramp(t, 0.26, 0.72); s_ = math.sin(PI * m); d.rotation_euler = (0, 0, 1.75 * k); g.place((-0.86 + 0.06 * m, -1.75 + 1.05 * m, 0), PI - 0.25); g.lean(0.04 + 0.14 * m, 0, (0.05, 0, 0.1 * m), (-0.6 * s_, 0.5 * s_)); g.rest(); g.reach("R", W(g, vlerp((-0.95, -0.2, 1.05), (-1.0, -0.72, 1.9), m)), palm=(0, 1, 0), fingers=dirw(g, vlerp((-0.2, -0.4, -1), (-0.4, -1, 0.35), m)), pole=(-1, 0.4, -1), curl=0.15); precip_update(S, t + 5, 1.8, 0.5); cam((0.35, -6.2 + 0.5 * ramp(t, 0.2, D), lerp(2.05, 2.35, m)), (0.08, lerp(0.0, 1.0, m), lerp(1.75, 1.5, m)), 38, 9, (0, 2, 1.0))
    return dict(up=up)


def s14():
    e, d = house((0, 0, 0), True); stars(60, y=(44, 58), x=20, z=(4, 30), seed=8, s=1.0); BG.inputs[0].default_value = (0.03, 0.05, 0.14, 1); BG.inputs[1].default_value = 0.8; tint("reddoor", (0.05, 0.2, 0.15)); tint("reddoor2", (0.035, 0.15, 0.11)); tint("rooft", (0.75, 0.82, 0.95)); tint("rooft2", (0.85, 0.9, 1.0)); tint("stepm", (0.72, 0.78, 0.9)); tint("hsw", (0.42, 0.24, 0.16)); box("grd", (90, 70, 0.2), (0, -12, -0.16), mat("sng", (0.62, 0.7, 0.86), 0.9)); F = mat("fpr2", (0.2, 0.27, 0.45), 1.0); g = Walt("mid", False, "left"); S = precip("snow", 7, -13, 1, 900)
    for i in range(26): y = -1.75 - 0.46 * i; x = 0.02 * i + 0.0035 * i * i; o = sphere("fp", (0.13, 0.2, 0.03), (x + 0.15 * (-1) ** i, y, -0.06), F, seg=12); o.rotation_euler = (0, 0, 0.007 * i)
    for x, y, h in ((-4.6, 1.5, 5.2), (-6.0, -1.5, 4.4), (6.6, 1.0, 5.6), (-3.9, 4, 6.0)): tree(x, y, h, (0.05, 0.14, 0.13), True)
    lamp("AREA", (0, 1.9, 2.6), 420, (1.0, 0.68, 0.36), (0, -4, 0.4), 1.5); lamp("AREA", (-0.7, -2.0, 2.5), 60, (1.0, 0.72, 0.42), (0, -0.3, 1.7), 0.5); lamp("AREA", (-6, -14, 10), 900, (0.6, 0.72, 1.0), (0, -3, 1.5), 5)
    def up(t):
        q = ramp(t, at(7, 8) - 0.05, at(7, 8) + 0.5); g.place((0.0, -0.35, 0.08), 0); g.lean(0.02 + 0.06 * q, 0, (0.05 + 0.4 * q, 0, 0)); g.rest(); g.face("sad", 0.5); precip_update(S, t + 2, 1.1, 0.15); cam((0.9, -13.2 - 0.55 * t, 3.4 + 0.1 * t), (0.25, -2.2, 1.35), 38, 11, (0, -2, 1))
    return dict(up=up)


# ---------------- 3. looking for red ----------------
def s15():
    d, L = entry(0.0, warm=170, cool=100, snow=False); g = Walt("mid", True, "shoes", hood=False); H = Walt("mid", True, "shoes", hood=True, name="WaltH"); e = lantern3(None, (0, 0, 0), 0); l = bpy.data.objects[e["light"]]; h0, on = 0.24, at(8, 2) - 0.02
    def up(t):
        k = t >= h0; show(g.root, not k); show(H.root, k); w = H if k else g; b = 0.12 * bump(t, h0 - 0.05, h0 + 0.2)
        if k: H.hood(True)
        else: g.hood(False)
        w.place((0, -1.15, 0), 0.0); w.lean(0.04 + b, 0, (0.16 * (1 - ramp(t, h0 + 0.1, h0 + 0.35)) + b, 0, 0)); w.rest(); w.reach("R", W(w, vlerp((-0.5, -0.45, 2.45), (-0.75, -0.3, 1.25), ramp(t, h0, h0 + 0.3))), palm=(0.2, 1, 0), fingers=(0.4, 0, 1), pole=(-1, 0.2, -0.5), curl=0.5) if t < h0 + 0.3 else None; lift_lantern(w, e, "L", vlerp((0.72, -0.45, 1.35), (0.62, -0.72, 1.95), ramp(t, h0 + 0.05, on)), t); l.data.energy = 60 if t > on else 0; bpy.data.materials["langlow"].node_tree.nodes["Principled BSDF"].inputs["Emission Strength"].default_value = 14.0 if t > on else 0.05
        w.face("neutral" if t < on else "angry", 0.5, (0.2, 0)); w.c.mouths["flat"].hide_render = False; cam((0.1, -4.8 + 0.2 * t, 2.15), (0.08, -1.1, 2.05), 40, 5.6, (0, -1.5, 2.3))
    return dict(up=up)


def leafy(x, y, h, r):
    """Round tree; returns its foliage material."""
    cyl("tk3", 0.1, h * 0.55, (x, y, h * 0.27), mat("bark3", (0.36, 0.2, 0.1), 0.95), seg=10); return [sphere("fol", (r * a, r * a, r * a * 0.9), (x + b * r, y, h * 0.62 + c * r), mat("foliage", (0.2, 0.45, 0.2), 0.95), seg=16) for a, b, c in ((1, 0, 0.3), (0.72, -0.65, 0), (0.75, 0.62, 0.05), (0.7, 0.1, 0.85))]


def s16():
    dark_street(0.2, fill=420, ground=(0.16, 0.17, 0.2)); G = mat("dsw", (0.189, 0.21, 0.273), 0.85); g = Walt("mid", True, "shoes", hood=True); e = lantern3(None, (0, 0, 0), 420, 1.5); [leafy(x, y, 4.2, 0.95) for x, y in ((-3.0, 3.0), (-0.6, 3.4), (1.7, 3.0), (3.9, 3.3))]; q = [precip("snow", 5, -2.5, 3.5, 260, 9.0) for _ in range(4)]; FO = mat("foliage", (0.2, 0.45, 0.2), 0.95); C = ((1.0, 0.5, 0.68), (1.0, 0.9, 0.3), (1.0, 0.42, 0.06), (1, 1, 1)); T = ((0.95, 0.45, 0.62), (0.16, 0.5, 0.18), (0.95, 0.36, 0.05), (0.86, 0.92, 1.0)); GR = ((0.32, 0.4, 0.3), (0.2, 0.36, 0.2), (0.45, 0.27, 0.13), (0.8, 0.86, 0.96))
    for i, p in enumerate(q):
        for o in p["objs"]: o.data.materials[0] = mat("pr" + str(i), C[i], 0.7, emit=1.0 if i != 1 else 5.0)
    A = [bpy.data.materials["dsw"]]
    def up(t):
        i = min(3, int(t / D * 4)); set_col(FO, T[i]); [set_col(m, GR[i]) for m in A]
        for k, p in enumerate(q): [show(o, k == i) for o in p["objs"]]; precip_update(p, t + k, 0.4 if k == 1 else 1.7, 0.3)
        x = lerp(-1.75, 1.75, t / D); g.place((x, 0.35, 0.16), PI / 2 - 0.35); g.walk(t, 1.5, (0, 0, 0.3 * math.sin(t * 6))); lift_lantern(g, e, "L", (0.45, -0.8, 1.6), t); g.face("neutral", 0.5); cam((0.2, -9.4, 3.3), (0.1, 1.0, 1.75), 38, 11)
    return dict(up=up)


def s17():
    dark_street(0.4); h = hydrant((0.62, -0.05, 0.16), 1.25); g = Walt("mid", True, "shoes", hood=True); e = lantern3(None, (0, 0, 0), 60); cap = cyl("cap", 0.14, 0.09, (0, 0, 0), mat("hydm", (0.85, 0.85, 0.88), 0.3, metal=0.5), seg=6); WT = mat("water3", (0.45, 0.75, 1.0), 0.1, emit=0.5); J = cyl("jet", 0.11, 1.0, (0, 0, 0), WT, r2=0.16, seg=14); q = random.Random(4); B = [(sphere("wd", (0.045,) * 3, (0, 0, 0), WT, seg=8), q.uniform(-1.6, 0.7), q.uniform(-1.6, 0.6), q.uniform(-0.3, 1.9), q.uniform(0, 0.3)) for _ in range(34)]; hit = at(9, 2) + 0.05
    def up(t):
        k = ramp(t, hit, hit + 0.07); g.kneel((-0.72, 0.05, 0.22), 1.0, 0.18 - 0.35 * k, (0.12 - 0.35 * k, 0.05 * math.sin(t * 40) * k, 0)); g.rest(); g.reach("R", W(g, vlerp((-0.55, -0.7, 1.45), (-0.9, -0.55, 2.2), k)), palm=dirw(g, (0, -1, 0)), fingers=(0.2, 0, 1), pole=(-1, 0.3, -1), curl=0.1); lift_lantern(g, e, "L", (0.5, -0.62, 1.55), t); g.face("happy" if t < hit else "scream", 0.5 + t, (0.3, -0.3)); a = V3((0.12, -0.05, 0.98)); b = W(g, (0, -0.58, 2.35)); show(J, t > hit); stick(J, a, vlerp(a, b, k + 0.001)); u = t - hit; show(cap, True); cap.location = (0.11 - 2.5 * max(0, u), -0.05 - 1.5 * max(0, u), 0.98 + 3 * max(0, u) - 6 * max(0, u) ** 2); cap.rotation_euler = (0, PI / 2 + 20 * max(0, u), 0)
        for o, x, y, z, w in B: v = (u - w * 0.5) % 0.34; show(o, u > w * 0.5 + 0.04); o.location = (b.x + x * v * 1.3, b.y + y * v * 1.5, b.z + z * v - 3.5 * v * v)
        cam((0.05, -4.9, 1.75), (0.0, 0, 1.52), 38, 8, (0, 0, 1.5)); kick(t, hit, 0.04)
    return dict(up=up)


def s18():
    dark_street(0.7, fill=170); S = stop_sign((0.78, 0.35, 0), 0.82); g = Walt("mid", True, "shoes", hood=True); e = lantern3(None, (0, 0, 0), 190); st = 0.42
    def up(t):
        k = min(1, t / st); x = lerp(-2.6, -0.86, k); s = math.sin(k * 9); g.place((x, -0.15, 0.16), 0.95); g.lean(0.12 - 0.22 * bump(t, st, st + 0.22), 0.02, (0, 0, -0.45 * ramp(t, st, st + 0.12)), (-0.55 * s, 0.55 * s) if k < 1 else (-0.95, 0.12)); g.rest(); lift_lantern(g, e, "L", (0.5, -0.72, 1.95), t if k < 1 else st); g.face("happy" if t < st else "deadpan", 0.5, (0.4, 0.5) if t < st else (0, 0)); cam((0.0, -6.4, 2.0), (-0.02, 0, 2.02), 38, 9, (0, 0, 2)); kick(t, st, 0.03)
    return dict(up=up)


def s19():
    dark_street(0.7, fill=260); S = make_santa(1.04); g = Walt("old", True, "shoes", hood=True); e = lantern3(None, (0, 0, 0), 130); P_ = precip("snow", 4, -3, 5, 330); tu = at(9, 8) - 0.16; lamp("AREA", (0.2, -3.4, 3.4), 60, (1.0, 0.85, 0.7), (0.4, 0.3, 2.4), 0.8)
    def up(t):
        k = ramp(t, tu, tu + 0.16); q = ramp(t, tu + 0.12, tu + 0.3); S.place((0.42, 0.35, 0.16), lerp(PI + 0.2, -0.3 + 2 * PI, k)); S.pose(armL=(-1.12 * k, 0, -0.85 * k), armR=(-0.95 * k, 0, 0.85 * k), head=(0.12 * k, 0, 0), body_rot=(0.05 * k, 0, 0)); S.face("angry", 0.5, (-0.6, 0)); tp = 0.09 * abs(math.sin(t * 11)) if t < tu - 0.1 else 0; g.place((-0.78 - 0.16 * q, -0.35, 0.16), lerp(2.25, 1.15, q)); g.lean(0.05 - 0.16 * q, 0, (0, 0, -0.6 * q)); g.rest()
        p = vlerp((0.0, -0.1, 2.0 + tp), (-0.45, -0.95, 1.75), q); g.reach("L" if False else "R", p, palm=vlerp((0, 0.3, -1), (0.6, -0.4, 0.2), q), fingers=vlerp((1, 0.6, -0.1), (0, -0.2, 1), q), pole=(-0.6, 0.2, -1), curl=0.1); finger(g.hand["R"]) if q < 0.4 else None; lift_lantern(g, e, "L", (0.75, -0.3, 1.15), t); g.face("happy" if q < 0.5 else "shock", 0.5, (0.2, 0.2)); precip_update(P_, t, 1.5, 0.2); cam((0.0, -5.9, 2.0), (-0.05, 0, 1.8), 38, 9, (0, 0, 2)); kick(t, tu + 0.14, 0.03)
    return dict(up=up)


def s20():
    R = alley(70, 0, 900, None); g = Walt("old", True, "shoes", hood=True); lamp("AREA", (0.9, -1.6, 1.7), 16, (1.0, 0.68, 0.36), (0, 0, 2.5), 0.4); lamp("AREA", (-2.2, 1.5, 3.8), 55, (0.6, 0.75, 1.0), (0, 0, 2.5), 0.8); B = [(sphere("dp", (0.016, 0.016, 0.03), (0, 0, 0), TEAR, seg=8), -0.45 + 0.13 * i, 0.31 * i % 0.4) for i in range(8)]
    def up(t):
        g.place((0, 0.4, 0), 0.12); g.lean(0.04, 0, (0.16 - 0.1 * ramp(t, 0.3, 0.8), 0, 0)); g.rest(); g.face("sad", 0.5, (0.0, -0.3 + 0.4 * ramp(t, 0.35, 0.7))); precip_update(R, t + 1)
        for o, x, p in B: u = (t + p) % 0.4; o.location = (x, -0.2, 2.86 - 5 * u * u)
        cam((0.12, -2.35 + 0.2 * t, 2.42), (0.03, 0.2, 2.44), 42, 4.5, (0, -0.1, 2.5))
    return dict(up=up)


def s21():
    R = alley(75, 0, 800, (0.1, 1.95)); d = pup((0.1, 1.62, 0.35), 0.0); show(d.st, False); T = empty("T", (0.2, 1.13, 0.83)); scarf_end(T, 0.28, 0.56); GL = []; w = [at(10, 6), at(10, 7), at(10, 8)]
    for i, fr in enumerate((0.59, 0.77, 0.955)): m = mat("gls" + str(i), (1, 0.97, 0.9), 0.8, emit=0.001); GL.append((box("gl", (0.285, 0.012, 0.56 * 0.088), (0, -0.041, -0.56 * fr), m, T, bevel=0.004), m))
    g = Walt("old", True, "shoes", hood=True); e = lantern3(None, (0, 0, 0), 60); k0 = lamp("AREA", (-0.7, -0.6, 1.5), 0, (1.0, 0.72, 0.4), (0.1, 1.2, 0.6), 0.4)
    def up(t):
        k = ramp(t, 0.25, w[1] + 0.05); g.place((-0.72, -2.6, 0), PI - 0.3); g.lean(0.05, 0, (0.1, 0, 0)); g.rest(); lift_lantern(g, e, "R", (-0.62, -0.75, lerp(1.2, 1.75, ramp(t, 0.0, 0.5))), t); k0.data.energy = 34 * ramp(t, 0.35, 1.2); d.look("sad", 0.5, (0, 0.3)); d.pose(t, 0, (0.15 - 0.35 * ramp(t, 1.5, 2.1), 0, 0), body_z=-0.05, shiver=1); T.rotation_euler = (0, 0.05 * math.sin(t * 4), 0)
        for (o, m), x in zip(GL, w): v = ramp(t, x - 0.05, x + 0.06); show(o, v > 0); m.node_tree.nodes["Principled BSDF"].inputs["Emission Strength"].default_value = 1.6 * v * (0.35 + 0.65 * math.exp(-3 * max(0, t - x - 0.06)))
        precip_update(R, t + 1); a, b = V3((0.62, -6.6, 2.35)), V3((0.34, -0.42, 0.95)); c = V3(vlerp(a, b, k)); c.z += 0.12 * bump(k, 0, 1); cam(tuple(c), vlerp((-0.1, 1.0, 1.35), (0.17, 1.1, 0.68), k), lerp(36, 42, k), 6.3, (0.17, 1.1, 0.6))
    return dict(up=up)


def lane(n=700, lit=2600):
    """The street seen along its length: walls left and right, one lamp far away on the right."""
    BG.inputs[0].default_value = (0.02, 0.03, 0.08, 1); BG.inputs[1].default_value = 0.8; box("lg", (30, 60, 0.2), (0, 15, -0.1), mat("asph", (0.07, 0.07, 0.08), 0.3)); BR = mat("brick", (0.55, 0.22, 0.16), 0.85); M = mat("mortar", (0.4, 0.36, 0.34), 0.9)
    for sg, x in ((1, 2.9), (-1, -2.6)):
        box("lwl", (0.4, 44, 9), (x + 0.25 * sg, 16, 4.5), M); box("lsw", (1.1, 44, 0.16), (x - 0.5 * sg, 16, 0.08), mat("sidew", (0.4, 0.4, 0.42), 0.55), bevel=0.02)
        for row in range(14): [box("brk", (0.1, 0.82, 0.32), (x + 0.02 * sg, -4.5 + i * 0.9 + (0.45 if row % 2 else 0), 0.35 + row * 0.38), BR) for i in range(26)]
    for i, (x, h) in enumerate(((-3.4, 9), (0.4, 7.5), (4.2, 10))): box("lh", (3.6, 3, h), (x, 34, h / 2), mat("dsh" + str(i), ((0.055, 0.06, 0.12), (0.07, 0.055, 0.11), (0.045, 0.06, 0.1))[i], 0.95)); box("dsl", (0.7, 0.05, 0.9), (x + 0.4, 32.4, 3.6 + i), mat("dsl", (1.0, 0.7, 0.35), 0.5, emit=1.6))
    s = street_lamp((2.2, 5.9, 0), lit, 4.3, PI); lamp("AREA", (-0.4, 8.0, 4.0), 420, (1.0, 0.75, 0.45), (1.0, 5.4, 0.8), 1.2); lamp("AREA", (2.5, -5.5, 5.0), 120, (0.55, 0.68, 1.0), (-0.4, 0, 1.6), 3); return precip("rain", 3.0, -2.8, 12, n)


# ---------------- 4. nobody, just him ----------------
def s22():
    R = alley(130, 0, 800, (1.0, 2.6)); d = pup((0.95, 2.3, 0.35), 0.1); g = Walt("old", True, "shoes", hood=True); e = lantern3(None, (0, 0, 0), 120)
    def up(t):
        k = ramp(t, 0.02, 0.36); h = 0.75 * math.sin((t - 0.36) * 9) * ramp(t, 0.36, 0.5); g.place((-0.35, 0.35, 0.22), lerp(PI, 0.15, k)); g.lean(0.05, 0, (0, 0, h)); g.rest(); lift_lantern(g, e, "L", (0.72, -0.62, 1.85), t); g.face("shock" if k > 0.6 else "neutral", 0.5, (0.8 * math.sin((t - 0.36) * 9), 0)); d.look("sad", 0.5, (-0.6, 0.6)); d.pose(t, 0, (-0.1, 0, -0.2), body_z=-0.05, shiver=1); precip_update(R, t + 1); cam((0.1, -4.2, 2.1), (0.05, 0.4, 1.9), 38, 6.3, (-0.3, 0, 2.3))
    return dict(up=up)


def s23():
    R = lane(); g = Walt("old", True, "shoes", hood=True); e = lantern3(None, (0, 0, 0), 70); b = make_leo2(0.72, False)
    def up(t):
        g.place((-0.72, -0.2, 0), 0.12); g.lean(0.05, 0, (0.03, 0, -0.42 + 0.3 * math.sin(t * 5))); g.rest(); lift_lantern(g, e, "R", (-0.1, -0.85, 1.45), t); g.face("sad", 0.5, (-0.6, 0)); y = 4.5 + 0.95 * t; b.place((0.86 + 0.05 * math.sin(t * 9), y, 0), PI + 0.05); s = math.sin(t * 9); pose(b, armL=(-1.2, 0, -0.95), armR=(-1.2, 0, 0.95), legL=(0.45 * s, 0, 0), legR=(-0.45 * s, 0, 0), head=(0.42, 0, 0), body_rot=(0.12, 0.05 * s, 0), body_z=0.03 * abs(s)); precip_update(R, t + 1); cam((-0.02, -4.9 + 0.35 * t, 1.95), (0.02, 3.0, 1.78), 38, 14, (0.9, 4.6, 1))
    return dict(up=up)


def s24():
    R = alley(80, 40, 700, ymin=0.3); d = pup((0.0, 1.35, 0.35), 0.25); H = {x: Arm3(x, s=0.72) for x in (1, -1)}; a = at(12, 3) - 0.42; ic = [cyl("ice", 0.02, 0.1, (0.03 * i, -0.66, -0.13), mat("ice", (0.7, 0.88, 1.0), 0.1, emit=0.3), d.head, r2=0.002, seg=8, rot=(PI, 0, 0)) for i in (-1, 1)]
    def up(t):
        k = ramp(t, a, a + 0.32); f = at(12, 2); q = 1 + 1.4 * (t > f and t < f + 0.4); d.look("sad", 0.5, (0, 0.5)); d.place((0.01 * q * math.sin(t * 71), 1.35, 0.35 + 0.05 * k), 0.25); d.pose(t, 0, (-0.12 - 0.1 * k, 0.03 * q * math.sin(t * 60), -0.1), (0.1, -0.1, 0.1, -0.1), body_z=-0.1, shiver=2.6 * q); [p.__setattr__("rotation_euler", (0, s * 0.75, 0)) for p, s in d.ears]
        for x, h in H.items(): h.put(vlerp((1.1 * x, 0.1, 0.35), (0.36 * x, 0.72, 0.5), k), (-0.75 * x, 0.1, 0.6), (-0.25 * x, 1, 0.1), (0.75 * x, -1, -0.25), 0.25, 0.1)
        precip_update(R, t + 2); cam((-0.12, -0.72, 1.16), (0.0, 1.0, 0.86), 38, 5.6, (0, 0.95, 0.95))
    return dict(up=up)


def in_coat(g, s=0.45, name="Pup"):
    """The puppy looks out of his coat."""
    d = make_max(s, name, big=1.15); d.root.parent = g.c.body; d.place((0, -0.02, 1.0 + 0.02), 0); show(d.st, False)
    for p in d.legs[2:] + d.legs[:2]: show(p, False)
    for x in (1, -1): o = box("lap", (0.4, 0.1, 0.95), (0.235 * x, -0.36, 1.42), COAT, g.c.body, bevel=0.045); o.rotation_euler = (0.04, 0.42 * x, 0.12 * x)
    return d


def s25():
    R = alley(150, 0, 800, None); g = Walt("old", True, "shoes", hood=True); d = in_coat(g); lamp("AREA", (-1.6, -4.2, 2.8), 90, (1.0, 0.78, 0.5), (0, -1, 2.0), 1.2)
    def up(t):
        k = bump(t, 0.75, 1.15); g.place((0.0, 0.2 - 0.75 * t, 0.22), 0.05); s = math.sin(t * 10); g.lean(0.03, 0.05 * abs(math.cos(t * 10)), (0.34 + 0.05 * s, 0.1 * k, 0), (-0.5 * s, 0.5 * s), 0.03 * s); g.rest(); g.reach("L", W(g, (0.34, -0.5, 1.12)), palm=dirw(g, (0, 1, 0.3)), fingers=dirw(g, (-1, 0, 0.12)), pole=(1, 0, -1), curl=0.18); g.reach("R", W(g, (-0.34, -0.62, 1.0)), palm=dirw(g, (0, 1, 0.3)), fingers=dirw(g, (1, 0, 0.1)), pole=(-1, 0, -1), curl=0.18); g.face("happy" if t < 0.78 else "joy", 0.5, (0, -0.9)); d.look("happy" if k < 0.2 else "joy", 0.5, (0, 0.6)); d.neck.rotation_euler = (-0.25 - 0.35 * k, 0.12 * math.sin(t * 7), 0); precip_update(R, t + 1); cam((0.1, -4.2 - 0.45 * t, 2.15), (0.0, 0, 2.05), 40, 5.6, (0, -0.8 - 0.6 * t, 2.1))
    return dict(up=up)


def desk(top=0.95, w=2.6, y=-0.35):
    box("dkt", (w, 1.15, 0.12), (0, y, top - 0.06), mat("dkt", (0.33, 0.17, 0.08), 0.45), bevel=0.03); [box("dkl", (0.14, 0.14, top - 0.1), (x, y + q, (top - 0.1) / 2), WOOD) for x in (w / 2 - 0.15, -w / 2 + 0.15) for q in (0.42, -0.42)]


def desk_lamp(base, head, target, energy=90):
    e = empty("dlp"); M = mat("dlpm", (0.1, 0.25, 0.2), 0.35, metal=0.3); cyl("dlb", 0.2, 0.06, (base[0], base[1], base[2] + 0.03), M, seg=20); mid = V3(base) + V3((0.22 * (1 if head[0] < base[0] else -1), 0.1, 0.55)); a, b = cyl("dla", 0.025, 1.0, (0, 0, 0), M, seg=8), cyl("dla", 0.025, 1.0, (0, 0, 0), M, seg=8); stick(a, base, mid); stick(b, mid, head); c = cyl("dls", 0.24, 0.3, head, M, r2=0.07, seg=20); c.rotation_euler = (V3(head) - V3(target)).to_track_quat("Z", "Y").to_euler(); u = (V3(target) - V3(head)).normalized(); sphere("dlu", (0.1,) * 3, V3(head) + u * 0.12, mat("dlu", (1, 0.9, 0.6), 0.4, emit=9.0), seg=12); l = lamp("SPOT", tuple(V3(head) + u * 0.2), energy, (1.0, 0.82, 0.55), target, 0.12); l.data.spot_size = 1.5; l.data.spot_blend = 0.5; return l


def interrogation():
    BG.inputs[0].default_value = (0.02, 0.02, 0.05, 1); BG.inputs[1].default_value = 0.6; wood_floor(); box("iw", (16, 0.3, 10), (0, 2.6, 5), mat("terra", TERRA, 0.95)); box("iwn", (16, 0.12, 1.25), (0, 2.42, 0.62), mat("wains", (0.27, 0.14, 0.07), 0.6)); desk(); desk_lamp((1.16, -0.3, 0.95), (1.02, -0.78, 2.02), (0.5, -0.35, 1.5), 75); lamp("AREA", (-2.6, -4.6, 3.6), 130, (0.75, 0.78, 1.0), (0, 0, 1.6), 2.0); g = Walt("old", False, "left"); d = pup((0.5, -0.12, 0.95), -0.3, 0.52, 1.1); return g, d


def s26():
    g, d = interrogation(); a = at(13, 3) - 0.1
    def up(t):
        k = ramp(t, a, a + 0.18); g.place((-0.78, 0.3, 0), 0.62); g.lean(0.14 + 0.14 * k, 0, (0.12, 0, 0.1)); g.rest(); g.reach("L", (0.0, 0.5, 1.2), palm=(0, 0, -1), fingers=(0.4, -1, 0), pole=(1, 0.5, 0), curl=0.1); p = W(d.st, (0, -0.02, -0.3)); g.reach("R", vlerp((-0.75, -0.8, 1.05), (p.x - 0.42, p.y - 0.28, p.z + 0.02), k), palm=(0.7, 0.4, -0.2), fingers=(1, 0.45, 0.0), pole=(-1, 0.2, -0.4), curl=0.5); finger(g.hand["R"]); g.face("angry", 0.5, (0.8, -0.3)); dog_sit(d, t, 0, (0.0, 0, -0.35)); d.look("neutral", 0.5, (-0.6, 0.35)); cam((0.05, -5.0 + 0.2 * t, 2.05), (0.0, 0, 1.82), 40, 6.3, (0, -0.2, 1.8))
    return dict(up=up)


def s27():
    g, d = interrogation(); a, b = 0.12, 0.72
    def up(t):
        q = lambda u: 0.5 * ramp(u, a, a + 0.12) - 1.0 * ramp(u, b, b + 0.14); k, w = q(t), q(t - 0.13); g.place((-0.62, 0.66, 0), 0.5); g.lean(0.24, 0, (0.08, w, 0.12)); g.rest(); g.face("neutral", 0.5, (0.8, -0.3)); g.reach("L", (0.0, 0.7, 1.2), palm=(0, 0, -1), fingers=(0.4, -1, 0), pole=(1, 0.5, 0), curl=0.1); dog_sit(d, t, 1.0 if t > b else 0, (0.0, k, 0.2)); d.look("neutral", 0.5, (0, 0.1)); [p.__setattr__("rotation_euler", (0, s * 0.2 - 0.5 * k, 0)) for p, s in d.ears]; cam((0.34, -3.0, 1.88), (0.22, 0, 1.8), 38, 4.0, (0.5, -0.5, 1.8))
    return dict(up=up)


# ---------------- 5. posters, windows ----------------
def day_street():
    set_street(False, False); BG.inputs[0].default_value = (0.5, 0.62, 0.85, 1); BG.inputs[1].default_value = 0.8; lamp("SUN", (0, 0, 10), 2.6, (1.0, 0.86, 0.66), rot=(0.9, 0.35, 0.3), angle=0.08); lamp("AREA", (-2, -7, 5), 260, (1.0, 0.9, 0.8), (0, 2, 1.8), 5)


def s28():
    day_street(); PS = []; r = random.Random(3); at_ = [(x, z) for z in (3.75, 2.35, 1.0) for x in (-2.05, -1.02, 0.02, 1.05, 2.08)]; r.shuffle(at_); at_.remove((0.02, 2.35))
    for i, (x, z) in enumerate(at_): p = poster3(None, (x + r.uniform(-0.06, 0.06), 4.08, z + r.uniform(-0.08, 0.08)), 0.92); p.rotation_euler = (0, r.uniform(-0.14, 0.14), 0); PS.append((p, 0.03 + 0.045 * i))
    M = poster3(None, (0.05, 4.04, 2.35), 1.12); g = Walt("old", True, "shoes", hood=False); hit = 0.72; d = pup((0.95, 1.9, 0.22), 0.35, 0.58, 1.0); o = poster3(d.root, (0, -0.72, 0.95), 0.7); o.parent = d.neck; o.location = (0, -0.72, 0.28); o.rotation_euler = (-0.1, 0.1, 0)
    def up(t):
        for p, x in PS: k = pop(t, x, 0.12, 0.3); show(p, k > 0.01); p.scale = (0.92 * max(k, 0.01),) * 3
        k = ramp(t, hit - 0.22, hit); show(M, t > hit - 0.25); M.location = (0.05, lerp(3.1, 4.04, k), lerp(2.2, 2.35, k)); g.place((-0.95, 2.5, 0.22), PI - 0.5); g.lean(0.02 + 0.06 * k, 0, (-0.05, 0, 0)); g.rest(); g.reach("R", (-0.3, lerp(2.75, 3.35, k), lerp(1.75, 1.95, k)), palm=(0, 1, 0), fingers=(0.55, 0.15, 0.85), pole=(1, -0.2, -1), curl=0.02); dog_sit(d, t, 1.0, (0.0, 0.1 * math.sin(t * 9), 0)); d.look("happy", 0.5); cam((0.1, -4.0, 2.1), (0.0, 3.2, 2.15), 38, 9, (0, 3.4, 2.2)); kick(t, hit, 0.05)
    return dict(up=up)


def s29():
    day_street(); p = poster3(None, (0, 4.05, 2.3), 1.5); h = Arm3(1, s=1.0); tap = [at(14, 6) - 0.05, at(14, 7), at(14, 7) + 0.22]; lamp("AREA", (-1.0, 0.8, 3.4), 60, (1.0, 0.9, 0.8), (0, 4, 2.2), 1.0)
    def up(t):
        k = ramp(t, 0.1, tap[0]); q = max(bump(t, x - 0.09, x + 0.09) for x in tap); T = V3((0.13, 4.0, 2.12)); a = T + V3((0.45, -0.72 + 0.0 * k, -0.42)); w = V3(vlerp((1.2, 2.2, 0.9), tuple(a + V3((0.02, -0.1 + 0.1 * q, -0.02))), k)); h.put(tuple(w), (0.15, 0.55, -0.7), (-0.6, 0.72, 0.5), (0.5, -1, -0.5)); finger(h.h); cam((0.05, 0.75 + 0.12 * t, 2.32), (0.02, 4, 2.28), 36, 8, (0, 4, 2.2)); kick(t, tap[0], 0.012); kick(t, tap[1], 0.012)
    return dict(up=up)


def people():
    A = Char("Mia", (0.5, 0.25, 0.75), (0.25, 0.2, 0.4), 0.82, hair_girl, (0.1, 0.05, 0.04)); B = Char("Joan", (0.1, 0.45, 0.7), (0.85, 0.82, 0.75), 0.92, hair_mom, (0.8, 0.45, 0.12)); C = Char("Bill", (0.95, 0.5, 0.1), (0.2, 0.25, 0.35), 0.98, hair_dad, (0.12, 0.07, 0.04))
    for c, i in ((A, (0.35, 0.2, 0.06)), (B, (0.1, 0.3, 0.6)), (C, (0.25, 0.14, 0.05))): style2(mega(c), i, lash=c is not C)
    return A, B, C


def heart(s=0.12):
    e = empty("hrt"); M = mat("hrt", (1.0, 0.16, 0.38), 0.5, emit=0.8)
    for x in (1, -1): o = sphere("hh", (0.62 * s, 0.3 * s, 0.95 * s), (0.36 * s * x, 0, 0), M, e, seg=14); o.rotation_euler = (0, 0.72 * x, 0)
    return e


def s30():
    day_street(); A, B, C = people(); d = pup((0, 0, 0), 0, 0.55, 1.0); g = Walt("old", True, "shoes", hood=False); p = poster3(None, (0, 0, 0), 0.86); H = [heart(0.13) for _ in range(7)]
    def up(t):
        w = 0.04 * math.sin(t * 12); d.place((0.38 + w, 0.2, 1.0 + 0.05 * abs(math.sin(t * 9))), 0.08 * math.sin(t * 6)); d.look("joy", 0.5); d.pose(t, 1.5, (-0.1, 0.25 * math.sin(t * 8), 0), (-0.5, -0.5, 0.2, 0.2))
        A.place((1.12, 0.25, 0.22), -1.0); pose(A, armL=(-1.42, 0, 0.35), armR=(-1.5, 0, 0.1 + w), head=(0.02, 0.1 * math.sin(t * 8), 0)); A.face("grin", 0.5); B.place((0.3, 1.25, 0.22), 0.05); pose(B, armL=(-2.35, 0, -0.5), armR=(-2.35, 0, 0.5), head=(0.16, -0.12 * math.sin(t * 7), 0)); B.face("joy", 0.5); C.place((1.2, 1.7, 0.22), -0.35); pose(C, armL=(-1.2, 0, -0.35), armR=(-1.2, 0, 0.35), head=(0.12, 0.08 * math.sin(t * 9 + 1), 0)); C.face("grin", 0.5)
        s = ramp(t, D - 0.62, D - 0.3); g.place((-0.92, 0.0, 0.22), 0.22); g.lean(0.02 + 0.07 * s, -0.04 * s, (0.1 * s, 0, 0.35 * (1 - s) - 0.2 * s)); g.rest(); g.reach("L", W(g, (0.3, -0.6, 1.02)), palm=dirw(g, (-0.3, 1, 0)), fingers=dirw(g, (-0.7, 0, 0.5)), pole=(1, 0.2, -1), curl=0.45); p.location = W(g, (-0.05, -0.62, 1.5)); p.rotation_euler = (-0.05, 0.05, 0.2); q = V3(p.location) + V3((0.0, -0.1, -0.12)); g.reach("R", (q.x - 0.5, q.y - 0.18, q.z - 0.16 + 0.05 * abs(math.sin(t * 13)) * (1 - s)), palm=(0.2, 0.7, -0.3), fingers=(1, 0.25, 0.3), pole=(-1, 0.1, -0.8)); finger(g.hand["R"]); g.face("neutral" if s < 0.5 else "deadpan", 0.5, (0.8 * (1 - s), -0.2))
        for i, h in enumerate(H): u = (t * 0.75 + i / 7) % 1; h.location = (0.0 + 0.2 * i + 0.1 * math.sin(6 * u + i), -0.3, 1.9 + 1.35 * u); x = math.sin(PI * u) ** 0.5; h.scale = (x, x, x); h.rotation_euler = (0, 0.3 * math.sin(5 * u + i), 0)
        cam((0.0, -6.1, 2.1), (0.0, 0.3, 1.88), 38, 9, (0, 0.2, 1.9))
    return dict(up=up)


def s31():
    S, X = bay(700); set_col(S, (0.2, 0.3, 0.62), 0.9); g = Walt("old", False, "left"); p = make_max(0.5, "Pup", big=1.1)
    def up(t):
        a, b = 0.12, 0.3; u, v = drop(t, a, 1.6, 0.16), drop(t, b, 1.4, 0.16); q = 0.12 * bump(t, a, a + 0.18); w = 0.08 * bump(t, b, b + 0.2); p.place((-X, 2.2, 0.96 + u), PI); dog_sit(p, t, 0.6 if t > a else 0); p.root.scale = (0.5 * (1 + q), 0.5 * (1 + q), 0.5 * (1 - q)); g.sit((X, 2.15, v), PI, 0.96, 0.06 + w, (0.1, 0, -0.05)); g.rest(); cam((0, -4.4, 2.3), (0, 2.6, 2.1), 36, 8); kick(t, a, 0.02); kick(t, b, 0.05)
    return dict(up=up)


WZ = 2.42
def facade(key=420, warm=230, w=1.6, h=1.75):
    """One window of Walt's house from outside; whoever sits behind it looks at us. Seat height 0.86, window centre z = WZ."""
    BG.inputs[0].default_value = (0.1, 0.13, 0.24, 1); BG.inputs[1].default_value = 0.8; B = mat("fcd", (0.42, 0.24, 0.16), 0.9); F = mat("winf", (0.9, 0.86, 0.78), 0.5); D2 = mat("fcd2", (0.3, 0.165, 0.11), 0.9); y = 0.0
    for a, b, x, z in ((6, 12, -w / 2 - 3, 4), (6, 12, w / 2 + 3, 4), (w, WZ - h / 2, 0, (WZ - h / 2) / 2), (w, 6, 0, WZ + h / 2 + 3)): box("fw", (a, 0.3, b), (x, y, z), B)
    for i in range(18):
        z = 0.2 + 0.32 * i; 
        for x0, l in (((-3.4 - w / 2, 6.0), (3.4 + w / 2, 6.0)) if abs(z - WZ) < h / 2 + 0.05 else ((0, 13),)): box("fl", (l + (0.35 if l < 12 else 0), 0.02, 0.025), (x0 + (0.2 if x0 < 0 else -0.2 if x0 > 0 else 0), y - 0.155, z), D2)
    for a, b, c, d in ((w + 0.34, 0.17, 0, h / 2 + 0.05), (0.17, h, w / 2 + 0.05, 0), (0.17, h, -w / 2 - 0.05, 0)): box("ff", (a, 0.42, b), (c, y - 0.03, WZ + d), F, bevel=0.03)
    box("fs", (w + 0.6, 0.6, 0.13), (0, y - 0.12, WZ - h / 2 - 0.05), F, bevel=0.03); plane("fi", 9, 7, (0, 3.4, 3), mat("terra", TERRA, 0.95)); [box("cur", (0.34, 0.12, 2.3), ((w / 2 - 0.02) * x, 0.32, WZ), mat("curt3", (0.55, 0.2, 0.12), 0.95), bevel=0.05) for x in (1, -1)]; sill = box("fsn", (w + 0.5, 0.42, 0.16), (0, y - 0.2, WZ - h / 2 + 0.05), SNOWM, bevel=0.07); lamp("AREA", (1.4, 1.6, 4.0), warm, (1.0, 0.72, 0.42), (0, 0.6, 2.2), 1.2); lamp("AREA", (-1.6, 2.2, 3.4), warm * 0.4, (1.0, 0.6, 0.3), (0, 0.6, 2.2), 1.0); K = lamp("AREA", (-2.6, -6, 5.2), key, (1.0, 0.9, 0.8), (0, 0.3, 2.3), 3.0); return K, sill


def s32():
    K, sn = facade(); SZ = (0.52, 0.66, 0.8, 0.96); DG = []; q = [precip("snow", 2.2, -2.5, -0.3, 110, 7.0) for _ in range(4)]; C = ((1.0, 0.5, 0.68), (1.0, 0.95, 0.5), (1.0, 0.42, 0.06), (1, 1, 1)); L = ((1.0, 0.86, 0.86), (1.0, 0.95, 0.72), (1.0, 0.72, 0.45), (0.6, 0.75, 1.0))
    for i, p in enumerate(q):
        for o in p["objs"]: o.data.materials[0] = mat("pr" + str(i), C[i], 0.7, emit=0.9)
    for i, s in enumerate(SZ): DG.append(make_max(s, "Pup" if i < 2 else "Max", big=(1.1, 1.0, 1.0, 1.0)[i]))
    def up(t):
        i = min(3, int(t / D * 4)); u = t - i * D / 4; b = pop(u, -0.05, 0.16, 0.5); K.data.color = L[i]; show(sn, i == 3)
        for k, d in enumerate(DG):
            show(d.root, k == i)
            if k == i: d.place((0, 0.72, 0.98 + 0.06 * (3 - k)), 0.0); dog_sit(d, t, 0, (-0.12, 0.16 * (-1) ** i, 0.0)); d.look("neutral" if i < 2 else "sad", 0.5, (0, 0.15)); d.root.scale = (SZ[k] * (2 - b) ** 0.5, SZ[k], SZ[k] * lerp(0.8, 1, b))
        for k, p in enumerate(q): [show(o, k == i) for o in p["objs"]]; precip_update(p, t + k, 0.5 if k == 1 else 1.4, 0.4)
        cam((0.0, -4.7, 2.35), (0, 0, 2.3), 40, 8, (0, 0.2, 2.4))
    return dict(up=up)


def s33():
    K, sn = facade(330); K.data.color = (0.6, 0.75, 1.0); g = Walt("old", False, "left"); S = precip("snow", 2.4, -3, -0.35, 170, 7.0); PF = puffs(9, (0.9, 0.94, 1.0), 5, "breath"); a = 0.72
    def up(t):
        k = bump(t, a - 0.3, a + 0.55); g.sit((0, 0.95, 0), 0.0, 0.88, 0.14, (0.0, 0.0, 0.0)); g.neck.rotation_euler = (-0.1 + 0.12 * k, -0.16, 0.0); g.rest(); g.c.body.location.z += 0.05 * bump(t, a - 0.4, a) - 0.03 * k; g.reach("L", (0.5, 0.36, 1.68), palm=(-0.9, 0.3, 0.2), fingers=(-0.25, 0.1, 1), pole=(1, 0.2, -1), curl=0.35); g.face("sad", 0.5, (0, 0.15)); PF((-0.1, -0.36, 1.9), ramp(t, a, a + 0.6) * 0.99, 0.17); precip_update(S, t + 2, 1.4, 0.4); cam((0.0, -4.7, 2.35), (0, 0, 2.3), 40, 8, (0, 0.2, 2.4))
    return dict(up=up)


# ---------------- 6. he ran ----------------
def s34():
    f, ph = den(chair=False, key=360); armchair((-1.05, 1.75, 0), 0.35); g = Walt("old", False, "left"); d = make_max(0.95); a, b = at(17, 4), at(17, 5) - 0.04; ZZ = [text_obj("zz", "z", 0.26 - 0.05 * i, (0, 0, 0), WHITE, extrude=0.01) for i in range(2)]
    def up(t):
        f(t); g.sit((-1.05, 1.6, 0), 0.35, 0.75, 0.12, (0.42, 0.12, 0)); g.rest(); g.face("joy", 0.5); [setattr(o, "hide_render", True) for o in g.c.tears]; g.c.mouths["grin"].hide_render = True; talk_mouth(g.c, 0.15 + 0.12 * math.sin(t * 3), -0.458, -0.3)
        for i, z in enumerate(ZZ): u = (t * 0.6 + 0.5 * i) % 1; z.location = (-0.75 + 0.3 * u, 1.1, 2.5 + 0.7 * u); z.scale = (0.3 + u,) * 3; show(z, t < b + 0.1)
        k, q = ramp(t, a - 0.1, a + 0.25), ramp(t, b, b + 0.1); sn = math.sin(t * 34) * (a - 0.35 < t < b); d.place((0.25, -0.35, 0), -0.12); d.lie(t, 0, (0.32 - 0.38 * k - 0.12 * q, 0, 0.0)); d.body.location.z = -0.5 + 0.12 * q; d.look("joy" if t < a - 0.15 else "neutral", 0.5, (0.0, 0.1 + 0.3 * q)); [d.head.children[i].__setattr__("scale", (1, 1, 1)) for i in ()]
        n = next(o for o in d.head.children if "_nose" in o.name); n.location.z = -0.02 + 0.035 * sn; n.scale = (0.1 + 0.012 * sn, 0.07, 0.07 + 0.012 * sn); [p.__setattr__("rotation_euler", (0, s * lerp(0.35, -0.55, q), 0)) for p, s in d.ears]
        if q > 0.5: [e.__setattr__("scale", (e.scale[0] * 1.12, e.scale[1], e.scale[2] * 1.15)) for e in d.eyes]
        cam((0.05, -3.6 + 0.35 * q, 1.4), (-0.05, 0, 1.12), 38, 5.6, (0.2, -0.9, 0.9)); kick(t, b, 0.025)
    return dict(up=up)


def gallop(d, t, sp=1.0):
    a = t * 17 * sp; d.pose(t, 0.4, (0.05 - 0.12 * math.sin(a), 0, 0), (-0.95 * math.sin(a), -0.8 * math.sin(a - 0.35), 0.95 * math.sin(a + 0.5), 0.8 * math.sin(a + 0.15)), 0.12 * abs(math.sin(a)), (0.13 * math.sin(a + 0.6), 0, 0))
    if d.st: d.st.rotation_euler = (-0.1, 0, 0); d.st.rotation_euler = (2.0 + 0.3 * math.sin(a), 0.5, 0)


def winter_house():
    e, d = house((0, 0, 0), False); stars(40, y=(44, 58), x=20, z=(4, 30), seed=8, s=1.0); BG.inputs[0].default_value = (0.05, 0.08, 0.2, 1); BG.inputs[1].default_value = 0.9; tint("reddoor", (0.05, 0.2, 0.15)); tint("reddoor2", (0.035, 0.15, 0.11)); tint("rooft", (0.75, 0.82, 0.95)); tint("rooft2", (0.85, 0.9, 1.0)); tint("stepm", (0.72, 0.78, 0.9)); tint("hsw", (0.42, 0.24, 0.16)); box("grd", (90, 70, 0.2), (0, -12, -0.16), mat("sng", (0.62, 0.7, 0.86), 0.9)); lamp("AREA", (0, 1.9, 2.6), 500, (1.0, 0.68, 0.36), (0, -4, 0.4), 1.5); lamp("AREA", (-5, -12, 7), 620, (0.62, 0.74, 1.0), (0, -3, 1.2), 4); return e, d


def s35():
    e, d = winter_house(); m = make_max(0.95); g = Walt("old", False, "left"); S = precip("snow", 5, -9, -0.5, 700); hit = 0.2; PF = puffs(16, (0.85, 0.9, 1.0), 4, "sn1"); PG = puffs(12, (0.85, 0.9, 1.0), 8, "sn2")
    def up(t):
        u = max(0, t - hit); k = min(1, u / 0.1); d.rotation_euler = (0, 0, 1.95 * k - 0.12 * bump(t, hit + 0.1, hit + 0.3)); y = lerp(0.6, -7.2, min(1, u / 0.72)); h = 1.0 * math.sin(PI * min(1, u / 0.36)) if u < 0.36 else 0; show(m.root, u > 0); m.place((0.1 + 0.6 * u, y, 0.1 * (y > -1.5) + h - 0.06), 0.08); gallop(m, t); m.look("neutral", 0.5, (0, 0)); show(m.root, False) if u <= 0 else None; PF((0, -0.7, 0.3), ramp(t, hit, hit + 0.5) * 0.99, 1.5); PG((0.3, -3.6, 0.1), ramp(t, hit + 0.36, hit + 0.75) * 0.99, 1.2); g.place((-0.05, 0.9 - 1.0 * ramp(t, 0.5, 0.85), 0), 0); g.walk(t, 1.6); g.face("shock", 0.5); show(g.root, t > 0.42); g.c.mouths["flat"].hide_render = True
        if t > 0.42: g.face("shock", 0.5)
        precip_update(S, t + 2, 2.2, 1.2); cam((0.75, -10.6, 1.25), (0.1, -1, 1.55), 38, 9, (0.2, -4, 1)); kick(t, hit, 0.07)
    return dict(up=up)


def storm(n=1500, key=260, drift=3.0):
    """White night: snow flying sideways, everything far away disappears."""
    BG.inputs[0].default_value = (0.24, 0.31, 0.46, 1); BG.inputs[1].default_value = 0.75; box("stg", (90, 90, 0.2), (0, 20, -0.1), mat("sng", (0.62, 0.7, 0.86), 0.9)); r = random.Random(7)
    for i in range(9): x, y = r.uniform(-4, 4), r.uniform(-1, 9); sphere("std", (r.uniform(0.8, 1.6), 0.7, r.uniform(0.16, 0.34)), (x, y + 1, 0), mat("sng", (0.62, 0.7, 0.86), 0.9), seg=18)
    lamp("AREA", (-4, -8, 7), key, (0.7, 0.8, 1.0), (0, 0, 1.4), 5); lamp("AREA", (4, 6, 6), key * 0.7, (0.65, 0.75, 1.0), (0, 0, 1.4), 3); S = precip("snow", 9, -3.5, 9, n, 9.0); return lambda t: precip_update(S, t * 1.0, 3.4, drift)


def s36():
    up_ = storm(2200, 220); g = Walt("old", True, "shoes", hood=True); e = lantern3(None, (0, 0, 0), 260); d = make_max(0.95); d.st.scale = (1.5, 1, 2.0)
    for m in (d.sc.children[0].data.materials[0], d.st.children[0].data.materials[0]): b = m.node_tree.nodes["Principled BSDF"]; b.inputs["Emission Color"].default_value = (0.9, 0.02, 0.04, 1); b.inputs["Emission Strength"].default_value = 0.35
    def up(t):
        up_(t + 1); s = math.sin(t * 8); g.place((-0.85, 0.2 + 0.8 * t, 0), PI - 0.45); g.lean(0.3 + 0.03 * s, 0.03 * abs(s), (0.05, 0, 0), (-0.55 * s, 0.55 * s), 0.04 * s); g.rest(); lift_lantern(g, e, "R", (-0.62, -0.85, 1.95), t); d.place((0.35 + 0.95 * t, 3.0 + 0.9 * t, 0), PI / 2 + 0.35); gallop(d, t, 0.9); d.st.rotation_euler = (2.0 + 0.25 * math.sin(t * 13), 0.3, 0.3 * math.sin(t * 9)); d.look("neutral", 0.5); cam((0.1, -7.6 + 0.5 * t, 2.2), (0.18, 1.5, 1.4), 38, 11, (0.4, 3, 1))
    return dict(up=up)


def nest(d, b, t, wake=0.0):
    """The dog has curled up round the boy."""
    d.place((-0.5, 0.62, 0), 1.2); d.lie(t, 0.35 * wake, (0.1 - 0.25 * wake, 0, -0.95)); b.place((-0.32, 0.0, 0), 0.12); b.pose(armL=(-1.2, 0, -0.75), armR=(-1.2, 0, 0.75), legL=(-1.75, 0, 0.05), legR=(-1.75, 0, -0.05), head=(0.45 - 0.5 * wake, 0.12, 0.1), body_z=-0.78, body_rot=(0.02, 0, 0))


def s37():
    up_ = storm(1300, 170, 2.2); BR = mat("brick", (0.55, 0.22, 0.16), 0.85); box("wb", (30, 0.4, 9), (0, 2.3, 4.5), mat("mortar", (0.75, 0.7, 0.65), 0.9)); [box("brk", (0.82, 0.1, 0.32), (i * 0.9 + (0.45 if r % 2 else 0), 2.07, 0.25 + r * 0.38), BR) for r in range(14) for i in range(-6, 7)]; d = make_max(0.95); b = make_leo2(0.72, False); K = lamp("AREA", (-1.4, -2.6, 2.4), 0, (1.0, 0.7, 0.38), (0, 0.2, 0.7), 0.5); [sphere("sc", (0.4, 0.3, 0.07), (0, 0.02, 0.52), SNOWM, b.head, seg=14)]; box("dn", (3.4, 0.6, 0.35), (0, 1.85, 0.05), SNOWM, bevel=0.15)
    def up(t):
        up_(t); k = ramp(t, 0.1, 0.6); w = ramp(t, at(19, 5) - 0.2, at(19, 5) + 0.15); K.data.energy = 110 * k; nest(d, b, t, w); d.look("joy" if w < 0.3 else "neutral", 0.5, (-0.3, 0.4)); b.face("joy" if w < 0.4 else "shock", 0.5, (0.0, 0.3)); [setattr(o, "hide_render", True) for o in b.tears]
        if w < 0.4: b.mouths["grin"].hide_render = True; b.kids_follow() if hasattr(b, "kids_follow") else None; b.mouths["frown"].hide_render = False
        cam((-0.2, -4.3 + 0.4 * t, 1.75), (0.0, 0.3, 0.95), 38, 6.3, (-0.2, -0.2, 1.0))
    return dict(up=up)


def s38():
    up_ = storm(1300, 300, 2.6); d = make_max(0.95); b = make_leo2(0.72, False); lamp("AREA", (-0.6, -4.4, 2.8), 110, (1.0, 0.74, 0.45), (0, 0, 1.4), 0.8)
    def up(t):
        up_(t); m = say("L", t); k = ramp(t, 0.0, 0.14); w = 0.012 * math.sin(t * 50); d.place((1.0, 1.3, 0), -0.4); d.pose(t, 0.3, (-0.1, 0.15, -0.1)); d.look("neutral", 0.5, (-0.5, 0.2)); b.place((-0.22 + w, 0, 0.12 * bump(t, 0, 0.18)), 0.05); pose(b, armL=(0, -1.45 * k, 0), armR=(0, 1.45 * k, 0), legL=(0, -0.2 * k, 0), legR=(0, 0.2 * k, 0), head=(-0.18 - 0.1 * m, 0, 0)); b.face("sad", 0.5, (0, 0.4)); talk_mouth(b, max(0.25, m * 1.35)); [o.__setattr__("rotation_euler", (0, -0.35 * s, 0)) for o, s in zip(b.brows, (1, -1))]; cam((0.05, -4.6, 1.35), (0.04, 0, 1.4), 38, 6.3, (0, -0.2, 1.6)); kick(t, 0.05, 0.04)
    return dict(up=up)


def s39():
    up_ = storm(1300, 90, 2.6); A = Walt("old", True, "shoes", hood=True, name="WaltS"); A.shade(True); B = Walt("old", True, "shoes", hood=True); e = lantern3(None, (0, 0, 0), 0); l = bpy.data.objects[e["light"]]; sw = at(20, 6) + 0.12; K = lamp("AREA", (0.9, -2.2, 1.6), 0, (1.0, 0.72, 0.42), (0, 0, 2.4), 0.5)
    def up(t):
        up_(t); on = t > sw; k = ramp(t, sw, sw + 0.16); show(A.root, not on); show(B.root, on); g = B if on else A
        if on: B.hood(True)
        g.place((0, 0, 0), 0.0); g.lean(0.12 - 0.08 * k, 0, (0.18 + 0.05 * k, 0, 0)); g.rest(); lift_lantern(g, e, "L", vlerp((0.8, -0.5, 1.1), (0.66, -0.6, 2.05), k), t); l.data.energy = 90 * k; K.data.energy = 45 * k; show(e, True); g.face("sad" if on else "neutral", 0.5, (0, -0.7)); g.reach("R", W(g, (-0.72, -0.78, 1.75 + 0.04 * math.sin(t * 20))), palm=dirw(g, (0, -1, 0)), fingers=(0, 0, 1), pole=(-1, 0.2, -1), curl=0.05) if on else None; cam((0.12, -4.4 + 0.25 * t, 0.95), (0.05, 0, 2.12), 36, 6.3, (0, -0.3, 2.2)); kick(t, sw, 0.02)
    return dict(up=up)


def s40():
    up_ = storm(1500, 260, 2.6); g = Walt("old", True, "shoes", hood=True); b = make_leo2(0.72, False); d = make_max(0.95); e = lantern3(None, (0, 0, 0), 150)
    def up(t):
        up_(t); g.place((-1.15, 0.2, 0), 1.05); g.lean(0.05, 0, (0.22, 0, 0)); g.rest(); lift_lantern(g, e, "R", (-0.5, -0.72, 1.35), t); g.face("sad", 0.5, (0.3, -0.5)); b.place((1.12, 0.1, 0), -1.05); pose(b, armL=(0, -0.55, 0), armR=(0, 0.55, 0), head=(-0.28, 0, 0)); b.face("sad", 0.5, (-0.3, 0.5)); k = math.cos(PI * min(1, max(0, (t - 0.18) / 0.16))); d.place((0.05, 0.75, 0), 0); d.pose(t, 0, (-0.2, 0, -0.85 * k)); d.look("neutral", 0.5, (-0.8 * k, 0.5)); cam((0.0, -6.6, 1.7), (0.0, 0, 1.5), 36, 9, (0, 0.2, 1.4))
    return dict(up=up)


# ---------------- 7. three bowls ----------------
def STEAM():
    m = mat("steam3", (0.95, 0.95, 0.98), 1, emit=0.25); m.node_tree.nodes["Principled BSDF"].inputs["Alpha"].default_value = 0.22; return m


def bowl(loc=(0, 0, 0), r=0.3, col=(0.2, 0.45, 0.75), parent=None, soup=(0.95, 0.5, 0.1)):
    """Returns (empty, steam update)."""
    e = empty("bowl", loc, parent); M = mat("bow" + str(col), col, 0.35); cyl("bw", r * 0.55, r * 0.75, (0, 0, r * 0.375), M, e, r2=r, seg=28); cyl("bs", r * 0.9, 0.03, (0, 0, r * 0.76), mat("soup", soup, 0.25), e, seg=28); ring("br", r * 0.96, (0, 0, r * 0.76), M, e, r * 0.07, rot=(PI / 2, 0, 0)); q = random.Random(int(r * 100))
    for i in range(6): a = q.uniform(0, 6.3); k = q.uniform(0.15, 0.65) * r; box("bc", (0.05, 0.05, 0.03), (k * math.cos(a), k * math.sin(a), r * 0.82), mat("bc" + str(i % 3), ((0.98, 0.35, 0.05), (0.25, 0.6, 0.15), (0.98, 0.85, 0.5))[i % 3], 0.6), e, bevel=0.008)
    S = [sphere("stm", (0.05,) * 3, (0, 0, 0), STEAM(), e, seg=10) for _ in range(5)]
    def steam(t):
        for i, o in enumerate(S): u = (t * 0.7 + i / 5) % 1; o.location = (0.3 * r * math.sin(5 * u + i * 2), 0, r * 0.85 + 0.5 * u); k = 0.085 * math.sin(PI * u) * (r / 0.3); o.scale = (k, k, k * 1.7)
    steam(0); return e, steam


def spoon(parent=None, loc=(0, 0, 0), s=1.0):
    e = empty("spn", loc, parent); e.scale = (s,) * 3; M = mat("spoon", (0.78, 0.8, 0.84), 0.2, metal=0.8); cyl("sp1", 0.018, 0.42, (0, 0, 0.02), M, e, seg=10); sphere("sp2", (0.075, 0.03, 0.1), (0, 0, -0.26), M, e, seg=14); return e


def halfwich(loc=(0, 0, 0), s=1.0, parent=None):
    """The other half of the sandwich from part 1, after a night in a pocket. Three pieces side by side (list of empties)."""
    e = empty("hw", loc, parent); e.scale = (s,) * 3; B, C, L = mat("bread", (0.95, 0.78, 0.48), 0.7), mat("cheese", (1, 0.8, 0.15), 0.5), mat("lettuce", (0.3, 0.8, 0.2), 0.6); T = []
    for i in range(3):
        p = empty("hwp", (-0.108 + 0.108 * i, 0, 0), e); T.append(p); h = (0.3, 0.31, 0.27)[i]; box("h1", (0.118, h, 0.06), (0, 0, 0.03), B, p, bevel=0.012); box("h2", (0.128, h + 0.03, 0.025), (0, -0.005, 0.07), L, p, bevel=0.008); box("h3", (0.12, h, 0.022), (0, 0, 0.09), C, p); o = box("h4", (0.118, h, (0.06, 0.05, 0.065)[i]), (0, 0, 0.13), B, p, bevel=0.012); o.rotation_euler = (0.0, 0.03 * (1 - i), 0)
    return e, T


def dining(key=430):
    """The table; behind it the plain side of the room with a dark window."""
    nook(TERRA, 2.4, key); window((-1.15, 2.36, 2.75), 1.25, 1.4); [box("cur", (0.34, 0.12, 2.0), (-1.15 + 0.82 * x, 2.32, 2.7), mat("curt", (0.12, 0.3, 0.28), 0.95), bevel=0.05) for x in (1, -1)]; desk(1.0, 3.0, -0.35); p = poster3(None, (1.05, 2.34, 2.7), 0.72); p.rotation_euler = (0, -0.04, 0)


def at_table(b, t=0.0, look=(0, 0, 0), armL=(-1.2, 0, -0.35), armR=(-1.2, 0, 0.35), y=0.5): b.place((0, y, 0.14), 0); b.pose(armL=armL, armR=armR, legL=(0, 0, 0), legR=(0, 0, 0), head=look, body_z=0.006 * math.sin(t * 2.4))


def s41():
    f, _ = den(key=420, chair=False); desk(1.0, 3.2, -0.2); B = [bowl((-0.5, 0.0, 1.0), 0.36, (0.16, 0.3, 0.55)), bowl((0.42, -0.12, 1.0), 0.27, (0.85, 0.25, 0.2)), bowl((0.02, -0.55, 1.0), 0.25, (0.95, 0.75, 0.2))]; tt = [0.06, 0.2, 0.36]; box("bn", (0.13, 0.03, 0.05), (0.02, -0.76, 1.1), WHITE, bevel=0.01); [sphere("bnk", (0.032,) * 3, (0.02 + 0.065 * x, -0.765, 1.1 + 0.022 * z), WHITE, seg=10) for x in (1, -1) for z in (1, -1)]
    P0 = [(-0.5, 0.0), (0.42, -0.12), (0.02, -0.55)]; bn = [o for o in bpy.data.objects if o.name.startswith("bn")]
    def up(t):
        f(t)
        for (e, s), x, p in zip(B, tt, P0): z = drop(t, x, 1.6, 0.13); q = 0.18 * bump(t, x, x + 0.14); e.location = (p[0], p[1], 1.0 + z); e.scale = (1 + q, 1 + q, 1 - q); s(t + p[0])
        [setattr(o, "hide_render", t < tt[2]) for o in bn]; cam((-0.04, -3.05, 2.95), (-0.03, 0.0, 1.06), 40, 6.3); [kick(t, x, 0.03) for x in tt]
    return dict(up=up)


def s42():
    dining(); b = make_leo2(0.72, False); e, T = halfwich((0, 0, 0), 1.12); B = bowl((0.0, -0.5, 1.0), 0.25, (0.85, 0.25, 0.2)); a = at(21, 5) - 0.12; CR = [box("crm", (0.03, 0.03, 0.03), (0, 0, 0), mat("bread", (0.95, 0.78, 0.48), 0.7), bevel=0.008) for _ in range(5)]
    def up(t):
        k = ramp(t, a - 0.1, a + 0.14); w = 0.03 * math.sin(t * 20) * (1 - ramp(t, a + 0.2, a + 0.5)); at_table(b, t, (0.28 - 0.18 * k, 0.05, 0), armL=(lerp(-0.6, -1.4, k), 0, -0.5), armR=(lerp(0.15, -1.4, k), 0, 0.5), y=0.35); b.face("neutral" if t < a else "happy", 0.5, (0, -0.8 + 0.5 * k)); q = V3(vlerp((-0.35, -0.05, 0.75), (0.0, -0.42, 1.38 + w), k)); e.location = q; e.rotation_euler = (PI / 2 - 0.35, 0.12 + w * 2, 0); B[1](t)
        for i, c in enumerate(CR): u = t - a - 0.12 - 0.05 * i; show(c, 0 < u < 0.4); c.location = (q.x - 0.12 + 0.06 * i, q.y - 0.05, q.z - 0.1 - 4 * u * u)
        cam((0.05, -3.0, 1.98), (0, 0, 1.7), 40, 5.6, (0, -0.2, 1.7))
    return dict(up=up)


def s43():
    dining(500); e, T = halfwich((0, 0, 0), 1.5); cyl("plt", 0.4, 0.03, (0, -0.35, 1.015), WHITE, seg=36); ring("pltr", 0.36, (0, -0.35, 1.035), mat("plr", (0.3, 0.5, 0.8), 0.4), None, 0.012, rot=(PI / 2, 0, 0)); e.location = (0, -0.35, 1.03); kn = empty("kn"); box("kb", (0.02, 0.4, 0.085), (0, -0.05, 0), mat("spoon", (0.78, 0.8, 0.84), 0.2, metal=0.8), kn, bevel=0.006); box("kh", (0.05, 0.26, 0.06), (0, -0.37, 0.01), WOOD, kn, bevel=0.015); c1, c2 = at(21, 9) - 0.02, at(21, 11) - 0.05; sp = at(21, 12) - 0.02; G = [(-0.62, 0.22), (0.02, -0.5), (0.62, 0.2)]; bowl((-0.72, 0.16, 1.0), 0.33, (0.16, 0.3, 0.55)); bowl((0.72, 0.12, 1.0), 0.25, (0.95, 0.75, 0.2)); h = Arm3(-1, False, 0.5, sleeve=L3.SKIN)
    def up(t):
        x = -0.095 if t < (c1 + c2) / 2 else 0.095; d = min(abs(t - c1), abs(t - c2)); z = 1.12 + min(0.34, 3.2 * d); q = ramp(t, c2 + 0.1, c2 + 0.24); kn.location = (x + 0.9 * q, -0.4, z + 0.1 * q); kn.rotation_euler = (0.12, 0, 0); h.put((x + 0.9 * q, -1.0, z + 0.02), (1, 0, 0), (0, 1, 0), (0.25, -1, 0.2), 0.8)
        for i, (p, g) in enumerate(zip(T, G)): k = ramp(t, sp - 0.02, sp + 0.2); s1 = ramp(t, c1, c1 + 0.06) if i == 0 else 0; s2 = ramp(t, c2, c2 + 0.06) if i == 2 else 0; a = V3((-0.108 + 0.108 * i - 0.06 * s1 + 0.06 * s2, 0, 0)); b = V3((g[0] * 0.62 / 1.5, g[1] * 0.62 / 1.5, 0)); p.location = a.lerp(b, k) + V3((0, 0, 0.12 * bump(t, sp, sp + 0.2))); p.rotation_euler = (0, 0, (0.5, 0, -0.5)[i] * k)
        cam((0.0, -1.15, 2.95), (0.0, -0.3, 1.02), 40, 6.3); kick(t, c1, 0.02); kick(t, c2, 0.02)
    return dict(up=up)


def s44():
    dining(); b = make_leo2(0.72, False); B = bowl((0.0, -0.42, 1.0), 0.25, (0.85, 0.25, 0.2)); s_ = spoon(b.sh["R"], (0.04, -0.12, -0.96), 1.1); s_.rotation_euler = (1.35 + PI, 0, 0.25); e, T = halfwich((0.42, -0.36, 1.0), 1.2); [show(p, False) for p in T[1:]]; a = at(22, 2) - 0.02
    def up(t):
        k = ramp(t, a, a + 0.3); c = math.sin(t * 17) * (1 - k); at_table(b, t, (lerp(0.36, -0.16, k) + 0.02 * c, 0, 0), armR=(-1.3 + 0.05 * k, 0, 0.5), armL=(-1.0, 0, -0.3)); b.face("happy" if k < 0.35 else "shock", 0.5, (0.12 * k, lerp(-0.8, 0.55, k))); [setattr(o, "hide_render", k >= 0.35) for o in b.blush]
        if k >= 0.35: b.mouths["open"].scale = (0.055, 0.02, 0.06)
        B[1](t); cam((0.05, -3.0 + 0.28 * t, 1.98), (0, 0, 1.78), 40, 5.6, (0, 0, 1.9))
    return dict(up=up)


def supper(boy=True, key=480):
    """Looking from the boy's side: Walt behind the table, the mantel with the photo behind him."""
    f, ph = den(key=key, chair=False); desk(1.0, 3.0, -0.2); g = Walt("old", False, "left"); B = bowl((-0.42, 0.0, 1.0), 0.33, (0.16, 0.3, 0.55)); b = None; ph.scale = (1.15,) * 3; ph.location = (0.72, 3.16, 2.94)
    if boy: b = make_leo2(0.72, False)
    return f, ph, g, B, b


def s45():
    f, ph, g, B, b = supper(); a = at(23, 5); lamp("SPOT", (0.6, 0.6, 4.3), 130, (1.0, 0.86, 0.6), (0.72, 3.2, 2.9), 0.2).data.spot_size = 0.5
    def up(t):
        f(t); m = say("L", t); k = ramp(t, 0.02, 0.24); z = ramp(t, 0.35, D); g.sit((-0.72, 0.95, 0), 0.05, 0.72, 0.05, (0.05, 0, -0.1 + 0.7 * ramp(t, a, a + 0.3))); g.rest(); g.reach("R", (-1.0, 0.1, 1.42), palm=(0, 0, -1), fingers=(0.5, -1, 0), pole=(-1, 0, -0.5), curl=0.6); g.face("neutral", 0.5, (0.35, -0.2)); b.place((0.3, -1.05, -0.32), PI + 0.05); pose(b, armR=(0, 0, -0.08), armL=(0, 0, 0.08), head=(-0.18, 0.02 * math.sin(t * 9) * m, -0.1)); b.sh["R"].rotation_euler = (-2.45 * k, -0.42 * k, 0); B[1](t); cam(vlerp((0.02, -4.9, 2.0), (0.3, -4.0, 2.1), z), vlerp((0.02, 0.9, 1.95), (0.42, 2.0, 2.2), z), 38, 9, (0.7, 3, 2.9))
    return dict(up=up)


def s46():
    f, ph, g, B, b = supper(False); s_ = spoon(None, (0, 0, 0), 1.25); r0 = 0.2; q = random.Random(5); DR = [(sphere("spl", (0.022,) * 3, (0, 0, 0), mat("soup", (0.95, 0.5, 0.1), 0.25), seg=8), q.uniform(-1, 1), q.uniform(-1, 0.6), q.uniform(1.6, 2.8)) for _ in range(12)]; B[0].location = (0.02, -0.32, 1.0)
    def up(t):
        f(t); fl = r0 + 0.2; g.sit((0, 0.75, 0), 0, 0.72, 0.05, (0.0, 0, 0)); g.rest(); g.reach("R", (-0.12, -0.18, 1.62), palm=(0.4, -0.2, -0.7), fingers=(0.9, -0.5, 0.1), pole=(-1, 0.1, -0.6), curl=0.75 - 0.5 * ramp(t, r0 - 0.08, r0 + 0.02)); g.reach("L", (0.72, 0.1, 1.12), palm=(0, 0, -1), fingers=(-0.3, -1, 0), pole=(1, 0.3, -0.4), curl=0.1); u = max(0, t - r0); z = 1.58 - 6.5 * u * u; h = min(u / 0.2, 1); s_.location = (0.2 - 0.14 * h, -0.42 + 0.06 * h, max(z, 1.36)); s_.rotation_euler = (0.15 * h, 1.1 - 0.75 * h, 0)
        for o, x, y, v in DR: w = t - fl; show(o, 0 < w < 0.42); o.location = (0.04 + 0.42 * x * w, -0.32 + 0.4 * y * w, 1.26 + v * w - 5 * w * w)
        g.face("stare" if t > r0 - 0.02 else "neutral", 0.5 + t, (0.05, -0.05)); B[1](t); cam((0.0, -3.4, 2.1), (0.02, 0.3, 1.88), 40, 5.6, (0, -0.1, 2.1)); kick(t, fl, 0.02)
    return dict(up=up)


def s47():
    f, ph, g, B, b = supper(); sw = D * 0.5; [show(o, False) for o in (B[0],)]
    def up(t):
        f(t); k = t < sw; show(g.root, k); show(b.root, not k); show(b.sc, False); u = t if k else t - sw
        if k: g.sit((0, 0.75, 0), 0, 0.72, 0.0, (0.0, 0, 0)); g.rest(); g.face("sad", 0.5, (0, -0.15)); g.c.mouths["frown"].hide_render = False; h = g.head.matrix_world; bpy.context.view_layer.update(); c = g.head.matrix_world.translation; cam((c.x, c.y - 2.0 + 0.1 * u, c.z + 0.08), (c.x, c.y, c.z + 0.05), 37, 5.6, (c.x, c.y - 0.45, c.z))
        else: at_table(b, t, (0, 0, 0)); b.face("sad", 0.5, (0, 0.15)); bpy.context.view_layer.update(); c = b.head.matrix_world.translation; cam((c.x, c.y - 1.36 + 0.07 * u, c.z + 0.05), (c.x, c.y, c.z + 0.035), 35, 5.6, (c.x, c.y - 0.32, c.z))
    return dict(up=up)


# ---------------- 8. he looked lost ----------------
def floor_sit(c, x, y, rz=0.0, t=0.0, armL=(-0.75, 0, -0.35), armR=(-0.75, 0, 0.35), head=(0, 0, 0), rot=0.0): s = c.root.scale[0]; c.place((x, y, -0.74 * s), rz); c.pose(armL=armL, armR=armR, legL=(-1.5, 0, 0.07), legR=(-1.5, 0, -0.07), head=head, body_z=0.006 * math.sin(t * 2.2 + x), body_rot=(rot, 0, 0))
def hearth(key=400, chair=True, **k): return den(key=key, chair=chair, **k)


def s48():
    f, ph = den(key=280, chair=False, amb=0.5); g = Walt("old", False, "left"); b = make_leo2(0.72, False); d = make_max(0.95); ph.scale = (1.15,) * 3; ph.location = (0.0, 3.16, 2.94); show_ = [o for o in bpy.data.objects if o.name.startswith(("bk1", "bk2"))]
    def up(t):
        f(t); q = ramp(t, 0.35, 0.8); g.sit((-0.82, 1.15, 0), PI - 0.12, 0.13, 0.04, (0.08, 0, -0.45 * q)); g.rest(); floor_sit(b, 0.72, 1.0, PI + 0.12, t, head=(0.12, 0, 0.0)); d.place((-0.02, 1.35, 0), PI + 0.05); d.lie(t, 0.25, (0.1, 0, -0.4)); cam((0.0, -4.9 + 0.2 * t, 1.75), (0, 2, 1.62), 38, 9, (0, 1, 1.2))
    return dict(up=up)


def s49():
    f, ph = hearth(300); b = make_leo2(0.72, False); a = at(24, 7) - 0.1; K = lamp("AREA", (-1.6, -1.8, 1.3), 40, (1.0, 0.6, 0.3), (0.2, 0.4, 1.0), 0.8)
    def up(t):
        f(t); K.data.energy = 40 * (1 + 0.12 * math.sin(t * 13)); k = ramp(t, a - 0.1, a + 0.05); floor_sit(b, 0.15, 0.4, 0.0, t, head=(0.2, 0, 0.36 * k * math.sin((t - a) * 7.5))); b.face("sad", 0.5, (0, -0.55)); cam((0.15, -2.35 + 0.12 * t, 1.42), (0.13, 0.4, 1.18), 40, 4.5, (0.15, 0.05, 1.25))
    return dict(up=up)


def trio(key=430, d_s=0.95):
    f, ph = hearth(key, chair=False); g = Walt("old", False, "left"); b = make_leo2(0.72, False); d = make_max(d_s); return f, g, b, d


def s50():
    f, g, b, d = trio(); w1, w2 = at(25, 4), at(25, 9); show(d.st, False); E_ = empty("Tc"); scarf_end(E_, 0.32, 0.66); B_ = ribbon("rb", [(0.1, 0.62, 1.2), (-0.06, 0.3, 1.0), (-0.32, -0.06, 0.96), (-0.5, -0.14, 1.0)], 0.2, YARN, 0.03)
    def up(t):
        f(t); show(d.st, False); k = ramp(t, w1 - 0.1, w1 + 0.2); q = ramp(t, w2 - 0.1, w2 + 0.1); g.sit((-0.95, 0.95, 0), 0.38, 0.13, 0.1, (0.2 - 0.12 * q, 0, 0.1)); floor_sit(b, 1.08, 0.5, -0.42, t, head=(-0.08, 0, 0.1)); b.face("neutral", 0.5, (-0.5, 0.35)); d.place((0.22, 1.3, 0), 0.0); dog_sit(d, t, 0.5, (0.0, 0.22 * q, -0.7 * (1 - k) + 0.7 * k * (1 - q))); d.look("neutral", 0.5, (0, 0.2)); w = 0.012 * math.sin(t * 3); E_.location = (-0.5, -0.16, 1.08 + w); E_.rotation_euler = (0.0, 0.06 + 0.05 * math.sin(t * 2.5), 0.1); g.rest(); g.reach("R", (-1.0, -0.02, 0.88 + w), palm=(0.75, 0.2, 0.3), fingers=(0.9, -0.25, 0.25), pole=(-1, 0.3, -1), curl=0.45, thumb=0.4); g.reach("L", (-0.2, 0.26, 0.76 + w), palm=(-0.5, -0.6, 0.6), fingers=(-0.8, -0.55, 0.1), pole=(1, 0.3, -1), curl=0.15, thumb=0.3 + 0.25 * math.sin(t * 6)); g.face("neutral", 0.5, (0.35, -0.6 + 0.6 * q)); cam((0.02, -6.0 + 0.25 * t, 1.95), (0.05, 0.5, 1.4), 40, 8, (0, 0.0, 1.4))
    return dict(up=up)


def flash(t, d=0.14, k=2.6): SC.view_settings.exposure = EXPO + k * (1 - min(1, t / d)) ** 2


def s51():
    R = alley(95, 30, 800, (0.32, 1.85)); d = pup((0.42, 1.3, 0.35), -0.35); b = make_leo2(0.72, False)
    def up(t):
        flash(t); k = 1 - ramp(t, 0.15, 0.5); sh = 0.006 * math.sin(t * 70); b.place((-0.56 + sh, 1.0, -0.42), 1.28); pose(b, armL=(-1.2 + 0.1 * k, 0, -0.05), armR=(-1.12 + 0.1 * k, 0, 0.12), legL=(1.5, 0, 0), legR=(1.5, 0, 0), head=(0.16, 0, -0.35)); b.face("happy", 0.5, (0.45, -0.35)); d.sc.scale = (1 + 0.5 * k, 1 + 0.5 * k, 1 + 0.2 * k); d.look("sad" if t < 0.45 else "happy", 0.5, (-0.6, 0.5)); d.pose(t, 1.0 if t > 0.45 else 0, (-0.25, 0, 0.0), body_z=-0.05, shiver=0.8); precip_update(R, t + 1); cam((0.0, -2.7, 1.5), (0.0, 1.1, 0.95), 40, 6.3, (0.1, 0.9, 1.0))
    return dict(up=up)


def s52():
    f, ph = hearth(330); b = make_leo2(0.72, False); K = lamp("AREA", (-1.6, -1.8, 1.3), 42, (1.0, 0.6, 0.3), (0.2, 0.4, 1.0), 0.8)
    def up(t):
        f(t); m = say("L", t); k = ramp(t, 0.05, 0.4); K.data.energy = 42 * (1 + 0.12 * math.sin(t * 13)); floor_sit(b, 0.1, 0.4, -0.05, t, head=(0.12 - 0.3 * k, 0.03 * math.sin(t * 2), -0.12 * k)); b.face("happy", 0.5, (-0.25, 0.5 * k)); talk_mouth(b, m); cam((0.12, -2.4 + 0.16 * t, 1.5), (0.1, 0.4, 1.2), 40, 4.5, (0.1, 0.05, 1.25))
    return dict(up=up)


def flakes(cx=0.85, cz=2.35, w=1.3, h=1.45, y=2.4, n=26):
    """Snow only inside the window pane."""
    q = random.Random(9); F = [(sphere("flk", (0.022 + 0.014 * q.random(),) * 3, (0, y, 0), mat("snow", (1, 1, 1), 0.6, emit=1.2, emit_col=(0.85, 0.9, 1.0)), seg=8), q.uniform(-0.5, 0.5), q.uniform(0, 1), q.uniform(0.35, 0.7)) for _ in range(n)]
    def up(t):
        for o, x, z, v in F: o.location = (cx + x * w * 0.94 + 0.03 * math.sin(3 * t + 9 * z), y, cz + h * (0.47 - 0.94 * ((z + v * t / h) % 1)))
    return up


def ruby_leo(): S = loft(); r = make_ruby(20, False); l = make_leo2(0.5, True, "Leo5"); return S, r, l


def s53():
    S, r, l = ruby_leo(); lk = at(27, 4)
    def up(t):
        flash(t, 0.12, 1.6); S(t); k = ramp(t, lk - 0.1, lk + 0.12); wrap(t, None, r, l, k); m = say("R", t); n = bump(t, 0.25, 0.55); r.place((-0.52, 0.12, -0.66), 0.82); r.pose(armL=(-1.18, 0, -0.1), armR=(-1.05 - 0.22 * k, 0, 0.42), legL=(1.45, 0, 0), legR=(1.45, 0, 0), head=(0.22, 0, 0.05), body_rot=(0.05, 0, 0)); r.face("happy", 0.5, (0.35, -0.5)); talk_mouth(r, m); l.place((0.42, -0.2, 0), -0.72); pose(l, head=(-0.24 + 0.12 * n, 0, 0.1), body_z=-0.05 * n); l.face("neutral" if t < D - 0.35 else "happy", 0.5, (-0.2, 0.5)); cam(*WRAP, 5.6, (0, -0.1, 1.4))
    return dict(up=up)


def s54():
    S, r, l = ruby_leo()
    def up(t):
        S(t + 2); m = say("R", t); k = ramp(t, 0.0, 0.6); r.place((-0.6 + 0.08 * k, 0.12, -0.78), 0.62); r.pose(armL=(-1.2, 0, -0.1), armR=(-1.1, 0, 0.5), legL=(1.45, 0, 0), legR=(1.45, 0, 0), head=(0.16, 0.16 * k, 0.12), body_rot=(0.06 + 0.03 * k, 0, 0)); r.face("happy" if t < 1.35 else "grin", 0.5, (0.35, -0.45)); talk_mouth(r, m); l.place((0.36, -0.2, 0), -0.6); pose(l, armL=(-0.6, 0, -0.2), armR=(-0.6, 0, 0.2), head=(-0.16, 0.14 * k, 0.0)); l.face("happy" if t < 1.25 else "grin", 0.5, (-0.3, 0.45)); cam((0.0, -3.7 + 0.2 * t, 1.55), (-0.04, 0, 1.42), 40, 5.6, (0, -0.25, 1.4))
    return dict(up=up)


# ---------------- 9. sorry I'm late ----------------


def tears(g, x=(0.24, -0.24)): return [(sphere("tr", (0.045, 0.03, 0.055), (0, 0, 0), TEAR, g.head, seg=12), a) for a in x]
def roll(T, t, t0, dur=0.9, side=(1, 1)):
    """Tears swell in the lower lids, then run down beside the nose."""
    for (o, x), s in zip(T, side): u = max(0, (t - t0) * s / dur); w = ramp(t, t0 - 0.5, t0); show(o, w > 0 and u < 1.0); o.location = (x * (1 + 0.1 * u), -0.478, -0.075 - 0.27 * u * u); o.scale = (0.045 * w, 0.03, (0.03 + 0.03 * min(1, u * 4)) * w)


def s55():
    f, ph = hearth(330, chair=False); g = Walt("old", False, "left"); T = tears(g); a = at(28, 5); K = lamp("AREA", (-1.4, -1.6, 1.6), 38, (1.0, 0.6, 0.3), (0, 0.4, 1.7), 0.7)
    def up(t):
        f(t); K.data.energy = 38 * (1 + 0.12 * math.sin(t * 13)); g.sit((0, 0.6, 0), 0.0, 0.13, 0.05, (0.1 + 0.02 * math.sin(t * 2.4), 0, 0.02)); g.rest(); g.face("sad", 0.5, (0, -0.35 + 0.3 * ramp(t, 0.2, 1.0))); roll(T, t, a, 1.0, (1, 0.6)); cam((0.0, -2.5 + 0.28 * t, 1.98), (0.0, 0.4, 1.8), 40, 4.5, (0, 0, 1.8))
    return dict(up=up)


def s56():
    f, g, b, d = trio(400); show(b.root, False); E_ = empty("Tc"); scarf_end(E_, 0.42, 1.12); RB = ribbon("rb", [(0, 0, 0)] * 3, 0.34, YARN, 0.03).data.splines[0].bezier_points
    def up(t):
        f(t); show(b.root, False); k = ramp(t, 0.08, 0.45); q = ramp(t, 0.55, 0.9); s = 0.024 * q * math.sin(t * 17); g.sit((-0.15, 0.75, 0.0 + s), 0.05, 0.13, 0.12 + 0.08 * k, (0.12 + 0.2 * k, 0, 0)); g.rest(); g.face("sad" if t < 0.4 else "joy", 0.5, (0, -0.5)); [setattr(o, "hide_render", True) for o in g.c.tears + g.c.blush]; h = W(g.head, (0, -0.5, 0.02)); z = lerp(1.12, h.z - 0.02, k); y = lerp(-0.05, h.y - 0.1, k); E_.location = (h.x + 0.5, y, z); E_.rotation_euler = (0, PI / 2, 0); [b.__setattr__("co", c) for b, c in zip(RB, ((h.x + 0.46, y, z), (h.x + 0.82, y + 0.1, lerp(z, 0.8, 0.35)), (1.12, 0.2, 0.82)))]
        for sd, x in (("L", 1), ("R", -1)): g.reach(sd, (h.x + 0.62 * x, y + 0.12, z - 0.22), palm=(-0.25 * x, 1, 0.1), fingers=(-0.62 * x, -0.12, 1), pole=(x, 0.1, -1), curl=0.22, thumb=0.1)
        d.place((1.2, 0.3, 0), -0.95); d.lie(t, 0.15, (0.12, 0.22, -0.2)); d.look("sad", 0.5, (-0.5, 0.5)); cam((0.1, -3.8 + 0.15 * t, 1.8), (0.08, 0.4, 1.46), 40, 5.6, (0, 0, 1.6))
    return dict(up=up)


def s57():
    f, ph = hearth(420); b = make_leo2(0.72, False); d = make_max(0.95); a = at(30, 2)
    def up(t):
        f(t); m = say("L", t); k = ramp(t, a - 0.1, a + 0.15); b.place((0.3, 0.1, 0), -0.08); pose(b, armL=(-0.5, 0, -0.5), armR=(-0.5, 0, 0.5), head=(-0.3, 0.2 * k, 0)); b.face("sad" if t < a else "happy", 0.5, (-0.05, 0.6)); talk_mouth(b, m); [o.__setattr__("rotation_euler", (0, 0.32 * s, 0)) for o, s in zip(b.brows, (1, -1))]; d.place((-0.68, 0.75, 0), 0.25); dog_sit(d, t, 0.8 * k, (-0.12, 0.32 * k, 0)); d.look("neutral", 0.5, (0.1, 0.5)); cam((0.02, -3.6, 2.55), (0.0, 0.15, 1.5), 40, 5.6, (0.2, -0.1, 1.7))
    return dict(up=up)


def s58():
    f, ph = hearth(360, chair=False); g = Walt("old", False, "left"); T = tears(g); K = lamp("AREA", (-1.4, -1.6, 1.6), 42, (1.0, 0.62, 0.34), (0, 0.4, 1.7), 0.7)
    def up(t):
        f(t); m = say("W", t); K.data.energy = 42 * (1 + 0.12 * math.sin(t * 13)); q = ramp(t, at(31, 2) + 0.1, D); g.sit((0, 0.6, 0), 0.0, 0.13, 0.1, (0.05 + 0.03 * math.sin(t * 13) * (t > 0.3), 0.04, 0)); g.rest(); g.face("happy", 0.5, (0.02, -0.12), m); [o.__setattr__("rotation_euler", (0, 0.4 * s, 0)) for o, s in zip(g.c.brows, (1, -1))]; roll(T, t, 0.45, 0.95, (0.8, 1))
        for sd, x in (("L", 1), ("R", -1)): g.reach(sd, (0.72 * x, lerp(0.1, -0.35, q), lerp(0.8, 1.2, q)), palm=(-x, -0.35, 0.2), fingers=(0.1 * x, -0.9, 0.5), pole=(x, 0.3, -1), curl=0.1)
        cam((0.0, -2.9 + 0.12 * t, 1.95), (0.0, 0.4, 1.72), 40, 4.5, (0, 0, 1.8))
    return dict(up=up)


def s59():
    f, g, b, d = trio(400); T = tears(g); K = lamp("AREA", (-1.9, -2.4, 2.0), 60, (1.0, 0.66, 0.38), (0, 0.3, 1.5), 0.9); h = 0.2
    def up(t):
        f(t); k = ramp(t, 0.0, h); q = ramp(t, h + 0.32, h + 0.62); s = 0.03 * math.sin(t * 5.5) * k; g.sit((-0.22, 0.78 - 0.06 * bump(t, h - 0.05, h + 0.2), 0), 0.28 + s, 0.13, 0.12, (0.1, 0.2 * k, 0.05)); g.rest(); b.place((lerp(0.75, 0.3, k), lerp(-0.7, 0.02, k), 0.1 * bump(t, 0, h)), PI - 0.42 + s); b.pose(armL=(-1.75, 0, 0.12), armR=(-1.6, 0, -0.1), legL=(0.12, 0, 0), legR=(0.3 * k, 0, 0), head=(0.02, -0.25 * k, 0.0), body_rot=(0.1, 0, 0)); b.face("joy", 0.5)
        g.face("sad" if t < h else "joy", 0.5 + t, (0, 0)); [setattr(o, "hide_render", True) for o in g.c.tears]; roll(T, t, h + 0.2, 1.1, (1, 0.8)); e = lerp(0.9, 0.0, k)
        g.reach("L", (0.86 + 0.2 * e, 0.12 - 0.2 * e, 1.02), palm=(-0.55, 0.85, 0), fingers=(-0.8, -0.5, 0.25), pole=(1, 0, -0.8), curl=0.12); g.reach("R", (-0.42 - 0.4 * e, -0.34, 1.18), palm=(0.25, 1, 0), fingers=(1, -0.12, 0.2), pole=(-1, 0, -0.8), curl=0.1)
        d.place((lerp(-2.0, -1.52, q), lerp(1.1, 0.78, q), 0), 0.95); d.pose(t, 1.6, (-0.1 - 0.12 * q, 0.3 * q + 0.06 * math.sin(t * 7), -0.35), body_z=0.02 + 0.08 * bump(t, h + 0.3, h + 0.7)); d.look("joy" if q > 0.5 else "happy", 0.5); cam((-0.1, -5.0 + 0.25 * t, 1.85), (-0.18, 0.3, 1.45), 40, 6.3, (0, 0, 1.6)); kick(t, h, 0.02)
    return dict(up=up)


def s60():
    f, g, b, d = trio(460); show(d.sc, False); q = at(32, 4) - 0.02; n = 28; R = [box("rg", (0.27, 0.09, 0.28), (0, 0, 0), K_RING(), bevel=0.035) for _ in range(n)]; T = empty("Tn"); scarf_end(T, 0.24, 0.5)
    def up(t):
        f(t); show(d.sc, False); k = ramp(t, q, q + 0.12); w = 0.03 * math.sin(t * 9); j = 0.05 * bump(t, q, q + 0.25); c = lerp(1.0, 0.82, k); g.sit((-0.6 * c, 0.6, 0.0), 0.12, 0.13, 0.02, (0.02, 0.12 * k + w, 0.12 * (1 - k))); g.rest(); floor_sit(b, 0.66 * c, 0.42, -0.1, t, head=(0.0, -0.18 * k + w, 0)); b.root.location.z += 0.2; d.place((0.05, 0.72, 0.0), 0); d.pose(t, 1.0, (-0.08, 0.1 * math.sin(t * 6), 0), body_z=-0.72 + j); d.look("happy" if t > q + 0.1 else "neutral", 0.5, (0, 0.2)); g.face("happy" if t < q else "stare", 0.5, (0.4, -0.4)); b.face("happy" if t < q else "grin", 0.5, (-0.3, 0)); a, e = 1.0 * c + 0.12, 0.62
        for i, o in enumerate(R): u = math.tau * i / n; o.location = (a * math.sin(u), 0.38 - e * math.cos(u), 1.08 - 0.26 * math.cos(u) + 0.2 * j); o.rotation_euler = (0.3 * math.cos(u), 0, math.atan2(e * math.sin(u), a * math.cos(u)))
        T.location = (0.56, -0.22, 0.86); T.rotation_euler = (0, 0.05 * math.sin(t * 6), 0.12); cam((0.0, -4.1, 1.8), (0.0, 0.3, 1.52), 40, 6.3, (0, -0.1, 1.6)); kick(t, q, 0.02)
    return dict(up=up)


def flat_band(pts, w=0.36):
    """The scarf lying on the floor."""
    o = ribbon("lng", pts, w, YARN, 0.03)
    for b in o.data.splines[0].bezier_points: b.tilt = PI / 2
    return o


def s61():
    f, ph = den(key=620, chair=False); armchair((-0.1, 1.95, 0), 0.0); g = Walt("old", False, "left"); b = make_leo2(0.72, False); d = make_max(0.95); show(d.sc, False); N = needles(); K = piece(0.36); y = ball((0, 0, 0), 0.2); a = at(32, 12) - 0.05; PTS = [(-0.1, 1.08, 0.07), (-0.05, 0.75, 0.07), (0.6, 0.42, 0.07), (1.2, 0.02, 0.07), (0.7, -0.5, 0.07), (-0.4, -0.42, 0.07), (-1.15, -0.75, 0.07), (-0.75, -1.35, 0.07), (0.3, -1.3, 0.07), (1.05, -1.6, 0.07)]; flat_band(PTS); E_ = empty("Te", (1.05, -1.6, 0.09)); scarf_end(E_, 0.36, 0.62); E_.rotation_euler = (-PI / 2 + 0.02, 0, 0.9)
    def up(t):
        f(t); show(d.sc, False); g.sit((-0.1, 1.8, 0), 0.0, 0.75, 0.1, (0.22, 0, 0.0)); g.rest(); c = V3((-0.1, 1.16, 1.4)); s = math.sin(t * 26)
        for sd, x, q in (("L", 1, s), ("R", -1, -s)): g.reach(sd, (c.x + 0.3 * x, c.y + 0.27, c.z - 0.1 + 0.03 * q), palm=(-x, -0.25, 0.1), fingers=(-0.35 * x, -1, 0.1), pole=(x, 0.3, -0.8), curl=0.8, thumb=0.5)
        for i, x in enumerate((1, -1)): p = c + V3((0.25 * x, -0.05, -0.07 + 0.03 * s * x)); q = c + V3((-0.13 * x, -0.02 * x, 0.2 - 0.05 * s * x)); stick(N[0][i], p, q); N[1][i].location = p
        K((c.x, c.y - 0.06, c.z), 0.0, 1.32); g.face("happy", 0.5, (0.0, -0.8)); floor_sit(b, -1.12, 0.12, 0.35, t, armL=(-2.6, 0, -0.1 + 0.15 * math.sin(t * 12)), armR=(-2.6, 0, 0.1 - 0.15 * math.sin(t * 12)), head=(-0.1, 0.12 * math.sin(t * 8), 0)); b.face("grin", 0.5); d.place((1.15 + 0.06 * math.sin(t * 6), 0.95, 0), -0.6 + 0.25 * math.sin(t * 6)); d.pose(t, 1.6, (0.1, 0.1 * math.sin(t * 9), 0.1), (0.2, 0.2, 0, 0), body_z=-0.05, body_rot=(0.1, 0, 0)); d.look("happy", 0.5); d.tongue.hide_render = True; y.location = W(d.head, (0, -0.72, -0.3)); y.rotation_euler = (t * 3, 0, 0); z = ramp(t, 0, D); cam((0.05, -5.6 - 0.9 * z, 3.7 + 0.5 * z), (0.0, 0.15, 0.95), 38, 11, (0, 0, 0.8))
    return dict(up=up)


def s62():
    f, g, N, K, put = out_of_red("old", "left", True); e = at(33, 2) + 0.06
    def up(t):
        f(t); k = ramp(t, e - 0.04, e + 0.12); q = ramp(t, D - 0.34, D - 0.12); seat(g, t, (0.12 + 0.3 * q, 0, -0.14 * k * (1 - q))); c = V3((0, -0.62, 1.36 + 0.06 * k)); knitting(g, N, t, 1.2 if t < e else 0.0, c); K(c, 0.0, 0.6); a = c + V3((-0.15, -0.06, 0.05)); w = math.exp(-4 * max(0, t - e)) * math.sin((t - e) * 26) if t > e else 0.0
        S = [a, a + V3((-0.25, -0.1, -0.3)), a + V3((-0.42, -0.08, -0.62)), a + V3((-0.5, 0, -0.95)), a + V3((-0.6, 0.1, -1.6))]; F = [a, a + V3((-0.2, -0.08, 0.16)), a + V3((-0.42, -0.08, 0.2 + 0.05 * w)), a + V3((-0.55, -0.06, 0.05 + 0.12 * w)), a + V3((-0.58 + 0.1 * w, -0.05, -0.12 + 0.16 * w))]; put([V3(vlerp(x, y, k)) for x, y in zip(S, F)])
        g.face("happy" if t < e else "stare" if t < D - 0.32 else "neutral", 0.5, (0, -0.8) if t < e or t > D - 0.32 else (-0.7, -0.35)); cam((0.0, -3.75, 1.85), (0, 0.2, 1.66), 40, 5.6, (0, -0.2, 1.8))
    return dict(up=up)


def s63():
    f, g, N, K = feet_shot("old", "bare", True); U = unravel(g, "L"); s_, put = strand("th", [(0, 0, 0)] * 4, mat("sock3", (0.97, 0.96, 0.93), 0.9), 0.016); a, c1, c2 = 0.52, 0.66, 0.95; L = empty("lfoot"); box("lt", (0.33, 0.34, 0.9), (0, 0, 0.55), mat("Leopants", (0.25, 0.27, 0.36), 0.7), L, bevel=0.04); box("ls", (0.345, 0.42, 0.34), (0, -0.03, 0.0), mat("sock3", (0.97, 0.96, 0.93), 0.9), L, bevel=0.06); box("lr", (0.35, 0.36, 0.04), (0, 0, 0.19), mat("sockg", (0.2, 0.55, 0.33), 0.8), L, bevel=0.01); M = empty("mpaw"); CT = mat("Maxcoat", (0.85, 0.52, 0.22), 0.75); box("mp", (0.26, 0.28, 0.9), (0, 0, 0.5), CT, M, bevel=0.06); box("mq", (0.29, 0.35, 0.16), (0, -0.03, 0.02), mat("Maxlight", (1.0, 0.9, 0.72), 0.75), M, bevel=0.05); PD = mat("pad", (0.25, 0.13, 0.1), 0.7); box("mk", (0.13, 0.11, 0.02), (0, 0.02, -0.065), PD, M, bevel=0.01); [box("mk", (0.05, 0.05, 0.02), (-0.08 + 0.08 * i, -0.11, -0.065), PD, M, bevel=0.008) for i in range(3)]
    def up(t):
        f(t); k = min(1, max(0, t / a)); seat(g, t, (0.3 - 0.12 * ramp(t, c1, c1 + 0.15), 0, 0.25 * ramp(t, c1, c1 + 0.15) - 0.5 * ramp(t, c2, c2 + 0.12))); c = (0, -0.62, 1.55); knitting(g, N, t, 1.8 if t < a else 0, c); K(c, 0.38 * k, 0.72); p = U(k); q = V3((0.16, -0.66, 1.6)); put([q, q + V3((0.3, -0.18, 0.02)), V3((0.62, -0.75, 1.1)), p]); show(s_, k < 0.985); w = 0.12 * math.sin(t * 24)
        for sd in "LR":
            for i, o in enumerate(g.toes.get(sd, [])): o.scale = (o.scale[0], o.scale[1], (0.062 if i else 0.08) * (1 + (0.5 * math.sin(t * 22 + i) if t > a else 0)))
        u = pop(t, c1, 0.2, 0.3); show(L, t > c1); L.location = vlerp((1.5, -0.55, 0.5), (0.72, -0.62, 0.72), u); L.rotation_euler = (-PI / 2 + 0.05, w * (t > c1 + 0.15), -0.5); v = pop(t, c2, 0.2, 0.3); show(M, t > c2); M.location = vlerp((-1.5, -0.55, 0.5), (-0.74, -0.62, 0.72), v); M.rotation_euler = (-PI / 2 + 0.05, -w * (t > c2 + 0.12), 0.45)
        g.face("neutral" if t < c1 else "happy", 0.5, (0, -0.9) if t < c1 else (0.7, -0.7) if t < c2 else (-0.7, -0.7)); cam((0.0, -4.75, 1.35), (0, 0, 1.12), 40, 6, (0, -0.6, 1.0))
    return dict(up=up)


def s64():
    f, ph = den(key=430, chair=False); d = make_max(0.95); b = make_leo2(0.72, False); show(d.st, False); T = empty("T", (0.03, 0.93, 0.86)); scarf_end(T, 0.33, 0.82); h = Arm3(-1, False, 0.86); lamp("AREA", (-0.95, -0.6, 1.9), 30, (1.0, 0.72, 0.42), (0, 0.5, 0.75), 0.35); B_ = ribbon("lng", [(0.2, 1.38, 0.95), (0.33, 1.3, 0.74), (0.5, 1.4, 0.74), (0.62, 1.62, 1.0)], 0.26, YARN, 0.03); show(b.sc, True); show(b.st, False)
    def up(t):
        f(t); k = 1.0; w = 0.02 * math.sin((t - D) * 3.2); T.rotation_euler = (lerp(-0.95, -0.62, ramp(t, 0.35, D)), 0, 0.05 + w); e = T.matrix_basis @ V3((0, 0, -0.6)); h.put((e.x + 0.1, e.y - 0.3, e.z - 0.17), (0, -0.15, 1), (-0.18, 1, 0.06), (0.42, -1, -0.5), 0.03, 0.15); d.place((-0.14, 1.95, 0.12), 0.05); d.lie(t, 1.0, (-0.3, 0.1 * math.sin(t * 5), 0)); d.look("happy" if t < 0.8 else "neutral", 0.5, (0, 0.5)); floor_sit(b, 0.72, 2.05, -0.2, t, head=(-0.25, -0.12, 0)); b.root.location.z += 0.12; b.face("grin", 0.5, (0, 0.5)); show(b.sc, True); show(b.st, False); cam((0.1, -1.5 + 0.12 * (t - D), 1.86), (0.03, 0.72, 0.8), 38, 5.6, (0, 0.35, 0.75))
    return dict(up=up)


def build(s):
    r = globals()[f"s{s}"](); flat_all(); return r


if __name__ == "__main__": run(build, DUR)
