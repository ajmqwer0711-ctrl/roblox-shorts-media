"""Kit for story 019 (the goose at the door): one red sock with a white toe in many places (hat, sleeping bag, tail warmer, glove, in a mouth), a goose that is not impressed,
a pigeon, an alley cat, a snowman, lost things (teddy, traffic cone, shopping cart), a small station with a LOST & FOUND window, a red thread over snow.
`from goose import *` re-exports snack and every older kit."""
from snack import *  # noqa: F401,F403
from rice import outside, snowground, pine_s, bridge, bz  # noqa: F401
from seollal import cottage, town, sky17, wall_clock  # noqa: F401

RIB = mat("skrib", (0.55, 0.012, 0.03), 0.95); GSW = mat("gsw", (0.97, 0.955, 0.92), 0.85); GSG = mat("gsg", (0.84, 0.83, 0.82), 0.85); GSO = mat("gso", (1.0, 0.42, 0.03), 0.42); GSO2 = mat("gso2", (0.8, 0.26, 0.02), 0.5)


# ---------------- a tube that can be bent in every frame ----------------
class Loft:
    """Round tube through a few points.  rad: one radius per point.  parts: [(share of the length where it starts, material)].  set(points) bends it."""

    def __init__(self, name, pts, rad, parts, parent=None, seg=20, res=5, sq=1.0):
        self.rad, self.seg, self.res, self.sq = list(rad), seg, res, sq; co = self.co(pts); n = len(co) // seg; me = self.me = bpy.data.meshes.new(name)
        F = [(i * seg + j, i * seg + (j + 1) % seg, (i + 1) * seg + (j + 1) % seg, (i + 1) * seg + j) for i in range(n - 1) for j in range(seg)] + [tuple(range(seg))[::-1], tuple((n - 1) * seg + j for j in range(seg))]; me.from_pydata(co, [], F); L = [0.0]
        for a, b in zip(self.C, self.C[1:]): L.append(L[-1] + (b - a).length)
        for _, m in parts: me.materials.append(m)
        for p in me.polygons: q = 0.0 if p.index == len(F) - 2 else 1.0 if p.index == len(F) - 1 else (L[p.index // seg] + L[p.index // seg + 1]) / 2 / L[-1]; p.material_index = max(k for k, (a, _) in enumerate(parts) if a <= q); p.use_smooth = p.index < len(F) - 2
        self.o = link(bpy.data.objects.new(name, me), parent)

    def co(self, pts):
        P = [V3(p) for p in pts]; n = len(P); C, R = [], []
        for i in range(n - 1):
            a, b, c, d = P[max(i - 1, 0)], P[i], P[i + 1], P[min(i + 2, n - 1)]
            for k in range(self.res): u = k / self.res; C.append(0.5 * (2 * b + (c - a) * u + (2 * a - 5 * b + 4 * c - d) * u * u + (3 * b - a - 3 * c + d) * u ** 3)); R.append(lerp(self.rad[i], self.rad[i + 1], u))
        C.append(P[-1]); R.append(self.rad[-1]); self.C = C; T = [(C[min(i + 1, len(C) - 1)] - C[max(i - 1, 0)]).normalized() for i in range(len(C))]; N = T[0].cross(V3((0, 1, 0))); N = (N if N.length > 0.1 else T[0].cross(V3((1, 0, 0)))).normalized(); out = []
        for c, t, r in zip(C, T, R):
            N = (N - t * N.dot(t)).normalized(); B = t.cross(N)
            for j in range(self.seg): a = j / self.seg * math.tau; out.append(tuple(c + N * (r * math.cos(a)) + B * (r * self.sq * math.sin(a))))
        return out

    def set(self, pts): self.me.vertices.foreach_set("co", [v for p in self.co(pts) for v in p]); self.me.update()


def cuff(parent, loc=(0, 0, 0), r=0.17, h=0.11, sq=1.0, rot=(0, 0, 0)):
    """Ribbed edge of a sock."""
    e = empty("cuf", loc, parent); e.rotation_euler = rot; e.scale = (1, sq, 1); cyl("cu0", r, h, (0, 0, 0), RED3M(), e, seg=28); n = 16
    for i in range(n): a = i / n * math.tau; cyl("cu1", 0.013, h * 1.02, (r * math.cos(a), r * math.sin(a), 0), RIB, e, seg=6)
    return e


def RED3M(): return mat("sockred", (0.72, 0.02, 0.04), 0.92)


class Sock:
    """kind hang: held at the cuff (origin = cuff), hat: origin = lower edge, tail: a sleeve that stands up, foot: on a leg (origin = ankle, foot along -y)."""
    PTS = {"hang": ([(0, 0, 0), (0, 0, -0.28), (0.02, 0, -0.54), (0.13, 0, -0.7), (0.32, 0, -0.76), (0.47, 0, -0.75), (0.55, 0, -0.745)], (0.15, 0.145, 0.14, 0.155, 0.145, 0.115, 0.02), 0.77, 0.7),
           "hat": ([(0, 0, 0), (0, 0, 0.15), (0.02, 0, 0.31), (0.13, 0, 0.47), (0.31, 0, 0.5), (0.45, 0, 0.38), (0.49, 0, 0.29)], (0.235, 0.225, 0.2, 0.165, 0.145, 0.125, 0.02), 0.72, 1.0),
           "tail": ([(0, 0, 0), (0, 0, 0.2), (0.01, 0, 0.42), (0.05, 0, 0.62), (0.14, 0, 0.75), (0.2, 0, 0.79)], (0.13, 0.13, 0.125, 0.13, 0.1, 0.02), 0.66, 1.0),
           "foot": ([(0, 0, 0.3), (0, 0, 0.12), (0, -0.03, -0.02), (0, -0.2, -0.09), (0, -0.4, -0.1), (0, -0.5, -0.1)], (0.15, 0.145, 0.16, 0.15, 0.12, 0.02), 0.66, 1.0)}

    def __init__(self, parent=None, loc=(0, 0, 0), s=1.0, kind="hang", rz=0.0):
        self.kind = kind; e = self.e = empty("sock", loc, parent); e.scale = (s,) * 3; e.rotation_euler = (0, 0, rz); self.pts, rad, toe, sq = self.PTS[kind]; self.L = Loft("sock", self.pts, rad, [(0.0, K_PLAIN()), (toe, WYARN)], e, sq=sq); z = {"foot": 0.3}.get(kind, 0.0); self.c = cuff(e, (0, 0, z), rad[0] * 1.06, 0.1, sq)

    def flop(self, dx=0.0, dy=0.0, dz=0.0):
        """Swing the end: every point moves in proportion to how far it is from the cuff."""
        n = len(self.pts) - 1; self.L.set([(p[0] + dx * (i / n) ** 2, p[1] + dy * (i / n) ** 2, p[2] + dz * (i / n) ** 2) for i, p in enumerate(self.pts)])


# ---------------- animals ----------------
class Goose:
    """White goose, 1.45 high at s=1, faces -y.  up(t, head, look, beak, lid, flop, wings, step, lean): head = where the head is, seen from the body; lid 0 = wide open, 0.5 = not impressed, 1 = asleep."""

    def __init__(self, s=1.0, hat=True, name="goose"):
        e = self.root = empty(name); e.scale = (s,) * 3; b = self.b = empty("gsb", (0, 0, 0.56), e); sphere("g1", (0.37, 0.56, 0.35), (0, 0.08, 0.0), GSW, b, seg=32); sphere("g2", (0.3, 0.31, 0.32), (0, -0.28, 0.03), GSW, b, seg=28)
        for i, x in enumerate((0, 0.08, -0.08)): o = cyl("g3", 0.17, 0.42, (x, 0.66, 0.14 + 0.02 * (i == 0)), GSW, b, r2=0.03, seg=14); o.rotation_euler = (-1.1, 0, -0.25 * (i == 1) + 0.25 * (i == 2))
        self.w = []
        for x in (1, -1):
            p = empty("gwp", (0.34 * x, -0.22, 0.16), b); sphere("g4", (0.075, 0.42, 0.22), (0.03 * x, 0.34, -0.06), GSW, p, seg=24)
            for i in range(3): sphere("g5", (0.05, 0.24, 0.07), (0.035 * x, 0.62 + 0.03 * i, 0.03 - 0.09 * i), GSG if i else GSW, p, seg=16)
            self.w.append(p)
        self.f = []
        for x in (1, -1):
            p = empty("gfp", (0.15 * x, 0.02, 0.32), e); cyl("g6", 0.04, 0.32, (0, 0, -0.15), GSO, p, seg=12)
            for i, a in enumerate((-0.42, 0, 0.42)): o = box("g7", (0.075, 0.27, 0.04), (0.11 * math.sin(a), -0.02 - 0.11 * math.cos(a), -0.3 + 0.004 * i), GSO, p, bevel=0.015); o.rotation_euler = (0, 0, a)
            sphere("g8", (0.12, 0.1, 0.012), (0, -0.12, -0.306), GSO, p, seg=16); self.f.append(p)
        self.n = Loft("gneck", [(0, -0.36, 0.05), (0, -0.44, 0.3), (0, -0.4, 0.6), (0, -0.42, 0.86)], (0.2, 0.145, 0.115, 0.125), [(0, GSW)], b, res=6); h = self.h = empty("ghd", (0, -0.45, 0.93), b)
        sphere("h1", (0.17, 0.2, 0.168), (0, 0, 0), GSW, h, seg=28); self.bk = empty("gbk", (0, -0.13, -0.035), h); sphere("h2", (0.095, 0.23, 0.062), (0, -0.13, -0.004), GSO, h, seg=20).location = (0, -0.26, -0.02); sphere("h3", (0.08, 0.2, 0.035), (0, -0.12, -0.022), GSO2, self.bk, seg=18); sphere("h4", (0.045, 0.14, 0.012), (0, -0.12, 0.006), mat("gtong", (0.95, 0.3, 0.35), 0.5), self.bk, seg=12); [sphere("h5", (0.012, 0.016, 0.008), (0.035 * x, -0.33, 0.028), BLACK, h, seg=8) for x in (1, -1)]
        self.lid, self.ey = [], []
        for x in (1, -1):
            q = empty("gey", (0.118 * x, -0.128, 0.04), h); q.rotation_euler = (0, 0, 0.62 * x); sphere("e1", (0.068, 0.03, 0.078), (0, 0, 0), GSO, q, seg=20); sphere("e2", (0.054, 0.03, 0.064), (0, -0.012, 0), WHITE_E, q, seg=20); p = sphere("e3", (0.034, 0.02, 0.042), (-0.004 * x, -0.034, -0.004), BLACK, q, seg=16); sphere("e4", (0.011, 0.01, 0.012), (0.01, -0.052, 0.014), WHITE_E, q, seg=8)
            l = box("e5", (0.15, 0.085, 0.085), (0, -0.014, 0.1), GSO, q, bevel=0.036, seg=5); self.lid.append(l); self.ey.append(p)
        self.hat = Sock(h, (0, 0.03, 0.075), 0.83, "hat") if hat else None
        if hat: self.hat.e.rotation_euler = (-0.16, 0, 0)
        self.up(0)

    def up(self, t, head=(0, -0.45, 0.93), look=(0, 0, 0), beak=0.0, lid=0.5, flop=(0, 0, 0), wings=0.0, step=0.0, lean=0.0, eye=(0, 0)):
        a = t * 9 * step; self.b.rotation_euler = (lean, 0.09 * math.sin(a) * (step > 0), 0); self.b.location.z = 0.56 + 0.02 * abs(math.cos(a)) * (step > 0) + 0.006 * math.sin(t * 2.2); H = V3(head); self.h.location = H; self.h.rotation_euler = look
        for f, x in zip(self.f, (1, -1)): f.rotation_euler = (0.5 * x * math.sin(a) * (step > 0), 0, 0); f.location.z = 0.32 + 0.07 * max(0, x * math.cos(a)) * (step > 0)
        base = V3((0, -0.36, 0.05)); back = V3((0, 0.06, -0.09)); self.n.set([base, base.lerp(H, 0.32) + V3((0, -0.05, 0.0)), base.lerp(H, 0.7) + V3((0, 0.045, 0)), H + back * 0.7])
        self.bk.rotation_euler = (0.62 * beak, 0, 0); k = 1 if (t * 0.31) % 1 > 0.05 else 2.2
        for l in self.lid: l.location.z = 0.104 - 0.1 * min(1.0, lid * k)
        for p, x in zip(self.ey, (1, -1)): p.location = (-0.004 * x + 0.016 * eye[0], -0.034, -0.004 + 0.02 * eye[1])
        for w, x in zip(self.w, (1, -1)): w.rotation_euler = (-0.5 * wings, -1.5 * wings * x, 0.35 * wings * x)
        if self.hat: self.hat.flop(*flop)


class Pigeon:
    """Grey street pigeon; its whole body is in a sock, the white toe behind.  Faces -y, 0.62 high at s=1."""

    def __init__(self, s=1.0, sock_=True):
        e = self.root = empty("pig"); e.scale = (s,) * 3; b = self.b = empty("pgbd", (0, 0, 0.24), e); G = mat("pgg", (0.36, 0.4, 0.5), 0.8); P = mat("pgp", (0.92, 0.36, 0.38), 0.6)
        if sock_: self.sk = Loft("pgsk", [(0, -0.2, 0.17), (0, -0.14, 0.05), (0, 0.04, -0.01), (0, 0.24, 0.02), (0, 0.44, 0.08), (0, 0.55, 0.12)], (0.155, 0.19, 0.205, 0.175, 0.125, 0.02), [(0, K_PLAIN()), (0.68, WYARN)], b); cuff(b, (0, -0.215, 0.195), 0.165, 0.08, rot=(0.6, 0, 0))
        else: sphere("p1", (0.19, 0.32, 0.18), (0, 0.06, 0), G, b, seg=24); [sphere("p2", (0.05, 0.27, 0.11), (0.17 * x, 0.12, 0.02), mat("pgw", (0.55, 0.58, 0.66), 0.8), b, seg=16) for x in (1, -1)]
        self.h = h = empty("pghd", (0, -0.27, 0.36), b); sphere("p3", (0.115, 0.12, 0.12), (0, -0.01, 0), G, h, seg=20); sphere("p4", (0.112, 0.11, 0.12), (0, 0.03, -0.11), mat("pgn", (0.06, 0.4, 0.32), 0.25, metal=0.5), h, seg=20); sphere("p5", (0.108, 0.108, 0.06), (0, 0.02, -0.18), mat("pgn2", (0.4, 0.12, 0.45), 0.25, metal=0.5), h, seg=20); o = cyl("p6", 0.035, 0.13, (0, -0.165, -0.02), mat("pgb", (0.12, 0.12, 0.14), 0.5), h, r2=0.012, seg=10); o.rotation_euler = (PI2 + 0.25, 0, 0); sphere("p7", (0.03, 0.03, 0.02), (0, -0.115, 0.012), WHITE, h, seg=8)
        for x in (1, -1): sphere("p8", (0.02, 0.036, 0.036), (0.1 * x, -0.045, 0.025), mat("pge", (1.0, 0.4, 0.02), 0.4), h, seg=14); sphere("p9", (0.014, 0.02, 0.02), (0.112 * x, -0.05, 0.025), BLACK, h, seg=10)
        self.f = []
        for x in (1, -1):
            p = empty("pgf", (0.075 * x, -0.02, 0.1), e); cyl("pa", 0.016, 0.1, (0, 0, -0.04), P, p, seg=8)
            for a in (-0.45, 0, 0.45): box("pb", (0.024, 0.11, 0.018), (0.045 * math.sin(a), -0.045 * math.cos(a), -0.09), P, p, bevel=0.006).rotation_euler = (0, 0, a)
            self.f.append(p)

    def up(self, t, step=0.0, look=(0, 0, 0)):
        a = t * 12 * step; k = step > 0; self.b.rotation_euler = (0, 0.07 * math.sin(a) * k, 0); self.h.location = (0, -0.27 - 0.05 * math.sin(a * 2) * k, 0.36); self.h.rotation_euler = look
        for f, x in zip(self.f, (1, -1)): f.location.y = -0.02 - 0.06 * x * math.sin(a) * k; f.location.z = 0.1 + 0.03 * max(0, x * math.cos(a)) * k


class Alley:
    """Grey alley cat, sits or walks, a sock on the tail (white toe on top).  Faces -y, 0.95 high at s=1 without the tail."""

    def __init__(self, s=1.0, sock_=True, col=(0.2, 0.21, 0.25)):
        e = self.root = empty("alley"); e.scale = (s,) * 3; C = mat("alc", col, 0.85); D = mat("ald", tuple(v * 0.45 for v in col), 0.85); L = mat("all", (0.86, 0.85, 0.83), 0.85); b = self.b = empty("alb", (0, 0, 0), e); self.st = empty("als", (0, 0, 0), b); self.wk = empty("alw", (0, 0, 0), b)
        sphere("a1", (0.24, 0.27, 0.34), (0, 0.06, 0.32), C, self.st, seg=24); sphere("a2", (0.15, 0.08, 0.22), (0, -0.19, 0.34), L, self.st, seg=18); [cyl("a3", 0.055, 0.34, (0.09 * x, -0.2, 0.17), C, self.st, seg=12) for x in (1, -1)]; [sphere("a4", (0.07, 0.1, 0.05), (0.09 * x, -0.24, 0.05), L, self.st, seg=12) for x in (1, -1)]; [sphere("a5", (0.12, 0.19, 0.14), (0.2 * x, 0.08, 0.14), C, self.st, seg=16) for x in (1, -1)]
        sphere("w1", (0.18, 0.4, 0.17), (0, 0.12, 0.42), C, self.wk, seg=24); [box("w2", (0.33, 0.045, 0.3), (0, 0.02 + 0.13 * i, 0.44), D, self.wk, bevel=0.02) for i in range(3)]; self.lg = []
        for x, y in ((0.1, -0.16), (-0.1, -0.16), (0.1, 0.4), (-0.1, 0.4)): p = empty("alp", (x, y, 0.38), self.wk); cyl("w3", 0.052, 0.36, (0, 0, -0.19), C, p, seg=12); sphere("w4", (0.06, 0.08, 0.04), (0, -0.02, -0.35), L, p, seg=12); self.lg.append(p)
        self.h = h = empty("alh", (0, -0.12, 0.74), b); box("b1", (0.44, 0.38, 0.36), (0, 0, 0), C, h, bevel=0.12, seg=5); [box("b2", (0.05, 0.24, 0.03), (0.08 * i, -0.02, 0.175), D, h, bevel=0.01) for i in (-1, 0, 1)]
        for x in (1, -1):
            cyl("b3", 0.09, 0.17, (0.14 * x, 0.02, 0.22), C, h, r2=0.008, seg=4, rot=(0, 0.2 * x, math.pi / 4)); sphere("b4", (0.075, 0.02, 0.07), (0.1 * x, -0.186, 0.02), mat("aly", (0.95, 0.82, 0.12), 0.35, emit=0.15), h, seg=18); sphere("b5", (0.02, 0.012, 0.05), (0.1 * x, -0.203, 0.015), BLACK, h, seg=12); sphere("b7", (0.05, 0.035, 0.036), (0.036 * x, -0.19, -0.07), L, h, seg=12)
            for q in (-0.03, 0.03): cyl("b8", 0.004, 0.17, (0.15 * x, -0.2, -0.065 + q), WHITE, h, seg=6, rot=(0, PI2 + 1.8 * q * x, 0))
        self.ld = [box("b6", (0.17, 0.045, 0.07), (0.1 * x, -0.188, 0.075), C, h, bevel=0.015) for x in (1, -1)]; [setattr(o, "rotation_euler", (0, 0.2 * x, 0)) for o, x in zip(self.ld, (1, -1))]; sphere("b9", (0.024, 0.02, 0.018), (0, -0.215, -0.042), mat("tnose", (0.9, 0.3, 0.35), 0.4), h, seg=10)
        self.tl = Loft("altl", [(0, 0.3, 0.1), (0, 0.4, 0.3), (0, 0.4, 0.55), (0, 0.38, 0.8)], (0.05, 0.05, 0.048, 0.045), [(0, C)], b, seg=12); self.sk = Sock(b, (0, 0.4, 0.5), 0.72, "tail") if sock_ else None; self.up(0)

    def up(self, t, step=0.0, look=(0, 0, 0), tail=None):
        k = step > 0; a = t * 9 * step; show(self.st, not k); show(self.wk, k); self.h.location = (0, -0.36, 0.7) if k else (0, -0.12, 0.76); self.h.rotation_euler = look; q = 0.07 * math.sin(t * 2.6) if tail is None else tail; y, z = (0.5, 0.42) if k else (0.28, 0.1); self.tl.set([(0, y, z), (0, y + 0.1, z + 0.18), (0.4 * q, y + 0.11, z + 0.42), (q, y + 0.08, z + 0.7)])
        if self.sk: self.sk.e.location = (0.5 * q, y + 0.11, z + 0.4); self.sk.e.rotation_euler = (0.08, 1.1 * q, 0); self.sk.flop(1.2 * q)
        for p, s in zip(self.lg, (1, -1, -1, 1)): p.rotation_euler = (0.5 * s * math.sin(a), 0, 0)


# ---------------- lost things ----------------
def teddy(loc=(0, 0, 0), s=1.0, rz=0.0, hat=True):
    e = empty("ted", loc); e.scale = (s,) * 3; e.rotation_euler = (0, 0, rz); B = mat("tedb", (0.5, 0.27, 0.11), 0.95); L = mat("tedl", (0.86, 0.66, 0.42), 0.95); sphere("t1", (0.27, 0.23, 0.3), (0, 0, 0.27), B, e); sphere("t2", (0.17, 0.06, 0.19), (0, -0.19, 0.26), L, e); h = empty("tedh", (0, -0.02, 0.68), e); sphere("t3", (0.24, 0.22, 0.22), (0, 0, 0), B, h); sphere("t4", (0.11, 0.08, 0.085), (0, -0.2, -0.05), L, h, seg=16); sphere("t5", (0.035, 0.025, 0.026), (0, -0.28, -0.02), BLACK, h, seg=10)
    for x in (1, -1): sphere("t6", (0.085, 0.05, 0.085), (0.2 * x, 0, 0.16), B, h, seg=16); sphere("t7", (0.03, 0.02, 0.035), (0.085 * x, -0.205, 0.045), BLACK, h, seg=10); sphere("t8", (0.09, 0.09, 0.2), (0.27 * x, -0.06, 0.33), B, e, seg=16).rotation_euler = (0.3, -0.7 * x, 0); sphere("t9", (0.1, 0.22, 0.1), (0.17 * x, -0.24, 0.09), B, e, seg=16); sphere("ta", (0.075, 0.03, 0.08), (0.18 * x, -0.45, 0.1), L, e, seg=14)
    sphere("tb", (0.05, 0.012, 0.05), (0.09, -0.225, 0.14), RED3M(), h, seg=4) if False else None; e["sock"] = 1; return e, h, (Sock(h, (0, 0.02, 0.08), 0.98, "hat") if hat else None)


def cone(loc=(0, 0, 0), s=1.0, hat=True):
    e = empty("tcone", loc); e.scale = (s,) * 3; O = mat("tco", (1.0, 0.25, 0.02), 0.5); W = mat("tcw", (0.97, 0.97, 0.97), 0.4); box("c1", (0.72, 0.72, 0.07), (0, 0, 0.035), O, e, bevel=0.03); cyl("c2", 0.27, 0.95, (0, 0, 0.53), O, e, r2=0.06, seg=28)
    for z, r in ((0.42, 0.207), (0.68, 0.151)): cyl("c3", r + 0.012, 0.13, (0, 0, z), W, e, r2=r - 0.017, seg=28)
    return e, Sock(e, (0, 0, 0.76), 0.72, "hat") if hat else None


def cart(loc=(0, 0, 0), s=1.0, rz=0.0):
    """A shopping cart somebody left behind, on its side view: handle at +x."""
    e = empty("cart", loc); e.scale = (s,) * 3; e.rotation_euler = (0, 0, rz); M = mat("cartm", (0.62, 0.65, 0.7), 0.3, metal=0.8); K = mat("tyre", (0.03, 0.03, 0.035), 0.6)
    def bar(a, b, r=0.014, m=M): a, b = V3(a), V3(b); o = cyl("cb", r, (b - a).length, (0, 0, 0), m, e, seg=8); o.location = (a + b) / 2; o.rotation_mode = "QUATERNION"; o.rotation_quaternion = (b - a).to_track_quat("Z", "Y")
    A = [(-0.55, 0.62), (0.45, 0.55), (0.55, 1.05), (-0.68, 0.95)]  # side of the basket (x, z)
    for y in (-0.27, 0.27):
        [bar((A[i][0], y, A[i][1]), (A[(i + 1) % 4][0], y, A[(i + 1) % 4][1]), 0.02) for i in range(4)]; [bar((lerp(-0.55, 0.45, k), y, lerp(0.62, 0.55, k)), (lerp(-0.68, 0.55, k), y, lerp(0.95, 1.05, k))) for k in (i / 9 for i in range(1, 9))]; [bar((lerp(-0.55, -0.68, k), y, lerp(0.62, 0.95, k)), (lerp(0.45, 0.55, k), y, lerp(0.55, 1.05, k))) for k in (0.35, 0.68)]
        bar((-0.5, y, 0.6), (-0.42, y, 0.16), 0.02); bar((0.5, y, 0.56), (0.42, y, 0.16), 0.02); bar((-0.5, y, 0.22), (0.5, y, 0.22), 0.02); bar((0.55, y, 1.05), (0.72, y, 1.12), 0.02)
        for x in (-0.44, 0.44): cyl("cw", 0.09, 0.045, (x, y, 0.09), K, e, rot=(PI2, 0, 0), seg=20)
    for i in range(6): x = lerp(-0.55, 0.45, i / 5); bar((x, -0.27, lerp(0.62, 0.55, i / 5)), (x, 0.27, lerp(0.62, 0.55, i / 5)))
    for k in (0.0, 0.5, 1.0): bar((lerp(-0.55, -0.68, k), -0.27, lerp(0.62, 0.95, k)), (lerp(-0.55, -0.68, k), 0.27, lerp(0.62, 0.95, k)), 0.018); bar((lerp(0.45, 0.55, k), -0.27, lerp(0.55, 1.05, k)), (lerp(0.45, 0.55, k), 0.27, lerp(0.55, 1.05, k)), 0.018)
    bar((0.72, -0.3, 1.12), (0.72, 0.3, 1.12), 0.032, mat("carth", (0.1, 0.35, 0.75), 0.5)); return e


def snowman(loc=(0, 0, 0), s=1.0, rz=0.0):
    """Returns (empty, head, tip of the carrot in head space)."""
    e = empty("snm", loc); e.scale = (s,) * 3; e.rotation_euler = (0, 0, rz); S = mat("snms", (0.93, 0.95, 1.0), 0.95); K = mat("coal", (0.02, 0.02, 0.025), 0.9); W = mat("twig", (0.2, 0.1, 0.04), 0.9); sphere("s1", (0.58, 0.55, 0.5), (0, 0, 0.42), S, e, seg=36); sphere("s2", (0.42, 0.4, 0.38), (0, 0, 1.1), S, e, seg=32); h = empty("snh", (0, 0, 1.68), e); sphere("s3", (0.31, 0.3, 0.29), (0, 0, 0), S, h, seg=32)
    for x in (1, -1):
        sphere("s4", (0.045, 0.03, 0.05), (0.115 * x, -0.27, 0.07), K, h, seg=12)
        for a, b, r in (((0.38, 0, 1.2), (0.86, -0.06, 1.5), 0.026), ((0.72, -0.04, 1.415), (0.8, -0.04, 1.62), 0.018), ((0.72, -0.04, 1.415), (0.93, -0.08, 1.38), 0.016)): a, b = V3((a[0] * x, a[1], a[2])), V3((b[0] * x, b[1], b[2])); o = cyl("s5", r, (b - a).length, (0, 0, 0), W, e, r2=r * 0.6, seg=8); o.location = (a + b) / 2; o.rotation_mode = "QUATERNION"; o.rotation_quaternion = (b - a).to_track_quat("Z", "Y")
    for i in range(5): a = -0.7 + 0.35 * i; sphere("s6", (0.022, 0.02, 0.022), (0.17 * math.sin(a), -0.275 + 0.03 * abs(a), -0.06 - 0.075 * math.cos(a)), K, h, seg=8)
    [sphere("s7", (0.04, 0.03, 0.04), (0, -0.4 + 0.02 * i, 1.22 - 0.17 * i), K, e, seg=10) for i in range(2)]; o = cyl("s8", 0.055, 0.42, (0, -0.47, 0.0), mat("carrot", (1.0, 0.36, 0.03), 0.6), h, r2=0.008, seg=14); o.rotation_euler = (PI2, 0, 0); return e, h, (0, -0.68, 0)


# ---------------- the station ----------------
def station(kind="dawn", key=420, warm=190, snow=True, bench=True, sign=True):
    """Small wooden station seen from the rails: wall at y=1.6, bench at y=0.95 (seat 0.62 high, centre x=0), LOST & FOUND window above it.  Returns the snow update."""
    N = kind == "night"; BG.inputs[0].default_value = {"night": (0.05, 0.07, 0.2, 1), "dawn": (0.45, 0.42, 0.6, 1), "day": (0.6, 0.74, 0.95, 1)}[kind]; BG.inputs[1].default_value = {"night": 0.8, "dawn": 0.85, "day": 1.0}[kind]
    W = mat("stw", (0.1, 0.3, 0.27), 0.85); W2 = mat("stw2", (0.065, 0.21, 0.19), 0.85); C = mat("stc", (0.93, 0.87, 0.74), 0.7); F = mat("stf", (0.5, 0.5, 0.55), 0.9); box("sf", (40, 4.6, 0.5), (0, 0.6, -0.25), F); box("sfs", (40, 4.6, 0.07), (0, 0.6, 0.02), mat("snown", (0.72, 0.78, 0.96), 0.95), bevel=0.03); box("sfl", (40, 0.14, 0.012), (0, -1.35, 0.06), mat("stl", (1.0, 0.76, 0.1), 0.6)); box("sgr", (60, 40, 0.2), (0, -21.7, -0.75), SNOW); box("sw", (40, 0.3, 7), (0, 1.75, 3.5), W)
    for i in range(44): box("swb", (0.05, 0.05, 7), (-8.6 + 0.4 * i, 1.6, 3.5), W2)
    box("swr", (40, 0.12, 0.14), (0, 1.58, 0.98), C, bevel=0.02); box("rf", (40, 2.6, 0.22), (0, 0.6, 4.55), W2); box("rfs", (40, 2.8, 0.3), (0, 0.6, 4.8), SNOW, bevel=0.12, seg=4); r = random.Random(4)
    for i in range(40): l = r.uniform(0.12, 0.5); cyl("ici", 0.035, l, (-8 + 0.41 * i, -0.68, 4.44 - l / 2), mat("ice", (0.75, 0.88, 1.0), 0.1, emit=0.25), r2=0.004, seg=8).rotation_euler = (math.pi, 0, 0)
    if sign:
        box("lf0", (2.3, 0.16, 1.02), (0, 1.55, 2.62), C, bevel=0.03); box("lf1", (2.1, 0.1, 0.82), (0, 1.5, 2.62), mat("lfs", (0.12, 0.1, 0.12), 0.8))
        for i in range(8): box("lf2", (2.08, 0.05, 0.085), (0, 1.45, 2.26 + 0.103 * i), mat("lfs2", (0.42, 0.44, 0.48), 0.5, metal=0.4), bevel=0.012)
        box("lf3", (2.9, 0.1, 0.5), (0, 1.5, 3.42), C, bevel=0.03); text_obj("lft", "LOST & FOUND", 0.33, (0, 1.42, 3.3), mat("lfr", (0.75, 0.03, 0.05), 0.6), extrude=0.012); box("lf4", (2.5, 0.42, 0.08), (0, 1.36, 2.08), C, bevel=0.02)
    if bench:
        B = mat("bnw", (0.42, 0.22, 0.09), 0.6); [box("bn1", (2.7, 0.15, 0.06), (0, 0.72 + 0.18 * i, 0.6), B, bevel=0.015) for i in range(3)]; [box("bn2", (2.7, 0.06, 0.15), (0, 1.26 + 0.03 * i, 0.82 + 0.2 * i), B, bevel=0.015) for i in range(2)]; I = mat("bni", (0.05, 0.06, 0.08), 0.5, metal=0.5)
        for x in (-1.15, 1.15): box("bn3", (0.07, 0.6, 0.06), (x, 0.92, 0.54), I); [box("bn4", (0.07, 0.06, 0.56), (x, y, 0.27), I) for y in (0.68, 1.18)]; box("bn5", (0.07, 0.06, 0.6), (x, 1.24, 0.84), I)
    lm = lamp("SPOT", (0.0, 0.35, 4.3), warm * 3.2, (1.0, 0.74, 0.42), (0, 0.8, 0.6), 0.4); lm.data.spot_size = 1.5; lm.data.spot_blend = 0.8; cyl("stlm", 0.2, 0.14, (0, 0.35, 4.36), mat("bni", (0.05, 0.06, 0.08), 0.5, metal=0.5), r2=0.09, seg=20); sphere("stlb", (0.09, 0.09, 0.07), (0, 0.35, 4.27), mat("lampg", (1, 0.85, 0.55), 0.3, emit=9.0, emit_col=(1, 0.78, 0.45)), seg=14)
    lamp("AREA", (-3.5, -6.5, 4.6), key, {"night": (0.62, 0.72, 1.0), "dawn": (1.0, 0.8, 0.74), "day": (1.0, 0.96, 0.9)}[kind], (0, 0.6, 1.1), 4); lamp("AREA", (4.5, -3.5, 3.4), key * 0.45, {"night": (0.5, 0.6, 1.0), "dawn": (1.0, 0.56, 0.42), "day": (0.8, 0.88, 1.0)}[kind], (0, 0.6, 1.1), 2.5)
    S = precip("snow", 6, -3.6, 0.0, 170, 9) if snow else None; return (lambda t, sp=1.1: precip_update(S, t, sp, 0.2)) if snow else (lambda t, sp=0: None)


def thread(name, pts, r=0.02): return strand(name, pts, mat("thr", (0.95, 0.02, 0.05), 0.8, emit=0.35), r)
