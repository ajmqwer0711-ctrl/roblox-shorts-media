"""Goblin kit: a huge, polite Korean goblin (no horns: horns belong to the Japanese oni), a boy with glasses, a chicken, goblin furniture,
a small house with a red door, a cave with a round-topped door, the mountain at night.  `from dokkaebi import *` re-exports korea_home and below.
The goblin has elbows, real hands and ears that show his mood: g.reach("R", world_point, palm=..., fingers=...), g.lean(angle), g.ear(k)."""
from korea_home import *  # noqa: F401,F403
from mathutils import noise
from PIL import ImageDraw, ImageFont

PURP = mat("gskin", (0.42, 0.25, 0.86), 0.55); PURD = mat("gskin2", (0.3, 0.15, 0.7), 0.55); GHAIR = mat("ghair", (0.035, 0.02, 0.07), 0.6); LINEN = mat("linen", (0.96, 0.92, 0.82), 0.85); GOLD = mat("goldc", (1.0, 0.68, 0.08), 0.28, emit=0.25, metal=0.55)
IRON = mat("iron", (0.1, 0.1, 0.12), 0.45, metal=0.5); PLANK = mat("plank", (0.4, 0.2, 0.085), 0.75); PLANK2 = mat("plank2", (0.5, 0.27, 0.12), 0.75); REDW = mat("reddoor", (0.8, 0.07, 0.06), 0.45); PAPER = mat("paperw", (1.0, 0.98, 0.9), 0.9)
V3 = Vector


def tex(name, n, draw):
    """Paint a picture once and keep it in the story's tex folder."""
    p = os.path.join(ROOT, "tex"); os.makedirs(p, exist_ok=True); p += f"/{name}.png"
    if not os.path.exists(p): im = Image.new("RGB", n if isinstance(n, tuple) else (n, n), (255, 255, 255)); draw(ImageDraw.Draw(im), im); im.save(f"{p}.{os.getpid()}.png"); os.replace(f"{p}.{os.getpid()}.png", p)
    return p


def patchwork(d, im):
    r = random.Random(21); n = im.size[0]; C = [(20, 92, 96), (226, 158, 34), (206, 62, 58), (238, 224, 190), (64, 138, 92), (34, 58, 118), (232, 128, 116)]; q = n // 5; last = None
    for y in range(5):
        x = 0
        while x < n:
            w = r.choice((q // 2, q, q * 3 // 2)); c = r.choice([k for k in C if k != last]); last = c; d.rectangle((x, y * q, x + w, (y + 1) * q), fill=c); s = tuple(min(255, int(v * 0.55 + 105)) for v in c)
            for k in range(x + 8, x + w - 6, 18): d.line((k, y * q + 7, k + 9, y * q + 7), fill=s, width=3); d.line((k, (y + 1) * q - 8, k + 9, (y + 1) * q - 8), fill=s, width=3)
            x += w


def gen_img(name, path, axes=(0, 2)):
    """Picture projected along one axis of the object's own box (front view = x, z)."""
    m = bpy.data.materials.get(name)
    if m: return m
    m = img_mat(name, path); nt = m.node_tree; N, L = nt.nodes, nt.links; t = next(n for n in N if n.type == "TEX_IMAGE"); g = N.new("ShaderNodeTexCoord"); s = N.new("ShaderNodeSeparateXYZ"); c = N.new("ShaderNodeCombineXYZ")
    L.new(g.outputs["Generated"], s.inputs[0]); L.new(s.outputs[axes[0]], c.inputs[0]); L.new(s.outputs[axes[1]], c.inputs[1]); L.new(c.outputs[0], t.inputs["Vector"]); return m


# ---------------- the goblin ----------------
def aim(u, hinge):
    """Rotation whose -z looks along u and whose x is the hinge."""
    z = -V3(u).normalized(); x = V3(hinge); x = (x - z * x.dot(z)).normalized(); y = z.cross(x); return Matrix((x, y, z)).transposed()


class Hand:
    """Four fat fingers and a thumb. Rest: fingers -z, palm -y, thumb outwards (x*sg)."""

    def __init__(self, parent, sg, loc, m=PURP, s=1.0):
        e = self.e = empty("hand", loc, parent); e.scale = (s,) * 3; box("palm", (0.56, 0.24, 0.5), (0, 0, -0.2), m, e, bevel=0.09, seg=4); self.f = []; self.s = s
        for i in range(4):
            a = empty("fa", ((-0.2 + 0.133 * i), 0, -0.4), e); l = (0.2, 0.23, 0.24, 0.19)[i if sg < 0 else 3 - i]; box("f1", (0.13, 0.17, l + 0.07), (0, 0, -l / 2), m, a, bevel=0.05, seg=3); b = empty("fb", (0, 0, -l), a); box("f2", (0.125, 0.16, l + 0.03), (0, 0, -l / 2), m, b, bevel=0.05, seg=3)
            box("nail", (0.075, 0.02, 0.09), (0, 0.082, -l + 0.07), PURD, b, bevel=0.008); self.f.append((a, b))
        a = empty("ta", (0.24 * sg, -0.03, -0.12), e); a.rotation_euler = (0, -0.75 * sg, 0); box("t1", (0.17, 0.19, 0.28), (0, 0, -0.11), m, a, bevel=0.06, seg=3); b = empty("tb", (0, 0, -0.22), a); box("t2", (0.15, 0.17, 0.22), (0, 0, -0.08), m, b, bevel=0.06, seg=3); self.t = (a, b); self.sg = sg; self.curl(0.25)

    def curl(self, k, thumb=None):
        """0 = flat, 1 = fist."""
        for i, (a, b) in enumerate(self.f): a.rotation_euler = (-1.35 * k - 0.03 * i, 0, 0); b.rotation_euler = (-1.7 * k, 0, 0)
        q = k if thumb is None else thumb; self.t[0].rotation_euler = (-1.0 * q, (-0.75 + 0.55 * q) * self.sg, 0); self.t[1].rotation_euler = (-0.9 * q, 0, 0)


def hair_wild(c, m):
    h = c.head; r = random.Random(12); box("gw0", (1.06, 0.98, 0.3), (0, 0.04, 0.38), m, h, bevel=0.13, seg=4); box("gwb", (1.08, 0.34, 0.86), (0, 0.34, 0.02), m, h, bevel=0.13, seg=4); c.wild = []
    def tuft(x, y, z, d, l, w=0.15):
        o = cyl("wt", w, l, (0, 0, 0), m, h, r2=0.012, seg=7); d = V3(d).normalized(); o.rotation_euler = d.to_track_quat("Z", "Y").to_euler(); o.location = V3((x, y, z)) + d * l * 0.4; o["r0"] = tuple(o.rotation_euler); c.wild.append(o)
    for i in range(9): a = math.pi * (i / 8); tuft(0.46 * math.cos(a), -0.3, 0.42 + 0.05 * math.sin(a), (math.cos(a) * 1.0, -0.75, 0.2 + 0.5 * math.sin(a)), 0.42 + 0.08 * (i % 2))
    for i in range(12): a = math.tau * i / 12; tuft(0.36 * math.cos(a), 0.1 + 0.32 * math.sin(a), 0.5, (math.cos(a), 0.2 + math.sin(a), 0.75), 0.5 + 0.12 * (i % 3), 0.17)
    for x in (1, -1):
        for z, l in ((0.3, 0.42), (0.08, 0.46), (-0.18, 0.4), (-0.38, 0.32)): tuft(0.46 * x, 0.18, z, (x, 0.35, -0.1 - 0.4 * (0.3 - z)), l)
    for i in range(6): tuft(-0.4 + 0.16 * i, 0.42, 0.1 - 0.16 * (i % 3), (0.3 * (i - 2.5), 1, -0.3), 0.42)
    cyl("tk", 0.12, 0.22, (0, 0.06, 0.66), mat("gband", (0.92, 0.08, 0.1), 0.5), h, seg=16); sphere("tkb", (0.21, 0.21, 0.23), (0, 0.06, 0.92), m, h, seg=16); tuft(0.02, 0.06, 1.08, (0.15, 0, 1), 0.26, 0.09); tuft(-0.05, 0.06, 1.06, (-0.6, 0, 0.8), 0.22, 0.08)


class Goblin:
    """Three metres of good manners. Everything in world coordinates except face()/lean()/ear()."""
    L1, L2 = 0.62, 0.62

    def __init__(self, s=1.75, name="Goblin"):
        c = self.c = Char(name, (0.96, 0.92, 0.82), (0.93, 0.88, 0.76), s, hair_wild, (0.035, 0.02, 0.07), shoes=(0.8, 0.6, 0.28)); self.s = s; b = c.body; reskin(c, PURP); self.root, self.head, self.neck, self.sh = c.root, c.head, c.neck, c.sh; c.neck.rotation_mode = "ZYX"
        c.torso.scale = (1.42, 1.45, 1.12); c.torso.data.materials[0] = LINEN; sphere("gbelly", (0.6, 0.4, 0.5), (0, -0.09, 1.3), LINEN, b, seg=28)
        for x in (1, -1): box("gcol", (0.12, 0.05, 0.62), (0.15 * x, -0.4, 1.86), mat("gcolr", (0.1, 0.3, 0.5), 0.8), b, bevel=0.02).rotation_euler = (0.12, 0.42 * x, 0)
        RB = mat("gband", (0.92, 0.08, 0.1), 0.5); box("gk", (0.2, 0.08, 0.14), (0.04, -0.44, 1.62), RB, b, bevel=0.03); [setattr(box("gr", (0.1, 0.04, l), (0.04 + q, -0.5, 1.62 - l / 2), RB, b, bevel=0.012), "rotation_euler", (0.05, a, 0)) for q, a, l in ((-0.05, 0.14, 0.5), (0.1, -0.2, 0.38))]
        box("gpt", (0.26, 0.03, 0.24), (-0.36, -0.385, 0.62), mat("gptm", (0.88, 0.55, 0.16), 0.9), b, bevel=0.01).rotation_euler = (0, 0.2, 0)
        V = gen_img("patchv", tex("patchwork", 700, patchwork))
        for x in (1, -1): box("vst", (0.56, 0.92, 1.18), (0.49 * x, 0.0, 1.5), V, b, bevel=0.11, seg=4)
        box("vbk", (1.4, 0.3, 1.18), (0, 0.3, 1.5), V, b, bevel=0.1, seg=4); box("bl", (1.5, 0.86, 0.12), (0, 0, 0.98), mat("gbelt", (0.62, 0.1, 0.12), 0.7), b, bevel=0.04)
        for sd, x in (("L", 0.32), ("R", -0.32)):
            p = c.hip[sd]; p.location.x = x
            for o in p.children:
                if "_leg" in o.name: o.scale = (1.28, 1.5, 0.92); o.location.z = -0.38
                if "_shoe" in o.name: o.scale = (1.15, 1.4, 1.15); o.location.y = -0.1
            box("ank", (0.52, 0.56, 0.1), (0, 0, -0.76), mat("gband", (0.92, 0.08, 0.1), 0.5), p, bevel=0.03)
        h = c.head; h.scale = (1.36, 1.18, 1.16); h.location = (0, -0.05, 0.5); h.data.materials[0] = PURP; self.el, self.hand = {}, {}
        for sd, x in (("L", 1), ("R", -1)):
            p = c.sh[sd]; p.location = (0.88 * x, 0, 1.92)
            for o in list(p.children): bpy.data.objects.remove(o)
            sphere("gsh", (0.31, 0.32, 0.3), (0, 0, -0.02), LINEN, p, seg=20); cyl("gup", 0.25, self.L1, (0, 0, -self.L1 / 2), LINEN, p, r2=0.27, seg=20); e = self.el[sd] = empty("gel", (0, 0, -self.L1), p); sphere("gej", (0.285, 0.285, 0.25), (0, 0, 0), LINEN, e, seg=20)
            cyl("gfo", 0.2, self.L2 - 0.02, (0, 0, -self.L2 / 2), PURP, e, r2=0.25, seg=20); sphere("gwr", (0.205, 0.205, 0.16), (0, 0, -self.L2 + 0.03), PURP, e, seg=18); self.hand[sd] = Hand(e, x, (0, 0, -self.L2))
        style2(mega(c, fy=-0.452), (0.95, 0.55, 0.05), lash=False, k=(1.42, 1.22)); self.ears = []
        for b_ in c.brows: b_.data.materials[0] = GHAIR
        for x in (1, -1):
            e = empty("gear", (0.47 * x, 0.02, 0.02), h); o = cyl("ge1", 0.17, 0.62, (0.3 * x, 0, 0.08), PURP, e, r2=0.02, seg=18, rot=(0, 1.3 * x, 0)); o.scale = (1, 0.45, 1); o = cyl("ge2", 0.1, 0.44, (0.25 * x, -0.055, 0.075), mat("gearin", (0.85, 0.35, 0.65), 0.6), e, r2=0.015, seg=14, rot=(0, 1.3 * x, 0)); o.scale = (1, 0.3, 1); self.ears.append(e)
        sphere("gnose", (0.13, 0.13, 0.105), (0, -0.52, -0.075), PURD, h, seg=20); TK = mat("tusk", (1.0, 0.96, 0.84), 0.35, emit=0.1); self.tusk = [cyl("gtk", 0.042, 0.13, (0.155 * x, -0.468, -0.262), TK, h, r2=0.012, seg=12) for x in (1, -1)]
        for o in c.blush: o.data.materials[0] = mat("gblush", (0.98, 0.3, 0.62), 0.6)
        self.ear(0.3); self.face("neutral", 0.5); self.rest()

    def place(self, loc, rz=0.0): self.c.place(loc, rz)

    def trim(self):
        """Indoors: no spikes that would go through the wall above the door."""
        for o in self.c.wild[:9] + self.c.wild[15:21]: o.hide_render = True

    def face(self, kind, t=0.0, look=(0, 0), k=None):
        """k = mouth opening while he talks."""
        c = self.c; c.face(kind, t, look)
        for b in c.brows: b.scale = (b.scale[0] * 1.35, b.scale[1] * 1.6, b.scale[2] * 2.0); b.location.y = -0.47; b.location.z += 0.045
        c.mouths["open"].location = (0, -0.456, -0.29)
        if k is not None and k >= 0.12: talk_mouth(c, k, -0.458, -0.3)
        for o in c.blush: o.location.z = -0.12; o.location.y = -0.45

    def ear(self, k=0.3, wig=0.0):
        """1 = pricked up, 0 = normal, -1 = hanging."""
        for e, x in zip(self.ears, (1, -1)): e.rotation_euler = (0, -x * (0.55 * k) + wig * x, 0.18 * x)

    def lean(self, a=0.0, z=0.0, look=(0.0, 0.0, 0.0), legs=(0.0, 0.0), roll=0.0):
        """Bow from the hips by a; the head stays level and then turns by look; z lowers the hips."""
        c, h = self.c, 0.95; c.body.rotation_euler = (a, roll, 0); c.body.location = (-h * math.sin(roll), h * math.sin(a), h - h * math.cos(a) * math.cos(roll) + z)
        c.hip["L"].rotation_euler = (-a + legs[0], 0, 0); c.hip["R"].rotation_euler = (-a + legs[1], 0, 0); c.neck.rotation_euler = (-a * 0.92 + look[0], look[1], look[2])

    def rest(self):
        """Arms hanging."""
        for sd, x in (("L", 1), ("R", -1)): self.sh[sd].rotation_euler = (0.42, 0.1 * -x, 0); self.el[sd].rotation_euler = (-0.95, 0, 0); self.hand[sd].e.rotation_euler = (0, 0, 1.2 * x); self.hand[sd].e.location = (0, 0, -self.L2); self.hand[sd].e.scale = (1, 1, 1); self.hand[sd].curl(0.3)

    def walk(self, t, sp=1.0, look=(0, 0, 0), a=0.08):
        s = math.sin(t * 6 * sp); self.lean(a, 0.05 * abs(math.cos(t * 6 * sp)), look, (-0.5 * s, 0.5 * s), 0.035 * s); self.rest()
        for sd, x in (("L", 1), ("R", -1)): self.sh[sd].rotation_euler = (0.35 + 0.45 * s * x, -0.1 * x, 0)

    def reach(self, sd, p, palm=None, fingers=None, pole=(0, 0.6, -1.0), curl=0.1, thumb=None):
        """Put the wrist of one hand at world point p; the elbow points to pole (body space). palm / fingers = world directions."""
        bpy.context.view_layer.update(); b = self.c.body; T = b.matrix_world.inverted() @ V3(p); S = self.sh[sd].location.copy(); d = T - S; L1, L2 = self.L1, self.L2; n = min(max(d.length, 0.25), L1 + L2 - 0.005); u = d.normalized(); w = V3(pole); w = (w - u * w.dot(u)).normalized()
        q = (L1 * L1 + n * n - L2 * L2) / (2 * n); E = S + u * q + w * math.sqrt(max(0.0, L1 * L1 - q * q)); T = S + u * n; hinge = w.cross(u); R1, R2 = aim(E - S, hinge), aim(T - E, hinge); self.sh[sd].rotation_euler = R1.to_euler(); self.el[sd].rotation_euler = (R1.transposed() @ R2).to_euler(); H = self.hand[sd]; H.curl(curl, thumb)
        if palm is not None:
            bpy.context.view_layer.update(); z = -V3(fingers).normalized(); y = -V3(palm); y = (y - z * y.dot(z)).normalized(); x = y.cross(z); R = Matrix((x, y, z)).transposed(); W = self.el[sd].matrix_world; H.e.matrix_world = Matrix.LocRotScale(W @ V3((0, 0, -L2)), R.to_euler(), W.to_scale())
        else: H.e.rotation_euler = (0, 0, 0); H.e.location = (0, 0, -L2)

    def palm_point(self, sd, off=(0, -0.13, -0.32)):
        """World point on the open palm (off in hand space)."""
        bpy.context.view_layer.update(); return self.hand[sd].e.matrix_world @ V3(off)


# ---------------- the boy, his mother ----------------
def hair_cowlick(c, m):
    h = c.head; box("cl0", (1.05, 0.98, 0.28), (0, 0.02, 0.39), m, h, bevel=0.12, seg=4); box("clb", (1.06, 0.3, 0.62), (0, 0.35, 0.12), m, h, bevel=0.11, seg=4)
    for x, rz, w in ((-0.33, 0.35, 0.3), (-0.05, 0.1, 0.34), (0.26, -0.25, 0.36)): box("clf", (w, 0.2, 0.2), (x, -0.42, 0.37), m, h, bevel=0.06).rotation_euler = (0.25, rz, 0)
    for x in (0.5, -0.5): box("cls", (0.1, 0.5, 0.34), (x, 0.0, 0.2), m, h, bevel=0.04)
    c.lick = cyl("lick", 0.09, 0.36, (0.1, 0.12, 0.66), m, h, r2=0.012, seg=8, rot=(-0.35, 0.45, 0))


def make_jun(s=0.62, scarf_=False, name="Jun"):
    """The boy: yellow pyjamas, round glasses, one lock of hair that never lies down."""
    Y = (1.0, 0.66, 0.05); c = Char(name, Y, Y, s, hair_cowlick, (0.05, 0.03, 0.025), shoes=(0.95, 0.32, 0.28)); reskin(c, KSKIN); W = mat("pjw", (1.0, 0.97, 0.88), 0.7); YM = c.torso.data.materials[0]
    for x in (1, -1): box("pjc", (0.34, 0.05, 0.13), (0.16 * x, -0.27, 1.9), W, c.body, bevel=0.02).rotation_euler = (0, 0.55 * x, 0)
    for z in (1.7, 1.48, 1.26): sphere("pjb", (0.045, 0.02, 0.045), (0, -0.268, z), mat("pjbt", (0.2, 0.45, 0.95), 0.4), c.body, seg=12)
    box("pjp", (0.24, 0.03, 0.24), (0.27, -0.265, 1.55), W, c.body, bevel=0.02)
    for sd in "LR": box("pjs", (0.475, 0.505, 0.4), (0, 0, -0.44), YM, c.sh[sd], bevel=0.05); box("pje", (0.49, 0.52, 0.08), (0, 0, -0.66), W, c.sh[sd], bevel=0.02); box("pjl", (0.5, 0.52, 0.08), (0, 0, -0.8), W, c.hip[sd], bevel=0.02)
    style2(mega(c), (0.28, 0.13, 0.04), lash=False, k=(1.4, 1.2)); G = mat("jgl", (0.08, 0.2, 0.62), 0.3)
    for x in (0.225, -0.225): ring("gl", 0.215, (x, -0.515, 0.045), G, c.head, 0.021)
    box("glb", (0.07, 0.03, 0.03), (0, -0.52, 0.07), G, c.head)
    for x in (0.475, -0.475): box("gla", (0.025, 0.5, 0.03), (x, -0.27, 0.07), G, c.head)
    c.scarf = empty("jsc", (0, 0, 0.02), c.neck); R = mat("jscm", (0.88, 0.05, 0.08), 0.85); box("js1", (1.02, 0.72, 0.22), (0, 0, 0), R, c.scarf, bevel=0.09, seg=4); box("js2", (0.22, 0.09, 0.62), (0.24, -0.38, -0.3), R, c.scarf, bevel=0.03).rotation_euler = (0.08, -0.1, 0); show(c.scarf, scarf_); return c


def make_nurse(s=0.98):
    """Mom on the way to her night shift: teal scrubs, cardigan, bag."""
    c = Char("NightMom", (0.1, 0.62, 0.62), (0.08, 0.5, 0.52), s, hair_bun, (0.1, 0.045, 0.03), shoes=(0.97, 0.97, 0.97)); reskin(c, KSKIN); W = mat("cardi", (0.95, 0.5, 0.42), 0.85)
    for x in (1, -1): box("cd", (0.34, 0.6, 1.02), (0.36 * x, 0.02, 1.46), W, c.body, bevel=0.08)
    box("cdb", (1.04, 0.2, 1.02), (0, 0.2, 1.46), W, c.body, bevel=0.07)
    for sd in "LR": box("cs", (0.5, 0.53, 0.62), (0, 0, -0.3), W, c.sh[sd], bevel=0.06)
    box("tag", (0.2, 0.03, 0.26), (0.0, -0.285, 1.42), mat("tagw", (0.98, 0.98, 1.0), 0.5), c.body, bevel=0.01); box("tagp", (0.1, 0.02, 0.1), (0.0, -0.305, 1.46), mat("tagb", (0.2, 0.5, 0.95), 0.5), c.body); B = mat("bag", (0.35, 0.16, 0.08), 0.6)
    box("bg", (0.28, 0.7, 0.5), (0.92, 0.0, 0.95), B, c.body, bevel=0.07); box("bgs", (0.08, 0.1, 1.05), (0.7, -0.02, 1.62), B, c.body, bevel=0.02).rotation_euler = (0, 0.32, 0); return style2(mega(c), (0.2, 0.09, 0.04))


# ---------------- chicken ----------------
def chicken(loc=(0, 0, 0), s=1.0, parent=None):
    """White hen with one thought per day. Returns (empty, up(t, walk, look, flap, squash)). Faces -y, stands on z=0."""
    e = empty("hen", loc, parent); e.scale = (s,) * 3; W = mat("henw", (1.0, 0.97, 0.92), 0.8); O = mat("heno", (1.0, 0.5, 0.05), 0.5); R = mat("henr", (0.92, 0.06, 0.07), 0.5); b = empty("hb", (0, 0, 0), e); sphere("hbd", (0.36, 0.46, 0.35), (0, 0.06, 0.62), W, b); sphere("hbc", (0.29, 0.28, 0.31), (0, -0.2, 0.74), W, b)
    for i, (a, x) in enumerate(((-0.5, 0), (-0.75, 0.13), (-0.75, -0.13), (-1.0, 0.0))): o = sphere("htl", (0.09, 0.09, 0.27), (x, 0.52 - 0.03 * i, 0.86 - 0.05 * i), W if i < 3 else mat("hent", (0.82, 0.74, 0.62), 0.8), b, seg=14); o.rotation_euler = (a, 1.6 * x, 0)
    h = empty("hh", (0, -0.3, 1.0), b); cyl("hnk", 0.2, 0.36, (0, 0.03, 0.0), W, h, r2=0.17, seg=20); sphere("hhd", (0.21, 0.21, 0.2), (0, 0, 0.24), W, h)
    for y, q in ((-0.1, 0.075), (0.02, 0.095), (0.14, 0.075)): sphere("hcm", (0.035, q, q * 1.15), (0, y, 0.46), R, h, seg=12)
    cyl("hbk", 0.075, 0.2, (0, -0.28, 0.2), O, h, r2=0.008, seg=10, rot=(math.pi / 2, 0, 0)); [sphere("hwt", (0.04, 0.03, 0.075), (0.035 * x, -0.2, 0.07), R, h, seg=10) for x in (1, -1)]; ey = []
    for x in (1, -1): a = sphere("hey", (0.075, 0.05, 0.082), (0.1 * x, -0.155, 0.29), EYEW, h, seg=16); p = sphere("hpp", (0.028, 0.016, 0.032), (0.1 * x, -0.203, 0.29), BLACK, h, seg=10); l = sphere("hld", (0.079, 0.054, 0.086), (0.1 * x, -0.153, 0.29), W, h, seg=16); l.hide_render = True; ey.append((a, p, l, x))
    wing = [sphere("hwg", (0.07, 0.3, 0.2), (0.345 * x, 0.1, 0.66), mat("hent2", (0.93, 0.88, 0.8), 0.8), b, seg=18) for x in (1, -1)]; leg = []
    for x in (1, -1):
        l = empty("hlg", (0.14 * x, 0.04, 0.36), e); cyl("hl1", 0.032, 0.34, (0, 0, -0.17), O, l, seg=8); [box("htoe", (0.035, 0.2, 0.035), (0.05 * k, -0.08, -0.34), O, l, bevel=0.01) for k in (-1, 0, 1)]
        for k, o in zip((-1, 0, 1), [q for q in l.children if q.name.startswith("htoe")]): o.rotation_euler = (0, 0, 0.45 * k)
        leg.append(l)

    def up(t, walk=0.0, look=(0, 0, 0), flap=0.0, eyes=(0, 0), shut_=False, sit=False):
        f = t * 11 * max(walk, 0.0); s_ = math.sin(f) if walk else 0; b.location = (0, 0, (0.04 * abs(math.cos(f)) if walk else 0.008 * math.sin(t * 5)) - (0.3 if sit else 0)); b.rotation_euler = (0, 0.05 * s_, 0); h.location.y = -0.3 - (0.09 * math.cos(2 * f) if walk else 0); h.rotation_euler = look
        for l, x in zip(leg, (1, -1)): l.rotation_euler = (0.75 * s_ * x, 0, 0); show(l, not sit)
        for w, x in zip(wing, (1, -1)): w.rotation_euler = (0, -x * (1.1 * flap * (0.6 + 0.4 * math.sin(t * 38))), 0); w.location.x = x * (0.345 + 0.14 * flap)
        for a, p, l, x in ey: a.hide_render = p.hide_render = shut_; l.hide_render = not shut_; p.location.x = 0.1 * x + 0.03 * eyes[0]; p.location.z = 0.29 + 0.035 * eyes[1]
    up(0); e["body"] = b.name; return e, up


# ---------------- things worth three dollars ----------------
def coin(parent=None, loc=(0, 0, 0), r=0.1, rot=(0, 0, 0)):
    e = empty("coin", loc, parent); e.rotation_euler = rot; cyl("cn", r, r * 0.24, (0, 0, 0), GOLD, e, seg=28); cyl("cni", r * 0.8, r * 0.27, (0, 0, 0), mat("goldd", (0.92, 0.5, 0.04), 0.35, emit=0.2, metal=0.5), e, seg=28)
    text_obj("cnt", "$", r * 1.35, (0, 0, r * 0.14), GOLD, rot=(0, 0, 0), extrude=r * 0.05, parent=e); return e


def coins3(g, sd, r=0.105, off=((-0.13, -0.17, -0.28), (0.12, -0.17, -0.26), (0.0, -0.17, -0.5))):
    """Three coins lying on one open hand of the goblin (hand space)."""
    return [coin(g.hand[sd].e, o, r, (math.pi / 2 + 0.05 * i, 0, 0.4 * i)) for i, o in enumerate(off)]


def goblin_lamp(loc=(0, 0, 0), s=1.0, parent=None, energy=70, glow=3.2, cord=True):
    """Table lamp that burns without a socket (nobody ever asks). Origin = foot."""
    e = empty("glamp", loc, parent); e.scale = (s,) * 3; B = mat("lampb", (0.1, 0.42, 0.5), 0.3); G = mat("brass", (0.95, 0.65, 0.2), 0.3, metal=0.8); cyl("lf", 0.3, 0.07, (0, 0, 0.035), G, e, seg=28); sphere("lv", (0.25, 0.25, 0.3), (0, 0, 0.36), B, e); cyl("ln", 0.05, 0.3, (0, 0, 0.74), G, e, seg=12)
    sh = cyl("lsd", 0.56, 0.62, (0, 0, 1.14), mat("shade", (1.0, 0.62, 0.22), 0.9, emit=glow, emit_col=(1.0, 0.56, 0.16)), e, r2=0.32, seg=32); T = mat("shadet", (0.85, 0.16, 0.12), 0.8, emit=0.35); cyl("ls1", 0.572, 0.06, (0, 0, 0.85), T, e, r2=0.55, seg=32); cyl("ls2", 0.336, 0.05, (0, 0, 1.44), T, e, seg=32)
    l = bpy.data.lights.new("gl", "POINT"); l.energy = energy; l.color = (1.0, 0.62, 0.28); l.shadow_soft_size = 0.4 * s; o = bpy.data.objects.new("gl", l); link(o, e); o.location = (0, 0, 1.1); e["light"] = o.name
    for q in e.children:
        if q.type == "MESH": q.visible_shadow = q.name.startswith("lv") and False
    if cord:
        K = mat("cord", (0.05, 0.04, 0.05), 0.6); cu = bpy.data.curves.new("cord", "CURVE"); cu.dimensions = "3D"; cu.bevel_depth = 0.022; sp = cu.splines.new("BEZIER"); P_ = [(0.2, 0.1, 0.05), (0.62, 0.25, -0.12), (0.5, 0.3, -0.62), (0.68, 0.25, -0.95)]; sp.bezier_points.add(3)
        for q, p in zip(sp.bezier_points, P_): q.co = p; q.handle_left_type = q.handle_right_type = "AUTO"
        k = bpy.data.objects.new("cord", cu); cu.materials.append(K); link(k, e); pl = empty("plug", P_[-1], e); box("plb", (0.13, 0.1, 0.17), (0, 0, -0.06), K, pl, bevel=0.02); [box("plp", (0.025, 0.02, 0.12), (0.035 * x, 0, -0.19), G, pl) for x in (1, -1)]; e["plug"] = pl.name; e["cord"] = k.name
    return e


SOFA = (0.04, 0.42, 0.36)


def half_couch(sg=1, loc=(0, 0, 0), parent=None, s=1.0, torn=True):
    """sg=1: the half with the arm on the right (x>0). Cut side at x=0, sits on z=0, faces -y."""
    e = empty("half", loc, parent); e.scale = (s,) * 3; C = mat("sofa", SOFA, 0.9); D = mat("sofad", tuple(v * 0.62 for v in SOFA), 0.9); F = mat("stuff", (0.98, 0.95, 0.88), 0.95); x = 0.66 * sg
    box("sb", (1.32, 1.15, 0.42), (x, 0, 0.42), D, e, bevel=0.08); box("ss", (1.22, 1.0, 0.3), (x * 0.95, -0.08, 0.74), C, e, bevel=0.12, seg=4); box("sbk", (1.32, 0.36, 1.05), (x, 0.44, 1.12), C, e, bevel=0.14, seg=4); box("sa", (0.36, 1.18, 0.75), (1.34 * sg, -0.02, 0.86), C, e, bevel=0.14, seg=4); box("spt", (0.34, 0.03, 0.3), (0.85 * sg, -0.59, 0.4), mat("spt", (0.92, 0.6, 0.12), 0.9), e, bevel=0.01).rotation_euler = (0, 0.15, 0)
    for y in (-0.4, 0.42): cyl("sf", 0.07, 0.24, (1.15 * sg, y, 0.11), WOOD, e, seg=10); cyl("sf", 0.07, 0.24, (0.2 * sg, y, 0.11), WOOD, e, seg=10)
    if torn:
        r = random.Random(5 + sg)
        for i in range(17): q = r.uniform(0.1, 0.18); a = i / 17; y, z = ((-0.5 + 0.9 * (i / 9), r.uniform(0.32, 0.8)) if i < 9 else (r.uniform(0.32, 0.55), 0.7 + 0.85 * ((i - 9) / 7))); sphere("stf", (q * 0.8, q, q), (0.02 * sg, y, z), F, e, seg=10)
    return e


def couch(loc=(0, 0, 0), rz=0.0, taped=True):
    """Both halves put back together with tape."""
    e = empty("couch", loc); e.rotation_euler = (0, 0, rz); half_couch(1, (0.03, 0, 0), e); h = half_couch(-1, (-0.03, 0.03, 0), e)
    if taped:
        T = mat("tape", (0.72, 0.74, 0.78), 0.35)
        for z, y in ((0.4, -0.6), (1.32, 0.25), (1.05, 0.25)): box("tp", (0.7, 0.03, 0.14), (0, y, z), T, e, bevel=0.005).rotation_euler = (0, 0.12 * (1 if z != 1.05 else -2), 0)
        box("tp2", (0.62, 0.5, 0.02), (0, -0.2, 0.895), T, e, bevel=0.005)
    return e


def cave_door(parent=None, loc=(0, 0, 0), w=2.9, h=4.7, lit=True, bits=True):
    """The goblin's front door: planks with a round top, a small round window, iron bands, two hinges. Origin = hinge side at the floor; the door extends to +x, faces -y."""
    e = empty("cdoor", loc, parent); n = 8; pw = w / n
    for i in range(n):
        x = (i + 0.5) * pw; u = (x - w / 2) / (w / 2); top = h - w * 0.42 * (1 - math.sqrt(max(0.0, 1 - (abs(u) * 0.97) ** 2))); box("pl", (pw * 0.97, 0.2, top), (x, 0, top / 2), PLANK if i % 2 else PLANK2, e, bevel=0.035)
    for z in (h * 0.2, h * 0.62): box("bd", (w * 0.9, 0.26, 0.2), (w * 0.45, 0, z), IRON, e, bevel=0.03); cyl("hg", 0.11, 0.42, (-0.03, 0, z), IRON, e, seg=14); [sphere("nl", (0.055, 0.04, 0.055), (w * k, -0.14, z), GOLD, e, seg=10) for k in (0.12, 0.35, 0.58, 0.8)]
    if bits:  # bits of rock still on the hinges
        for z in (h * 0.2, h * 0.62): o = sphere("rb", (0.2, 0.16, 0.2), (-0.2, 0.02, z + 0.05), ROCK, e, seg=7)
    wz = h * 0.8; cyl("wn", 0.42, 0.28, (w / 2, 0, wz), IRON, e, rot=(math.pi / 2, 0, 0), seg=28); cyl("wg", 0.32, 0.32, (w / 2, 0, wz), mat("wgl" + str(lit), (1.0, 0.7, 0.3) if lit else (0.05, 0.07, 0.14), 0.4, emit=2.2 if lit else 0.0), e, rot=(math.pi / 2, 0, 0), seg=28)
    for a in (0, math.pi / 2): box("wc", (0.62, 0.36, 0.05), (w / 2, 0, wz), IRON, e).rotation_euler = (0, a, 0)
    ring("kn", 0.19, (w * 0.87, -0.2, h * 0.42), IRON, e, 0.04); cyl("knb", 0.09, 0.14, (w * 0.87, -0.14, h * 0.42 + 0.19), IRON, e, rot=(math.pi / 2, 0, 0), seg=14); return e


def club(parent=None, loc=(0, 0, 0), s=1.0):
    """Goblin club, plain wood. Origin = grip, the thick end up (+z)."""
    e = empty("club", loc, parent); e.scale = (s,) * 3; W = mat("clubw", (0.62, 0.34, 0.14), 0.6); D = mat("clubd", (0.4, 0.2, 0.08), 0.7); cyl("c1", 0.11, 1.9, (0, 0, 0.6), W, e, r2=0.3, seg=20); sphere("c2", (0.3, 0.3, 0.22), (0, 0, 1.55), W, e); sphere("c3", (0.15, 0.15, 0.1), (0, 0, -0.36), W, e, seg=16); r = random.Random(4)
    for i in range(13): a, z = i * 2.4, 0.55 + 0.075 * i; q = 0.12 + 0.19 * (z + 0.35) / 1.9; sphere("ckn", (0.07, 0.07, 0.07), (q * math.cos(a), q * math.sin(a), z), D, e, seg=10)
    for z in (-0.18, -0.08, 0.02, 0.12): cyl("cwr", 0.135, 0.07, (0, 0, z), mat("gband", (0.92, 0.08, 0.1), 0.5), e, seg=18)
    return e


def doorbell(loc=(0, 0, 0), s=1.0, parent=None, tag=True):
    """Cheap white doorbell, price tag still on. up(press, swing, lit). Faces -y."""
    e = empty("bell", loc, parent); e.scale = (s,) * 3; W = mat("bellw", (0.97, 0.97, 0.95), 0.35); box("bb", (0.52, 0.14, 0.86), (0, 0, 0), W, e, bevel=0.06, seg=4); box("bb2", (0.6, 0.06, 0.94), (0, 0.06, 0), mat("bellg", (0.72, 0.74, 0.78), 0.4), e, bevel=0.03); ring("brg", 0.165, (0, -0.075, -0.13), mat("bellr", (1.0, 0.6, 0.12), 0.4, emit=2.5), e, 0.022)
    b = cyl("bbt", 0.14, 0.1, (0, -0.09, -0.13), mat("bellb", (0.93, 0.95, 1.0), 0.3), e, rot=(math.pi / 2, 0, 0), seg=30); I = mat("belli", (0.95, 0.55, 0.1), 0.4, emit=0.5); ic = empty("ic", (0, -0.078, 0.24), e); sphere("i1", (0.08, 0.02, 0.09), (0, 0, 0.02), I, ic, seg=18); box("i2", (0.2, 0.03, 0.028), (0, 0, -0.055), I, ic, bevel=0.01); sphere("i3", (0.025, 0.02, 0.025), (0, 0, -0.09), I, ic, seg=10)
    T = empty("tag", (0.3, -0.2, 0.4), e); cyl("tsn", 0.03, 0.16, (0.3, -0.13, 0.4), mat("bellg", (0.72, 0.74, 0.78), 0.4), e, rot=(math.pi / 2, 0, 0), seg=10)
    if tag:
        cyl("ts", 0.008, 0.3, (0, 0, -0.15), PAPER, T, seg=6); q = empty("tq", (0, 0, -0.28), T); box("tp", (0.46, 0.02, 0.56), (0, 0, -0.27), mat("tagy", (1.0, 0.86, 0.12), 0.6, emit=0.1), q, bevel=0.03); cyl("th", 0.035, 0.03, (0, 0, -0.05), WHITE, q, rot=(math.pi / 2, 0, 0), seg=14)
        text_obj("tt", "$3", 0.36, (0, -0.022, -0.32), mat("tagr", (0.85, 0.04, 0.05), 0.6), extrude=0.006, parent=q); box("tl", (0.32, 0.01, 0.03), (0, -0.016, -0.49), mat("tagr", (0.85, 0.04, 0.05), 0.6), q); e["tag"] = q.name

    def up(press=0.0, swing=0.0, turn=0.0): b.location.y = -0.09 + 0.05 * press; T.rotation_euler = (0, swing, turn)
    return e, up


def draw_bike(d, im):
    """The boy's own crayon drawing: his bike, one seat."""
    W = im.size[0] / 600; r = random.Random(8); d.rectangle((0, 0, *im.size), fill=(255, 251, 235))
    def L(p, c, w=13):
        for k in range(3): d.line([(x * W + r.uniform(-2.5, 2.5), y * W + r.uniform(-2.5, 2.5)) for x, y in p], fill=c, width=int(w * W), joint="curve")
    def O(x, y, q, c, w=13): L([(x + q * math.cos(a / 24 * math.tau) * r.uniform(0.97, 1.03), y + q * math.sin(a / 24 * math.tau) * r.uniform(0.97, 1.03)) for a in range(25)], c, w)
    K, R, B, Y, G = (40, 40, 60), (225, 40, 45), (40, 105, 225), (250, 180, 20), (60, 170, 80); O(165, 420, 88, K); O(435, 420, 88, K)
    for q in range(6): a = q * math.pi / 6; L([(165 - 80 * math.cos(a), 420 - 80 * math.sin(a)), (165 + 80 * math.cos(a), 420 + 80 * math.sin(a))], (150, 150, 165), 4); L([(435 - 80 * math.cos(a), 420 - 80 * math.sin(a)), (435 + 80 * math.cos(a), 420 + 80 * math.sin(a))], (150, 150, 165), 4)
    L([(165, 420), (235, 290), (395, 290), (290, 425), (165, 420)], R, 17); L([(235, 290), (290, 425)], R, 17); L([(435, 420), (385, 240)], R, 17); L([(345, 236), (425, 225)], K, 16); L([(190, 268), (278, 268)], K, 24)
    L([(232, 262), (245, 165)], B, 22); O(248, 112, 42, K, 9); L([(245, 185), (385, 232)], B, 15); L([(232, 262), (300, 330), (292, 420)], B, 15); d.ellipse((230 * W, 100 * W, 240 * W, 110 * W), fill=K); d.ellipse((256 * W, 100 * W, 266 * W, 110 * W), fill=K); d.arc((232 * W, 105 * W, 264 * W, 135 * W), 10, 170, fill=K, width=int(6 * W))
    O(515, 85, 42, Y, 16); [L([(515 + 58 * math.cos(q), 85 + 58 * math.sin(q)), (515 + 82 * math.cos(q), 85 + 82 * math.sin(q))], Y, 9) for q in [k * math.tau / 8 for k in range(8)]]; L([(20, 520), (580, 516)], G, 16)
    try: f = ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf", int(58 * W)); d.text((28 * W, 22 * W), "BIKE", font=f, fill=B)
    except OSError: pass


def money_jar(loc=(0, 0, 0), s=1.0, fill=0.75, parent=None):
    """Big glass jar full of coins with the drawing on it. Returns (empty, list of the coins). Faces -y."""
    e = empty("jar", loc, parent); e.scale = (s,) * 3; GL = ghost("jarg", (0.75, 0.9, 1.0), 0.16, 0.15); cyl("jg", 0.62, 1.35, (0, 0, 0.7), GL, e, seg=40); cyl("jr", 0.5, 0.12, (0, 0, 1.43), GL, e, seg=36); ring("jri", 0.5, (0, 0, 1.5), mat("jarrim", (0.8, 0.92, 1.0), 0.15), e, 0.03, rot=(math.pi / 2, 0, 0)); r = random.Random(3); cs = []; n = int(95 * fill)
    for i in range(n):
        a = i * 2.399; q = 0.5 * math.sqrt(((i * 7) % 13 + 0.5) / 13); cs.append(coin(e, (q * math.cos(a), q * math.sin(a), 0.07 + 1.1 * i / 95), 0.115, (r.uniform(-0.5, 0.5), r.uniform(-0.5, 0.5), r.uniform(0, 6))))
    p = box("jp", (0.74, 0.015, 0.74), (-0.08, -0.635, 0.8), PAPER, e); plane("jpp", 0.7, 0.7, (-0.08, -0.645, 0.8), img_mat("bikep", tex("bike", 900, draw_bike)), parent=e)
    for x in (-0.41, 0.25): box("jt", (0.22, 0.01, 0.09), (x, -0.652, 1.14), mat("tapeb", (0.45, 0.8, 0.95), 0.5), e).rotation_euler = (0, 0.6 * (1 if x > 0 else -1), 0)
    return e, cs


def tandem(loc=(0, 0, 0), rz=0.0, s=1.0):
    """A bicycle for two very different people. Rides towards -x; front seat small, back seat enormous. Returns (empty, wheels, seat positions, pedals)."""
    e = empty("tandem", loc); e.scale = (s,) * 3; e.rotation_euler = (0, 0, rz); R = mat("bker", (0.92, 0.07, 0.08), 0.25); K = mat("bkek", (0.03, 0.03, 0.035), 0.6); C = mat("bkec", (0.85, 0.87, 0.9), 0.2, metal=0.8); wh = []
    def bar(a, b, r=0.065, m=R): a, b = V3(a), V3(b); d = b - a; o = cyl("br", r, d.length, (a + b) / 2, m, e, seg=12); o.rotation_euler = d.to_track_quat("Z", "Y").to_euler(); return o
    for x, q, w in ((-2.1, 0.68, 0.085), (2.15, 0.95, 0.16)):
        h = empty("wh", (x, 0, q), e); wh.append((h, q)); ring("ty", q - w, (0, 0, 0), K, h, w); ring("rm", q - 2 * w, (0, 0, 0), C, h, 0.025)
        for i in range(8): o = cyl("sp", 0.012, 2 * (q - 1.8 * w), (0, 0, 0), C, h, seg=5); o.rotation_euler = (0, i * math.pi / 8, 0)
        cyl("hub", 0.09, 0.24, (0, 0, 0), C, h, rot=(math.pi / 2, 0, 0), seg=14)
    A, B1, B2, C1, C2 = (-2.1, 0, 0.68), (-0.55, 0, 0.6), (0.95, 0, 0.62), (-0.85, 0, 1.45), (1.1, 0, 1.7); H = (-1.72, 0, 1.75); bar(A, H); bar(H, C1); bar(C1, B1); bar(H, B1); bar(B1, B2); bar(C1, C2, 0.08); bar(B2, C2, 0.08); bar(B2, (2.15, 0, 0.95), 0.08); bar(C2, (2.15, 0, 0.95), 0.08); bar(H, (-1.62, 0, 2.05), 0.05, C); bar((-1.62, -0.45, 2.1), (-1.62, 0.45, 2.1), 0.05, K); bar(C1, (-0.9, 0, 1.62), 0.05, C); bar(C2, (1.16, 0, 1.92), 0.07, C); bar((-0.35, 0, 1.55), (-0.28, 0, 2.45), 0.05, C); bar((-0.28, -0.8, 2.45), (-0.28, 0.8, 2.45), 0.055, K)
    sphere("s1", (0.33, 0.2, 0.09), (-0.88, 0, 1.68), K, e, seg=18); sphere("s2", (0.68, 0.6, 0.16), (1.2, 0, 2.02), K, e, seg=22); [cyl("spr", 0.09, 0.2, (1.35, y, 1.85), C, e, seg=12) for y in (-0.3, 0.3)]; ped = []
    for x, z in ((-0.55, 0.6), (0.95, 0.62)):
        q = empty("crk", (x, 0, z), e); cyl("crw", 0.2, 0.05, (0, -0.1, 0), C, q, rot=(math.pi / 2, 0, 0), seg=22); ped.append(q)
        for y, k in ((-0.2, 1), (0.2, -1)): box("cra", (0.05, 0.04, 0.34), (0, y, 0.17 * k), C, q); box("crp", (0.24, 0.24, 0.06), (0, y * 1.7, 0.34 * k), K, q, bevel=0.015)
    b = empty("bsk", (-2.25, 0, 1.6), e); M = mat("bskm", (0.78, 0.55, 0.25), 0.85)
    for z in (0.0, 0.14, 0.28, 0.42): box("bk1", (0.8, 0.045, 0.05), (0, -0.36, z), M, b); box("bk1", (0.8, 0.045, 0.05), (0, 0.36, z), M, b); box("bk2", (0.045, 0.72, 0.05), (-0.4, 0, z), M, b); box("bk2", (0.045, 0.72, 0.05), (0.4, 0, z), M, b)
    for x in (-0.4, -0.13, 0.13, 0.4): [box("bk3", (0.05, 0.05, 0.46), (x, y, 0.21), M, b) for y in (-0.36, 0.36)]
    box("bk4", (0.8, 0.72, 0.04), (0, 0, -0.02), M, b); sphere("hl", (0.14, 0.14, 0.14), (-2.05, 0, 1.36), mat("hlb", (1.0, 0.92, 0.65), 0.3, emit=9.0), e, seg=16); e["bsk"] = b.name; return e, wh, ped


# ---------------- rock, cave, mountain ----------------
def rock_mat(name="rock", c1=(0.2, 0.19, 0.25), c2=(0.34, 0.32, 0.4)):
    if name in bpy.data.materials: return bpy.data.materials[name]
    m = mat(name, c1, 0.95); nt = m.node_tree; N, L = nt.nodes, nt.links; b = next(n for n in N if n.type == "BSDF_PRINCIPLED"); tc = N.new("ShaderNodeTexCoord"); v = N.new("ShaderNodeTexNoise"); v.inputs["Scale"].default_value = 1.4; v.inputs["Detail"].default_value = 2; L.new(tc.outputs["Object"], v.inputs["Vector"])
    r = N.new("ShaderNodeValToRGB"); r.color_ramp.elements[0].position = 0.38; r.color_ramp.elements[0].color = (*c1, 1); r.color_ramp.elements[1].position = 0.64; r.color_ramp.elements[1].color = (*c2, 1); L.new(v.outputs["Fac"] if "Fac" in v.outputs else v.outputs[0], r.inputs[0]); L.new(r.outputs[0], b.inputs["Base Color"]); return m


ROCK = rock_mat(); MOSS = mat("moss", (0.1, 0.24, 0.12), 0.95); GRASS = mat("grassn", (0.07, 0.2, 0.1), 0.95)


def rock(size, loc, seed=0, m=None, sub=3, k=0.22, parent=None, flat=True):
    """Low-poly boulder."""
    me = bpy.data.meshes.new("rock"); bm = bmesh.new(); bmesh.ops.create_icosphere(bm, subdivisions=sub, radius=1.0); o = V3((seed * 3.7, seed * 1.3, seed * 2.1))
    for v in bm.verts: q = 1 + k * noise.noise(v.co * 1.6 + o) + 0.5 * k * noise.noise(v.co * 3.7 + o); v.co = V3((v.co.x * size[0], v.co.y * size[1], v.co.z * size[2])) * q
    bm.to_mesh(me); bm.free(); [setattr(p, "use_smooth", not flat) for p in me.polygons]; me.materials.append(m or ROCK); ob = bpy.data.objects.new("rock", me); ob.location = loc; return link(ob, parent)


def arch_wall(w=2.9, h=4.7, y=0.0, W=26, H=17, m=None, thick=0.9, seed=3, bump=0.5, rim=True):
    """Cliff with a round-topped hole (centre x=0, floor z=0). One displaced sheet plus a rim of stones."""
    me = bpy.data.meshes.new("cliff"); vs, fs = [], []; nx, nz = 60, 40; inside = lambda x, z: z < h - w * 0.42 * (1 - math.sqrt(max(0.0, 1 - min(1, abs(x) / (w / 2)) ** 2))) and abs(x) < w / 2; ids = {}
    for j in range(nz + 1):
        for i in range(nx + 1):
            x, z = -W / 2 + W * i / nx, -0.4 + H * j / nz; d = min(1.0, max(0.0, math.hypot(max(0, abs(x) - w / 2), max(0, z - h)) / 1.6)); q = noise.noise(V3((x * 0.42, z * 0.42, seed))) * 1.6 + noise.noise(V3((x * 1.1, z * 1.1, seed + 9))) * 0.55; ids[i, j] = len(vs); vs.append((x + 0.12 * noise.noise(V3((x * 3, z * 3, 1))), y - bump * q * d + 0.05 * z, z))
    for j in range(nz):
        for i in range(nx):
            cx, cz = -W / 2 + W * (i + 0.5) / nx, -0.4 + H * (j + 0.5) / nz
            if not inside(cx, cz): a, b, c, d = ids[i, j], ids[i + 1, j], ids[i + 1, j + 1], ids[i, j + 1]; fs += [(a, b, c), (a, c, d)]
    me.from_pydata(vs, [], fs); me.materials.append(m or ROCK); o = bpy.data.objects.new("cliff", me); link(o); r = random.Random(seed); pts = [(sx * (w / 2 + 0.16), z) for sx in (1, -1) for z in (0.2, 0.95, 1.7, 2.4, 3.05)] + [((w / 2 + 0.18) * math.cos(a), h - w * 0.42 + 0.06 + (w * 0.42 + 0.14) * math.sin(a)) for a in [math.pi * k / 8 for k in range(9)]]
    for i, (x, z) in enumerate(pts if rim else []): rock((r.uniform(0.34, 0.46), thick * 0.62, r.uniform(0.36, 0.48)), (x, y + 0.02, z), i + 1, m, sub=2, k=0.18)
    return o


def cave_room(hole=True, w=2.9, h=4.7, R=(6.4, 6.4, 7.6), m=None, floor=(0.24, 0.2, 0.24)):
    """Inside of the cave: rough dome round (0,0,0). The entrance is on the +y side at y=R[1]*0.93."""
    me = bpy.data.meshes.new("dome"); bm = bmesh.new(); bmesh.ops.create_icosphere(bm, subdivisions=5, radius=1.0)
    for v in bm.verts: q = 1 + 0.12 * noise.noise(v.co * 2.3 + V3((4, 1, 2))) + 0.055 * noise.noise(v.co * 6 + V3((1, 8, 2))); v.co = V3((v.co.x * R[0] * q, v.co.y * R[1] * q, v.co.z * R[2] * q))
    kill = [f for f in bm.faces if f.calc_center_median().z < -0.9 or f.calc_center_median().y < -0.3 * R[1] or (hole and f.calc_center_median().y > 0 and abs(f.calc_center_median().x) < w / 2 + 0.05 and f.calc_center_median().z < h - w * 0.42 * (1 - math.sqrt(max(0.0, 1 - min(1, abs(f.calc_center_median().x) / (w / 2)) ** 2))))]
    bmesh.ops.delete(bm, geom=kill, context="FACES"); bmesh.ops.reverse_faces(bm, faces=bm.faces); bm.to_mesh(me); bm.free(); me.materials.append(m or ROCK); o = bpy.data.objects.new("dome", me); link(o); box("cfl", (30, 30, 0.2), (0, 0, -0.1), mat("cfl" + str(floor), floor, 0.95))
    if hole:
        r = random.Random(2); y = R[1] * 0.94; pts = [(sx * (w / 2 + 0.2), z) for sx in (1, -1) for z in (0.2, 0.95, 1.7, 2.4, 3.05)] + [((w / 2 + 0.2) * math.cos(a), h - w * 0.42 + 0.06 + (w * 0.42 + 0.16) * math.sin(a)) for a in [math.pi * k / 8 for k in range(9)]]
        for i, (x, z) in enumerate(pts): rock((r.uniform(0.36, 0.5), 0.6, r.uniform(0.38, 0.5)), (x, y, z), i + 1, m, sub=2, k=0.18)
    return o


def hinges(x=-1.45, y=-0.3, h=4.7, s=1.0):
    """What is left of a door."""
    out = []
    for i, z in enumerate((h * 0.2, h * 0.62)):
        e = empty("hng", (x, y, z)); e.scale = (s,) * 3; e.rotation_euler = (0, 0.35 if i else -0.06, 0.1); box("h1", (0.75, 0.07, 0.22), (0.32, 0, 0), IRON, e, bevel=0.02); cyl("h2", 0.1, 0.42, (-0.06, 0, 0), IRON, e, seg=14); [sphere("h3", (0.045, 0.03, 0.045), (0.2 + 0.2 * k, -0.05, 0), GOLD, e, seg=8) for k in range(3)]; out.append(e)
    return out


def moon_sky(moon=(3, 40, 17), r=3.2, amb=1.0, col=(0.038, 0.065, 0.19), n=90, glow=2.2, halo=True, stars_z=(2, 40)):
    BG.inputs[0].default_value = (*col, 1); BG.inputs[1].default_value = amb
    if n: stars(n, y=(44, 60), x=34, z=stars_z, seed=8, s=1.1)
    if moon:
        disc(r, moon, (1.0, 0.94, 0.76), glow)
        if halo: [disc(r * q, (moon[0], moon[1] + 0.5 + 0.3 * i, moon[2]), c, 0.8) for i, (q, c) in enumerate(((1.28, (0.09, 0.12, 0.27)), (1.7, (0.055, 0.08, 0.2))))]


def ridge(z0, amp, y, col, seed=1, x=(-34, 34), n=60, peak=None):
    """Mountain silhouette; peak=(x, height, width) adds one big summit."""
    vs, fs = [], []
    for i in range(n + 1):
        u = x[0] + (x[1] - x[0]) * i / n; z = z0 + amp * noise.noise(V3((u * 0.13, seed * 5.1, 0))) + 0.35 * amp * noise.noise(V3((u * 0.42, seed * 2.3, 0)))
        if peak: z += peak[1] * math.exp(-((u - peak[0]) / peak[2]) ** 2)
        vs += [(u, y, -4), (u, y, z)]
    for i in range(n): fs.append((2 * i, 2 * i + 2, 2 * i + 3, 2 * i + 1))
    me = bpy.data.meshes.new("ridge"); me.from_pydata(vs, [], fs); me.materials.append(mat("ridge" + str(col), col, 1.0, emit=1.0)); o = bpy.data.objects.new("ridge", me); return link(o)


def tuft_grass(n=60, x=(-6, 6), y=(-3, 6), seed=4, h=(0.12, 0.34), m=None):
    r = random.Random(seed)
    for i in range(n):
        p = (r.uniform(*x), r.uniform(*y), 0)
        for k in range(3): o = cyl("gs", 0.035, r.uniform(*h), (p[0] + 0.06 * (k - 1), p[1], p[2] + 0.1), m or GRASS, r2=0.004, seg=5); o.rotation_euler = (r.uniform(-0.3, 0.3), 0.4 * (k - 1), 0)


# ---------------- the house ----------------
DW, DH = 2.0, 3.45  # front door opening
WALLIN = (0.2, 0.31, 0.6)


def front_door(e=None, handle=True):
    """Red front door; origin = hinge (left edge) at the floor, extends to +x."""
    e = e or empty("fdoor"); box("fd", (DW, 0.12, DH), (DW / 2, 0, DH / 2), REDW, e, bevel=0.02)
    for z, h in ((0.95, 1.2), (2.45, 1.3)):
        for y in (-0.065, 0.065): box("fp", (DW * 0.68, 0.02, h), (DW / 2, y, z), mat("reddoor2", (0.6, 0.04, 0.04), 0.45), e, bevel=0.01)
    if handle:
        for y in (-0.12, 0.12): sphere("fk", (0.09, 0.09, 0.09), (DW * 0.9, y, 1.55), GOLD, e, seg=16)
    return e


def hall(out="clear", warm=190, cool=260, cave_lit=True, y=0.0, door=1.75, floor_col=(0.5, 0.26, 0.11), amb=0.9, mountain=True):
    """Inside the boy's house looking at the open front door (in the wall y=0, centre x=0): night and mountain outside. Returns (door empty, lights). door = how far it is open (radians, inwards to the right)."""
    BG.inputs[0].default_value = (0.03, 0.05, 0.14, 1); BG.inputs[1].default_value = amb; W = mat("hwall", WALLIN, 0.95); F = mat("hframe", (0.95, 0.9, 0.8), 0.6); box("floor", (14, 9, 0.2), (0, y - 4.4, -0.1), mat("hfloor", floor_col, 0.4))
    for i in range(12): box("fl", (0.02, 9, 0.01), (-4.4 + 0.8 * i, y - 4.4, 0.002), mat("hfl2", tuple(v * 0.6 for v in floor_col), 0.6))
    for x in (1, -1): box("hw", (5, 0.24, 9), (x * (DW / 2 + 2.5), y + 0.12, 4.5), W); box("hf", (0.2, 0.36, DH + 0.2), (x * (DW / 2 + 0.1), y + 0.1, DH / 2 + 0.05), F, bevel=0.02); box("bb", (5, 0.06, 0.24), (x * (DW / 2 + 2.7), y - 0.02, 0.12), F, bevel=0.01)
    box("ht", (DW + 0.02, 0.24, 6), (0, y + 0.12, DH + 3), W); box("hft", (DW + 0.4, 0.36, 0.2), (0, y + 0.1, DH + 0.1), F, bevel=0.02); box("mat", (1.7, 0.9, 0.04), (0, y - 0.65, 0.02), mat("dmat", (0.35, 0.5, 0.25), 0.95), bevel=0.015); d = empty("fdoor", (DW / 2, y - 0.02, 0)); q = empty("fdq", (0, 0, 0), d); q.scale = (-1, 1, 1); front_door(q); d.rotation_euler = (0, 0, door)
    box("grd", (60, 40, 0.2), (0, y + 20.3, -0.25), mat("ngrass", (0.05, 0.11, 0.09), 0.95)); box("step", (3.0, 1.4, 0.16), (0, y + 0.95, -0.08), mat("stepm", (0.4, 0.4, 0.45), 0.9), bevel=0.03)
    if mountain:
        ridge(5.5, 3.5, 30, (0.012, 0.02, 0.05), 2, peak=(-4.0, 7.5, 7.0)); ridge(2.2, 1.6, 22, (0.006, 0.01, 0.025), 5)
        if cave_lit: sphere("cvl", (0.32, 0.05, 0.4), (-2.6, 29.6, 8.4), mat("cvl", (1.0, 0.7, 0.3), 1, emit=6.0), seg=10)
        stars(40, y=(44, 58), x=18, z=(9, 34), seed=8, s=1.0)
    L = [lamp("AREA", (-0.6, y - 5.2, 5.0), warm, (1.0, 0.8, 0.58), (0, y + 1.0, 1.7), 3.0), lamp("AREA", (2.6, y + 3.2, 6.2), cool, (0.5, 0.65, 1.0), (0, y + 0.6, 2.4), 2.0), lamp("AREA", (-3.2, y + 2.6, 5.0), cool * 0.6, (0.6, 0.5, 1.0), (0, y + 0.8, 2.2), 2.0)]; return d, L


def house(loc=(0, 0, 0), open_=True, lit=True):
    """The same house from outside: cream walls, red door in the wall y=0 (centre x=0), window, tiled roof, porch lamp. Everything behind the wall is just light."""
    e = empty("house", loc); W = mat("hsw", (0.9, 0.82, 0.66), 0.9); F = mat("hframe", (0.95, 0.9, 0.8), 0.6); T = mat("rooft", (0.52, 0.16, 0.12), 0.7); box("hl", (2.4, 0.3, 4.6), (-DW / 2 - 1.2, 0, 2.3), W, e); box("hr", (5.2, 0.3, 4.6), (DW / 2 + 2.6, 0, 2.3), W, e); box("hu", (DW + 0.02, 0.3, 4.6 - DH), (0, 0, DH + (4.6 - DH) / 2), W, e)
    for x in (1, -1): box("hf", (0.2, 0.42, DH + 0.2), (x * (DW / 2 + 0.1), 0, DH / 2 + 0.05), F, e, bevel=0.02)
    box("hft", (DW + 0.4, 0.42, 0.2), (0, 0, DH + 0.1), F, e, bevel=0.02); plane("glow", DW + 1.6, DH + 3.0, (0, 2.6, DH / 2 + 1.0), mat("inglow", (1.0, 0.66, 0.34), 1, emit=1.0), parent=e); box("ifl", (DW + 2, 3.0, 0.1), (0, 1.5, -0.04), mat("hfloor", (0.5, 0.26, 0.11), 0.4), e); box("ifw", (0.1, 3, DH + 2), (-DW / 2 - 0.4, 1.5, DH / 2 + 0.8), mat("hwall", WALLIN, 0.95), e); box("ifw", (0.1, 3, DH + 2), (DW / 2 + 0.4, 1.5, DH / 2 + 0.8), mat("hwall", WALLIN, 0.95), e)
    box("wnf", (2.0, 0.4, 1.7), (3.6, -0.02, 2.4), F, e, bevel=0.03); plane("wng", 1.7, 1.4, (3.6, -0.24, 2.4), mat("wing", (1.0, 0.72, 0.36), 1, emit=1.7 if lit else 0.1), parent=e); box("wnx", (0.07, 0.05, 1.4), (3.6, -0.25, 2.4), F, e); box("wnx", (1.7, 0.05, 0.07), (3.6, -0.25, 2.4), F, e)
    for k in range(5): o = box("rf", (8.8, 0.72, 0.14), (1.4, -0.75 + 0.62 * k, 4.62 + 0.36 * k), T, e, bevel=0.04); o.rotation_euler = (0.5, 0, 0)
    for x in [-2.8 + 0.42 * i for i in range(21)]: cyl("rt", 0.13, 3.4, (x, 0.55, 5.45), mat("rooft2", (0.62, 0.22, 0.15), 0.7), e, rot=(math.pi / 2 + 0.52, 0, 0), seg=10)
    box("step", (3.0, 1.4, 0.16), (0, -0.85, 0.02), mat("stepm", (0.4, 0.4, 0.45), 0.9), e, bevel=0.03); box("mat", (1.7, 0.8, 0.04), (0, -0.75, 0.12), mat("dmat", (0.35, 0.5, 0.25), 0.95), e, bevel=0.015); sphere("pl", (0.16, 0.16, 0.2), (-1.5, -0.32, 3.2), mat("plb", (1.0, 0.8, 0.45), 0.4, emit=7.0), e, seg=16); box("pla", (0.12, 0.26, 0.1), (-1.5, -0.18, 3.42), IRON, e)
    d = empty("fdoor", (-DW / 2, -0.02, 0.1), e); front_door(d); d.rotation_euler = (0, 0, 1.9 if open_ else 0.0); return e, d
