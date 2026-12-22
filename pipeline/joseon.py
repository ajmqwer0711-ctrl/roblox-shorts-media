"""Old-Korea kit for folk-tale Shorts: hanbok cast, a tiger, thatched house with paper doors, lantern, big tree, clouds.
A story does `from joseon import *` (re-exports comedy + lib3d). Everything is built from primitives; the tales are public domain."""
from comedy import *  # noqa: F401,F403
import lib3d as L3

KSKIN = mat("kskin", (0.98, 0.7, 0.5), 0.5)
INK = (0.02, 0.015, 0.02)
WHITE = mat("kwhite", (0.97, 0.96, 0.93), 0.7)
PINK = (0.95, 0.32, 0.5)
WOOD = mat("kwood", (0.2, 0.1, 0.05), 0.7)
STRAW = mat("kstraw", (0.78, 0.6, 0.3), 0.95)
ORANGE = mat("torange", (1.0, 0.42, 0.05), 0.6)
STRIPE = mat("tstripe", (0.03, 0.02, 0.02), 0.6)
CREAM = mat("tcream", (1.0, 0.93, 0.8), 0.7)
CLOUD = mat("kcloud", (0.9, 0.93, 1.0), 0.95, emit=0.25)


def reskin(c, m):
    for o in c.root.children_recursive:
        if o.type == "MESH":
            for i, x in enumerate(o.data.materials):
                if x == SKIN:
                    o.data.materials[i] = m


# ---------------- hanbok ----------------
def stride(c, t, speed=1.0, head=(0, 0, 0)):
    """walk() for people in wide skirts: small steps, skirt swings instead of legs poking through."""
    c.walk(t, speed, head)
    if hasattr(c, "skirt"):
        for h in c.hip.values(): h.rotation_euler.x *= 0.42
        c.skirt.rotation_euler = (0.1 * math.sin(t * 9 * speed), 0.05 * math.sin(t * 9 * speed + 1), 0)


def hold_up(c, l, k=1.0, side="L", out=0.05):
    """Lantern in the hand: k=0 hanging at the side, k=1 lifted overhead like a torch. l must be parented to that shoulder."""
    a = lerp(-0.55, -3.0, k); c.sh[side].rotation_euler = (a, 0, out if side == "L" else -out); l.rotation_euler = (-a, 0, 0); l.location = (0, -0.1 * (1 - k), lerp(-1.55, -1.42, k))


def hanbok(c, skirt=None, ribbon=(0.9, 0.06, 0.1), cuffs=None, sleeve=None):
    """Long sleeves, white V collar, chest ribbon, wide skirt."""
    b = c.body; R = mat("rib" + str(ribbon), ribbon, 0.6); top = c.torso.data.materials[0]
    for x in (1, -1):
        box("collar", (0.1, 0.03, 0.56), (0.13 * x, -0.275, 1.76), WHITE, b, bevel=0.01).rotation_euler = (0, 0.5 * x, 0)
    if skirt:
        k = cyl("chima", 0.98, 1.32, (0, 0, 0.68), mat(c.name + "chima", skirt, 0.8), b, r2=0.55, seg=28); k.scale = (1, 0.74, 1); c.skirt = k
        w = cyl("waist", 0.565, 0.1, (0, 0, 1.36), WHITE, b, seg=28); w.scale = (1, 0.62, 1)
    box("rk", (0.17, 0.06, 0.12), (0.03, -0.3, 1.5), R, b, bevel=0.02)
    for x, r, l in ((-0.03, 0.12, 0.55), (0.12, -0.16, 0.44)):
        box("rt", (0.09, 0.03, l), (x, -0.31 - (0.12 if skirt else 0), 1.5 - l / 2), R, b, bevel=0.01).rotation_euler = (0.2 if skirt else 0, r, 0)
    for sd in "LR":
        if cuffs:  # rainbow stripes
            for i, cc in enumerate(cuffs):
                box("band", (0.52, 0.55, 0.125), (0, 0, -0.2 - i * 0.12), mat("cf" + str(cc), cc, 0.7), c.sh[sd], bevel=0.02)
        else:
            box("slv", (0.51, 0.54, 0.5), (0, 0, -0.45), top, c.sh[sd], bevel=0.05); box("cuff", (0.52, 0.55, 0.09), (0, 0, -0.7), WHITE, c.sh[sd], bevel=0.02)


def hair_part(c, m):
    """Centre-parted black hair, long braid with a red ribbon."""
    h = c.head; box("hp0", (1.04, 0.9, 0.24), (0, 0.05, 0.39), m, h, bevel=0.1, seg=4); box("hpb", (1.05, 0.3, 0.8), (0, 0.34, 0.06), m, h, bevel=0.1, seg=4)
    for x in (1, -1):
        box("hpf", (0.56, 0.12, 0.2), (0.27 * x, -0.42, 0.37), m, h, bevel=0.05).rotation_euler = (0, 0.42 * x, 0); box("hps", (0.1, 0.66, 0.6), (0.49 * x, 0.03, 0.14), m, h, bevel=0.04)
    for i in range(6): sphere("braid", (0.17 - 0.008 * i, 0.15, 0.15), (0.03 * (-1) ** i, 0.56 + 0.02 * i, -0.3 - 0.2 * i), m, h, seg=14)
    R = mat("rib(0.9, 0.06, 0.1)", (0.9, 0.06, 0.1), 0.6); box("br1", (0.3, 0.1, 0.12), (0, 0.67, -1.44), R, h, bevel=0.03); box("br2", (0.2, 0.05, 0.42), (0, 0.67, -1.68), R, h, bevel=0.02)


def hair_sprout(c, m):
    h = c.head; box("hs0", (1.05, 0.98, 0.28), (0, 0.02, 0.38), m, h, bevel=0.12, seg=4); box("hsb", (1.05, 0.3, 0.6), (0, 0.35, 0.12), m, h, bevel=0.1, seg=4); box("hsf", (0.92, 0.12, 0.17), (0, -0.44, 0.32), m, h, bevel=0.05)
    cyl("tie", 0.09, 0.1, (0, 0, 0.56), mat("tie", (1.0, 0.75, 0.05), 0.5), h, seg=14)
    for x, r in ((0, 0), (0.13, 0.6), (-0.13, -0.6)): sphere("spr", (0.08, 0.08, 0.2), (x, 0, 0.73), m, h, seg=12).rotation_euler = (0, r, 0)


def hair_bun(c, m):
    h = c.head; box("hb0", (1.04, 0.92, 0.24), (0, 0.04, 0.39), m, h, bevel=0.1, seg=4); box("hbb", (1.05, 0.3, 0.7), (0, 0.34, 0.1), m, h, bevel=0.1, seg=4); sphere("bun", (0.26, 0.2, 0.24), (0, 0.58, -0.2), m, h)
    for x in (1, -1): box("hbf", (0.56, 0.12, 0.2), (0.27 * x, -0.42, 0.37), m, h, bevel=0.05).rotation_euler = (0, 0.42 * x, 0); box("hbs", (0.1, 0.66, 0.5), (0.49 * x, 0.03, 0.18), m, h, bevel=0.04)


def kerchief(head, s=1.0, col=PINK):
    """Mom's pink head scarf. Returns an empty (parented to the head) for show()."""
    e = empty("kerchief", (0, 0, 0), head); P = mat("kerch", col, 0.75); W = mat("kdot", (1, 0.9, 0.93), 0.75)
    box("k0", (1.12 * s, 1.0 * s, 0.32 * s), (0, 0.03, 0.4 * s), P, e, bevel=0.13, seg=4); box("k1", (1.12 * s, 0.34 * s, 0.75 * s), (0, 0.36 * s, 0.05), P, e, bevel=0.12, seg=4)
    for x in (1, -1):
        box("k2", (0.09 * s, 0.6 * s, 0.85 * s), (0.53 * x * s, 0.0, -0.02), P, e, bevel=0.035); box("k4", (0.13 * s, 0.05, 0.3 * s), (0.1 * x * s, -0.47 * s, -0.62 * s), P, e, bevel=0.02).rotation_euler = (0, -0.35 * x, 0)
        for y, z in ((-0.12, 0.12), (0.1, -0.15), (-0.12, -0.3)): sphere("kd", (0.02, 0.055, 0.055), (0.578 * x * s, y * s, z * s), W, e, seg=10)
    for x, z in ((-0.3, 0.43), (0, 0.46), (0.3, 0.43)): sphere("kd", (0.055, 0.02, 0.055), (x * s, -0.475 * s, z * s), W, e, seg=10)
    sphere("kk", (0.12 * s, 0.08 * s, 0.09 * s), (0, -0.46 * s, -0.47 * s), P, e, seg=14); return e


def make_sister():
    c = Char("Dal", (0.5, 0.78, 0.98), (0.9, 0.9, 0.95), 0.86, hair_part, INK, shoes=(0.96, 0.96, 0.96)); hanbok(c, skirt=(0.07, 0.13, 0.6)); reskin(c, KSKIN); return style2(mega(c), (0.32, 0.12, 0.05))


def make_haru():
    c = Char("Haru", (1.0, 0.7, 0.06), (0.93, 0.9, 0.85), 0.66, hair_sprout, INK, shoes=(0.2, 0.45, 0.95))
    hanbok(c, cuffs=((0.92, 0.08, 0.1), (0.1, 0.35, 0.92), (0.08, 0.65, 0.3), (1.0, 0.45, 0.65), (0.95, 0.95, 0.95))); reskin(c, KSKIN); return style2(mega(c), (0.5, 0.24, 0.03), lash=False)


def make_mother(scarf=True):
    c = Char("Mom", (0.97, 0.94, 0.86), (0.9, 0.9, 0.9), 1.0, hair_bun, INK, shoes=(0.96, 0.96, 0.96)); hanbok(c, skirt=PINK, ribbon=(0.45, 0.1, 0.35)); reskin(c, KSKIN); style2(mega(c), (0.25, 0.1, 0.05))
    c.scarf = kerchief(c.head, 1.03); c.scarf.location = (0, 0, 0.04); c.bangs = [o for o in c.head.children if o.name.startswith(("hbf", "hp0", "hb0", "bun"))]

    def wear(on):
        show(c.scarf, on)
        for o in c.bangs: o.hide_render = on
    c.wear = wear; wear(scarf); return c


def villager(i):
    """Neighbours for crowds."""
    C = [((0.85, 0.85, 0.75), None, hair_dad), ((0.55, 0.8, 0.5), (0.6, 0.15, 0.2), hair_bun), ((0.8, 0.7, 0.95), (0.25, 0.3, 0.6), hair_part), ((0.75, 0.6, 0.4), None, hair_messy)][i % 4]
    c = Char("V" + str(i), C[0], (0.75, 0.7, 0.62), (1.0, 0.95, 0.75, 0.6)[i % 4], C[2], INK if i % 3 else (0.7, 0.7, 0.72), shoes=(0.5, 0.35, 0.2)); hanbok(c, skirt=C[1], ribbon=((0.2, 0.3, 0.7), (0.8, 0.1, 0.2))[i % 2]); reskin(c, KSKIN); return style2(mega(c), lash=i % 4 in (1, 2))


def style2(c, iris=(0.3, 0.13, 0.04), lash=True, k=(1.5, 1.28)):
    """Bigger eyes with coloured irises and highlights, happy closed eyes, mouths with teeth and tongue. Adds c.look(x, z)."""
    I = mat("iris" + str(iris), iris, 0.25, emit=0.35); parts = []
    for e in c.eyes:
        e.data.materials[0] = EYEW; e.location.x *= 1.12
        a = sphere("iris", (0.74, 0.6, 0.78), (0, -0.72, -0.04), I, e, seg=18); b = sphere("pupil", (0.44, 0.5, 0.48), (0, -1.02, -0.04), BLACK, e, seg=14)
        h1 = sphere("hl1", (0.22, 0.4, 0.18), (0.24, -1.35, 0.3), WHITE_E, e, seg=10); h2 = sphere("hl2", (0.11, 0.3, 0.09), (-0.22, -1.4, -0.34), WHITE_E, e, seg=8); parts.append((a, b, h1, h2))
        if lash: sphere("lash", (1.1, 0.9, 1.05), (0, 0.2, 0.12), BLACK, e, seg=18)
    arcs = [arc_curve("smileeye", [(x - 0.1, -0.455, 0.0), (x, -0.459, 0.1), (x + 0.1, -0.455, 0.0)], BLACK, c.head, 0.024) for x in (0.21, -0.21)]
    for n in ("grin", "open"):
        o = c.mouths[n]; o.data.materials[0] = RED
        if n == "grin": o.scale = (0.17, 0.025, 0.095); box("gt", (1.34, 0.5, 0.42), (0, -0.75, 0.56), TEETH, o, bevel=0.08)
        sphere("gg", (0.6, 0.5, 0.42), (0, -0.62, -0.58), TONG, o, seg=12)
    bars = [box("lidbar", (0.31, 0.05, 0.045), (x, -0.465, 0.08), BLACK, c.head, bevel=0.015) for x in (0.212, -0.212)]
    ex, fc = c.expr, c.face

    def kids_follow():
        for n in ("grin", "open"):
            for q in c.mouths[n].children: q.hide_render = c.mouths[n].hide_render

    def expr(kind, t):
        ex(kind, t)
        for e in c.eyes: e.scale = (e.scale[0] * k[0], e.scale[1], e.scale[2] * k[1])
        kids_follow()

    def face(kind, t=0.0, look=(0, 0)):
        c.mouths["open"].scale = (0.075, 0.02, 0.1); c.mouths["open"].location = (0, -0.452, -0.23); fc("neutral" if kind == "deadpan" else kind, t, look); shut = kind in ("grin", "joy")
        for b in bars: b.hide_render = kind != "deadpan"
        if kind == "deadpan":
            for e in c.eyes: e.scale = (0.095 * k[0], 0.03, 0.135 * 0.62 * (0.2 if (t * 0.4 + 0.37) % 1.0 < 0.05 else 1)); e.location.z = 0.0
            for b in c.brows: b.location.z = 0.2; b.scale = (1.25, 1, 1.1)
        else:
            for e in c.eyes: e.location.z = 0.04
        for a in arcs: a.hide_render = not shut
        if shut:
            for e in c.eyes: show(e, False)
        for a, b, h1, h2 in parts:
            for o, y, z, x in ((a, -0.72, -0.04, 0), (b, -1.02, -0.04, 0), (h1, -1.35, 0.3, 0.24), (h2, -1.4, -0.34, -0.22)): o.location = (x + 0.36 * look[0], y, z + 0.3 * look[1])
        kids_follow()

    c.expr, c.face, c.kids_follow = expr, face, kids_follow; face("neutral", 0.5); return c


def talk_mouth(c, k, y=-0.458, z=-0.24):
    """Opens the character's mouth by k (0..1) while speaking; call after face()."""
    if k < 0.12: return
    for m in c.mouths.values(): m.hide_render = True
    o = c.mouths["open"]; o.hide_render = False; o.scale = (0.08 + 0.04 * k, 0.022, 0.03 + 0.095 * k); o.location = (0, y, z)
    if hasattr(c, "kids_follow"): c.kids_follow()


# ---------------- tiger ----------------
class Tiger:
    """Big, vain and not very bright. dress(True) puts Mom's scarf and skirt on him."""

    def __init__(self, scale=1.22):
        c = self.c = Char("Tiger", (1.0, 0.42, 0.05), (1.0, 0.42, 0.05), scale, shoes=(1.0, 0.93, 0.8)); reskin(c, ORANGE); h = c.head
        h.scale = (1.3, 1.16, 1.16); h.location = (0, -0.04, 0.55); c.torso.data.materials[0] = ORANGE
        mega(c, ex=0.215, ez=0.13, my=-0.29, s=0.82); self.root = c.root; self.head = h; self.sh = c.sh; self.neck = c.neck
        for e in c.eyes: show(e, False)
        self.ears = []
        for x in (1, -1):
            e = empty("ear", (0.37 * x, 0.05, 0.37), h); sphere("eo", (0.165, 0.09, 0.185), (0, 0, 0.13), ORANGE, e, seg=18); sphere("ei", (0.095, 0.05, 0.11), (0, -0.065, 0.13), CREAM, e, seg=14); sphere("et", (0.1, 0.08, 0.07), (0, 0.02, 0.285), STRIPE, e, seg=12); self.ears.append(e)
            sphere("puff", (0.135, 0.07, 0.1), (0.1 * x, -0.46, -0.1), CREAM, h, seg=16)
            for z, l in ((0.02, 0.17), (-0.12, 0.2), (-0.26, 0.15)):
                box("st", (l, 0.03, 0.05), (0.42 * x, -0.445, z), STRIPE, h, bevel=0.012).rotation_euler = (0, 0.18 * x, 0); box("sts", (0.03, 0.34, 0.055), (0.488 * x, -0.12, z), STRIPE, h, bevel=0.01)
            for q in (-0.05, 0.05): cyl("wh", 0.007, 0.34, (0.3 * x, -0.53, -0.11 + q), WHITE, h, seg=6, rot=(0, math.pi / 2 + 1.6 * q * x, 0))
            f = cyl("fang", 0.035, 0.12, (0.12 * x, -0.49, -0.24), WHITE, h, r2=0.004, seg=10, rot=(math.pi, 0, 0)); f.name = "fang"
        sphere("nose", (0.075, 0.05, 0.05), (0, -0.52, -0.03), mat("tnose", (0.9, 0.3, 0.35), 0.4), h, seg=14)
        for z, l in ((0.4, 0.3), (0.335, 0.2)): box("sf", (l, 0.03, 0.045), (0, -0.44, z), STRIPE, h, bevel=0.01)
        sphere("belly", (0.36, 0.08, 0.43), (0, -0.225, 1.45), CREAM, c.body, seg=28)
        for z in (1.25, 1.55, 1.8):
            for x in (1, -1): box("sb", (0.2, 0.54, 0.075), (0.42 * x, 0, z), STRIPE, c.body, bevel=0.01)
        self.cl = []
        for sd in "LR":
            for z in (-0.22, -0.46, -0.68): box("sa", (0.48, 0.51, 0.075), (0, 0, z), STRIPE, c.sh[sd], bevel=0.015)
            for z in (-0.3, -0.55): box("sl", (0.5, 0.51, 0.075), (0, 0, z), STRIPE, c.hip[sd], bevel=0.015)
            for i in (-1, 0, 1): self.cl.append(cyl("claw", 0.045, 0.24, (0.14 * i, -0.16, -0.98), WHITE, c.sh[sd], r2=0.004, seg=10, rot=(math.pi, 0, 0)))
        self.tl = [sphere("tail", (0.13,) * 3, (0, 0, 0), STRIPE if i % 3 == 2 or i > 12 else ORANGE, c.body, seg=14) for i in range(14)]
        self.pup = [o for o in h.children if o.name.startswith("mp")][:2]; self.shine = [sphere("shine", (0.03, 0.012, 0.032), (0, -0.5, 0.1), WHITE_E, h, seg=8) for _ in "ab"]; self.lash = []
        for x in (1, -1):
            for i, (dx, a) in enumerate(((0.07, 0.45), (0.125, 0.8), (0.165, 1.15))): self.lash.append(box("lsh", (0.028, 0.02, 0.1), ((0.215 + dx) * x, -0.48, 0.13 + 0.19 * math.cos(a)), BLACK, h)); self.lash[-1].rotation_euler = (0, a * x, 0)
        g = c.mouths["grin"]; g.data.materials[0] = RED; self.tong = sphere("tng", (0.62, 0.5, 0.42), (0, -0.62, -0.55), TONG, g, seg=14)
        self.scarf = kerchief(h, 1.0); self.scarf.location = (0, 0, 0.05); k = cyl("tchima", 1.0, 1.25, (0, 0, 0.72), mat("tch", PINK, 0.8), c.body, r2=0.6, seg=28); k.scale = (1, 0.76, 1)
        w = cyl("tw", 0.62, 0.1, (0, 0, 1.36), WHITE, c.body, seg=28); w.scale = (1, 0.64, 1); self.skirt = [k, w]
        self.dress(True); self.claws(0); self.tail(0); self.face("evil", 0)

    def dress(self, on=True, skirt=None):
        show(self.scarf, on)
        for o in self.skirt: o.hide_render = not (on if skirt is None else skirt)

    def claws(self, k):
        for o in self.cl: o.hide_render = k < 0.03; o.scale = (1, 1, max(k, 0.01)); o.location.z = -0.9 - 0.1 * k

    def ear(self, k=1.0, wig=0.0):
        for e, x in zip(self.ears, (1, -1)): e.scale = (max(k, 0.01),) * 3; e.rotation_euler = (0, 0.5 * x + wig * x, 0)

    def tail(self, t, mode="wag", sp=5.0):
        if mode == "scarf":  # wrapped round his own neck
            for i, o in enumerate(self.tl):
                a = math.radians(110 - 27 * i); o.location = (0.7 * math.cos(a), 0.6 * math.sin(a) - 0.02, 1.86 + 0.035 * math.sin(i)) if i < 11 else (-0.5 + 0.03 * i, -0.62, 1.86 - 0.2 * (i - 10)); o.scale = (0.15,) * 3
            return
        p = Vector((0, 0.3, 1.02))
        for i, o in enumerate(self.tl):
            up = min(1.45, 0.05 + 0.13 * i); la = 0.65 * math.sin(t * sp - i * 0.42) * min(1, i / 4); p = p + 0.17 * Vector((math.sin(la), math.cos(up) * math.cos(la), math.sin(up) * math.cos(la))); o.location = p; o.scale = (0.135 - 0.003 * i,) * 3

    def face(self, kind, t, look=(0, 0), k=None, fang=True):
        """kind: evil, stare, deadpan, scream, angry, sweet, sad. k = mouth opening while talking."""
        c = self.c; m = {"sweet": "stare", "sad": "stare"}.get(kind, kind); c.face(m, t, look)
        for e in c.eyes: show(e, False)
        for o in self.lash: o.hide_render = kind != "sweet"
        if kind == "sweet":
            for o in self.pup: o.scale = (0.088, 0.02, 0.105); o.location.x -= 0.006 * math.sin(t * 61)
            for n in c.mouths.values(): n.hide_render = True
            for o in self.head.children:
                if o.name.startswith("me") and k is None: o.hide_render = False
        for a, b in zip(self.shine, self.pup): a.hide_render = kind not in ("sweet", "sad"); a.location = b.location + Vector((0.03, -0.02, 0.04))
        for b, s in zip(c.brows, (1, -1)):
            b.location.z += 0.06; b.location.y = -0.5
            if kind in ("sweet", "sad"): b.rotation_euler = (0, s * 0.42, 0); b.location.z = 0.37; b.scale = (1.0, 2, 1.0)
        if k is not None:
            for n in c.mouths.values(): n.hide_render = True
            for o in self.head.children:
                if o.name.startswith(("me", "ms", "mt")): o.hide_render = True
            o = c.mouths["grin"]; o.hide_render = False; o.location = (0, -0.462, -0.3); o.scale = (0.2 - 0.03 * k, 0.03, 0.025 + 0.12 * k)
        else: c.mouths["grin"].location = (0, -0.452, -0.21)
        self.tong.hide_render = c.mouths["grin"].hide_render

    def pose(self, **k): self.c.pose(**k)
    def place(self, loc, rz=0.0): self.c.place(loc, rz)


def cat(loc=(0, 0, 0), s=0.5):
    """What is left of the tiger. Returns (empty, up(t, look))."""
    e = empty("cat", loc); e.scale = (s,) * 3; sphere("cb", (0.42, 0.5, 0.48), (0, 0.12, 0.46), ORANGE, e); sphere("cbl", (0.27, 0.1, 0.33), (0, -0.32, 0.42), CREAM, e)
    for x in (1, -1): sphere("cp", (0.13, 0.17, 0.1), (0.18 * x, -0.4, 0.1), CREAM, e, seg=14)
    for z in (0.5, 0.68): box("cs", (0.8, 0.9, 0.06), (0, 0.14, z), STRIPE, e, bevel=0.02).scale = (0.98 if z < 0.6 else 0.86, 0.98 if z < 0.6 else 0.86, 1)
    h = empty("ch", (0, -0.12, 1.12), e); hd = box("chd", (0.98, 0.86, 0.8), (0, 0, 0), ORANGE, h, bevel=0.26, seg=6)
    for x in (1, -1):
        cyl("ce", 0.17, 0.3, (0.32 * x, 0.02, 0.46), ORANGE, h, r2=0.01, seg=4, rot=(0, 0.2 * x, math.pi / 4)); sphere("cw", (0.16, 0.03, 0.17), (0.21 * x, -0.42, 0.06), EYEW, h); sphere("cpp", (0.05, 0.02, 0.1), (0.21 * x, -0.455, 0.06), BLACK, h, seg=12)
        box("cl", (0.35, 0.08, 0.15), (0.21 * x, -0.425, 0.185), ORANGE, h, bevel=0.02); sphere("cpf", (0.1, 0.06, 0.07), (0.075 * x, -0.43, -0.13), CREAM, h, seg=12); box("cst", (0.03, 0.3, 0.05), (0.488 * x, -0.1, 0.0), STRIPE, h, bevel=0.01)
        for q in (-0.05, 0.05): cyl("cwh", 0.007, 0.34, (0.32 * x, -0.45, -0.12 + q), WHITE, h, seg=6, rot=(0, math.pi / 2 + 1.6 * q * x, 0))
    sphere("cn", (0.05, 0.04, 0.035), (0, -0.48, -0.07), mat("tnose", (0.9, 0.3, 0.35), 0.4), h, seg=10); box("cm", (0.16, 0.02, 0.025), (0, -0.45, -0.22), STRIPE, h)
    k = kerchief(hd, 0.98); tl = [sphere("ct", (0.085,) * 3, (0, 0, 0), STRIPE if i % 3 == 2 else ORANGE, e, seg=10) for i in range(9)]
    def up(t, hrot=(0, 0, 0)):
        h.rotation_euler = hrot
        for i, o in enumerate(tl): a = 0.35 * i; o.location = (0.3 + 0.17 * i * 0.6, 0.42 + 0.05 * math.sin(a), 0.12 + 0.1 * i + 0.05 * math.sin(t * 3 - i * 0.6))
    up(0); return e, up


# ---------------- props ----------------
def lantern_ko(parent=None, loc=(0, 0, 0), energy=60, s=1.0, col=(1.0, 0.68, 0.32), glow=5.0):
    """Red and blue silk lantern on a short stick. e['light'] is its lamp."""
    e = empty("lant", loc, parent); e.scale = (s,) * 3; cyl("lb", 0.25, 0.4, (0, 0, 0), mat("lglow" + str(col), col, 0.6, emit=glow), e, seg=20)
    cyl("lt", 0.262, 0.13, (0, 0, 0.25), mat("lblue", (0.05, 0.2, 0.95), 0.6, emit=0.5), e, seg=20); cyl("lr", 0.262, 0.13, (0, 0, -0.25), mat("lred", (0.95, 0.04, 0.06), 0.6, emit=0.5), e, seg=20)
    for z in (0.33, -0.33): cyl("lc", 0.2, 0.05, (0, 0, z), WOOD, e, seg=20)
    cyl("tass", 0.05, 0.26, (0, 0, -0.47), mat("lred", (0.95, 0.04, 0.06), 0.6, emit=0.5), e, r2=0.015, seg=10); cyl("stick", 0.025, 0.5, (0, 0, 0.55), WOOD, e, seg=8)
    l = bpy.data.lights.new("ll", "POINT"); l.energy = energy; l.color = col; l.shadow_soft_size = 0.35; o = bpy.data.objects.new("ll", l); link(o, e); o.location = (0, 0, 0); e["light"] = o.name
    for q in e.children:  # the lamp must not be boxed in by its own shade
        if q.type == "MESH": q.visible_shadow = False
    return e


TTEOK = ((0.98, 0.97, 0.93), (1.0, 0.62, 0.72), (0.6, 0.82, 0.45))


def ricecake(i=0, loc=(0, 0, 0), parent=None, s=1.0):
    o = sphere("tteok", (0.19 * s, 0.19 * s, 0.115 * s), loc, mat("tk" + str(i % 3), TTEOK[i % 3], 0.45), parent, seg=16); return o


def basket(loc=(0, 0, 0), parent=None, full=True):
    e = empty("basket", loc, parent); B = mat("bamboo", (0.72, 0.5, 0.22), 0.8); cyl("bk", 0.5, 0.24, (0, 0, 0.12), B, e, r2=0.66, seg=24); cyl("bkr", 0.67, 0.06, (0, 0, 0.25), mat("bamb2", (0.5, 0.32, 0.12), 0.8), e, seg=24); cyl("bki", 0.6, 0.03, (0, 0, 0.275), mat("bamb3", (0.4, 0.26, 0.1), 0.9), e, seg=24)
    c = [ricecake(i, ((0.36 if i < 7 else 0.18) * math.cos(i * math.tau / (7 if i < 7 else 4)), (0.36 if i < 7 else 0.18) * math.sin(i * math.tau / (7 if i < 7 else 4)), 0.36 if i < 7 else 0.5), e) for i in range(11)]
    for o in c: o.hide_render = not full
    e2 = c; return e, e2


def rope(p0, p1, r=0.05, new=True):
    """Rope between two points (thin cylinder with wraps). Returns an object to move."""
    e = empty("rope", p1); L = p0[2] - p1[2]; M = mat("ropeN" if new else "ropeO", (1.0, 0.8, 0.3) if new else (0.42, 0.34, 0.24), 0.8, emit=0.9 if new else 0.0)
    cyl("rp", r, L, (0, 0, L / 2), M, e, seg=10)
    for i in range(int(L / 0.5)): cyl("rw", r * 1.35, 0.07, (0, 0, 0.2 + i * 0.5), mat("ropeW" + str(new), (1.0, 0.93, 0.6) if new else (0.3, 0.24, 0.17), 0.8, emit=0.6 if new else 0), e, seg=10)
    return e


def stars(n=110, y=(38, 60), x=30, z=(-4, 46), seed=5, s=1.0):
    r = random.Random(seed); M = [mat("star" + str(i), c, 1, emit=e) for i, (c, e) in enumerate((((1, 1, 1), 5), ((0.75, 0.85, 1), 3.5), ((1, 0.9, 0.7), 3)))]
    for i in range(n):
        q = r.uniform(0.05, 0.14) * s; sphere("star", (q,) * 3, (r.uniform(-x, x), r.uniform(*y), r.uniform(*z)), M[i % 3], seg=6)


def lamp(kind, loc, energy, col, target=None, size=1.0, rot=(0, 0, 0), angle=0.1):
    l = bpy.data.lights.new("lamp", kind); l.energy = energy; l.color = col
    if kind == "AREA": l.size = size
    elif kind == "SUN": l.angle = angle
    else: l.shadow_soft_size = size
    o = bpy.data.objects.new("lamp", l); link(o); o.location = loc; o.rotation_euler = rot
    if target is not None: look_at(o, target)
    return o


def night(fill=260, amb=1.0, target=(0, 0, 1.6), cam_side=(-3, -9, 7)):
    """Dark but readable: blue ambient, cool fill from the camera side, faint back light."""
    BG.inputs[0].default_value = (0.022, 0.035, 0.11, 1); BG.inputs[1].default_value = amb
    lamp("AREA", cam_side, fill, (0.6, 0.72, 1.0), target, 8); lamp("SUN", (0, 0, 10), 0.5, (0.55, 0.68, 1.0), rot=(0.7, -0.4, 0.6), angle=0.3)


def paper_door(e, w=3.4, h=3.6, glow=1.35, hole=None):
    """Two sliding paper doors in the local xz plane, facing -y. Returns the list of lattice bars."""
    P = mat("paper", (1.0, 0.8, 0.5), 0.9, emit=glow, emit_col=(1.0, 0.66, 0.3)); plane("paper", w, h, (0, 0, h / 2), P, parent=e); bars = []
    for x in (-w / 2, 0, w / 2): bars.append(box("fr", (0.14, 0.12, h), (x, -0.06, h / 2), WOOD, e, bevel=0.02))
    for z in (0.06, h - 0.05): bars.append(box("fr", (w, 0.12, 0.14), (0, -0.06, z), WOOD, e, bevel=0.02))
    for i in range(1, 8):
        if i != 4: bars.append(box("lv", (0.045, 0.05, h), (-w / 2 + i * w / 8, -0.06, h / 2), WOOD, e))
    for i in range(1, 9): bars.append(box("lh", (w, 0.05, 0.045), (0, -0.06, i * h / 9), WOOD, e))
    return bars


def hut(loc=(0, 0, 0), rz=0.0, glow=1.35, roof=True, detail=True):
    """Thatched house: porch, clay walls, glowing paper doors (centre at local y=0, floor at z=0.5)."""
    e = empty("hut", loc); e.rotation_euler = (0, 0, rz); CL = mat("clay", (0.72, 0.55, 0.36), 0.95); ST = mat("kstone", (0.42, 0.42, 0.44), 0.9)
    box("base", (8.6, 4.4, 0.34), (0, 0.9, 0.17), ST, e, bevel=0.05); box("porch", (7.6, 1.5, 0.16), (0, -0.75, 0.42), mat("maru", (0.45, 0.25, 0.12), 0.6), e, bevel=0.02)
    for x in (-2.75, 2.75): box("wall", (2.1, 0.2, 3.7), (x, 0.1, 2.35), CL, e)
    d = empty("door", (0, 0, 0.5), e); paper_door(d, glow=glow)
    for x in (-3.75, -1.8, 1.8, 3.75): cyl("post", 0.13, 3.8, (x, -0.02, 2.4), WOOD, e, seg=12)
    for x in (-3.6, 3.6): cyl("post2", 0.12, 3.8, (x, -1.35, 2.3), WOOD, e, seg=12)
    box("beam", (8.2, 0.24, 0.24), (0, -0.02, 4.25), WOOD, e, bevel=0.03); box("beam2", (8.2, 0.2, 0.2), (0, -1.35, 4.2), WOOD, e, bevel=0.03); box("back", (7.6, 0.2, 3.7), (0, 3.0, 2.35), CL, e)
    for x in (-3.75, 3.75): box("side", (0.2, 3.0, 3.7), (x, 1.5, 2.35), CL, e)
    if roof:
        r = cyl("thatch", 5.9, 1.0, (0, 0.8, 4.75), STRAW, e, r2=5.0, seg=30); r.scale = (1, 0.66, 1); r = cyl("thatch2", 5.0, 1.1, (0, 0.8, 5.75), STRAW, e, r2=2.6, seg=30); r.scale = (1, 0.66, 1); r = sphere("thatch3", (2.9, 1.8, 0.75), (0, 0.8, 6.15), STRAW, e)
        for i in range(5): box("tie", (0.07, 7.4 - abs(i - 2) * 1.2, 0.05), (-2.6 + 1.3 * i, 0.8, 5.3), mat("ropeO", (0.42, 0.34, 0.24), 0.8), e)
    if detail:
        J = mat("onggi", (0.24, 0.1, 0.05), 0.25)
        for x, y, s in ((4.9, -0.9, 1.0), (5.9, -0.4, 1.25), (5.3, 0.3, 0.8)):
            sphere("jar", (0.62 * s, 0.62 * s, 0.75 * s), (x, y, 0.68 * s), J, e); cyl("jl", 0.45 * s, 0.14, (x, y, 1.42 * s), J, e, r2=0.3 * s)
    return e


def ground(col=(0.2, 0.17, 0.13)):
    box("gr", (120, 120, 0.2), (0, 0, -0.1), mat("kground", col, 0.95))


def hills(col=(0.05, 0.09, 0.12), y=26, n=7, seed=3, h=(5, 11)):
    r = random.Random(seed); M = mat("hill" + str(col), col, 1)
    for i in range(n): sphere("hill", (r.uniform(6, 11), 5, r.uniform(*h)), (-24 + 48 * i / (n - 1) + r.uniform(-2, 2), y + r.uniform(0, 8), -1), M, seg=28)


def big_tree(z0=0.0, h=16.0, r=1.15, leaves=True):
    B = mat("kbark", (0.24, 0.14, 0.09), 0.95); cyl("trunk", r, h, (0, 0, z0 + h / 2), B, r2=r * 0.72, seg=20)
    for i in range(7): a = i * 0.9; box("ridge", (0.16, 0.14, h), (r * 0.86 * math.cos(a), r * 0.86 * math.sin(a), z0 + h / 2), mat("kbark2", (0.15, 0.085, 0.055), 0.95), bevel=0.04)
    for i in range(5): a = i * math.tau / 5 + 0.3; sphere("root", (0.8, 0.35, 0.35), (r * 1.15 * math.cos(a), r * 1.15 * math.sin(a), z0), B, seg=14).rotation_euler = (0, 0, a)
    if leaves:
        rr = random.Random(8); L = [mat("leafn" + str(i), c, 0.9) for i, c in enumerate(((0.05, 0.2, 0.1), (0.07, 0.27, 0.12), (0.04, 0.15, 0.09)))]
        for i in range(16): a = rr.uniform(0, math.tau); q = rr.uniform(1.5, 4.2); sphere("leaf", (rr.uniform(1.2, 2.0),) * 3, (q * math.cos(a), q * math.sin(a) + 0.8, z0 + h + rr.uniform(-1.5, 2.0)), L[i % 3], seg=16)


def clouds(z=0.0, x=(-9, 9), y=(-2, 14), n=34, seed=2, m=None, s=1.0):
    r = random.Random(seed); out = []
    for i in range(n): q = r.uniform(0.9, 2.0) * s; out.append(sphere("cld", (q * 1.35, q * 1.1, q * 0.62), (r.uniform(*x), r.uniform(*y), z - q * 0.5 + r.uniform(-0.15, 0.15)), m or CLOUD, seg=18))
    return out


def disc(r, loc, col, emit, parent=None, h=0.12, seg=64, name="disc"):
    return cyl(name, r, h, loc, mat(name + str(col) + str(emit), col, 0.8, emit=emit), parent, seg=seg, rot=(math.pi / 2, 0, 0))


def rays(r0, r1, n, col, emit, loc, w=0.5, parent=None):
    """Flat triangular sun rays around a disc. Returns an empty to spin (rotation_euler.y)."""
    e = empty("rays", loc, parent); M = mat("ray" + str(col) + str(emit), col, 0.9, emit=emit)
    for i in range(n):
        a = math.tau * i / n; q = r1 if i % 2 == 0 else r0 + (r1 - r0) * 0.6; me = bpy.data.meshes.new("ray"); ca, sa = math.cos(a), math.sin(a)
        me.from_pydata([(r0 * ca - w * sa / 2, 0, r0 * sa + w * ca / 2), (r0 * ca + w * sa / 2, 0, r0 * sa - w * ca / 2), (q * ca, 0, q * sa)], [], [(0, 1, 2)]); me.materials.append(M); o = bpy.data.objects.new("ray", me); link(o, e)
    return e
