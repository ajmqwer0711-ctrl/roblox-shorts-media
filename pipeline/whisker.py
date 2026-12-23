"""Kit for story 015 (my stepmom is feeding a tiger): a big tiger on four legs, the boy with a brass pot for a helmet (its two handles look like ears: that is
the point), the stepmom in a bride's green and red, the old healer, the yard with the ten-step line, the clearing on the mountain, the healer's hut.
`from whisker import *` re-exports walt and everything below it.  The yard and the clearing use the same staging on purpose: she sits in front, facing us, eyes
closed; whoever is behind her comes closer."""
from walt import *  # noqa: F401,F403

TG = mat("tgo", (1.0, 0.36, 0.035), 0.62); TIN = mat("tgin", (1.0, 0.62, 0.55), 0.6); WHISK = mat("whisk", (1, 1, 0.97), 0.4, emit=0.7); TNOSE = mat("tnose2", (0.95, 0.35, 0.42), 0.35)
BRASS = mat("brass2", (0.95, 0.62, 0.12), 0.24, metal=0.75, emit=0.05); DIRT = (0.36, 0.25, 0.16); STEP = 0.62; LINE_Y = -2.7


# ---------------- the tiger ----------------
def band(q, y, w, a=0.63, c=0.54, R=0.34, low=0.0, z0=0.06, m=STRIPE, off=0.012, name="bnd"):
    """A pointed stripe that hugs the rounded trunk (cross-section in x, z) from one flank over the back to the other."""
    P = [(a, low)] + [(a - R + R * math.cos(u), c - R + R * math.sin(u)) for u in [i * PI2 / 6 for i in range(7)]]; P += [(-x, z) for x, z in reversed(P)]; n = len(P); vs, fs = [], []
    L = [0.0]
    for i in range(1, n): L.append(L[-1] + math.dist(P[i], P[i - 1]))
    for i, (x, z) in enumerate(P):
        u = L[i] / L[-1]; k = min(1.0, 3.2 * min(u, 1 - u)) ** 0.7; r = math.hypot(x, z); ox, oz = x * (1 + off / r), z * (1 + off / r); vs += [(ox, y - w * k / 2 + 0.1 * (1 - k), oz + z0), (ox, y + w * k / 2 + 0.1 * (1 - k), oz + z0)]
    for i in range(n - 1): fs.append((2 * i, 2 * i + 1, 2 * i + 3, 2 * i + 2))
    me = bpy.data.meshes.new(name); me.from_pydata(vs, [], fs); me.materials.append(m); return link(bpy.data.objects.new(name, me), q)


PI2 = math.pi / 2


def hy(x, z):
    """Front surface of the tiger's head (rounded box 1.5 x 1.1 x 1.22)."""
    dx, dz = max(0.0, abs(x) - 0.37), max(0.0, abs(z) - 0.23); return -(0.17 + math.sqrt(max(0.0, 0.1444 - dx * dx - dz * dz)))


class Beast:
    """Four legs, faces -y. stand / sit / lie set the body, look sets the face."""

    def __init__(self, s=1.25):
        r = self.root = empty("beast"); r.scale = (s,) * 3; self.s = s; b = self.body = empty("bb", (0, 0, 0), r); q = self.tr = empty("btr", (0, 1.0, 1.2), b); self.neck = empty("bnk", (0, -2.12, 0.42), q); h = self.head = empty("bhd", (0, -0.3, 0.3), self.neck)
        box("bt", (1.26, 2.5, 1.08), (0, -0.95, 0.06), TG, q, bevel=0.34, seg=6); box("bch", (0.92, 0.5, 0.86), (0, -2.02, -0.08), CREAM, q, bevel=0.2, seg=4); box("bbl", (0.98, 2.0, 0.34), (0, -0.95, -0.36), CREAM, q, bevel=0.14, seg=4); sphere("bnc", (0.5, 0.5, 0.5), (0, -2.05, 0.3), TG, q)
        for i, y in enumerate((-1.72, -1.4, -1.06, -0.72, -0.38, -0.06)): band(q, y, 0.19 if i % 2 else 0.15, low=(-0.12, 0.12)[i % 2])
        self.leg, self.paw = {}, {}
        for k, x, y in (("FL", 0.4, -1.72), ("FR", -0.4, -1.72), ("RL", 0.42, 0), ("RR", -0.42, 0)):
            p = empty("bl" + k, (x, y, -0.23), q) if k[0] == "F" else empty("bl" + k, (x, 1.0, 0.97), b); box("blg", (0.46, 0.5, 0.86), (0, 0, -0.36), TG, p, bevel=0.14, seg=4); j = self.paw[k] = empty("bpj", (0, 0, -0.72), p); box("bpw", (0.54, 0.64, 0.27), (0, -0.07, -0.115), CREAM, j, bevel=0.11, seg=4)
            for i in (-1, 1): box("btoe", (0.025, 0.05, 0.13), (0.1 * i, -0.385, -0.14), STRIPE, j)
            for z in (-0.22, -0.46): box("bls", (0.475, 0.3, 0.085), (0.0, 0.11, z), STRIPE, p, bevel=0.03)
            if k[0] == "R": sphere("bhn", (0.34, 0.5, 0.5), (0.02 * (1 if x > 0 else -1), -0.02, 0.0), TG, p)
            self.leg[k] = p
        box("bhx", (1.5, 1.1, 1.22), (0, 0, 0), TG, h, bevel=0.38, seg=7); self.ears = []
        for x in (1, -1):
            e = empty("ber", (0.5 * x, 0.06, 0.5), h); sphere("be1", (0.25, 0.12, 0.27), (0, 0, 0.12), TG, e, seg=20); sphere("be2", (0.15, 0.06, 0.17), (0, -0.085, 0.12), TIN, e, seg=16); sphere("be3", (0.15, 0.1, 0.09), (0, 0.02, 0.33), STRIPE, e, seg=14); self.ears.append(e)
            sphere("bck", (0.34, 0.16, 0.3), (0.42 * x, -0.4, -0.27), CREAM, h, seg=20); sphere("bpf", (0.27, 0.2, 0.2), (0.2 * x, -0.57, -0.2), CREAM, h, seg=22); sphere("beb", (0.17, 0.05, 0.1), (0.33 * x, hy(0.33, 0.42) + 0.02, 0.42), CREAM, h, seg=16)
            for z, l in ((0.16, 0.22), (-0.04, 0.28), (-0.24, 0.24)): o = box("bfs", (0.05, l, 0.085), (0.752 * x, -0.06, z), STRIPE, h, bevel=0.02); o = box("bfs2", (0.2, 0.05, 0.08), (0.62 * x, hy(0.62, z) - 0.03, z), STRIPE, h, bevel=0.02); o.rotation_euler = (0, 0, 0.75 * x)
            for y in (0.05, 0.3): box("bts", (0.42, 0.1, 0.05), (0.3 * x, y, 0.6), STRIPE, h, bevel=0.02)
        for z, l in ((0.54, 0.3), (0.43, 0.22), (0.32, 0.32)): box("bk", (l, 0.05, 0.05), (0, hy(0, z) - 0.005, z), STRIPE, h, bevel=0.015)  # the sign for "king" that Korean painters see on a tiger's forehead
        for z in (0.375, 0.485): box("bkv", (0.05, 0.05, 0.11), (0, hy(0, z) - 0.002, z), STRIPE, h)
        sphere("bno", (0.13, 0.08, 0.085), (0, -0.765, -0.06), TNOSE, h, seg=18); self.lip = [arc_curve("bm", [(0, -0.785, -0.13), (0.09 * x, -0.79, -0.27), (0.25 * x, -0.735, -0.255)], STRIPE, h, 0.017) for x in (1, -1)]; sphere("bcn", (0.2, 0.13, 0.11), (0, -0.53, -0.42), CREAM, h, seg=16)
        self.mouth = sphere("bmo", (0.26, 0.09, 0.2), (0, -0.6, -0.36), RED, h, seg=22); self.tong = sphere("btg", (0.17, 0.07, 0.1), (0, -0.655, -0.45), TONG, h, seg=16); self.fang = [cyl("bfg", 0.045, 0.16, (0.15 * x, -0.72, -0.31), WHITE, h, r2=0.005, seg=10, rot=(math.pi, 0, 0)) for x in (1, -1)]
        IR = mat("tgeye", (1.0, 0.74, 0.08), 0.25, emit=0.35); GL = mat("tgglow", (1.0, 0.85, 0.25), 0.4, emit=7.0); self.eye, self.glow, self.arc, self.arcs = [], [], [], []
        for x in (1, -1):
            e = empty("bey", (0.36 * x, -0.545, 0.13), h); sphere("by0", (0.225, 0.045, 0.245), (0, 0.012, 0), STRIPE, e, seg=22); sphere("by1", (0.195, 0.06, 0.215), (0, 0, 0), IR, e, seg=24); p = sphere("by2", (0.09, 0.03, 0.15), (0, -0.05, 0), BLACK, e, seg=18); l = sphere("by3", (0.045, 0.02, 0.05), (0.05, -0.078, 0.075), WHITE_E, e, seg=10); l2 = sphere("by4", (0.022, 0.015, 0.025), (-0.045, -0.076, -0.07), WHITE_E, e, seg=8); self.eye.append((e, p, l, l2, x))
            self.glow.append(sphere("bgl", (0.19, 0.05, 0.2), (0.36 * x, -0.58, 0.13), GL, h, seg=22)); self.arc.append(arc_curve("bhp", [((0.36 + d) * x, -0.57, z) for d, z in ((-0.18, 0.08), (0, 0.21), (0.18, 0.08))], STRIPE, h, 0.026)); self.arcs.append(arc_curve("bsl", [((0.36 + d) * x, -0.57, z) for d, z in ((-0.18, 0.13), (0, 0.04), (0.18, 0.13))], STRIPE, h, 0.026))
        self.wh = []
        for x in (1, -1):
            for i, a in enumerate((0.2, 0.02, -0.17)):
                e = empty("bw", (0.33 * x, -0.66, -0.16 - 0.06 * i), h); o = cyl("bwh", 0.0135, 0.78, (0.39 * x, 0, 0), WHISK, e, r2=0.006, seg=8, rot=(0, PI2 * x, 0)); e.rotation_euler = (0, -a * x, 0.22 * x); self.wh.append(e)
        self.one = self.wh[0]  # the whisker she is after (his left, the top one)
        self.tl = [sphere("btl", (0.13,) * 3, (0, 0, 0), STRIPE if i % 3 == 2 or i > 13 else TG, q, seg=14) for i in range(16)]; self.stand(0); self.look("calm", 0.5)

    def place(self, loc, rz=0.0): self.root.location = loc; self.root.rotation_euler = (0, 0, rz)

    def ear(self, k=0.0, wig=0.0):
        """k: 0 up, 1 flat (afraid), -0.3 pricked."""
        for e, x in zip(self.ears, (1, -1)): e.rotation_euler = (0, (0.25 + 1.0 * k) * x + wig, 0); e.scale = (1, 1, 1 - 0.35 * max(k, 0))

    def tail(self, t, up=1.0, sp=3.0, amp=0.5):
        p = Vector((0, 0.22, 0.2))
        for i, o in enumerate(self.tl): a = up * min(1.35, -0.5 + 0.17 * i) - (1 - up) * 0.35 * (1 if i < 3 else 0.0); la = amp * math.sin(t * sp - i * 0.33) * min(1, i / 5); p = p + 0.155 * Vector((math.sin(la), math.cos(a) * math.cos(la), math.sin(a) * math.cos(la))); o.location = p; o.scale = (0.14 - 0.003 * i,) * 3

    def legs(self, FL=0, FR=0, RL=0, RR=0, out=0.0, fz=1.0):
        for k, a in (("FL", FL), ("FR", FR), ("RL", RL), ("RR", RR)): x = 1 if k[1] == "L" else -1; self.leg[k].rotation_euler = (a, 0, out * x if k[0] == "R" else 0); self.leg[k].scale = (1, 1, fz if k[0] == "F" else 1); self.paw[k].rotation_euler = (-a if a < -1.2 else 0, 0, 0)  # lying: the sole stays on the ground

    def stand(self, t, walk=0.0, sp=1.0, head=(0, 0, 0), crouch=0.0):
        w = math.sin(t * 7 * sp) * walk; self.body.location = (0, 0, 0.05 * abs(math.cos(t * 7 * sp)) * walk + 0.012 * math.sin(t * 2.2) - 0.16 * crouch); self.tr.rotation_euler = (0.05 * crouch, 0.03 * w, 0); self.legs(0.5 * w - 0.35 * crouch, -0.5 * w - 0.35 * crouch, -0.5 * w + 0.35 * crouch, 0.5 * w + 0.35 * crouch); self.neck.rotation_euler = (head[0] + 0.03 * w, head[1], head[2]); self.tail(t, 1.0)

    def lie(self, t, head=(0, 0, 0), breathe=1.0, tail=0.35):
        self.body.location = (0, 0, -0.71 + 0.014 * breathe * math.sin(t * 2.4)); self.tr.rotation_euler = (0, 0, 0); self.legs(-1.5, -1.5, -1.42, -1.42, 0.5); self.neck.rotation_euler = head; self.tail(t, tail, 1.6, 0.7)

    def sit(self, t, head=(0, 0, 0), pitch=0.46):
        self.body.location = (0, 0, -0.55 + 0.01 * math.sin(t * 2.4)); self.tr.rotation_euler = (-pitch, 0, 0); self.legs(pitch, pitch, -1.42, -1.42, 0.45, 1.2); self.neck.rotation_euler = (head[0] + pitch * 0.92, head[1], head[2]); self.tail(t, 0.25, 2.4, 0.9)

    def purr(self, t, k=1.0): self.root.location.x += 0.011 * k * math.sin(t * 131); self.root.location.z += 0.008 * k * math.sin(t * 173 + 1)

    def look(self, kind="calm", t=0.5, at=(0, 0), k=None):
        """kind: calm, wide (round pupils), slit (hunting), happy and sleep (closed), one (one eye open), glow (only the eyes, in the dark). k = open mouth."""
        shut = {"happy": self.arc, "sleep": self.arcs, "one": self.arcs}.get(kind); blink = kind in ("calm", "wide") and (t * 0.31 + 0.2) % 1.0 < 0.045; pw, ph = {"wide": (0.135, 0.165), "slit": (0.04, 0.165), "one": (0.075, 0.15)}.get(kind, (0.09, 0.15))
        for A in (self.arc, self.arcs):
            for o in A: o.hide_render = A is not shut
        for i, (e, p, l, l2, x) in enumerate(self.eye):
            on = kind != "glow" and (shut is None or (kind == "one" and i == 0)); show(e, on); e.scale = (1, 1, 0.08 if blink else 0.62 if kind == "one" else 1); p.scale = (pw, 0.03, ph); p.location = (0.07 * at[0], -0.05, 0.07 * at[1]); l.location = (0.05 + 0.07 * at[0], -0.078, 0.075 + 0.07 * at[1]); l2.location = (-0.045 + 0.07 * at[0], -0.076, -0.07 + 0.07 * at[1])
        if kind == "one": self.arcs[0].hide_render = True
        for o in self.glow: o.hide_render = kind != "glow"; o.scale = (0.19, 0.05, 0.2 * (0.08 if (t * 0.5 + 0.1) % 1.0 < 0.05 else 1))
        m = k is not None and k > 0.05; self.mouth.hide_render = self.tong.hide_render = not m
        for o in self.fang: o.hide_render = not m
        if m: self.mouth.scale = (0.2 + 0.06 * k, 0.09, 0.06 + 0.17 * k); self.mouth.location.z = -0.3 - 0.09 * k; self.tong.location.z = -0.33 - 0.16 * k; self.tong.scale = (0.16, 0.07, 0.04 + 0.07 * k)

    def eyes_world(self): bpy.context.view_layer.update(); return self.head.matrix_world.translation.copy()


# ---------------- people ----------------
def pot(parent=None, loc=(0, 0, 0), s=1.0):
    """Brass cooking pot, upside down, two loop handles on top of the sides: from the front, a head with two ears."""
    e = empty("pot", loc, parent); e.scale = (s,) * 3; cyl("pt1", 0.63, 0.5, (0, 0, 0.12), BRASS, e, r2=0.56, seg=36); cyl("pt2", 0.56, 0.12, (0, 0, 0.42), BRASS, e, r2=0.42, seg=36); cyl("pt3", 0.68, 0.06, (0, 0, -0.12), BRASS, e, seg=36); cyl("pt4", 0.635, 0.03, (0, 0, 0.2), mat("brass3", (0.6, 0.34, 0.05), 0.35, metal=0.7), e, seg=36)
    for x in (1, -1): o = ring("pth", 0.165, (0.5 * x, 0, 0.46), BRASS, e, 0.05); o.rotation_euler = (0, 0.55 * x, 0)
    return e


def make_dol(s=0.66, pot_=True):
    """The boy. .pot is the helmet (show it or not), .ladle is in his right hand."""
    c = Char("Dol", (0.95, 0.92, 0.84), (0.82, 0.78, 0.7), s, hair_cowlick, INK, shoes=(0.45, 0.28, 0.14)); hanbok(c, ribbon=(0.95, 0.55, 0.06)); reskin(c, KSKIN); V = mat("dvest", (0.05, 0.27, 0.78), 0.8); F = mat("dfur", (0.98, 0.96, 0.92), 0.95)
    for x in (1, -1): box("dv", (0.36, 0.58, 0.92), (0.345 * x, 0, 1.5), V, c.body, bevel=0.07); box("dvf", (0.07, 0.05, 0.92), (0.165 * x, -0.29, 1.5), F, c.body, bevel=0.02)
    box("dvb", (1.03, 0.16, 0.92), (0, 0.22, 1.5), V, c.body, bevel=0.06); box("dvl", (1.06, 0.6, 0.08), (0, 0.004, 1.06), F, c.body, bevel=0.03); box("dgap", (0.27, 0.05, 0.12), (0, -0.3, 1.06), mat("Doltop", (0.95, 0.92, 0.84), 0.6), c.body); style2(mega(c), (0.36, 0.17, 0.05), lash=False, k=(1.5, 1.3))
    for o in c.body.children:  # these lay exactly level with the vest and the shirt: two surfaces in one place give black patches
        if o.name.startswith("collar"): o.location.y -= 0.005 if o.location.x > 0 else 0.0
        elif o.name.startswith(("rk", "rt")): o.location.y -= 0.011
    c.pot = pot(c.head, (0, 0.02, 0.36), 0.98); c.pot.rotation_euler = (0.1, 0.06, 0); c.crown = [o for o in c.head.children if o.name.startswith(("lick", "cl0", "clf"))]
    def helmet(on=True):
        show(c.pot, on)
        for o in c.crown: o.hide_render = on
    c.helmet = helmet; helmet(pot_); return c


def spread(name, m, parent, R=1.3, H=0.5, n=14, seg=112, rings=10):
    """A wide skirt spread on the ground, with pleats. Lies round (0, -0.16, 1.0) of the body."""
    vs, fs = [(0, 0, H)], []
    for j in range(1, rings + 1):
        u = j / rings
        for i in range(seg): a = i * math.tau / seg; w = math.cos(n * a) * u ** 1.5; r = R * math.sin(u * PI2) * (1 + 0.035 * w); vs.append((r * math.cos(a), 0.93 * r * math.sin(a), H * math.cos(u * PI2) ** 0.8 + 0.035 * w * (1 - 0.6 * u)))
    for i in range(seg): fs.append((0, 1 + i, 1 + (i + 1) % seg))
    for j in range(rings - 1):
        for i in range(seg): a, b = 1 + j * seg + i, 1 + j * seg + (i + 1) % seg; fs.append((a, a + seg, b + seg, b))
    me = bpy.data.meshes.new(name); me.from_pydata(vs, [], fs); me.materials.append(m); me.polygons.foreach_set("use_smooth", [True] * len(me.polygons)); o = bpy.data.objects.new(name, me); o.location = (0, -0.16, 1.0); return link(o, parent)


def make_seya(s=0.95):
    """The stepmom: green jacket and red skirt, what a bride wears. sit_(True) puts her on the ground in a circle of red."""
    c = Char("Seya", (0.05, 0.4, 0.17), (0.9, 0.9, 0.9), s, hair_bun, INK, shoes=(0.96, 0.96, 0.96)); hanbok(c, skirt=(0.86, 0.035, 0.05), ribbon=(0.98, 0.75, 0.12)); reskin(c, KSKIN); style2(mega(c), (0.3, 0.13, 0.05), k=(1.42, 1.24)); J = mat("jade", (0.35, 0.85, 0.62), 0.2)
    cyl("binyeo", 0.035, 0.98, (0, 0.6, -0.16), GOLD, c.head, seg=12, rot=(0, PI2, 0)); [sphere("bin", (0.075,) * 3, (0.5 * x, 0.6, -0.16), J, c.head, seg=14) for x in (1, -1)]; RS = mat("Seyachima", (0.86, 0.035, 0.05), 0.8)
    c.dome = spread("dome", RS, c.body); c.folds = [box("bk2", (1.06, 0.3, 0.55), (0, 0.342, -0.2), bpy.data.materials.get("Seyahair") or mat("Seyahair", INK, 0.55), c.head, bevel=0.1, seg=4)]
    keep = [o for o in c.body.children if o.name.startswith("chima")] + [o for h in c.hip.values() for o in h.children]
    def sit_(on=True):
        c.dome.hide_render = not on
        for o in keep: o.hide_render = on
        c.sat = on
    c.sit_ = sit_; sit_(False); return c


def seat(c, loc, rz=0.0, t=0.0, head=(0, 0, 0), armL=(-0.62, 0, -0.42), armR=(-0.62, 0, 0.42), lean=0.0):
    """Seya on the ground, hands in her lap."""
    s = c.root.scale[0]; c.place((loc[0], loc[1], loc[2] - 0.93 * s), rz); c.pose(armL=armL, armR=armR, head=head, body_z=0.012 * math.sin(t * 2.1), body_rot=(lean, 0, 0))


def lids(c, t=0.0, smile=True):
    """Eyes closed, calm: the smiling arcs without the grin."""
    c.face("grin" if smile else "neutral", t)
    if smile:
        for m in c.mouths.values(): m.hide_render = True
        c.mouths["smile"].hide_render = False
        if hasattr(c, "kids_follow"): c.kids_follow()


def hair_healer(c, m):
    h = c.head; box("hh0", (1.04, 0.94, 0.26), (0, 0.04, 0.38), m, h, bevel=0.12, seg=4); box("hhb", (1.06, 0.32, 0.8), (0, 0.34, 0.04), m, h, bevel=0.12, seg=4); sphere("hhn", (0.33, 0.3, 0.42), (0, 0.1, 0.78), m, h); cyl("hhs", 0.03, 1.0, (0, 0.1, 0.74), WOOD, h, seg=8, rot=(0.2, 1.25, 0))
    for x in (0.52, -0.52): sphere("hhl", (0.1, 0.22, 0.42), (x, 0.02, 0.0), m, h)
    for i, (x, z) in enumerate(((0.44, 0.92), (0.55, 0.86), (0.5, 1.0))): sphere("hlf", (0.1, 0.03, 0.05), (x, 0.1, z), mat("lett", (0.25, 0.7, 0.15), 0.7), h, seg=12).rotation_euler = (0, -0.5 + 0.7 * i, 0)


def make_healer(s=0.74):
    c = Char("Healer", (0.62, 0.5, 0.34), (0.4, 0.34, 0.3), s, hair_healer, (0.93, 0.93, 0.96), shoes=(0.5, 0.36, 0.2)); hanbok(c, skirt=(0.27, 0.2, 0.34), ribbon=(0.35, 0.12, 0.1)); reskin(c, KSKIN); style2(mega(c), (0.12, 0.2, 0.28), lash=False, k=(1.15, 0.95)); W = mat("hbrow", (0.96, 0.96, 0.98), 0.9)
    for b in c.brows: b.data.materials[0] = W; [sphere("bb", (0.145, 0.06, 0.062), (0, -0.02, 0.012), W, b, seg=16), sphere("bb", (0.06, 0.05, 0.075), (math.copysign(0.115, b.location.x), -0.02, -0.03), W, b, seg=12)]
    for x in (1, -1): [arc_curve("wr", [((0.33 + 0.04 * i) * x, -0.452, -0.02 - 0.06 * i), ((0.38 + 0.04 * i) * x, -0.44, -0.07 - 0.06 * i), ((0.42 + 0.02 * i) * x, -0.42, -0.14 - 0.05 * i)], mat("wrk", (0.72, 0.42, 0.28), 0.7), c.head, 0.01) for i in range(2)]
    for i in range(9): a = PI2 + 1.5 * (i - 4) / 4; sphere("neckl", (0.075, 0.06, 0.085), (0.42 * math.cos(a), -0.3, 1.98 - 0.5 * math.sin(a)), (mat("garl", (0.97, 0.94, 0.86), 0.6), mat("chil", (0.85, 0.06, 0.04), 0.4))[i % 2], c.body, seg=12)
    return c


def make_baba(s=1.04):
    """Dad, in a horsehair hat."""
    c = Char("Baba", (0.72, 0.8, 0.86), (0.88, 0.86, 0.8), s, hair_dad, INK, shoes=(0.96, 0.96, 0.96)); hanbok(c, ribbon=(0.1, 0.2, 0.45)); reskin(c, KSKIN); style2(mega(c), (0.2, 0.1, 0.05), lash=False); G = mat("gat", (0.02, 0.02, 0.025), 0.5)
    cyl("gt1", 0.98, 0.035, (0, 0.02, 0.5), G, c.head, seg=40); cyl("gt2", 0.46, 0.5, (0, 0.02, 0.75), G, c.head, r2=0.4, seg=32); box("mst", (0.32, 0.05, 0.05), (0, -0.465, -0.13), BLACK, c.head, bevel=0.02); return c


# ---------------- things ----------------
CELAD = mat("porc", (0.95, 0.96, 0.98), 0.22); BLUEP = mat("porcb", (0.06, 0.18, 0.7), 0.3)
def bowl(loc=(0, 0, 0), kind="soup", parent=None, s=1.0, steam=True):
    """THE bowl: white with a blue band. Returns (empty, up(t))."""
    e = empty("bowl", loc, parent); e.scale = (s,) * 3; cyl("bw0", 0.2, 0.08, (0, 0, 0.04), CELAD, e, seg=28); cyl("bw1", 0.24, 0.26, (0, 0, 0.2), CELAD, e, r2=0.42, seg=36); cyl("bw2", 0.385, 0.07, (0, 0, 0.255), BLUEP, e, r2=0.417, seg=36); cyl("bw3", 0.43, 0.035, (0, 0, 0.335), CELAD, e, seg=36); f = empty("bwf", (0, 0, 0.35), e); st = []
    if kind == "soup":
        cyl("sp", 0.385, 0.015, (0, 0, 0.006), mat("soup", (0.98, 0.72, 0.3), 0.2), f, seg=32); [sphere("spd", (0.12, 0.12, 0.06), (0.17 * math.cos(a), 0.17 * math.sin(a), 0.03), mat("dump", (1.0, 0.96, 0.86), 0.5), f, seg=14) for a in (0.4, 2.4, 4.5)]
        [cyl("spg", 0.045, 0.02, (0.24 * math.cos(a), 0.24 * math.sin(a), 0.022), mat("scal", (0.2, 0.62, 0.12), 0.6), f, seg=10) for a in (1.4, 3.4, 5.6, 0.0)]
    elif kind == "meat": meat((0, 0, 0.12), f, 0.62)
    if steam and kind == "soup": st = [(sphere("stm", (0.07,) * 3, (0, 0, 0), mat("steam", (1, 1, 1), 1, emit=0.5), e, seg=10), i) for i in range(6)]
    def up(t):
        for o, i in st: u = (t * 0.55 + i / 6) % 1.0; o.location = (0.1 * math.sin(i * 2.1 + 5 * u), 0.05 * math.cos(i), 0.42 + 0.75 * u); q = 0.085 * math.sin(math.pi * u); o.scale = (q, q, q * 1.3)
    up(0.3); e["food"] = f.name; return e, up


def meat(loc=(0, 0, 0), parent=None, s=1.0):
    """The one everybody knows from cartoons."""
    e = empty("meat", loc, parent); e.scale = (s,) * 3; M = mat("meat2", (0.62, 0.2, 0.08), 0.35); B = mat("bone", (1, 0.96, 0.85), 0.5); sphere("mt1", (0.52, 0.36, 0.36), (0, 0, 0), M, e); cyl("mt2", 0.075, 1.5, (0, 0, 0), B, e, seg=14, rot=(0, PI2, 0))
    for x in (0.76, -0.76): [sphere("mt3", (0.1,) * 3, (x, 0, 0.075 * k), B, e, seg=12) for k in (1, -1)]
    for x in (-0.2, 0.05, 0.28): box("mt4", (0.05, 0.3, 0.02), (x, -0.12, 0.31), mat("grill", (0.28, 0.08, 0.03), 0.5), e).rotation_euler = (0.35, 0, 0.3)
    return e


def scissors(parent=None, loc=(0, 0, 0), s=1.0):
    """Old iron scissors with big round grips. Returns (empty, open_(angle)). They point to +z."""
    e = empty("scis", loc, parent); e.scale = (s,) * 3; M = mat("steel", (0.78, 0.82, 0.88), 0.16, metal=0.85, emit=0.06); H = []
    for x in (1, -1):
        a = empty("sch", (0, 0, 0), e); o = box("scb", (0.13, 0.03, 1.0), (0.03 * x, 0.02 * x, 0.5), M, a, bevel=0.012); cyl("scp", 0.045, 0.62, (-0.12 * x, 0.02 * x, -0.28), M, a, seg=10).rotation_euler = (0, 0.42 * x, 0); ring("scr", 0.24, (-0.36 * x, 0.02 * x, -0.74), M, a, 0.05); H.append((a, x))
    cyl("scx", 0.05, 0.1, (0, 0, 0), GOLD, e, seg=12, rot=(PI2, 0, 0))
    def open_(k): [setattr(a, "rotation_euler", (0, k * x, 0)) for a, x in H]
    open_(0.3); return e, open_


def big_whisker(parent=None, loc=(0, 0, 0), l=0.9, r=0.018): return cyl("onew", r, l, loc, mat("whglow", (1, 1, 0.92), 0.4, emit=2.6), parent, r2=r * 0.4, seg=8)


# ---------------- places ----------------
def footprints(n, y0, dy=-STEP, x=0.0, m=None):
    M = m or mat("fprint", (0.13, 0.08, 0.05), 1.0); return [box("fpr", (0.23, 0.38, 0.012), (x + 0.16 * (1 if i % 2 else -1), y0 + dy * (i + 0.5), 0.008), M, bevel=0.005) for i in range(n)]


def dirt_line(y=LINE_Y, w=4.4, k=1.0, x0=None):
    """The line he scratched into the yard. k: how much of it is there; the wind takes a little more each time."""
    r = random.Random(4); M = mat("dline", (0.93, 0.86, 0.7), 0.95, emit=0.12); out = []
    for i in range(22): x = -w / 2 + w * (i + 0.5) / 22; o = box("dl", (w / 22 * r.uniform(0.85, 1.25), 0.085 * r.uniform(0.8, 1.2), 0.012), (x, y + r.uniform(-0.02, 0.02), 0.012), M); o.rotation_euler = (0, 0, r.uniform(-0.08, 0.08)); o.hide_render = r.random() > k; out.append(o)
    return out


class Home:
    """The house (porch in front, floor 0.5 high) with one sliding door: .door(k) opens it. Its porch edge is ten steps from the line."""

    def __init__(self, night_=True, glow=1.5, y=5.0, lit=True):
        e = self.e = hut((0, y, 0), glow=glow if night_ else 0.12); [setattr(o, "hide_render", True) for q in e.children if q.name.startswith("door") for o in q.children]; d = self.d = empty("bdoor", (0, 0, 0.5), e); self.y = y
        P = mat("paperN" if night_ else "paperD", (1.0, 0.82, 0.55) if night_ else (0.98, 0.94, 0.84), 0.9, emit=glow if night_ else 0.15, emit_col=(1.0, 0.66, 0.3) if night_ else (1, 1, 1)); I = mat("inroom" + str(night_), (0.9, 0.5, 0.2) if night_ else (0.1, 0.07, 0.05), 1, emit=0.55 if night_ else 0.0); plane("inr", 3.4, 3.5, (0, 1.4, 1.75), I, parent=d); box("inf", (3.4, 1.5, 0.06), (0, 0.7, 0.0), mat("ondol", (0.5, 0.29, 0.1), 0.3), d)
        def panel(x, y_):
            q = empty("pnl", (x, y_, 0), d); plane("pnp", 1.66, 3.44, (0, 0, 1.74), P, parent=q)
            for a in (-0.8, 0.8): box("pf1", (0.1, 0.07, 3.5), (a, -0.03, 1.75), WOOD, q, bevel=0.015)
            for z in (0.05, 3.45): box("pf2", (1.7, 0.07, 0.1), (0, -0.03, z), WOOD, q, bevel=0.015)
            for a in (-0.4, 0, 0.4): box("pf3", (0.035, 0.04, 3.44), (a, -0.03, 1.74), WOOD, q)
            for i in range(1, 7): box("pf4", (1.6, 0.04, 0.035), (0, -0.03, 0.05 + 3.4 * i / 7), WOOD, q)
            return q
        self.left = panel(-0.83, 0.05); self.right = panel(0.83, -0.05); self.light = lamp("AREA", (0.6, y + 0.9, 2.3), 0, (1.0, 0.66, 0.34), (0.6, -4, 0.0), 1.2); box("step", (2.2, 0.55, 0.24), (0, y - 1.75, 0.12), mat("kstone", (0.42, 0.42, 0.44), 0.9), bevel=0.05)

    def door(self, k, energy=420): self.right.location.x = 0.83 - 1.6 * k; self.light.data.energy = energy * k


def wall_gate(y=0.0, w=2.9, open_=True):
    """Mud wall with a small straw roof and a gap in it."""
    CL = mat("clay", (0.72, 0.55, 0.36), 0.95); r = random.Random(6)
    for x in (1, -1):
        box("gw", (9, 0.6, 1.7), (x * (w / 2 + 4.6), y, 0.85), CL, bevel=0.05); box("gwr", (9.2, 1.1, 0.34), (x * (w / 2 + 4.6), y, 1.85), STRAW, bevel=0.14); cyl("gp", 0.17, 4.1, (x * w / 2, y, 2.05), WOOD, seg=14)
        for i in range(16): rock((0.26, 0.12, 0.2), (x * (w / 2 + 0.5 + r.uniform(0, 7.5)), y - 0.32, r.uniform(0.2, 1.4)), i, mat("kstone", (0.42, 0.42, 0.44), 0.9), 2)
    box("gb", (w + 0.9, 0.3, 0.26), (0, y, 4.0), WOOD, bevel=0.04); o = cyl("gr1", 2.5, 0.7, (0, y, 4.45), STRAW, r2=1.2, seg=4, rot=(0, 0, math.pi / 4)); o.scale = (1.05, 0.5, 1)


def sky_day():
    BG.inputs[0].default_value = (0.45, 0.72, 1.0, 1); BG.inputs[1].default_value = 0.9
    for i, (x, z, q) in enumerate(((-12, 15, 1.0), (3, 19, 1.3), (14, 13, 0.9))): [sphere("mcl", (q * 1.8, 1.2, q * 1.2), (x + 1.7 * q * k, 46, z + (0.8 * q if k == 0 else 0)), mat("cloud", (1, 1, 1), 0.9, emit=0.5), seg=16) for k in (-1, 0, 1)]
    lamp("SUN", (0, 0, 10), 4.4, (1.0, 0.9, 0.74), rot=(0.8, 0.25, 0.5), angle=0.05); lamp("AREA", (-4, -10, 6), 420, (1.0, 0.92, 0.84), (0, 0, 1.2), 8)


def blossom(loc=(0, 0, 0), s=1.0, seed=1):
    r = random.Random(seed); e = empty("tree", loc); e.scale = (s,) * 3; B = mat("kbark", (0.24, 0.14, 0.09), 0.95); cyl("tr", 0.24, 2.6, (0, 0, 1.3), B, e, r2=0.15, seg=12)
    for a, l in ((0.7, 1.5), (-0.8, 1.6), (0.1, 1.3)): o = cyl("br", 0.1, l, (0.55 * a, 0, 2.9), B, e, r2=0.04, seg=8); o.rotation_euler = (0, a, 0)
    for i in range(15): a = r.uniform(0, math.tau); q = r.uniform(0.2, 1.5); sphere("bls", (r.uniform(0.5, 0.85),) * 3, (q * math.cos(a), 0.7 * q * math.sin(a), 3.6 + r.uniform(-0.6, 0.9)), mat("blsm" + str(i % 3), ((1.0, 0.62, 0.74), (1.0, 0.75, 0.83), (0.98, 0.5, 0.66))[i % 3], 0.9), e, seg=14)
    return e


def petals(n=24, seed=2, x=(-4, 4), y=(-3, 3), z=(0, 6)):
    r = random.Random(seed); P = [(sphere("pet", (0.06, 0.045, 0.012), (0, 0, 0), mat("blsm1", (1.0, 0.75, 0.83), 0.9), seg=8), r.uniform(*x), r.uniform(*y), r.uniform(*z), r.uniform(0, 6)) for _ in range(n)]
    def up(t):
        for o, a, b, c, f in P: h = (c - 0.9 * t) % (z[1] - z[0]); o.location = (a + 0.35 * math.sin(t * 1.6 + f) - 0.3 * t, b, z[0] + h); o.rotation_euler = (t * 2 + f, t * 1.3 + f, 0)
    up(0); return up


def yard(kind="night", glow=1.5, line=0.95, warm=130, key=560, gate_=False, moon=(-6, 40, 16)):
    """The yard, seen from the gate side. Returns the Home. She sits at (0, LINE_Y); he lives behind the paper door."""
    if kind == "day": sky_day(); ridge(5.0, 2.5, 30, (0.2, 0.42, 0.4), 3); ground(DIRT); blossom((-5.2, 3.0, 0), 1.35, 2)
    else: moon_sky(moon, 2.3, n=70); ridge(5.0, 2.6, 32, (0.02, 0.035, 0.085), 2); ground((0.2, 0.15, 0.13)); lamp("AREA", (-5, -10, 7), key, (0.62, 0.72, 1.0), (0, -1, 1.4), 4); lamp("AREA", (7, 1, 7), key * 0.55, (0.55, 0.6, 1.0), (0, -1, 1.2), 2.5); lamp("AREA", (0, 3.0, 2.4), warm, (1.0, 0.64, 0.32), (0, -3, 0.6), 2.4)
    h = Home(kind != "day", glow); r = random.Random(9)
    if line: dirt_line(k=line)
    for i in range(26): rock((0.07, 0.07, 0.04), (r.uniform(-5, 5), r.uniform(-6, 3), 0.01), i, mat("kstone", (0.42, 0.42, 0.44), 0.9), 1)
    return h


def pine_k(loc, s=1.0, col=(0.03, 0.1, 0.09)):
    e = empty("pinek", loc); e.scale = (s,) * 3; cyl("pk0", 0.2, 3.0, (0, 0, 1.5), mat("kbark", (0.24, 0.14, 0.09), 0.95), e, r2=0.14, seg=10)
    for i, (z, r) in enumerate(((2.2, 1.35), (3.1, 1.1), (3.95, 0.8), (4.7, 0.5))): cyl("pk1", r, 1.25, (0, 0, z), mat("pk" + str(col), col, 0.95), e, r2=0.08, seg=9)
    return e


def clearing(moon=(5.5, 40, 16), r=2.6, key=640, lan=150, gap=True, grass=True):
    """The place on the mountain. Same staging as the yard: she sits at (0, LINE_Y) facing us, the bowl behind her, and behind the bowl a dark gap between two rocks."""
    moon_sky(moon, r, n=90); ridge(7.0, 3.5, 34, (0.018, 0.03, 0.075), 6); ground((0.075, 0.12, 0.095)); lamp("AREA", (-5, -10, 7), key, (0.6, 0.72, 1.0), (0, -1, 1.4), 4); lamp("AREA", (7, 2, 8), key * 0.7, (0.5, 0.62, 1.0), (0, 0, 1.4), 2.5)
    if gap:
        rock((3.4, 2.4, 4.2), (-4.9, 6.4, 1.2), 3); rock((3.2, 2.2, 3.6), (4.9, 6.2, 1.0), 5); rock((6.8, 2.2, 5.0), (0.2, 11.5, 0.9), 21, mat("darkrock", (0.012, 0.014, 0.024), 1.0))
    for x, y, s in ((-7.6, 4.0, 1.5), (7.8, 5.0, 1.7), (-9.5, 8.0, 1.9), (10.5, 9.0, 2.0)): pine_k((x, y, 0), s)
    for i, (x, y, s) in enumerate(((-3.5, 0.8, 0.5), (3.7, 1.6, 0.6), (-4.4, -2.4, 0.42), (4.3, -3.4, 0.5), (2.9, -0.6, 0.25))): rock((s, s * 0.8, s * 0.75), (x, y, s * 0.25), i + 11)
    if grass: tuft_grass(34, (-5, -1.7), (-5, 3), 4, m=MOSS); tuft_grass(30, (1.7, 5), (-5, 3), 5, m=MOSS)
    if lan: l = lantern_ko(None, (1.45, LINE_Y + 0.15, 0.42), lan, 0.72); return l


def drop(name, m, parent=None):
    """A flame: round at the foot, pointed at the top. 1 high."""
    vs, fs, n, k = [(0, 0, 0)], [], 14, 9
    for j in range(1, k):
        u = j / k; r = math.sin(math.pi * u ** 0.62) * (1 - 0.35 * u)
        vs += [(r * math.cos(i * math.tau / n), r * math.sin(i * math.tau / n), u) for i in range(n)]
    vs.append((0, 0, 1.0)); fs += [(0, 1 + (i + 1) % n, 1 + i) for i in range(n)]; L = len(vs) - 1
    for j in range(k - 2): fs += [(1 + j * n + i, 1 + j * n + (i + 1) % n, 1 + (j + 1) * n + (i + 1) % n, 1 + (j + 1) * n + i) for i in range(n)]
    fs += [(L, 1 + (k - 2) * n + i, 1 + (k - 2) * n + (i + 1) % n) for i in range(n)]; me = bpy.data.meshes.new(name); me.from_pydata(vs, [], fs); me.materials.append(m); me.polygons.foreach_set("use_smooth", [True] * len(me.polygons)); return link(bpy.data.objects.new(name, me), parent)


def healer_room(key=300, fire=260, win=True):
    """Inside the healer's hut: hearth in the middle, herbs under the beam, a paper window at the back. Returns (fire update, window empty)."""
    BG.inputs[0].default_value = (0.04, 0.035, 0.07, 1); BG.inputs[1].default_value = 0.7; CL = mat("clayh", (0.42, 0.28, 0.17), 0.95); box("floor", (14, 14, 0.2), (0, 0, -0.1), mat("hfl", (0.28, 0.17, 0.09), 0.7)); box("wall", (14, 0.3, 9), (0, 3.2, 4), CL); box("bm", (14, 0.4, 0.32), (0, 2.9, 4.7), WOOD, bevel=0.03)
    for x in (-3.6, 3.6): box("po", (0.3, 0.4, 9), (x, 3.0, 4), WOOD, bevel=0.03)
    r = random.Random(5)
    for i in range(11):
        x = -3.1 + 0.62 * i; c = i % 4; cyl("hs", 0.012, 0.5, (x, 2.62, 4.35), STRAW, seg=6)
        if c == 0: [sphere("hg", (0.1, 0.1, 0.11), (x + 0.07 * (-1) ** k, 2.6, 4.1 - 0.13 * k), mat("garl", (0.97, 0.94, 0.86), 0.6), seg=12) for k in range(5)]
        elif c == 1: [cyl("hr", 0.045, 0.34, (x + 0.06 * (k - 1.5), 2.6, 3.95 - 0.05 * (k % 2)), mat("chil", (0.85, 0.06, 0.04), 0.4), r2=0.006, seg=8, rot=(math.pi, 0.2 * (k - 1.5), 0)) for k in range(4)]
        elif c == 2: [sphere("hb", (0.05, 0.05, 0.3), (x + 0.05 * (k - 2), 2.6, 3.9), mat("herb", (0.24, 0.4, 0.14), 0.9), seg=8).__setattr__("rotation_euler", (0, 0.16 * (k - 2), 0)) for k in range(5)]
        else: sphere("hgrd", (0.17, 0.17, 0.2), (x, 2.6, 3.95), mat("gourd", (0.85, 0.65, 0.3), 0.5), seg=16); sphere("hgr2", (0.1, 0.1, 0.12), (x, 2.6, 4.16), mat("gourd", (0.85, 0.65, 0.3), 0.5), seg=14)
    box("shf", (2.5, 0.5, 0.09), (2.35, 2.75, 2.75), WOOD, bevel=0.02); J = mat("onggi", (0.24, 0.1, 0.05), 0.25)
    for x, q in ((1.4, 0.2), (1.9, 0.26)): sphere("hj", (q, q, q * 1.15), (x, 2.75, 2.8 + q), J, seg=18); cyl("hjl", q * 0.7, 0.07, (x, 2.75, 2.82 + 2.1 * q), J, r2=q * 0.4, seg=18)
    c, cu = cat((2.95, 2.72, 2.8), 0.5); c.rotation_euler = (0, 0, -0.35); cu(0.4, (0.25, 0, 0)); w = None
    if win:
        w = empty("hwin", (-1.35, 3.02, 2.75)); plane("hwp", 1.7, 1.5, (0, -0.02, 0), mat("moonp", (0.75, 0.82, 1.0), 0.9, emit=0.75, emit_col=(0.62, 0.74, 1.0)), parent=w)
        for a in (-0.88, 0.88): box("hw1", (0.11, 0.1, 1.7), (a, -0.06, 0), WOOD, w, bevel=0.015)
        for z in (-0.78, 0.78): box("hw2", (1.85, 0.1, 0.11), (0, -0.06, z), WOOD, w, bevel=0.015)
        for a in (-0.42, 0, 0.42): box("hw3", (0.035, 0.05, 1.5), (a, -0.06, 0), WOOD, w)
        for z in (-0.38, 0, 0.38): box("hw4", (1.7, 0.05, 0.035), (0, -0.06, z), WOOD, w)
    for i in range(9): a = i * math.tau / 9; rock((0.2, 0.18, 0.16), (0.1 + 0.78 * math.cos(a), 0.55 + 0.6 * math.sin(a), 0.08), i, mat("kstone", (0.42, 0.42, 0.44), 0.9), 2)
    for i in range(4): cyl("log", 0.075, 0.95, (0.1, 0.55, 0.12 + 0.03 * i), mat("kbark", (0.24, 0.14, 0.09), 0.95), seg=10, rot=(PI2, 0, i * 0.8))
    F = [(drop("flm", mat("flm" + str(i % 2), ((1.0, 0.2, 0.015), (1.0, 0.52, 0.05))[i % 2], 0.6, emit=(2.2, 2.6)[i % 2])), i) for i in range(9)]; L = lamp("POINT", (0.1, 0.3, 0.75), fire, (1.0, 0.52, 0.2), size=0.3); lamp("AREA", (-2.6, -6, 4.8), key, (1.0, 0.8, 0.6), (0, 0.6, 1.3), 3)
    def fup(t, k=1.0, col=None):
        for o, i in F:
            inn = i % 2; a = i * 0.7; r = 0.12 if inn else 0.25; q = 0.78 + 0.22 * math.sin(t * (12 + i % 3) + i * 2.1); o.location = (0.1 + r * math.cos(a), 0.55 - 0.1 * inn + r * 0.8 * math.sin(a), 0.14); h = (0.5 if inn else 0.72) * q * k; o.scale = (0.12, 0.11, h); o.rotation_euler = (0, 0.12 * math.sin(t * 9 + i) + 0.35 * math.cos(a) * (1 - inn), 0)
        L.data.energy = fire * k * (0.92 + 0.08 * math.sin(t * 17))
        if col: L.data.color = col
    fup(0); return fup, w


def pot_shadow(parent, loc=(0, 0, 0), s=1.0, body=True):
    """His shadow with the pot on. It is the tiger's head: wide, small round ears on the corners, whiskers."""
    S = mat("shd15", (0.02, 0.016, 0.03), 1.0, emit=0.02); e = empty("psh", loc, parent); e.scale = (s, 0.02, s); box("s1", (1.34, 0.4, 1.04), (0, 0, 0.05), S, e, bevel=0.19, seg=5)
    for x in (1, -1):
        o = sphere("s4", (0.21, 0.2, 0.25), (0.46 * x, 0, 0.6), S, e, seg=20); o.rotation_euler = (0, 0.3 * x, 0)
        for i, a in enumerate((0.22, 0.02, -0.18)): o = box("s8", (0.62, 0.3, 0.035), (0.88 * x, 0, -0.12 - 0.07 * i + 0.3 * a), S, e); o.rotation_euler = (0, -a * x, 0)
    if body: box("s5", (1.0, 0.4, 1.6), (0, 0, -1.2), S, e, bevel=0.15); [box("s6", (0.4, 0.4, 1.2), (0.68 * x, 0, -1.02), S, e, bevel=0.12) for x in (1, -1)]
    return e


# ---------------- his drawings ----------------
def crayon(d, pts, col, w=16, seed=1, j=3):
    """A wobbly wax line."""
    r = random.Random(seed)
    for _ in range(3):
        q = [(x + r.uniform(-j, j), y + r.uniform(-j, j)) for x, y in pts]; d.line(q, fill=tuple(min(255, max(0, c + r.randint(-14, 14))) for c in col), width=max(3, int(w * r.uniform(0.6, 0.95))), joint="curve")


def oval(x, y, a, b, n=30, s=0.0): return [(x + a * math.cos(s + i / n * math.tau), y + b * math.sin(s + i / n * math.tau)) for i in range(n + 1)]


def scribble(d, x, y, a, b, col, w=15, seed=1, step=12):
    """Fill an oval the way children do."""
    r = random.Random(seed); n = int(2 * b / step)
    for i in range(n):
        v = -b + (i + 0.5) * 2 * b / n; h = a * math.sqrt(max(0, 1 - (v / b) ** 2)); d.line([(x - h + r.uniform(0, 9), y + v + r.uniform(-4, 4)), (x + h - r.uniform(0, 9), y + v + r.uniform(-7, 7))], fill=tuple(min(255, max(0, c + r.randint(-16, 16))) for c in col), width=w)


OR, BK_, RD_, BL_, BR_ = (244, 138, 32), (28, 24, 30), (214, 34, 40), (40, 96, 214), (150, 72, 30)
def d_tiger(d, x, y, s=1.0, belly=1.0, mouth="smile"):
    scribble(d, x, y + 230 * s, 120 * s * belly, 120 * s * belly, OR, seed=3); crayon(d, oval(x, y + 230 * s, 120 * s * belly, 120 * s * belly), BK_, 9, 4)
    for q in (-1, 1): crayon(d, oval(x + 78 * s * q, y - 92 * s, 34 * s, 36 * s), OR, 16, 5); crayon(d, oval(x + 78 * s * q, y - 92 * s, 36 * s, 38 * s), BK_, 8, 6); crayon(d, [(x + 60 * s * q * belly, y + (225 + 108 * belly) * s), (x + 66 * s * q * belly, y + (300 + 108 * belly) * s)], OR, 34, 7)
    scribble(d, x, y, 118 * s, 104 * s, OR, seed=8); crayon(d, oval(x, y, 118 * s, 104 * s), BK_, 9, 9)
    for q in (-1, 1): d.ellipse((x + q * 44 * s - 20 * s, y - 42 * s, x + q * 44 * s + 20 * s, y + 2 * s), fill=(255, 255, 240)); d.ellipse((x + q * 44 * s - 8 * s, y - 28 * s, x + q * 44 * s + 8 * s, y - 8 * s), fill=BK_); [crayon(d, [(x + q * 58 * s, y + (26 + 14 * k) * s), (x + q * 150 * s, y + (14 + 26 * k) * s)], BK_, 6, 10 + k) for k in range(3)]; [crayon(d, [(x + q * 116 * s, y + z * s), (x + q * 82 * s, y + (z + 6) * s)], BK_, 11, 20 + z) for z in (-34, 0)]
    for k in (-1, 0, 1): crayon(d, [(x + 24 * k * s, y - 98 * s), (x + 20 * k * s, y - 62 * s)], BK_, 10, 30 + k)
    for k in range(4): crayon(d, [(x - 100 * s * belly + 6 * k, y + (170 + 34 * k * belly) * s), (x - 46 * s * belly, y + (178 + 34 * k * belly) * s)], BK_, 12, 40 + k); crayon(d, [(x + 100 * s * belly - 6 * k, y + (170 + 34 * k * belly) * s), (x + 46 * s * belly, y + (178 + 34 * k * belly) * s)], BK_, 12, 50 + k)
    if mouth == "smile": crayon(d, [(x - 40 * s, y + 38 * s), (x - 16 * s, y + 58 * s), (x + 16 * s, y + 58 * s), (x + 40 * s, y + 38 * s)], RD_, 12, 12)


def d_paper(d, im):
    r = random.Random(2); d.rectangle((0, 0, *im.size), fill=(247, 238, 214))
    for _ in range(900): x, y = r.uniform(0, im.size[0]), r.uniform(0, im.size[1]); d.point((x, y), fill=(226, 212, 182))


def draw_first(d, im):
    """First, she feeds him meat."""
    d_paper(d, im); d_tiger(d, 610, 330, 1.35); x, y = 215, 560; crayon(d, [(x - 120, y), (x + 120, y)], (250, 246, 236), 34, 1); crayon(d, [(x - 120, y), (x + 120, y)], BK_, 6, 2); scribble(d, x, y, 82, 62, BR_, 16, 3); crayon(d, oval(x, y, 84, 64), BK_, 9, 4); crayon(d, [(330, 470), (420, 420), (470, 400)], RD_, 20, 5); crayon(d, [(432, 372), (474, 398), (440, 442)], RD_, 20, 6)
    crayon(d, oval(150, 150, 62, 62), (250, 204, 40), 40, 7); [crayon(d, [(150 + 88 * math.cos(a), 150 + 88 * math.sin(a)), (150 + 124 * math.cos(a), 150 + 124 * math.sin(a))], (250, 204, 40), 14, 8) for a in [k * math.tau / 9 for k in range(9)]]


def draw_then(d, im):
    """Then, she feeds him me: a very round tiger, two feet in his mouth, a pot on the ground."""
    d_paper(d, im); x, y = 470, 300; d_tiger(d, x, y, 1.3, 1.75, None); s = 1.3; d.ellipse((x - 62, y + 20, x + 62, y + 116), fill=(120, 14, 24)); crayon(d, oval(x, y + 68, 64, 50), BK_, 9, 3)
    for q in (-1, 1): crayon(d, [(x + 24 * q, y + 78), (x + 34 * q, y + 176)], BL_, 34, 4 + q); crayon(d, [(x + 34 * q, y + 180), (x + 66 * q, y + 184)], BR_, 26, 6 + q)
    crayon(d, [(96, 740), (96, 826), (210, 826), (210, 740)], (222, 168, 40), 18, 9); crayon(d, oval(153, 738, 62, 14), (222, 168, 40), 14, 10); [crayon(d, oval(q, 760, 18, 22), (222, 168, 40), 10, 11) for q in (74, 232)]; crayon(d, [(690, 130), (740, 60)], RD_, 22, 12); crayon(d, [(770, 160), (840, 120)], RD_, 22, 13); crayon(d, [(640, 90), (650, 20)], RD_, 22, 14)


def draw_rules(d, im):
    """His three rules: no talking, no looking, ten steps."""
    d_paper(d, im); n = im.size[0]
    def no(cx, cy, r=150): crayon(d, oval(cx, cy, r, r), RD_, 26, 3); crayon(d, [(cx - r * 0.7, cy - r * 0.7), (cx + r * 0.7, cy + r * 0.7)], RD_, 26, 4)
    cx = n // 2; y = 230; crayon(d, oval(cx, y, 92, 64), BK_, 13, 5); crayon(d, [(cx - 30, y + 58), (cx - 62, y + 104), (cx + 6, y + 64)], BK_, 13, 6); [d.ellipse((cx + 36 * k - 10, y - 10, cx + 36 * k + 10, y + 10), fill=BK_) for k in (-1, 0, 1)]; no(cx, y + 6)
    y = 610; crayon(d, [(cx - 104, y), (cx - 50, y - 56), (cx + 50, y - 56), (cx + 104, y), (cx + 50, y + 56), (cx - 50, y + 56), (cx - 104, y)], BK_, 13, 7); d.ellipse((cx - 36, y - 36, cx + 36, y + 36), fill=BL_); d.ellipse((cx - 16, y - 16, cx + 16, y + 16), fill=BK_); no(cx, y)
    y = 985; f = ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf", 210); d.text((cx - 262, y - 130), "10", font=f, fill=RD_)
    for i in range(4): fx, fy = cx + 104 + 46 * (i % 2), y + 100 - 66 * i; d.ellipse((fx - 17, fy - 28, fx + 17, fy + 28), fill=BR_)


def sheet(name, draw, w=1.3, h=1.4, parent=None, loc=(0, 0, 0), px=(860, 930)):
    """One of his drawings on paper (upright, facing -y)."""
    e = empty("sheet", loc, parent); plane("sht", w, h, (0, 0, 0), img_cached("pic_" + name, tex(name, px, draw), 0.12), parent=e); box("shb", (w * 1.015, 0.012, h * 1.012), (0, 0.012, 0), mat("shtb", (0.93, 0.88, 0.76), 0.9), e); return e
