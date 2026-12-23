"""Kit for the stray-puppy series from part 3 on (story 013): Walt with elbows and huge hands, Ruby at six and at twenty, Leo, Max with real eyes,
the knitted scarf with its three white stripes, Walt's den, and all the red things he finds in the night.
`from walt import *` re-exports dokkaebi and everything below it.  All three of the family have the same green eyes."""
from dokkaebi import *  # noqa: F401,F403
import lib3d as L3

def box(name, size, loc, m, parent=None, bevel=0.0, seg=3):
    """Like lib3d.box, but flat faces when there is no bevel (smooth shading makes big walls look round)."""
    o = L3.box(name, size, loc, m, parent, bevel, seg)
    if not bevel: o.data.polygons.foreach_set("use_smooth", [False] * len(o.data.polygons))
    return o


def flat_all():
    """Same correction for the boxes other kits have made. Call once after building a scene."""
    for me in {o.data for o in bpy.data.objects if o.type == "MESH" and len(o.data.vertices) == 8}: me.polygons.foreach_set("use_smooth", [False] * len(me.polygons)); me.update()


FAMILY = (0.06, 0.46, 0.16)  # their eye colour
RED3, OFFW = (206, 24, 34), (250, 244, 232)
YARN = mat("yarn", (0.72, 0.02, 0.04), 0.9); WYARN = mat("wyarn", (0.96, 0.93, 0.86), 0.9); COAT = mat("coat3", (0.055, 0.062, 0.095), 0.85); NAIL3 = mat("nail3", (1.0, 0.86, 0.42), 0.4); SNOWM = mat("snowm", (0.86, 0.91, 1.0), 0.8)


# ---------------- knitting ----------------
def knit(name, cols, rows, colour, axes=(0, 2), cell=(30, 26)):
    """V stitches, one colour per row (row 0 = top), projected on the front of an object."""
    def draw(d, im):
        cw, ch = cell
        for r in range(rows):
            c = colour(r); dk = tuple(int(v * 0.5) for v in c); lt = tuple(min(255, int(v * 1.1 + 16)) for v in c); d.rectangle((0, r * ch, im.size[0], (r + 1) * ch), fill=dk)
            for i in range(cols):
                x, y = i * cw, r * ch
                for a, b in (((0.12, -0.3), (0.42, 0.78)), ((0.88, -0.3), (0.58, 0.78))):
                    p, q = (x + a[0] * cw, y + a[1] * ch), (x + b[0] * cw, y + b[1] * ch); w = int(cw * 0.34); d.line((p, q), fill=c, width=w)
                    for z in (p, q): d.ellipse((z[0] - w / 2, z[1] - w / 2, z[0] + w / 2, z[1] + w / 2), fill=c)
                    d.line(((p[0] - 2, p[1] + 3), (q[0] - 2, q[1] - 2)), fill=lt, width=3)
    m = gen_img(name, tex(name, (cols * cell[0], rows * cell[1]), draw), axes); m.node_tree.nodes["Principled BSDF"].inputs["Roughness"].default_value = 0.95; return m


STRIPED = {12, 13, 16, 17, 20, 21}
def K_RING(): return knit("kn_ring", 24, 5, lambda r: RED3)
def K_TAIL(): return knit("kn_tail", 7, 22, lambda r: OFFW if r in STRIPED else RED3)
def K_PLAIN(): return knit("kn_plain", 7, 22, lambda r: RED3)
def K_BEIGE(): return knit("kn_beige", 22, 20, lambda r: (196, 160, 104))


def scarf3(parent=None, loc=(0, 0, 0), size=(1.08, 0.74, 0.24), tail=0.8, w=0.3, sd=1, ty=None, stripes=True, second=True):
    """The scarf: two loops and a hanging end.  Returns (empty, tail pivot): turn the pivot to swing or lift the end."""
    e = empty("sc3", loc, parent); R = K_RING(); box("sr", size, (0, 0, 0), R, e, bevel=min(0.09, size[2] * 0.42), seg=4)
    if second: box("sr2", (size[0] * 0.95, size[1] * 0.97, size[2] * 0.85), (0, -0.015, -size[2] * 0.55), R, e, bevel=min(0.08, size[2] * 0.38), seg=4).rotation_euler = (0.05, 0.07, 0)
    T = empty("st", (sd * size[0] * 0.22, -size[1] * 0.5 - 0.03 if ty is None else ty, -0.06), e); scarf_end(T, w, tail, stripes); return e, T


def scarf_end(T, w=0.3, tail=0.8, stripes=True):
    box("stl", (w, 0.075, tail), (0, 0, -tail / 2), K_TAIL() if stripes else K_PLAIN(), T, bevel=0.02)
    for i in range(6): cyl("fr", w * 0.05, 0.13, (w * (-0.42 + 0.168 * i), 0, -tail - 0.05), WYARN if stripes else YARN, T, seg=6).rotation_euler = (0, 0.12 * math.sin(i * 2.3), 0)


def ribbon(name, pts, w=0.26, m=None, thick=0.035, res=6):
    """Long scarf laid through world points (smooth). w is its height."""
    cu = bpy.data.curves.new(name, "CURVE"); cu.dimensions = "3D"; cu.extrude = w / 2; cu.bevel_depth = thick; cu.bevel_resolution = 2; cu.twist_mode = "Z_UP"; cu.resolution_u = res; sp = cu.splines.new("BEZIER"); sp.bezier_points.add(len(pts) - 1)
    for b, p in zip(sp.bezier_points, pts): b.co = p; b.handle_left_type = b.handle_right_type = "AUTO"
    o = bpy.data.objects.new(name, cu); o.data.materials.append(m or YARN); return link(o)


def strand(name, pts, m=None, r=0.012, parent=None):
    """Thin thread through points; returns (object, set(points))."""
    cu = bpy.data.curves.new(name, "CURVE"); cu.dimensions = "3D"; cu.bevel_depth = r; cu.bevel_resolution = 1; sp = cu.splines.new("BEZIER"); sp.bezier_points.add(len(pts) - 1); o = bpy.data.objects.new(name, cu); o.data.materials.append(m or YARN); link(o, parent)
    def put(q):
        for b, p in zip(sp.bezier_points, q): b.co = p; b.handle_left_type = b.handle_right_type = "AUTO"
    put(pts); return o, put


def ball(loc=(0, 0, 0), r=0.3, m=None, parent=None):
    """Ball of wool."""
    e = empty("ball", loc, parent); M = m or YARN; sphere("wb", (r,) * 3, (0, 0, 0), M, e, seg=20); q = random.Random(3)
    for i in range(16): o = ring("wr", r * 1.0, (0, 0, 0), M, e, r * 0.055); o.rotation_euler = (q.uniform(0, 3), q.uniform(0, 3), q.uniform(0, 3))
    return e


# ---------------- Walt ----------------
class Walt(Goblin):
    """age: young (30s), mid (50s), old.  coat = the long dark coat with the hood, otherwise the sweater he knitted himself.
    feet: shoes, socks, left (only the left sock is still there), bare."""
    L1, L2 = 0.45, 0.42

    def __init__(self, age="old", coat=True, feet="shoes", s=1.0, hood=False, name="Walt"):
        TOP = (0.055, 0.062, 0.095) if coat else (0.77, 0.6, 0.38); c = self.c = Char(name, TOP, (0.1, 0.1, 0.13) if coat else (0.2, 0.17, 0.2), s, None, None, shoes=(0.05, 0.04, 0.04)); self.s = s; self.hs = 0.8; b = c.body; self.age = age; self.shaded = False
        self.root, self.head, self.neck, self.sh = c.root, c.head, c.neck, c.sh; c.neck.rotation_mode = "ZYX"; SL = COAT if coat else mat("swslv", (0.7, 0.53, 0.32), 0.95); c.torso.data.materials[0] = COAT if coat else K_BEIGE(); c.torso.scale = (1.06, 1.12, 1.0)
        if coat:
            box("ck", (1.1, 0.64, 0.62), (0, 0, 0.84), COAT, b, bevel=0.07); box("ckl", (0.03, 0.02, 1.5), (0, -0.325, 1.25), mat("coatl", (0.02, 0.022, 0.04), 0.9), b)
            for z in (1.12, 1.42, 1.72): sphere("btn3", (0.05, 0.025, 0.05), (0.11, -0.31, z), mat("btn", (0.62, 0.45, 0.18), 0.3, metal=0.6), b, seg=12)
        else:
            sphere("wbelly", (0.46, 0.27, 0.42), (0, -0.08, 1.32), K_BEIGE(), b, seg=24); box("hem", (1.09, 0.61, 0.13), (0, 0, 1.02), SL, b, bevel=0.04); box("ncol", (0.62, 0.5, 0.14), (0, 0, 2.02), SL, b, bevel=0.05)
        self.el, self.hand = {}, {}
        for sd, x in (("L", 1), ("R", -1)):
            p = c.sh[sd]; p.location = (0.68 * x, 0, 1.84)
            for o in list(p.children): bpy.data.objects.remove(o)
            sphere("wsh", (0.235, 0.25, 0.23), (0, 0, -0.01), SL, p, seg=20); cyl("wup", 0.185, self.L1, (0, 0, -self.L1 / 2), SL, p, r2=0.205, seg=20); e = self.el[sd] = empty("wel", (0, 0, -self.L1), p); sphere("wej", (0.2, 0.2, 0.18), (0, 0, 0), SL, e, seg=20)
            cyl("wfo", 0.165, self.L2 - 0.02, (0, 0, -self.L2 / 2), SL, e, r2=0.185, seg=20); cyl("wcf", 0.185, 0.1, (0, 0, -self.L2 + 0.09), mat("cuff3", (0.09, 0.1, 0.15), 0.9) if coat else mat("swcuf", (0.6, 0.43, 0.24), 0.95), e, seg=20); H = self.hand[sd] = Hand(e, x, (0, 0, -self.L2), L3.SKIN, self.hs)
            for o in H.e.children_recursive:
                if o.type == "MESH" and o.data.materials[0] == PURD: o.data.materials[0] = NAIL3
        self.feet(feet); h = c.head; h.scale = (1.08, 1.03, 1.03); h.location = (0, -0.02, 0.5); G = mat("whair" + age, {"young": (0.24, 0.11, 0.04), "mid": (0.4, 0.31, 0.26), "old": (0.78, 0.78, 0.82)}[age], 0.75)
        style2(mega(c), FAMILY, lash=False, k=(1.4, 1.2))
        for o in c.brows: o.data.materials[0] = G
        self.old = []
        if age == "old":
            self.old += [box("oh1", (1.05, 0.32, 0.52), (0, 0.33, 0.13), G, h, bevel=0.12, seg=4), box("oh2", (0.12, 0.52, 0.4), (0.49, 0.06, 0.1), G, h, bevel=0.05), box("oh3", (0.12, 0.52, 0.4), (-0.49, 0.06, 0.1), G, h, bevel=0.05)]
            for i, (x, r) in enumerate(((-0.12, -0.5), (0.02, 0.1), (0.15, 0.6))): cyl("ohw", 0.025, 0.3, (x, 0.02, 0.5), G, h, r2=0.006, seg=6).rotation_euler = (-0.5, r, 0)  # three stubborn hairs
            box("bd1", (0.7, 0.17, 0.2), (0, -0.4, -0.43), G, h, bevel=0.075); self.beard = [box("bd2", (0.13, 0.56, 0.46), (0.475 * x, -0.12, -0.25), G, h, bevel=0.055) for x in (1, -1)]
        else:
            box("oh0", (1.04, 0.96, 0.24), (0, 0.03, 0.4), G, h, bevel=0.1, seg=4); box("oh1", (1.04, 0.26, 0.6), (0, 0.35, 0.14), G, h, bevel=0.09); [box("oh2", (0.1, 0.42, 0.42), (0.49 * x, 0.08, 0.12), G, h, bevel=0.04) for x in (1, -1)]; box("oh4", (0.62, 0.2, 0.16), (0.12, -0.4, 0.4), G, h, bevel=0.06).rotation_euler = (0.1, 0.16, 0)
        self.stache = [box("ms3", (0.3, 0.12, 0.13), (0.135 * x, -0.475, -0.115), G, h, bevel=0.05) for x in (1, -1)]
        for o, x in zip(self.stache, (1, -1)): o.rotation_euler = (0, 0.3 * x, 0)
        sphere("wnose", (0.095, 0.1, 0.08), (0, -0.5, -0.02), mat("wnose", (1.0, 0.62, 0.12), 0.5), h, seg=16); self.hoodp = []
        if coat:
            self.hoodp = [box("hd1", (1.24, 1.14, 0.22), (0, 0.04, 0.5), COAT, h, bevel=0.1, seg=4), box("hd2", (1.24, 0.22, 1.12), (0, 0.52, 0.0), COAT, h, bevel=0.09, seg=4), box("hd5", (1.2, 0.26, 0.13), (0, -0.54, 0.43), COAT, h, bevel=0.055)] + [box("hd3", (0.14, 1.12, 1.12), (0.575 * x, 0.02, 0.0), COAT, h, bevel=0.06) for x in (1, -1)]
            self.hoodd = [box("hdd", (1.12, 0.42, 0.34), (0, 0.4, -0.52), COAT, h, bevel=0.14, seg=4)]
            self.hood(hood)
        self.face("neutral", 0.5); self.rest()

    def feet(self, kind):
        W = mat("sock3", (0.97, 0.96, 0.93), 0.9); self.sock, self.toes = {}, {}
        for sd, x in (("L", 1), ("R", -1)):
            p = self.c.hip[sd]; bare = kind == "bare" or (kind == "left" and sd == "R")
            for o in p.children:
                if "_shoe" in o.name and kind != "shoes": o.data.materials[0] = L3.SKIN if bare else W; o.scale = (0.92, 1.06, 1.0)
            if kind != "shoes":
                self.sock[sd] = [box("rib", (0.47, 0.5, 0.2), (0, 0, -0.76), L3.SKIN if bare else W, p, bevel=0.04)] + ([] if bare else [box("ribr", (0.475, 0.505, 0.035), (0, 0, -0.69), mat("sockr", (0.75, 0.05, 0.07), 0.9), p, bevel=0.01)])
                if bare: self.toes[sd] = [sphere("toe", (0.062 if i else 0.08, 0.08, 0.062 if i else 0.08), (x * (-0.17 + 0.09 * i), -0.3, -0.94), L3.SKIN, p, seg=12) for i in range(5)]

    def hood(self, on):
        for o in self.hoodp: o.hide_render = not on
        for o in self.hoodd: o.hide_render = on

    def shade(self, on=True):
        """How he looks to somebody who is afraid of him (as in part 2): a black face with two pale eyes."""
        self.shaded = on

    def face(self, kind, t=0.5, look=(0, 0), k=None):
        c = self.c; c.face(kind, t, look)
        for b in c.brows: b.scale = (b.scale[0] * 1.3, b.scale[1] * 1.9, b.scale[2] * 1.9); b.location.y = -0.468; b.location.z += 0.05
        for n, m in c.mouths.items(): m.location = (0, -0.456, -0.29) if n == "open" else ((0, -0.456, -0.27) if n == "grin" else (0, -0.004, -0.06))
        if k is not None and k >= 0.12: talk_mouth(c, k, -0.458, -0.3)
        for o in c.blush: o.location.z = -0.08; o.location.x = math.copysign(0.36, o.location.x)
        if self.shaded:
            for o in self.head.children_recursive: o.hide_render = True
            for o in self.hoodp: o.hide_render = False
            self.head.data.materials[0] = mat("shade3", (0.004, 0.004, 0.006), 1.0, spec=0.0)
            for e in c.eyes: e.hide_render = False; e.data.materials[0] = mat("glow3", (0.9, 0.95, 1.0), 0.4, emit=2.6); e.scale = (0.085, 0.03, 0.05)

    def ear(self, k=0.0, wig=0.0): pass

    def rest(self, a=0.12, e=-0.42, out=0.12):
        for sd, x in (("L", 1), ("R", -1)): self.sh[sd].rotation_euler = (a, -out * x, 0); self.el[sd].rotation_euler = (e, 0, 0); H = self.hand[sd].e; H.rotation_euler = (0, 0, 1.2 * x); H.location = (0, 0, -self.L2); H.scale = (self.hs,) * 3; self.hand[sd].curl(0.32)

    def reach(self, sd, p, palm=None, fingers=None, pole=(0, 0.6, -1.0), curl=0.1, thumb=None): Goblin.reach(self, sd, p, palm, fingers, pole, curl, thumb); self.hand[sd].e.scale = (self.hs,) * 3

    def walk(self, t, sp=1.0, look=(0, 0, 0), a=0.08):
        s = math.sin(t * 7 * sp); self.lean(a, 0.05 * abs(math.cos(t * 7 * sp)), look, (-0.55 * s, 0.55 * s), 0.03 * s); self.rest()
        for sd, x in (("L", 1), ("R", -1)): self.sh[sd].rotation_euler = (0.1 + 0.5 * s * x, -0.1 * x, 0)

    def sit(self, loc, rz=0.0, seat=0.62, a=0.08, look=(0, 0, 0), legs=-1.5):
        """On a seat of that height."""
        self.place((loc[0], loc[1], loc[2] + seat - 0.86 * self.s), rz); self.lean(a, 0, look, (legs, legs))

    def kneel(self, loc, rz=0.0, a=0.12, look=(0, 0, 0)): self.place((loc[0], loc[1], loc[2] - 0.62 * self.s), rz); self.lean(a, 0, look, (1.42, 1.42)); self.c.hip["L"].rotation_euler = (1.5 - a, 0, 0); self.c.hip["R"].rotation_euler = (1.5 - a, 0, 0)


class Arm3:
    """Only a forearm and a hand, for close-ups. put(wrist, palm normal, finger direction, direction from wrist to elbow)."""

    def __init__(self, sg=1, coat=True, s=0.8, skin=None, sleeve=None, r=0.165):
        self.e = empty("arm3"); self.f = empty("fore3"); SL = sleeve or (COAT if coat else mat("swslv", (0.7, 0.53, 0.32), 0.95)); k = s / 0.8
        cyl("af1", r * k, 1.6 * k, (0, 0, -0.86 * k), SL, self.f, r2=r * 0.95 * k, seg=22); cyl("af2", r * 1.12 * k, 0.12 * k, (0, 0, -0.1 * k), mat("cuff3", (0.09, 0.1, 0.15), 0.9) if coat else (sleeve or mat("swcuf", (0.6, 0.43, 0.24), 0.95)), self.f, seg=22); self.h = Hand(self.e, sg, (0, 0, 0), skin or L3.SKIN, s)
        for o in self.h.e.children_recursive:
            if o.type == "MESH" and o.data.materials[0] == PURD: o.data.materials[0] = NAIL3

    def put(self, p, palm, fingers, fore, curl=0.1, thumb=None):
        z = -V3(fingers).normalized(); y = -V3(palm); y = (y - z * y.dot(z)).normalized(); x = y.cross(z); self.e.matrix_world = Matrix.LocRotScale(V3(p), Matrix((x, y, z)).transposed().to_quaternion(), V3((1, 1, 1))); self.f.location = p; self.f.rotation_euler = V3(fore).to_track_quat("-Z", "Y").to_euler(); self.h.curl(curl, thumb)

    def point(self, off=(0, -0.13, -0.3)): bpy.context.view_layer.update(); return self.h.e.matrix_world @ V3(off)


# ---------------- Ruby, Leo ----------------
def hair_pig(c, m):
    h = c.head; box("pg0", (1.05, 0.97, 0.28), (0, 0.02, 0.38), m, h, bevel=0.12, seg=4); box("pgb", (1.04, 0.3, 0.62), (0, 0.34, 0.1), m, h, bevel=0.1, seg=4); box("pgf", (0.92, 0.13, 0.19), (0.03, -0.44, 0.31), m, h, bevel=0.05).rotation_euler = (0, 0.06, 0); Y = mat("pgy", (1.0, 0.76, 0.1), 0.5); c.pig = []
    for x in (1, -1): p = empty("pgp", (0.5 * x, 0.12, 0.26), h); sphere("pgt", (0.09, 0.09, 0.09), (0.03 * x, 0, 0), Y, p, seg=12); sphere("pgq", (0.17, 0.17, 0.3), (0.17 * x, 0, -0.14), m, p, seg=16).rotation_euler = (0, -0.5 * x, 0); c.pig.append(p)


def make_ruby(age=6, scarf_=True, coat=False):
    """Walt's daughter, as in the photo: brown hair, cream pullover."""
    kid = age < 12; c = Char("Ruby" + str(age), (0.95, 0.88, 0.74), (0.2, 0.34, 0.66), 0.52 if kid else 0.94, hair_pig if kid else hair_mom, (0.3, 0.145, 0.05), shoes=(1.0, 0.72, 0.1) if kid else (0.36, 0.18, 0.09)); style2(mega(c), FAMILY); CR = c.torso.data.materials[0]
    for sd in "LR": box("rsl", (0.475, 0.505, 0.42), (0, 0, -0.42), CR, c.sh[sd], bevel=0.05)
    if kid:  # dungarees
        B = mat("dung", (0.2, 0.34, 0.66), 0.75); box("dg", (1.03, 0.56, 0.62), (0, 0, 1.26), B, c.body, bevel=0.05); box("dg2", (0.6, 0.05, 0.36), (0, -0.27, 1.68), B, c.body, bevel=0.02); [box("dg3", (0.13, 0.57, 0.5), (0.24 * x, 0, 1.78), B, c.body, bevel=0.03) for x in (1, -1)]
    c.sc, c.st = scarf3(c.neck, (0, -0.02, 0.0), (1.2, 0.95, 0.36) if kid else (1.08, 0.76, 0.24), 1.15 if kid else 0.8, 0.42 if kid else 0.3); show(c.sc, scarf_); return c


def make_leo2(s=0.72, scarf_=False, name="Leo", old=True):
    """Leo from parts 1 and 2 with the family's eyes. old=False: five years old."""
    c = Char(name, (0.2, 0.55, 0.33), (0.25, 0.27, 0.36), s, hair_messy, (0.3, 0.145, 0.05), shoes=(0.85, 0.85, 0.88)); style2(mega(c), FAMILY, lash=False); box("ptch", (0.24, 0.03, 0.22), (0.26, -0.262, 0.62), mat("ptch", (0.75, 0.55, 0.3), 0.9), c.body, bevel=0.01).rotation_euler = (0, 0.15, 0)
    c.sc, c.st = scarf3(c.neck, (0, -0.02, 0.0), (1.14, 0.86, 0.3), 1.0, 0.36); show(c.sc, scarf_); return c


# ---------------- Max ----------------
def make_max(s=0.95, name="Max", scarf_=True, big=0.0):
    """The dog with eyes that can look, narrow and laugh. d.look(kind, t, (x, z)); kinds: happy sad scared neutral joy flat."""
    d = Dog(name, s); br = mat("dogiris", (0.24, 0.1, 0.025), 0.3, emit=0.15); parts = []; h = d.head
    for e in d.eyes:
        for q in list(e.children): bpy.data.objects.remove(q)
        e.location.z = 0.13; e.location.x *= 1.06; a = sphere("di", (0.84, 0.5, 0.86), (0, -0.62, 0), br, e, seg=16); b = sphere("dp", (0.6, 0.45, 0.64), (0, -0.88, 0), BLACK, e, seg=14); c = sphere("dh", (0.27, 0.35, 0.25), (0.27, -1.2, 0.36), WHITE_E, e, seg=10); g = sphere("dh2", (0.13, 0.3, 0.12), (-0.25, -1.25, -0.32), WHITE_E, e, seg=8); parts.append((a, b, c, g))
    arcs = [arc_curve("dsm", [(x - 0.1, -0.4, 0.1), (x, -0.404, 0.2), (x + 0.1, -0.4, 0.1)], BLACK, h, 0.024) for x in (0.21, -0.21)]; bars = [box("dfl", (0.3, 0.05, 0.1), (x, -0.395, 0.245), h.data.materials[0], h, bevel=0.03) for x in (0.212, -0.212)]; m0 = d.mood
    for b in d.brows: b.location.z = 0.33; b.scale = (1.15, 1, 1.3)

    def look(kind="neutral", t=0.5, at=(0, 0)):
        m0({"joy": "happy", "flat": "neutral"}.get(kind, kind), t)
        for e in d.eyes: e.scale = (e.scale[0] * 1.5, 0.045, e.scale[2] * 1.4); show(e, kind != "joy")
        for a in arcs: a.hide_render = kind != "joy"
        for b in bars: b.hide_render = kind != "flat"
        for q in parts:
            for o, y, z, x in zip(q, (-0.62, -0.88, -1.2, -1.25), (0, 0, 0.36, -0.32), (0, 0, 0.27, -0.25)): o.location = (x + 0.34 * at[0], y, z + 0.3 * at[1])
    d.look = look; d.sc = d.st = None; look("neutral", 0.5)
    if scarf_:
        k = big or (1.0 if s > 0.7 else 0.62 / s); d.sc, d.st = scarf3(d.neck, (0, -0.02, 0.02), (0.96 * (1.12 if k > 1 else 1), 0.78 * (1.12 if k > 1 else 1), 0.2 * k), 0.62 * k, 0.24 * k, second=True, ty=-0.42)
    return d


def dog_sit(d, t=0.0, wag=0.0, head=(0, 0, 0)):
    """Sitting up like a good dog."""
    d.pose(t, wag, (head[0] + 0.62, head[1], head[2]), (0.62, 0.62, -0.95, -0.95), -0.16, (-0.62, 0, 0))


# ---------------- the red things ----------------
def hydrant(loc=(0, 0, 0), s=1.0):
    e = empty("hyd", loc); e.scale = (s,) * 3; R = mat("hydr", (0.85, 0.05, 0.05), 0.35); M = mat("hydm", (0.85, 0.85, 0.88), 0.3, metal=0.5); cyl("h0", 0.36, 0.14, (0, 0, 0.07), R, e); cyl("h1", 0.26, 0.85, (0, 0, 0.5), R, e); cyl("h2", 0.33, 0.1, (0, 0, 0.92), R, e); sphere("h3", (0.27, 0.27, 0.24), (0, 0, 0.97), R, e); cyl("h4", 0.07, 0.14, (0, 0, 1.24), M, e, seg=6)
    for x in (1, -1): cyl("h5", 0.13, 0.16, (0.3 * x, 0, 0.64), R, e, rot=(0, PI2, 0)); cyl("h6", 0.08, 0.06, (0.4 * x, 0, 0.64), M, e, rot=(0, PI2, 0), seg=6)
    cyl("h7", 0.17, 0.16, (0, -0.28, 0.62), R, e, rot=(PI2, 0, 0)); cyl("h8", 0.11, 0.06, (0, -0.38, 0.62), M, e, rot=(PI2, 0, 0), seg=6); return e


PI2 = math.pi / 2


def stop_sign(loc=(0, 0, 0), s=1.0):
    e = empty("stop", loc); e.scale = (s,) * 3; cyl("sp", 0.05, 3.2, (0, 0.06, 1.6), mat("spm", (0.62, 0.64, 0.68), 0.35, metal=0.6), e, seg=12)
    for r, m, y in ((0.86, WHITE, 0.0), (0.78, mat("hydr", (0.85, 0.05, 0.05), 0.35), -0.02)): cyl("so", r, 0.05, (0, y, 3.3), m, e, seg=8, rot=(PI2, 0, 0)).rotation_euler = (PI2, math.pi / 8, 0)
    text_obj("stx", "STOP", 0.5, (0, -0.06, 3.29), mat("stopw", (1, 1, 1), 0.5, emit=0.3), extrude=0.005, parent=e); return e


def make_santa(s=1.02):
    R = (0.8, 0.03, 0.05); c = Char("Santa", R, R, s, None, None, shoes=(0.03, 0.03, 0.03)); W = mat("sfur", (0.97, 0.97, 0.98), 0.95); RM = c.torso.data.materials[0]; b, h = c.body, c.head; sphere("sbl", (0.62, 0.46, 0.55), (0, -0.1, 1.35), RM, b, seg=28); box("sh", (1.24, 0.98, 0.16), (0, -0.05, 0.9), W, b, bevel=0.07); box("sbt", (1.27, 1.0, 0.15), (0, -0.07, 1.2), mat("sblt", (0.03, 0.025, 0.025), 0.4), b, bevel=0.03); box("sbk", (0.3, 0.06, 0.22), (0, -0.58, 1.2), GOLD, b, bevel=0.03)
    for sd in "LR": box("ssl", (0.48, 0.52, 0.45), (0, 0, -0.42), RM, c.sh[sd], bevel=0.05); box("scf", (0.53, 0.56, 0.14), (0, 0, -0.68), W, c.sh[sd], bevel=0.05); box("smt", (0.46, 0.49, 0.22), (0, 0, -0.84), mat("sblt", (0.03, 0.025, 0.025), 0.4), c.sh[sd], bevel=0.07)
    box("sbd", (0.98, 0.3, 0.6), (0, -0.4, -0.5), W, h, bevel=0.14, seg=4); [box("sbs", (0.12, 0.5, 0.6), (0.49 * x, -0.08, -0.12), W, h, bevel=0.05) for x in (1, -1)]; box("shb", (1.12, 1.04, 0.2), (0, 0, 0.42), W, h, bevel=0.09, seg=4); box("shk", (1.03, 0.3, 0.8), (0, 0.36, -0.04), W, h, bevel=0.1, seg=4); cyl("sht", 0.5, 0.75, (0, 0.06, 0.82), RM, h, r2=0.12, seg=20).rotation_euler = (-0.2, 0.3, 0); sphere("shp", (0.15,) * 3, (0.2, 0.2, 1.18), W, h, seg=14)
    mega(c); [box("sms", (0.32, 0.12, 0.15), (0.15 * x, -0.5, -0.16), W, h, bevel=0.06).__setattr__("rotation_euler", (0, 0.35 * x, 0)) for x in (1, -1)]; sphere("sns", (0.09, 0.09, 0.08), (0, -0.52, -0.04), mat("sns", (1.0, 0.5, 0.3), 0.5), h, seg=14)
    for o in c.brows: o.data.materials[0] = W
    return c


def duck(loc=(0, 0, 0), s=1.0, baby=True):
    """Returns (empty, up(t, phase))."""
    e = empty("duck", loc); e.scale = (s,) * 3; M = mat("dkb", (1.0, 0.8, 0.12), 0.8) if baby else mat("dkm", (0.96, 0.96, 0.94), 0.8); O = mat("dko", (1.0, 0.45, 0.03), 0.5); b = empty("dbd", (0, 0, 0.3), e); sphere("d1", (0.3, 0.42, 0.28), (0, 0.05, 0.1), M, b); cyl("d2", 0.12, 0.3, (0, 0.46, 0.2), M, b, r2=0.01, seg=10, rot=(-1.1, 0, 0)); sphere("d3", (0.23, 0.23, 0.23), (0, -0.28, 0.5), M, b); box("d4", (0.2, 0.2, 0.07), (0, -0.55, 0.45), O, b, bevel=0.03)
    for x in (1, -1): sphere("d5", (0.035, 0.03, 0.045), (0.12 * x, -0.46, 0.56), BLACK, b, seg=8); sphere("d6", (0.07, 0.26, 0.17), (0.28 * x, 0.08, 0.14), M, b, seg=12)
    F = [box("d7", (0.13, 0.2, 0.05), (0.12 * x, -0.03, 0.03), O, e, bevel=0.015) for x in (1, -1)]
    def up(t, ph=0.0):
        a = t * 13 + ph; b.rotation_euler = (0, 0.16 * math.sin(a), 0); b.location.z = 0.3 + 0.03 * abs(math.cos(a))
        for f, x in zip(F, (1, -1)): f.location.y = -0.03 - 0.12 * x * math.sin(a); f.location.z = 0.03 + 0.05 * max(0, x * math.cos(a))
    up(0); return e, up


# ---------------- paper ----------------
FONT3 = "/usr/share/fonts/opentype/inter/Inter-Black.otf"
def draw_poster(d, im):
    """Same poster as in part 2; the scarf now has all three of its white stripes."""
    W, H = im.size; K, SC_, COATC, LIGHT = (35, 30, 30), (210, 25, 30), (205, 140, 75), (250, 232, 200); d.rectangle((0, 0, W, H), fill=(246, 238, 214)); d.rectangle([22, 22, W - 22, H - 22], outline=K, width=9)
    for i, ln in enumerate(["WHO IS", "HIS FAMILY?"]): d.text((W // 2, 120 + i * 115), ln, font=ImageFont.truetype(FONT3, 118), fill=(200, 25, 30), anchor="mm")
    px, py = 450, 560; d.rounded_rectangle([px - 170, py + 130, px + 170, py + 400], radius=60, fill=COATC, outline=K, width=9)
    for lx in (-150, 60): d.rounded_rectangle([px + lx, py + 320, px + lx + 90, py + 430], radius=25, fill=LIGHT, outline=K, width=8)
    for ex in (-245, 175): d.rounded_rectangle([px + ex, py - 150, px + ex + 70, py + 40], radius=28, fill=(150, 98, 50), outline=K, width=8)
    d.rounded_rectangle([px - 195, py - 190, px + 195, py + 150], radius=95, fill=COATC, outline=K, width=9); d.ellipse([px - 105, py - 5, px + 105, py + 130], fill=LIGHT, outline=K, width=7); d.ellipse([px - 38, py, px + 38, py + 52], fill=K)
    for ex in (-95, 95): d.ellipse([px + ex - 28, py - 100, px + ex + 28, py - 25], fill=K); d.ellipse([px + ex - 4, py - 90, px + ex + 14, py - 70], fill=(255, 255, 255))
    d.rounded_rectangle([px - 185, py + 135, px + 185, py + 205], radius=30, fill=SC_, outline=K, width=8); d.rectangle([px + 40, py + 195, px + 130, py + 420], fill=SC_, outline=K, width=8)
    for k in range(3): d.rectangle([px + 45, py + 258 + 54 * k, px + 125, py + 286 + 54 * k], fill=(255, 250, 240))
    d.text((W // 2, 1085), "HE WAITS FOR YOU", font=ImageFont.truetype(FONT3, 78), fill=K, anchor="mm")


def draw_photo(d, im):
    """Ruby, the day before the fight. Same photo as at the end of part 2, with her green eyes."""
    W, H = im.size; K, HAIR, SK, SC_ = (35, 30, 30), (95, 55, 28), (250, 208, 40), (210, 25, 30); d.rectangle((0, 0, W, H), fill=(150, 195, 215)); d.rectangle([0, 560, W, H], fill=(120, 165, 110)); d.rounded_rectangle([205, 120, 595, 640], radius=90, fill=HAIR, outline=K, width=9); d.rectangle([255, 560, 545, 800], fill=(235, 225, 205), outline=K, width=9); d.rounded_rectangle([255, 190, 545, 500], radius=75, fill=SK, outline=K, width=9); d.rounded_rectangle([240, 150, 560, 265], radius=45, fill=HAIR)
    for ex in (-62, 62):
        d.ellipse([400 + ex - 34, 296, 400 + ex + 34, 382], fill=(255, 255, 255), outline=K, width=5); d.ellipse([400 + ex - 23, 308, 400 + ex + 23, 372], fill=(40, 150, 70)); d.ellipse([400 + ex - 14, 320, 400 + ex + 14, 362], fill=K); d.ellipse([400 + ex + 2, 312, 400 + ex + 18, 330], fill=(255, 255, 255)); d.ellipse([400 + ex * 1.6 - 25, 392, 400 + ex * 1.6 + 25, 419], fill=(255, 130, 130))
    d.arc([345, 365, 455, 455], 15, 165, fill=K, width=11); d.rounded_rectangle([225, 490, 575, 575], radius=36, fill=SC_, outline=K, width=9); d.rectangle([436, 560, 514, 760], fill=SC_, outline=K, width=8)
    for k in range(3): d.rectangle([441, 612 + 46 * k, 509, 634 + 46 * k], fill=(255, 250, 240))


def poster3(parent=None, loc=(0, 0, 0), s=1.0):
    """Sheet facing -y, about 0.95 x 1.25."""
    e = empty("po3", loc, parent); e.scale = (s,) * 3; plane("pof", 0.95, 1.25, (0, -0.012, 0), img_cached("poster3", tex("poster3", (900, 1180), draw_poster), 0.12), parent=e); box("pob", (0.97, 0.012, 1.27), (0, 0, 0), PAPER, e); return e


def photo3(parent=None, loc=(0, 0, 0), s=1.0):
    e = empty("ph3", loc, parent); e.scale = (s,) * 3; G = mat("gold3", (0.75, 0.5, 0.15), 0.35, metal=0.6); plane("php", 0.76, 0.76, (0, -0.035, 0), img_cached("photo3", tex("photo3", 800, draw_photo), 0.3), parent=e)
    for x, z, w, h in ((0.42, 0, 0.1, 0.94), (-0.42, 0, 0.1, 0.94), (0, 0.42, 0.94, 0.1), (0, -0.42, 0.94, 0.1)): box("phf", (w, 0.08, h), (x, 0, z), G, e, bevel=0.02)
    box("phb", (0.9, 0.03, 0.9), (0, 0.03, 0), WOOD, e); return e


_im = {}
def img_cached(name, path, emit=0.0):
    if name not in _im: _im[name] = img_mat(name, path, emit)
    return _im[name]


# ---------------- sets ----------------
TERRA = (0.5, 0.33, 0.21)
def wood_floor(col=(0.36, 0.19, 0.09), x=(-8, 8), y=(-9, 6)):
    box("fl0", (x[1] - x[0], y[1] - y[0], 0.2), ((x[0] + x[1]) / 2, (y[0] + y[1]) / 2, -0.1), mat("den_fl", col, 0.45))
    for i in range(int((x[1] - x[0]) / 0.8)): box("fl1", (0.02, y[1] - y[0], 0.01), (x[0] + 0.8 * i, (y[0] + y[1]) / 2, 0.002), mat("den_fl2", tuple(v * 0.55 for v in col), 0.6))


def den(key=520, fire=1.0, photo=True, chair=True, amb=0.55, win=True, rug=True):
    """Walt's living room, the fireplace wall (as at the end of part 2). Returns (fire update, photo empty)."""
    BG.inputs[0].default_value = (0.05, 0.05, 0.09, 1); BG.inputs[1].default_value = amb; wood_floor(); W = mat("terra", TERRA, 0.95); D = mat("wains", (0.27, 0.14, 0.07), 0.6); box("dw", (16, 0.3, 10), (0, 3.9, 5), W); box("dwn", (16, 0.12, 1.25), (0, 3.72, 0.62), D); box("dwr", (16, 0.18, 0.1), (0, 3.7, 1.28), mat("wains2", (0.36, 0.2, 0.1), 0.6), bevel=0.02)
    for i in range(20): box("dwp", (0.04, 0.02, 1.2), (-7.5 + 0.8 * i, 3.655, 0.62), mat("wains3", (0.18, 0.09, 0.045), 0.7))
    up = fireplace((0, 3.5, 0)); plane("fglow", 1.55, 1.5, (0, 3.73, 0.95), mat("fglow", (0.55, 0.16, 0.03), 1, emit=0.9)); ph = photo3(None, (0.55, 3.18, 2.88), 1.0) if photo else None; cyl("cnd", 0.07, 0.36, (-0.85, 3.25, 2.56), mat("wax", (0.95, 0.9, 0.8), 0.5)); sphere("cfl", (0.035, 0.035, 0.08), (-0.85, 3.25, 2.82), FLAME, seg=10); box("bk1", (0.12, 0.4, 0.5), (-1.25, 3.25, 2.63), mat("bk1", (0.15, 0.3, 0.25), 0.7), bevel=0.01); box("bk2", (0.1, 0.4, 0.44), (-1.12, 3.25, 2.6), mat("bk2", (0.6, 0.3, 0.12), 0.7), bevel=0.01).rotation_euler = (0, 0.12, 0)
    if rug: cyl("rug3", 2.6, 0.03, (0, 0.6, 0.015), mat("rug3", (0.5, 0.1, 0.1), 0.95), seg=48); cyl("rug4", 2.05, 0.034, (0, 0.6, 0.018), mat("rug4", (0.78, 0.55, 0.33), 0.95), seg=48); cyl("rug5", 1.75, 0.038, (0, 0.6, 0.02), mat("rug3", (0.5, 0.1, 0.1), 0.95), seg=48)
    if win:
        window((3.3, 3.68, 3.2), 1.7, 1.9); [box("cur", (0.45, 0.14, 2.5), (3.3 + 1.1 * x, 3.55, 3.1), mat("curt", (0.12, 0.3, 0.28), 0.95), bevel=0.06) for x in (1, -1)]
    if chair: armchair((-2.55, 1.9, 0), 0.75)
    lamp("AREA", (-2.4, -5.8, 5.0), key, (1.0, 0.8, 0.58), (0, 0.8, 1.2), 3.2); lamp("AREA", (4.2, -1.5, 5.0), key * 0.35, (0.55, 0.66, 1.0), (0, 0.8, 1.2), 2.0)
    def fup(t):
        up(t); o = bpy.data.lights.get("fire_l")
        if o: o.energy *= fire
    fup(0); return fup, ph


def armchair(loc=(0, 0, 0), rz=0.0, s=1.0):
    e = empty("arm", loc); e.rotation_euler = (0, 0, rz); e.scale = (s,) * 3; G = mat("armc", (0.1, 0.27, 0.22), 0.9); L = mat("armc2", (0.14, 0.34, 0.28), 0.9); box("a1", (1.5, 1.3, 0.4), (0, 0, 0.32), G, e, bevel=0.1, seg=4); box("a2", (1.12, 1.1, 0.24), (0, -0.08, 0.58), L, e, bevel=0.1, seg=4); box("a3", (1.5, 0.34, 1.35), (0, 0.62, 1.05), G, e, bevel=0.14, seg=5)
    for x in (1, -1): box("a4", (0.3, 1.3, 0.62), (0.72 * x, -0.02, 0.62), G, e, bevel=0.13, seg=5); [cyl("a5", 0.05, 0.14, (0.6 * x, y, 0.06), WOOD, e, seg=8) for y in (-0.5, 0.5)]
    return e


def bay(key=420, amb=0.7):
    """Two windows with a long seat under them, seen from behind the people who sit there. Returns the sky material and window centres."""
    BG.inputs[0].default_value = (0.05, 0.05, 0.09, 1); BG.inputs[1].default_value = amb; wood_floor(); W = mat("terra", TERRA, 0.95); D = mat("wains", (0.27, 0.14, 0.07), 0.6); F = mat("winf", (0.9, 0.86, 0.78), 0.5); X = 0.98; w, h, z = 1.42, 1.9, 2.55
    for x, sx in ((-X - w / 2 - 3, 6), (0, 2 * X - w), (X + w / 2 + 3, 6)): box("bw", (sx, 0.3, 10), (x, 2.9, 5), W)
    for x in (X, -X):
        box("bw2", (w, 0.3, 6.5), (x, 2.9, z + h / 2 + 3.25), W); box("bw3", (w, 0.3, z - h / 2), (x, 2.9, (z - h / 2) / 2), W)
        for a, b, c, d in ((w + 0.24, 0.14, 0, h / 2), (w + 0.24, 0.18, 0, -h / 2), (0.14, h, w / 2, 0), (0.14, h, -w / 2, 0), (0.06, h, 0, 0), (w, 0.06, 0, 0.12)): box("bf", (a, 0.26, b), (x + c, 2.82, z + d), F, bevel=0.02)
        box("cus", (1.6, 0.8, 0.2), (x, 2.2, 0.86), mat("cus" + str(x > 0), (0.12, 0.3, 0.28) if x < 0 else (0.62, 0.3, 0.12), 0.95), bevel=0.08, seg=4)
    box("seat", (5.4, 0.95, 0.76), (0, 2.25, 0.38), D, bevel=0.03); [box("cur", (0.42, 0.14, 2.7), (x, 2.68, 2.55), mat("curt3", (0.55, 0.2, 0.12), 0.95), bevel=0.06) for x in (-1.98, 0, 1.98)]
    S = mat("baysky", (0.3, 0.4, 0.7), 1, emit=1.0); plane("bs", 30, 20, (0, 16, 5), S); box("bg", (30, 14, 0.1), (0, 10, -0.6), mat("bayg", (0.3, 0.4, 0.3), 0.95))
    lamp("AREA", (-2.6, -5.5, 5.0), key, (1.0, 0.78, 0.55), (0, 1.5, 1.4), 3.0); lamp("AREA", (0, 4.6, 5.4), 200, (0.7, 0.8, 1.0), (0, 1.0, 1.0), 3.0); return S, X


def set_col(m, col, emit=None):
    b = m.node_tree.nodes["Principled BSDF"]; b.inputs["Base Color"].default_value = (*col, 1); b.inputs["Emission Color"].default_value = (*col, 1)
    if emit is not None: b.inputs["Emission Strength"].default_value = emit


def entry(door=1.75, warm=300, cool=300, snow=True, prints=0):
    """Inside Walt's front door (opening centre x=0 in the wall y=0; outside is +y): green door, snow, footprints that lead away."""
    tint("hwall", TERRA); mat("hwall", WALLIN, 0.95); d, L = hall(warm=warm, cool=cool, cave_lit=False, door=door, mountain=False, floor_col=(0.36, 0.19, 0.09)); tint("hwall", TERRA); tint("reddoor", (0.05, 0.2, 0.15)); tint("reddoor2", (0.035, 0.15, 0.11)); tint("ngrass", (0.62, 0.7, 0.85) if snow else (0.05, 0.1, 0.08)); tint("stepm", (0.72, 0.78, 0.9) if snow else (0.4, 0.4, 0.45)); stars(40, y=(44, 58), x=18, z=(4, 30), seed=8, s=1.0)
    for i in range(prints): y = 1.5 + 0.62 * i; sphere("fpr", (0.12, 0.2, 0.03), (0.12 * (-1) ** i + 0.012 * i * i, y, -0.14 if y > 1.6 else 0.0), mat("fpr", (0.2, 0.27, 0.45), 1.0), seg=12)
    return d, L


def dark_street(fog=0.0, warm=0, fill=230, ground=(0.09, 0.1, 0.13), houses=True, amb=0.8):
    """Empty street at night for the search: a few lit windows far away, one street lamp."""
    BG.inputs[0].default_value = (0.03 + 0.05 * fog, 0.045 + 0.06 * fog, 0.12 + 0.07 * fog, 1); BG.inputs[1].default_value = amb; box("dsg", (60, 60, 0.2), (0, 10, -0.1), mat("dsg", ground, 0.8)); box("dsw", (60, 3.4, 0.16), (0, 1.0, 0.08), mat("dsw", tuple(min(1, v * 2.1) for v in ground), 0.85), bevel=0.02); r = random.Random(5)
    if houses:
        for i in range(8):
            h = r.uniform(4.5, 8.5); x = -14 + 4.2 * i; box("dsh", (3.9, 4, h), (x, 13, h / 2), mat("dsh" + str(i % 3), ((0.055, 0.06, 0.12), (0.07, 0.055, 0.11), (0.045, 0.06, 0.1))[i % 3], 0.95))
            for k in range(3):
                if r.random() < 0.55: box("dsl", (0.7, 0.05, 0.8), (x - 1.0 + r.random() * 2.0, 10.96, 1.6 + 2.0 * k * (h > 5)), mat("dsl", (1.0, 0.7, 0.35), 0.5, emit=1.6))
    lamp("AREA", (-5, -8, 7), fill, (0.6, 0.72, 1.0), (0, 0, 1.6), 5); lamp("AREA", (5, 5, 7), fill * 0.8, (0.55, 0.6, 1.0), (0, 0, 1.8), 2.5)


def street_lamp(loc=(0, 0, 0), energy=500, h=4.4, rz=0.0):
    e = empty("slp", loc); e.rotation_euler = (0, 0, rz); P = mat("polec", (0.12, 0.13, 0.15), 0.4, metal=0.6); cyl("sl1", 0.08, h, (0, 0, h / 2), P, e, seg=12); box("sl2", (0.9, 0.1, 0.1), (0.42, 0, h), P, e); sphere("sl3", (0.22, 0.22, 0.15), (0.8, 0, h - 0.1), mat("lampg", (1, 0.85, 0.55), 0.3, emit=9.0, emit_col=(1, 0.78, 0.45)), e, seg=16); l = lamp("SPOT", (0, 0, 0), energy, (1.0, 0.76, 0.46), size=0.3); l.data.spot_size = 1.35; l.data.spot_blend = 0.7; l.parent = e; l.location = (0.8, 0, h - 0.25); l.rotation_euler = (0, 0, 0); return e


def lantern3(parent=None, loc=(0, 0, 0), energy=110, s=1.25):
    """Walt's lantern (lib3d) with its light not boxed in by the frame."""
    e = lantern("lan3", parent, loc, energy); e.scale = (s,) * 3
    for q in e.children:
        if q.type == "MESH": q.visible_shadow = False
    bpy.data.objects[e["light"]].location = (0, -0.05, 0.0); return e


def hold_lantern(g, e, sd="L", k=0.0, sway=0.0):
    """Hang the lantern from that hand (e has no parent). k: how high he lifts it is up to the arm."""
    p = g.palm_point(sd, (0, -0.02, -0.42)); e.location = (p.x, p.y, p.z - 0.42); e.rotation_euler = (sway, 0.6 * sway, 0)


def meadow(clouds_=True, key=5.0):
    """Bright spring day."""
    BG.inputs[0].default_value = (0.4, 0.68, 1.0, 1); BG.inputs[1].default_value = 1.0; box("mdw", (120, 120, 0.2), (0, 30, -0.1), mat("mdw", (0.2, 0.52, 0.14), 0.95)); r = random.Random(3)
    for i in range(9): sphere("mh", (r.uniform(6, 11), 4, r.uniform(2, 4.5)), (-26 + 6.5 * i, 40, -0.5), mat("mh", (0.16, 0.45, 0.16), 0.95), seg=20)
    for i in range(26): x, y = r.uniform(-7, 7), r.uniform(-1.5, 9); sphere("fw", (0.07, 0.07, 0.05), (x, y, 0.14), mat("fw" + str(i % 3), ((1, 0.95, 0.9), (1.0, 0.8, 0.2), (1.0, 0.55, 0.7))[i % 3], 0.7), seg=8); cyl("fs", 0.012, 0.14, (x, y, 0.07), GRASS, seg=5)
    for i in range(8 if clouds_ else 0):
        x, z = -17 + 4.8 * i + r.uniform(-1, 1), 13 + r.uniform(-3, 7)
        for k in range(4): sphere("mcl", (r.uniform(1.3, 2.0), 1.4, r.uniform(1.0, 1.7)), (x + 1.5 * (k - 1.5), 50, z + (0.7 if k in (1, 2) else 0)), mat("cloud", (1, 1, 1), 0.9, emit=0.5), seg=16)
    lamp("SUN", (0, 0, 10), key, (1.0, 0.9, 0.74), rot=(0.75, 0.3, 0.4), angle=0.05); lamp("AREA", (-3, -9, 6), 420, (1.0, 0.9, 0.8), (0, 0, 1.0), 8)


def footlights(e, target, energy=60, col=(1.0, 0.7, 0.4), size=0.8, loc=(0, -1.6, 1.4)): return lamp("AREA", loc, energy, col, target, size)
