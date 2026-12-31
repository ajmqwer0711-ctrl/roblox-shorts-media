"""Kit for story 020 (Mom counts to three): Gus' tiny mother and her even tinier mothers, giant numbers that fall on the floor, a messy room that hops, a vacuum cleaner, a wardrobe,
a washing basket, a news studio, a street that cleans up in the middle of the night.  `from mama import *` re-exports goose and every older kit."""
from goose import *  # noqa: F401,F403

DRESS = ((0.88, 0.05, 0.36), (0.05, 0.46, 0.22), (1.0, 0.5, 0.04), (0.14, 0.2, 0.82))
CLOTHES = ((0.9, 0.22, 0.22), (0.98, 0.76, 0.18), (0.22, 0.52, 0.92), (0.36, 0.72, 0.4), (0.78, 0.42, 0.85), (0.95, 0.94, 0.9), (0.18, 0.22, 0.42), (1.0, 0.55, 0.7))
WHITE_ = mat("mwht", (0.98, 0.98, 0.96), 0.6)


# ---------------- the mothers ----------------
def hair_curlers(c, m):
    """She has not finished her hair."""
    h = c.head; P = mat("curlr", (0.05, 0.62, 0.95), 0.45); K = mat("curlk", (0.01, 0.22, 0.4), 0.7); box("hc0", (1.05, 0.95, 0.28), (0, 0.05, 0.36), m, h, bevel=0.12, seg=4); box("hc1", (1.05, 0.32, 0.74), (0, 0.34, 0.08), m, h, bevel=0.12, seg=4); [sphere("hc2", (0.12, 0.26, 0.22), (x, 0.0, 0.16), m, h, seg=18) for x in (0.52, -0.52)]
    for x, y, z in ((-0.33, -0.3, 0.52), (0, -0.33, 0.56), (0.33, -0.3, 0.52), (-0.31, 0.03, 0.62), (0.02, 0.0, 0.67), (0.35, 0.03, 0.62), (-0.2, 0.34, 0.56), (0.18, 0.34, 0.56)): cyl("cr0", 0.135, 0.31, (x, y, z), P, h, rot=(0, PI2, 0), seg=20); cyl("cr1", 0.155, 0.17, (x, y, z), m, h, rot=(0, PI2, 0), seg=20); cyl("cr2", 0.075, 0.32, (x, y, z), K, h, rot=(0, PI2, 0), seg=14)


def make_mama(s=0.44, i=0):
    """i 0: Gus' mother (pink dress, curlers).  1 2 3: her mother, HER mother and hers: the same pose, another dress, a white bun.  c.finger(side, n): 0 fist, 1 one finger, 2 two."""
    c = Char(f"Mama{i}", DRESS[i], (0.93, 0.8, 0.66), s, hair_curlers if i == 0 else hair_gran, (0.34, 0.2, 0.13) if i == 0 else (0.93, 0.93, 0.95), shoes=((1.0, 0.62, 0.78), (0.4, 0.22, 0.1), (0.5, 0.1, 0.1), (0.95, 0.85, 0.3))[i]); dk = tuple(v * 0.72 for v in DRESS[i])
    glasses(c, ((0.08, 0.06, 0.1), (0.85, 0.6, 0.12), (0.08, 0.06, 0.1), (0.85, 0.6, 0.12))[i], 0.24); A = mat("apron", (1, 0.97, 0.92), 0.8); c.skirt = box("skirt", (1.1, 0.66, 0.66), (0, 0, 0.78), mat(f"mskirt{i}", dk, 0.85), c.body, bevel=0.07)
    c.apron = [box("ap1", (0.66, 0.05, 0.66), (0, -0.29, 1.52), A, c.body, bevel=0.02), box("ap2", (0.84, 0.05, 0.6), (0, -0.35, 0.8), A, c.body, bevel=0.02), box("ap3", (1.12, 0.68, 0.09), (0, 0, 1.12), A, c.body, bevel=0.02), box("ap4", (0.4, 0.04, 0.24), (0, -0.385, 0.84), mat(f"mpoc{i}", DRESS[i], 0.85), c.body, bevel=0.02)]
    style2(mega(c), (0.2, 0.09, 0.03), k=(1.4, 1.2)); c.F = {sd: [box("fgr", (0.15, 0.16, 0.4), (x, -0.05, -1.06), SKIN, c.sh[sd], bevel=0.06, seg=4) for x in (0.0, 0.11, -0.11)] for sd in "LR"}
    for b in c.brows: b.location.y = -0.5
    def finger(side="R", n=1):
        for sd, F in c.F.items(): F[0].hide_render = not (sd == side and n == 1); F[1].hide_render = F[2].hide_render = not (sd == side and n == 2)
    c.finger = finger; finger("R", 0); return c


def lenses(c, k=0.0):
    """White glare on her glasses: returns the two discs (scale z = how much of the lens it covers)."""
    M = mat("lens", (0.85, 0.93, 1.0), 0.1, emit=1.1); return [sphere("lns", (0.225, 0.012, 0.225), (x, -0.512, 0.06), M, c.head, seg=30) for x in (0.23, -0.23)]


# ---------------- the numbers ----------------
def numeral(txt="1", h=2.4, parent=None, loc=(0, 0, 0), col=(0.95, 0.02, 0.03), edge=(1.0, 0.97, 0.9), dp=0.2, emit=0.55):
    """Huge solid number that stands on the floor (origin at the middle of its foot, faces -y)."""
    e = empty("num", loc, parent); k = h / 2.4; ext = None
    def glyph(size, off, m):
        q = text_obj("nu", txt, size, (0, 0, 0), m, extrude=dp * k); q.data.offset = off; q.data.resolution_u = 4; bpy.context.view_layer.update(); me = bpy.data.meshes.new_from_object(q.evaluated_get(bpy.context.evaluated_depsgraph_get())); R = q.matrix_world.copy(); bpy.data.objects.remove(q)
        for v in me.vertices: v.co = R @ v.co
        return me, [min(v.co[i] for v in me.vertices) for i in range(3)], [max(v.co[i] for v in me.vertices) for i in range(3)]
    _, lo, hi = glyph(1.0, 0.0, BLACK); size = h / (hi[2] - lo[2]); cx, z0 = (lo[0] + hi[0]) / 2 * size, lo[2] * size
    for off, y, m in ((0.0, 0.0, mat("numf" + str(col), col, 0.35, emit=emit)), (0.045 * k, 0.05 * k, mat("nume" + str(edge), edge, 0.5, emit=0.35)), (0.09 * k, 0.1 * k, mat("numk", (0.03, 0.0, 0.02), 0.6))):
        me, _, _ = glyph(size, off, m); me.materials.clear(); me.materials.append(m)
        for v in me.vertices: v.co = (v.co.x - cx, v.co.y + y, v.co.z - z0)
        link(bpy.data.objects.new("num1", me), e)
    return e


# ---------------- the mess ----------------
def pizza(parent=None, loc=(0, 0, 0), rz=0.0, s=1.0):
    e = empty("piz", loc, parent); e.scale = (s,) * 3; e.rotation_euler = (0, 0, rz); C = mat("cardboard", (0.62, 0.43, 0.24), 0.9); box("pz0", (0.86, 0.86, 0.07), (0, 0, 0.035), C, e, bevel=0.015); l = box("pz1", (0.86, 0.05, 0.84), (0, 0.45, 0.45), C, e, bevel=0.015); l.rotation_euler = (-0.25, 0, 0); cyl("pz2", 0.3, 0.012, (0, 0.415, 0.47), mat("pzr", (0.85, 0.1, 0.08), 0.7), e, rot=(PI2 - 0.25, 0, 0), seg=24)
    for a in (0.5, 2.0, 4.3): p = empty("pz3", (0.05 * math.cos(a), 0.05 * math.sin(a), 0.085), e); p.rotation_euler = (0, 0, a); o = cyl("pz4", 0.2, 0.035, (0.18, 0, 0), mat("pzc", (1.0, 0.72, 0.18), 0.5), p, seg=3); o.scale = (1.15, 0.85, 1); box("pz5", (0.06, 0.32, 0.06), (0.1, 0, 0.0), mat("pzb", (0.78, 0.45, 0.16), 0.8), p, bevel=0.02); [cyl("pz6", 0.035, 0.02, (0.17 + 0.09 * i, 0.03 * (-1) ** i, 0.02), mat("pzp", (0.75, 0.08, 0.05), 0.5), p, seg=12) for i in range(2)]
    return e


def can(parent=None, loc=(0, 0, 0), i=0, lie=False, rz=0.0):
    e = empty("can", loc, parent); e.rotation_euler = (PI2 if lie else 0, 0, rz); cyl("cn0", 0.095, 0.29, (0, 0, 0 if lie else 0.15), mat("can" + str(i), ((0.1, 0.6, 0.95), (0.95, 0.25, 0.55), (0.3, 0.75, 0.3))[i % 3], 0.3, metal=0.4), e, seg=20); [cyl("cn1", 0.082, 0.02, (0, 0, z - (0.15 if lie else 0)), mat("chrm", (0.9, 0.92, 0.95), 0.2, metal=0.7), e, seg=20) for z in (0.0, 0.3)]; return e


def plates(parent=None, loc=(0, 0, 0), n=7, seed=3):
    e = empty("pls", loc, parent); r = random.Random(seed); P = []
    for i in range(n): P.append(cyl("pl", 0.17, 0.045, (r.uniform(-0.03, 0.03) * i ** 0.5, r.uniform(-0.03, 0.03), 0.03 + 0.055 * i), mat("plt" + str(i % 3), ((0.97, 0.97, 0.98), (0.55, 0.78, 0.95), (0.98, 0.85, 0.5))[i % 3], 0.3), e, r2=0.27, seg=28))
    return e


def rags(parent=None, loc=(0, 0, 0), n=8, r=0.42, seed=1, h=0.5, s=0.24):
    """A heap of clothes: soft lumps, sleeves and socks."""
    e = empty("rag", loc, parent); q = random.Random(seed)
    for i in range(n):
        a = i * 2.4; k = (i / max(1, n - 1)); d = r * (1 - k * 0.85); x, y, z = d * math.cos(a), d * math.sin(a) * 0.8, 0.1 + (h - 0.1) * k; C = mat("clth" + str((i + seed) % 8), CLOTHES[(i + seed) % 8], 0.95); o = sphere("rg", (s * q.uniform(0.9, 1.3), s * q.uniform(0.8, 1.1), s * q.uniform(0.45, 0.7)), (x, y, z), C, e, seg=16); o.rotation_euler = (q.uniform(-0.4, 0.4), q.uniform(-0.4, 0.4), q.uniform(0, 3))
        if i % 3 == 0: b = box("rs", (s * 1.7, s * 0.55, s * 0.32), (x * 1.35, y * 1.35, z * 0.8), C, e, bevel=s * 0.14); b.rotation_euler = (0, 0.35, a)
    return e


class Mess:
    """Rubbish all over the lounge floor.  up(q): q = seconds since something heavy landed; everything hops.  k 0..1 keeps the first share of the things."""
    AT = (("rags", (-1.12, 0.35), 0.0), ("pizza", (-0.62, -0.62), 0.35), ("plates", (0.28, 0.42), 0), ("can", (-0.05, -0.3), 0), ("can", (0.98, -0.72), 1), ("can2", (0.02, -0.95), 2), ("can2", (-1.15, -0.95), 1), ("bag", (1.25, 0.1), 0), ("rags2", (1.35, 0.75), 0), ("chips", (-0.25, 0.1), 0), ("shoe", (0.62, -1.05), 0), ("can", (-0.42, 0.45), 2), ("ball", (-1.3, -0.3), 0), ("mug", (0.72, 0.3), 0))

    def __init__(self, k=1.0, seed=7, sock=True):
        r = random.Random(seed); self.I = []
        for j, (n, (x, y), a) in enumerate(self.AT[: round(len(self.AT) * k)]):
            p = (x, y, 0.0)
            if n == "rags": o = rags(None, p, 9, 0.42, 1, 0.55)
            elif n == "rags2": o = rags(None, p, 7, 0.34, 4, 0.42, 0.2)
            elif n == "pizza": o = pizza(None, p, a)
            elif n == "plates": o = plates(None, p)
            elif n == "can": o = can(None, p, a)
            elif n == "can2": o = can(None, (x, y, 0.095), a, True, r.uniform(0, 3))
            elif n == "bag": o = bag(None, (x, y, 0.16), 0.5)[0]; o.rotation_euler = (-1.2, 0, 0.7)
            elif n == "chips":
                o = empty("chs", p)
                for i in range(7): c = chip(o, (r.uniform(-0.3, 0.3), r.uniform(-0.25, 0.25), 0.05), 0.55); c.rotation_euler = (PI2 + r.uniform(-0.3, 0.3), 0, r.uniform(0, 3))
            elif n == "shoe": o = empty("shw", p); box("sh0", (0.2, 0.42, 0.12), (0, 0, 0.07), mat("shw", (0.95, 0.2, 0.2), 0.6), o, bevel=0.05); box("sh1", (0.2, 0.2, 0.16), (0, 0.1, 0.17), mat("shw", (0.95, 0.2, 0.2), 0.6), o, bevel=0.05); box("sh2", (0.21, 0.44, 0.05), (0, 0, 0.025), WHITE_, o, bevel=0.02); o.rotation_euler = (0, 0, 0.9)
            elif n == "ball": o = empty("bll", p); sphere("bl0", (0.15,) * 3, (0, 0, 0.15), mat("bll", (0.95, 0.42, 0.08), 0.7), o, seg=24); ring("bl1", 0.151, (0, 0, 0.15), BLACK, o, 0.008)
            else: o = empty("mgg", p); cyl("mg0", 0.09, 0.2, (0, 0, 0.1), mat("mgg", (0.2, 0.45, 0.9), 0.35), o, seg=20); ring("mg1", 0.06, (0.11, 0, 0.1), mat("mgg", (0.2, 0.45, 0.9), 0.35), o, 0.016)
            self.I.append((o, tuple(o.location), tuple(o.rotation_euler), r.uniform(0.75, 1.25) * (0.6 if "rags" in n else 1), r.uniform(-1, 1)))
        self.sock = Sock(None, (-0.05, 0.92, 0.09), 0.62, "hang") if sock else None  # the last sock looks out from under the sofa
        if sock: self.sock.e.rotation_euler = (PI2, 0.3, -0.5)

    def up(self, q):
        for o, l, a, k, w in self.I:
            u = q / (0.34 * k ** 0.5); z = 0.62 * k * 4 * u * (1 - u) if 0 < u < 1 else 0.0; o.location = (l[0], l[1], l[2] + 0.55 * z); o.rotation_euler = (a[0] + 0.5 * w * z, a[1] + 0.4 * w * z, a[2] + (0.6 * w * min(1, max(0, u))))


# ---------------- machines and furniture ----------------
def vacuum(parent=None, loc=(0, 0, 0)):
    """Upright vacuum cleaner facing -y, origin on the floor under its head, grip at about (0, 0.98, 1.42).  Returns (empty, the swinging part)."""
    e = empty("vac", loc, parent); R = mat("vacr", (0.95, 0.08, 0.1), 0.28); K = mat("vack", (0.04, 0.04, 0.06), 0.45); G = mat("vacg", (0.75, 0.85, 0.95), 0.15); box("v1", (0.92, 0.52, 0.22), (0, 0, 0.14), R, e, bevel=0.08, seg=4); box("v2", (0.84, 0.08, 0.1), (0, -0.25, 0.08), K, e, bevel=0.03); [sphere("v8", (0.09, 0.03, 0.05), (0.25 * x, -0.255, 0.18), mat("vacl", (1, 0.95, 0.7), 0.3, emit=7.0), e, seg=14) for x in (1, -1)]
    p = empty("v3", (0, 0.16, 0.2), e); p.rotation_euler = (-0.6, 0, 0); box("v4", (0.44, 0.36, 0.86), (0, 0.02, 0.46), R, p, bevel=0.12, seg=4); cyl("v5", 0.16, 0.56, (0, -0.16, 0.5), G, p, seg=24); cyl("v5b", 0.13, 0.3, (0, -0.19, 0.38), mat("vacd", (0.45, 0.4, 0.38), 0.95), p, seg=20); cyl("v6", 0.035, 0.7, (0, 0.06, 1.15), K, p, seg=12); box("v7", (0.34, 0.1, 0.1), (0, 0.06, 1.5), K, p, bevel=0.04); return e, p


def wardrobe(loc=(0, 0, 0), w=2.1, h=3.3, d=1.2, col=(0.72, 0.42, 0.2)):
    """Returns (empty, right door, left door): right rotation z > 0 opens, left < 0 opens."""
    e = empty("wrd", loc); M = mat("wrd" + str(col), col, 0.6); I = mat("wrdi", (0.16, 0.08, 0.05), 0.9); box("w0", (w, 0.08, h), (0, d / 2, h / 2), I, e); [box("w1", (0.1, d, h), (x * w / 2, 0, h / 2), M, e, bevel=0.02) for x in (1, -1)]; box("w2", (w + 0.24, d + 0.14, 0.16), (0, 0, h), M, e, bevel=0.04); box("w3", (w + 0.1, d, 0.14), (0, 0, 0.07), M, e, bevel=0.03); D = []
    for x in (1, -1):
        p = empty("wdr", (x * (w / 2), -d / 2, 0), e); box("w4", (w / 2 - 0.01, 0.09, h - 0.24), (-x * w / 4, 0, h / 2 + 0.02), M, p, bevel=0.025); [box("w5", (w / 2 - 0.3, 0.04, h * 0.36), (-x * w / 4, -0.045, h * (0.29 + 0.44 * i)), mat("wrdp", tuple(v * 1.18 for v in col), 0.55), p, bevel=0.03) for i in range(2)]; sphere("w6", (0.06,) * 3, (-x * (w / 2 - 0.14), -0.1, h * 0.5), GOLDM, p, seg=14); D.append(p)
    return e, D[0], D[1]


def hamper(loc=(0, 0, 0), s=1.0, full=True):
    """Round washing basket, 0.75 high, the washing looks out of it."""
    e = empty("hmp", loc); e.scale = (s,) * 3; B = mat("hmp", (0.86, 0.62, 0.32), 0.85); B2 = mat("hmp2", (0.66, 0.42, 0.18), 0.85); cyl("h0", 0.4, 0.66, (0, 0, 0.34), B, e, r2=0.52, seg=36); [ring("h1", 0.41 + 0.028 * i, (0, 0, 0.08 + 0.145 * i), B2, e, 0.03, rot=(PI2, 0, 0)) for i in range(5)]
    for i in range(16): a = i / 16 * math.tau; o = cyl("h2", 0.022, 0.66, (0.468 * math.cos(a), 0.468 * math.sin(a), 0.34), B2, e, seg=8); o.rotation_euler = (-0.18 * math.sin(a), 0.18 * math.cos(a), 0)
    [ring("h3", 0.12, (0.53 * x, 0, 0.62), B2, e, 0.03, rot=(0, 0, PI2)) for x in (1, -1)]; cyl("h4", 0.47, 0.02, (0, 0, 0.665), mat("hmpd", (0.14, 0.08, 0.05), 0.9), e, seg=36)
    if full: rags(e, (0, 0, 0.56), 9, 0.3, 2, 0.3, 0.2)
    return e


def gleam(n=9, seed=3, x=(-1.3, 1.3), y=(-0.5, 2.5), z=(0.4, 3.2), s=0.22, name="glm"):
    """Four-pointed sparkles that come and go: up(t) with t = seconds since everything is clean."""
    r = random.Random(seed); M = mat("glm", (1, 1, 0.92), 1, emit=7.0); G = []
    for i in range(n): e = empty(name, (r.uniform(*x), r.uniform(*y), r.uniform(*z))); [sphere(name + "a", v, (0, 0, 0), M, e, seg=8) for v in ((1, 0.04, 0.07), (0.07, 0.04, 1))]; G.append((e, r.uniform(0, 0.5), r.uniform(0.6, 1.2) * s))
    def up(t):
        for e, a, k in G: u = ((t - a) / 0.42) if t >= a else -1; u = u % 1.7 if u >= 0 else -1; v = math.sin(PI * u) if 0 <= u <= 1 else 0; e.scale = (k * v + 1e-3,) * 3; e.rotation_euler = (0, 0.5 * u, 0); [show(q, v > 0.03) for q in e.children]
    return up


def broom(parent=None, loc=(0, 0, 0), s=1.0):
    """Origin at the grip, the brush hangs down."""
    e = empty("brm", loc, parent); e.scale = (s,) * 3; cyl("bm0", 0.035, 1.5, (0, 0, -0.35), mat("bmw", (0.55, 0.3, 0.12), 0.7), e, seg=10); cyl("bm1", 0.2, 0.42, (0, 0, -1.28), mat("bms", (0.95, 0.74, 0.25), 0.95), e, r2=0.07, seg=14); cyl("bm2", 0.1, 0.06, (0, 0, -1.1), mat("bmr", (0.8, 0.1, 0.1), 0.7), e, seg=14); return e


# ---------------- other people who heard it ----------------
def make_anchor(s=0.8):
    """News reader: dark suit, red tie, perfect hair."""
    c = Char("Anchor", (0.035, 0.06, 0.17), (0.03, 0.04, 0.1), s, hair_dad, (0.07, 0.035, 0.02), shoes=(0.02, 0.02, 0.03)); style2(mega(c), (0.1, 0.3, 0.6), lash=False); W_ = WHITE_; R = mat("tie", (0.85, 0.03, 0.05), 0.6); o = cyl("an0", 0.23, 0.03, (0, -0.262, 1.78), W_, c.body, seg=3, rot=(PI2, 0, 0)); o.rotation_euler = (PI2, PI2 * 3, 0); o.scale = (1.7, 1.0, 1); box("an1", (0.11, 0.03, 0.52), (0, -0.285, 1.62), R, c.body, bevel=0.01); box("an2", (0.15, 0.04, 0.1), (0, -0.29, 1.93), R, c.body, bevel=0.02); box("an3", (0.16, 0.02, 0.06), (0.3, -0.27, 1.72), W_, c.body); sphere("an4", (0.22, 0.2, 0.13), (0.14, -0.28, 0.52), mat("Anchorhair", (0.07, 0.035, 0.02), 0.5), c.head, seg=20); return c


def make_sleeper(i=0, s=0.62):
    """A neighbour in pyjamas and a nightcap."""
    C = ((0.35, 0.6, 0.95), (0.95, 0.5, 0.65), (0.45, 0.78, 0.45), (0.95, 0.75, 0.3))[i % 4]; M = mat("ncap" + str(i % 4), C, 0.85); c = Char(f"Slp{i}", C, C, s, hair_dad if i % 2 == 0 else hair_mom, ((0.2, 0.1, 0.05), (0.85, 0.55, 0.15), (0.1, 0.08, 0.08), (0.6, 0.25, 0.08))[i % 4], shoes=(0.95, 0.9, 0.85)); style2(mega(c), lash=False)
    cyl("nc0", 0.5, 0.12, (0, 0, 0.5), WHITE_, c.head, seg=28); L_ = Loft("ncl", [(0, 0, 0.5), (0.02, 0, 0.72), (0.14, 0, 0.95), (0.38, 0, 1.0), (0.58, 0, 0.82)], (0.47, 0.4, 0.27, 0.15, 0.05), [(0, M)], c.head); sphere("nc1", (0.1,) * 3, (0.6, 0, 0.77), WHITE_, c.head, seg=14); [box("pjb", (0.05, 0.02, 0.05), (0, -0.265, z), WHITE_, c.body) for z in (1.3, 1.52, 1.74)]; return c
