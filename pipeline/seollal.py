"""Kit for story 017 (if you fall asleep on New Year's Eve, your eyebrows turn white): the girl with the brush, Haru in his dinosaur hood at every age, a warm
living room with a low table and TWO bowls, a snowy town at night and in the morning, the door on the roof.  `from seollal import *` re-exports whisker and below."""
from whisker import *  # noqa: F401,F403
from PIL import Image as PImage

SNOW = mat("snowt", (0.86, 0.91, 1.0), 0.85, emit=0.06); WBROW = mat("wbrow", (1, 1, 1), 0.8, emit=0.75); PAINT = mat("paintw", (1, 1, 1), 0.35, emit=0.5); JANG = (0.83, 0.55, 0.2); PI2 = math.pi / 2; PLUM = (0.5, 0.1, 0.22)
SIZE = {6: 0.5, 7: 0.57, 8: 0.645, 9: 0.71, 11: 0.8, 12: 0.85}


# ---------------- the girl with the brush ----------------
def brush(parent=None, loc=(0, 0, 0), s=1.0, wet=True):
    """Big paint brush. Origin = tip of the hair, handle goes up (+z)."""
    e = empty("brush", loc, parent); e.scale = (s,) * 3; cyl("bh0", 0.012, 0.2, (0, 0, 0.1), PAINT, e, r2=0.1, seg=18); cyl("bh1", 0.1, 0.24, (0, 0, 0.32), PAINT if wet else mat("bhr", (0.35, 0.2, 0.1), 0.9), e, r2=0.115, seg=18)
    cyl("bh2", 0.12, 0.14, (0, 0, 0.5), GOLD, e, r2=0.07, seg=18); cyl("bh3", 0.055, 1.35, (0, 0, 1.24), mat("bhnd", (0.55, 0.05, 0.05), 0.35), e, r2=0.045, seg=14); sphere("bh4", (0.075,) * 3, (0, 0, 1.94), GOLD, e, seg=12); return e


def hair_bob(c, m):
    h = c.head; box("bo0", (1.06, 0.98, 0.24), (0, 0.02, 0.43), m, h, bevel=0.11, seg=4); box("bob", (1.1, 0.34, 1.02), (0, 0.34, -0.03), m, h, bevel=0.12, seg=4); box("bof", (0.98, 0.12, 0.13), (0, -0.43, 0.43), m, h, bevel=0.05)
    for x in (1, -1): box("bos", (0.13, 0.76, 0.98), (0.52 * x, 0.03, -0.05), m, h, bevel=0.05)
    R = mat("bobr", (0.95, 0.05, 0.1), 0.5); box("bor", (1.13, 0.13, 0.12), (0, -0.12, 0.52), R, h, bevel=0.03); [box("bor2", (0.12, 0.14, 0.62), (0.575 * x, -0.12, 0.22), R, h, bevel=0.03) for x in (1, -1)]
    for x in (1, -1): o = box("bow", (0.28, 0.1, 0.2), (0.36 + 0.14 * x, -0.2, 0.64), R, h, bevel=0.05); o.rotation_euler = (0, -0.4 * x, 0)
    sphere("bowk", (0.07, 0.07, 0.07), (0.36, -0.23, 0.63), GOLD, h, seg=10)


def thick(c, k=(1.75, 1.6, 2.3), dz=0.045):
    """Big eyebrows: this is a story about eyebrows. c.white(True) turns them white."""
    f0 = c.face; c.wb = False
    def face(kind, t=0.0, look=(0, 0)):
        f0(kind, t, look)
        for b in c.brows: b.scale = tuple(a * q for a, q in zip(b.scale, k)) if kind != "deadpan" else (2.0, 1.6, 2.3); b.location.z += dz; b.location.y = -0.468
    def white(on=True, which=(0, 1)):
        for i in which: c.brows[i].data.materials[0] = WBROW if on else BLACK
    c.face, c.white = face, white; c.face("neutral", 0.5); return c


def make_nari(s=0.8, back=True):
    """The girl who paints eyebrows. Eleven years old for six hundred years. .bb = brush on her back, .hb = brush in her right hand."""
    c = Char("Nari", (0.97, 0.94, 0.86), (0.93, 0.93, 0.95), s, hair_bob, INK, shoes=(0.95, 0.06, 0.1)); hanbok(c, skirt=PLUM, ribbon=(1.0, 0.72, 0.1), cuffs=((0.92, 0.08, 0.1), (1.0, 0.72, 0.08), (0.08, 0.6, 0.35), (0.1, 0.35, 0.92), (0.95, 0.4, 0.65)))
    reskin(c, KSKIN); thick(style2(mega(c), (0.35, 0.12, 0.08), k=(1.5, 1.28)))
    for o in c.body.children:
        if o.name.startswith(("rk", "rt")): o.location.y -= 0.012
        if o.name.startswith("collar") and o.location.x > 0: o.location.y -= 0.005
    c.bb = brush(c.body, (-0.72, 0.42, 0.62), 1.15); c.bb.rotation_euler = (0, 0.62, 0); c.hb = brush(c.sh["R"], (0, -0.18, -1.62), 0.9); show(c.hb, False); show(c.bb, back)
    c.dome = spread("dome", mat("Narichima", PLUM, 0.8), c.body); c.dome.hide_render = True; keep = [o for o in c.body.children if o.name.startswith("chima")] + [o for h in c.hip.values() for o in h.children]
    def sit_(on=True):
        c.dome.hide_render = not on
        for o in keep: o.hide_render = on
    c.sit_ = sit_; return c


def hold(c, on=True): show(c.hb, on); show(c.bb, not on)


def sitg(c, loc, rz=0.0, t=0.0, head=(0, 0, 0), armL=(-0.62, 0, -0.42), armR=(-0.62, 0, 0.42), lean=0.0): c.sit_(True); seat(c, loc, rz, t, head, armL, armR, lean)


# ---------------- Haru ----------------
def hood(c, up_=True):
    G = mat("dino", (0.1, 0.58, 0.2), 0.85); G2 = mat("dino2", (1.0, 0.72, 0.1), 0.7); e = empty("hood", (0, 0, 0), c.head)
    if up_:
        box("hd0", (1.2, 1.08, 0.24), (0, 0.04, 0.47), G, e, bevel=0.12, seg=4); box("hd1", (1.2, 0.34, 1.05), (0, 0.42, -0.02), G, e, bevel=0.13, seg=4); [box("hd2", (0.14, 0.92, 1.0), (0.555 * x, 0.02, -0.04), G, e, bevel=0.06) for x in (1, -1)]
        for i in range(5): cyl("hdt", 0.075, 0.13, (-0.34 + 0.17 * i, -0.49, 0.335), TEETH, e, r2=0.004, seg=4, rot=(math.pi, 0, math.pi / 4))
        for x in (1, -1): sphere("hde", (0.13, 0.1, 0.14), (0.3 * x, -0.4, 0.66), EYEW, e, seg=16); sphere("hdp", (0.055, 0.03, 0.07), (0.3 * x, -0.495, 0.67), BLACK, e, seg=12)
        for y, z, q in ((-0.12, 0.68, 0.2), (0.2, 0.7, 0.22), (0.5, 0.52, 0.22)): cyl("hds", 0.16, 0.34, (0, y, z), G2, e, r2=0.01, seg=4, rot=(-0.25 - y, 0, math.pi / 4))
    else:
        e.parent = c.body; box("hd3", (0.98, 0.46, 0.46), (0, 0.36, 1.98), G, e, bevel=0.17, seg=4); [cyl("hds", 0.12, 0.26, (0, 0.62, 1.95 - 0.35 * i), G2, e, r2=0.01, seg=4, rot=(-PI2, 0, math.pi / 4)) for i in range(3)]; [box("hstr", (0.04, 0.03, 0.4), (0.16 * x, -0.275, 1.72), mat("hstr", (0.95, 0.95, 0.9), 0.7), e) for x in (1, -1)]
    return e


def make_boy17(age=6):
    """Haru: the same dinosaur hood every year; at eleven he wears it down."""
    G = (0.1, 0.58, 0.2); old = age >= 11; c = Char("Haru17", G, G if not old else (0.13, 0.15, 0.24), SIZE[age], hair_cowlick if old else None, (0.05, 0.03, 0.025), shoes=(1.0, 0.72, 0.1) if not old else (0.95, 0.95, 0.95)); reskin(c, KSKIN); GM = c.torso.data.materials[0]
    if not old: sphere("bel", (0.33, 0.06, 0.4), (0, -0.235, 1.45), mat("dinob", (0.75, 0.9, 0.45), 0.8), c.body, seg=24); box("frg", (0.72, 0.1, 0.16), (0, -0.42, 0.36), mat("Haru17fr", (0.05, 0.03, 0.025), 0.55), c.head, bevel=0.05)
    else: box("pkt", (0.62, 0.05, 0.3), (0, -0.265, 1.2), mat("dinop", (0.08, 0.48, 0.16), 0.85), c.body, bevel=0.02)
    for sd in "LR": box("bsl", (0.475, 0.505, 0.45), (0, 0, -0.46), GM, c.sh[sd], bevel=0.05); box("bcf", (0.49, 0.52, 0.09), (0, 0, -0.68), mat("dinop", (0.08, 0.48, 0.16), 0.85), c.sh[sd], bevel=0.02)
    style2(mega(c), (0.3, 0.15, 0.04), lash=False, k=(1.55, 1.32)); c.hood = hood(c, not old); thick(c, (1.35, 1.4, 1.6), 0.03); [sphere("frk", (0.017, 0.008, 0.017), (x * q, -0.452, -0.03 - 0.03 * (i % 2)), mat("frk", (0.7, 0.35, 0.2), 0.8), c.head, seg=8) for x in (1, -1) for i, q in enumerate((0.24, 0.3, 0.36))]; return c


def sitb(c, loc, rz=0.0, t=0.0, head=(0, 0, 0), armL=(-0.62, 0, -0.3), armR=(-0.62, 0, 0.3), lean=0.0):
    s = c.root.scale[0]; c.place((loc[0], loc[1], loc[2] - 0.74 * s), rz); c.pose(armL=armL, armR=armR, head=head, legL=(-1.45, 0, 0.42), legR=(-1.45, 0, -0.42), body_z=0.01 * math.sin(t * 2.1 + 1), body_rot=(lean, 0, 0))


def yawn(c, k):
    """k 0..1: eyes closed, mouth wide open."""
    if k < 0.08: wake(c); c.face("deadpan", 0.5); return
    shut(c); [setattr(m, "hide_render", True) for m in c.mouths.values()]; o = c.mouths["open"]; o.hide_render = False; o.scale = (0.09 + 0.07 * k, 0.03, 0.05 + 0.15 * k); o.location = (0, -0.458, -0.2 - 0.05 * k); c.kids_follow()
    for b in c.brows: b.location.z += 0.05 * k


# ---------------- people asleep ----------------
def frost(c, z=0.27):
    """Painted eyebrows for anybody. Returns set(left, right) with 0..1 = how much is painted."""
    F = []
    for x in (0.21, -0.21):
        e = empty("fro", (x, -0.475, z), c.head); e.rotation_euler = (0, 0.1 if x > 0 else -0.1, 0); [box("frb", (0.11, 0.05, 0.085), (0.075 * i, -0.008 * (i % 2), 0.012 * (1 - abs(i))), WBROW, e, bevel=0.02) for i in (-1, 0, 1)]; F.append(e)
    def set_(a, b=None):
        b = a if b is None else b
        for e, k, br, sg in zip(F, (a, b), c.brows, (1, -1)): show(e, k > 0.05); e.scale = (max(k, 0.01), 1, 1); br.hide_render = k > 0.5
    set_(0); return set_


def sleeper(i, s=0.8, body=False):
    """Six different people, fast asleep."""
    T, H, C = [((0.3, 0.45, 0.75), hair_dad, (0.05, 0.035, 0.03)), ((0.95, 0.5, 0.55), hair_mom, (0.12, 0.05, 0.03)), ((0.98, 0.72, 0.8), hair_perm, GREY), ((0.35, 0.65, 0.4), hair_cowlick, (0.05, 0.03, 0.025)), ((1.0, 0.75, 0.2), hair_girl, (0.08, 0.04, 0.03)), ((0.55, 0.4, 0.75), hair_messy, (0.2, 0.09, 0.04))][i % 6]
    c = Char(f"Sl{i}", T, (0.4, 0.42, 0.5), s, H, C); reskin(c, KSKIN); mega(c); shut(c)
    if not body: head_only(c)
    c.fr = frost(c); return c


# ---------------- soup ----------------
def wisp(parent, h, m, r=0.02, n=11):
    """A wavy line of warm air, thick in the middle."""
    e = empty("wsp", (0, 0, 0), parent)
    for i in range(n): u = i / (n - 1); q = r * (0.35 + 0.65 * math.sin(math.pi * u)); sphere("ws", (q, q, h / n * 0.8), (0.16 * h * math.sin(u * 6.3), 0, h * u), m, e, seg=8)
    return e


def ttbowl(loc=(0, 0, 0), parent=None, s=1.0, steam=True, full=True):
    """Rice cake soup: white ovals, green onion, yellow egg. Returns (empty, up(t))."""
    e, _ = bowl(loc, "none", parent, s, False); f = bpy.data.objects[e["food"]]; st = []; r = random.Random(3)
    if full:
        cyl("tb0", 0.385, 0.015, (0, 0, 0.004), mat("broth", (0.93, 0.86, 0.66), 0.15), f, seg=32); W = mat("ricec", (1, 0.99, 0.96), 0.4, emit=0.12)
        for i in range(9): a = i * 2.4; q = 0.06 + 0.03 * i; o = sphere("tb1", (0.105, 0.075, 0.022), (q * math.cos(a), q * math.sin(a), 0.022 + 0.004 * (i % 3)), W, f, seg=16); o.rotation_euler = (r.uniform(-0.1, 0.1), r.uniform(-0.1, 0.1), a)
        for i in range(7): a = r.uniform(0, 6.3); q = r.uniform(0.05, 0.27); cyl("tb2", 0.034, 0.02, (q * math.cos(a), q * math.sin(a), 0.05 + 0.006 * i), mat("scal", (0.2, 0.62, 0.12), 0.6), f, seg=10)
        for i in range(5): a = r.uniform(0, 6.3); o = box("tb3", (0.16, 0.03, 0.014), (0.12 * math.cos(a), 0.12 * math.sin(a), 0.085 + 0.016 * i), mat("eggy", (1.0, 0.75, 0.08), 0.5), f); o.rotation_euler = (0, 0, a * 2)
    if steam and full: st = [(wisp(e, 0.32, mat("steam", (1, 0.97, 0.9), 1, emit=0.35), 0.02), i) for i in range(3)]
    def up(t):
        for o, i in st: u = (t * 0.6 + i / 3) % 1.0; o.location = (0.16 * (i - 1), 0.05 * (i % 2), 0.42 + 0.3 * u); q = math.sin(math.pi * u); o.scale = (max(0.05, q),) * 3; show(o, q > 0.12)
    up(0.3); return e, up


def two_bowls(loc=(0, 1.55, 0), s=0.75, steam=False, spoons=True):
    """The low table. There have always been two bowls on it."""
    e = low_table((0, 0, 0), False); e.scale = (s,) * 3; e.location = loc; U = [ttbowl((0.48 * x, -0.25, 0.77), e, 1.0, steam)[1] for x in (-1, 1)]
    if spoons: [(cyl("spn", 0.022, 0.42, (0.48 * x + 0.02, -0.82, 0.79), GOLD, e, seg=8, rot=(PI2, 0, 0)), sphere("sph", (0.075, 0.1, 0.02), (0.48 * x + 0.02, -0.56, 0.79), GOLD, e, seg=12)) for x in (-1, 1)]
    return e, lambda t: [u(t + i) for i, u in enumerate(U)]


def flour(loc=(0, 0, 0), s=1.0, parent=None, open_=False):
    e = empty("flour", loc, parent); e.scale = (s,) * 3; B = mat("fbag", (0.93, 0.83, 0.64), 0.9); box("fb0", (0.9, 0.52, 1.15), (0, 0, 0.58), B, e, bevel=0.1, seg=4)
    if open_: box("fb1", (0.84, 0.46, 0.2), (0, 0, 1.2), B, e, bevel=0.03); sphere("fb2", (0.38, 0.2, 0.13), (0, 0, 1.3), PAINT, e, seg=18)
    else: box("fb1", (0.86, 0.16, 0.22), (0, 0, 1.22), B, e, bevel=0.04)
    box("fbl", (0.74, 0.02, 0.42), (0, -0.262, 0.62), mat("fbl", (0.1, 0.35, 0.8), 0.6), e, bevel=0.005); text_obj("fbt", "FLOUR", 0.185, (0, -0.28, 0.62), WHITE, extrude=0.004, parent=e); return e


# ---------------- skies ----------------
def grad(name, stops, h=512):
    """Vertical colour gradient (bottom to top) as a glowing plane material."""
    p = os.path.join(ROOT, "tex"); os.makedirs(p, exist_ok=True); p += f"/{name}.png"
    if not os.path.exists(p):
        z = np.linspace(1, 0, h); xs = [a for a, _ in stops]; im = np.stack([np.interp(z, xs, [c[i] for _, c in stops]) for i in range(3)], 1); PImage.fromarray(np.repeat((im[:, None, :] * 255).astype(np.uint8), 8, 1)).save(p + f".{os.getpid()}.png"); os.replace(p + f".{os.getpid()}.png", p)
    m = mat("g_" + name, (0, 0, 0), 1); nt = m.node_tree
    if not m.get("g"): i = nt.nodes.new("ShaderNodeTexImage"); i.image = bpy.data.images.load(p); q = nt.nodes.new("ShaderNodeEmission"); nt.links.new(i.outputs[0], q.inputs[0]); q.inputs[1].default_value = 1.75 if "morn" in name else 1.25; o = next(n for n in nt.nodes if n.type == "OUTPUT_MATERIAL"); nt.links.new(q.outputs[0], o.inputs[0]); m["g"] = 1
    return m


def sky17(kind="night", y=46, sun=(2.5, 7.0), moon=(5.0, 19.0), r=3.0, w=110, z=(-14, 46), amb=None):
    M = {"night": grad("sk_night", ((0, (0.42, 0.34, 0.66)), (0.33, (0.24, 0.24, 0.6)), (0.6, (0.1, 0.13, 0.42)), (1, (0.04, 0.06, 0.24)))), "dawn": grad("sk_dawn", ((0, (1.0, 0.62, 0.45)), (0.3, (0.98, 0.5, 0.55)), (0.5, (0.45, 0.32, 0.68)), (1, (0.1, 0.12, 0.42)))),
         "morning": grad("sk_morn", ((0, (1.0, 0.9, 0.55)), (0.3, (1.0, 0.74, 0.32)), (0.55, (1.0, 0.62, 0.42)), (1, (0.62, 0.68, 0.95))))}[kind]
    plane("sky17", w, z[1] - z[0], (0, y, (z[0] + z[1]) / 2), M); BG.inputs[0].default_value = {"night": (0.07, 0.09, 0.26, 1), "dawn": (0.5, 0.33, 0.45, 1), "morning": (1.0, 0.82, 0.55, 1)}[kind]; BG.inputs[1].default_value = amb if amb is not None else {"night": 0.9, "dawn": 0.8, "morning": 0.8}[kind]; d = None
    if kind == "night": stars(70, y=(y - 6, y - 3), x=26, z=(8, 40), seed=4, s=1.0); moon and disc(r, (moon[0], y - 2, moon[1]), (1.0, 0.95, 0.8), 2.0)
    if kind == "morning" and sun: d = disc(r, (sun[0], y - 2, sun[1]), (1.0, 0.95, 0.62), 3.2); [disc(r * q, (sun[0], y - 1.5 + 0.2 * i, sun[1]), c, 1.0) for i, (q, c) in enumerate(((1.35, (1.0, 0.86, 0.42)), (1.9, (1.0, 0.78, 0.36))))]
    return d


# ---------------- the snowy town ----------------
def cottage(loc, w=4.0, h=2.6, d=3.2, col=(0.75, 0.45, 0.35), lit=(1, 1), parent=None, chim=True):
    """Small house seen from the front: snow on the roof, lit windows."""
    e = empty("cot", loc, parent); W = mat("cot" + str(col), col, 0.9); box("cw", (w, d, h), (0, 0, h / 2), W, e)
    for sg in (1, -1): o = box("cr", (w + 0.6, d * 0.72, 0.3), (0, -sg * d * 0.3, h + 0.5), SNOW, e, bevel=0.12, seg=4); o.rotation_euler = (0.62 * sg, 0, 0)
    box("ce", (w + 0.5, 0.1, 0.16), (0, -d * 0.6, h - 0.08), mat("cedge", (0.3, 0.16, 0.12), 0.8), e, bevel=0.02)
    for x, on in zip((-w * 0.24, w * 0.24), lit): box("cwf", (w * 0.27, 0.08, 1.05), (x, -d / 2 - 0.02, h * 0.52), mat("cwf", (0.95, 0.9, 0.8), 0.6), e, bevel=0.02); plane("cwg", w * 0.22, 0.86, (x, -d / 2 - 0.07, h * 0.52), mat("cwin" + str(bool(on)), (1.0, 0.72, 0.32) if on else (0.08, 0.1, 0.25), 1, emit=2.2 if on else 0.4), parent=e); box("cwx", (0.05, 0.03, 0.86), (x, -d / 2 - 0.09, h * 0.52), mat("cwf", (0.95, 0.9, 0.8), 0.6), e)
    if chim: box("cch", (0.5, 0.5, 1.2), (w * 0.3, 0.3, h + 1.2), mat("cbrick", (0.5, 0.2, 0.15), 0.9), e); box("ccs", (0.6, 0.6, 0.16), (w * 0.3, 0.3, h + 1.85), SNOW, e, bevel=0.05)
    return e


def town(rows=((5, 0.0), (10, 1.2), (16, 3.0), (23, 5.0)), seed=3, lit=0.45, x=9, skip=None):
    """Rows of houses going up a hill behind y=0."""
    r = random.Random(seed); C = ((0.72, 0.36, 0.32), (0.32, 0.45, 0.68), (0.8, 0.62, 0.36), (0.42, 0.56, 0.48), (0.66, 0.5, 0.66))
    for k, (y, z) in enumerate(rows):
        a = -x + r.uniform(-1, 1) - 2 * k; box("hil", (90, 7, 6), (0, y + 1.5, z - 3.02), SNOW)
        while a < x + 2 * k: w = r.uniform(3.2, 4.6); cottage((a + w / 2, y, z), w, r.uniform(2.2, 3.4), col=C[r.randrange(5)], lit=(r.random() < lit, r.random() < lit), chim=r.random() < 0.6); a += w + r.uniform(0.5, 1.4)


def roofline(z=0.0, y=0.0, w=16, col=None):
    """The roof she stands on: a long snowy ridge. Top at z."""
    for sg in (1, -1): o = box("rl", (w, 3.4, 0.4), (0, y - sg * 1.32, z - 0.98), col or SNOW, bevel=0.14, seg=4); o.rotation_euler = (0.6 * sg, 0, 0)
    cyl("rlr", 0.2, w, (0, y, z - 0.16), SNOW, rot=(0, PI2, 0), seg=16); box("rlb", (w - 0.8, 4.4, 6), (0, y, z - 4.95), mat("rlb", (0.36, 0.26, 0.42), 0.9))


def roof_light(key=700, kind="night"):
    lamp("AREA", (0, -2, 14), key * (1.5 if kind == "night" else 5), (0.6, 0.7, 1.0) if kind == "night" else (1.0, 0.8, 0.5), (0, 12, -2), 6)
    if kind == "night": lamp("AREA", (-4.5, -8, 7), key * 1.7, (0.72, 0.8, 1.0), (0, 0, 1.2), 4); lamp("AREA", (5, 6, 7), key * 0.8, (0.55, 0.62, 1.0), (0, 0, 1.4), 2.5); lamp("AREA", (-5, 4, 4), key * 0.35, (1.0, 0.6, 0.75), (0, 0, 1.2), 2.5)
    else: lamp("AREA", (4, 8, 6), key * 1.1, (1.0, 0.72, 0.36), (0, 0, 1.2), 3); lamp("AREA", (-4.5, -8, 6), key * 0.75, (1.0, 0.88, 0.74), (0, 0, 1.4), 4)


def home_door(loc=(0, 0, 0), s=1.0, text=None, k=0.0, glow=3.0):
    """Her way home: a round-topped door that stands on the roof. k = how far open."""
    e = empty("hdoor", loc); e.scale = (s,) * 3; F = mat("hdf", (0.95, 0.68, 0.12), 0.4, emit=0.1, metal=0.4)
    for x in (1, -1): box("hj", (0.2, 0.4, 2.3), (0.78 * x, 0, 1.15), F, e, bevel=0.03)
    for i in range(9): a = math.pi * (i + 0.5) / 9; o = box("ha", (0.2, 0.4, 0.34), (0.78 * math.cos(a), 0, 2.3 + 0.78 * math.sin(a)), F, e, bevel=0.03); o.rotation_euler = (0, -a, 0)
    G = mat("hdg", (0.75, 0.85, 1.0), 1, emit=glow); box("hg", (1.4, 0.04, 2.3), (0, 0.12, 1.15), G, e); cyl("hg2", 0.7, 0.04, (0, 0.12, 2.3), G, e, rot=(PI2, 0, 0), seg=32)
    d = empty("hdr", (-0.68, -0.08, 0), e); R = mat("hdred", PLUM, 0.5); q = empty("hdq", (0.68, 0, 0), d); box("hd", (1.36, 0.12, 2.3), (0, 0, 1.15), R, q, bevel=0.02); c = cyl("hd2", 0.68, 0.12, (0, 0, 2.3), R, q, rot=(PI2, 0, 0), seg=32); sphere("hk", (0.08,) * 3, (0.5, -0.12, 1.2), GOLD, q, seg=12)
    disc(0.34, (0, -0.07, 2.35), (1.0, 0.95, 0.8), 0.9, q, 0.04); sphere("hmn", (0.3, 0.05, 0.3), (0.14, -0.1, 2.42), R, q, seg=20); T = {}
    for i, tx in enumerate(text or ()):
        n = empty("hs", (0, -0.1, 1.55), q); box("hsb", (1.12, 0.05, 0.62), (0, 0, 0), WHITE, n, bevel=0.03)
        for j, ln in enumerate(tx.split("\n")): text_obj("hst", ln, 0.2, (0, -0.035, 0.13 - 0.25 * j if "\n" in tx else 0), mat("hink", (0.75, 0.02, 0.1), 0.6), extrude=0.004, parent=n)
        T[i] = n
    d.rotation_euler = (0, 0, -1.9 * k); return e, d, T


# ---------------- Haru's living room ----------------
WALL17 = (0.86, 0.5, 0.42)
def home(kind="night", key=230, moon=230, warm=120, wall=WALL17, chart_=None, clock_=None, wx=-1.15, open_=False, win=True):
    """Window at the back left (centre wx), warm yellow floor. kind: night / dawn / morning."""
    N_ = kind != "morning"; W = mat("w17" + str(wall), wall, 0.95); D_ = mat("w17d", tuple(v * 0.62 for v in wall), 0.9); F = mat("f17", (0.97, 0.93, 0.84), 0.6); box("floor", (16, 16, 0.2), (0, -1, -0.1), mat("jang17", JANG, 0.38)); w, z0, z1, y = 2.5, 1.35, 3.85, 3.1
    if win:
        box("wl", (9, 0.3, 11), (wx - w / 2 - 4.5, y, 5), W); box("wr", (9, 0.3, 11), (wx + w / 2 + 4.5, y, 5), W); box("wb", (w + 0.02, 0.3, z0 + 0.4), (wx, y, (z0 - 0.4) / 2), W); box("wt", (w + 0.02, 0.3, 7), (wx, y, z1 + 3.5), W)
        for a, b, c, d in ((w + 0.4, 0.18, 0, z1 + 0.05), (w + 0.5, 0.2, 0, z0 - 0.06)): box("wf", (a, 0.5, b), (wx + c, y - 0.06, d), F, bevel=0.03)
        for x in (1, -1): box("wf", (0.18, 0.46, z1 - z0), (wx + x * (w / 2 + 0.05), y - 0.05, (z0 + z1) / 2), F, bevel=0.03)
        if not open_: box("wf", (0.1, 0.12, z1 - z0), (wx, y + 0.05, (z0 + z1) / 2), F); box("wf", (w, 0.12, 0.08), (wx, y + 0.05, (z0 + z1) / 2 + 0.3), F)
        sky17(kind, y=30, sun=(wx - 0.5, 5.6), moon=(wx - 2.6, 10.6), r=1.5, w=60, z=(-6, 26)); town(((9, -3.9), (14, -2.6), (20, -1.2)), 5, 0.5, 7); lamp("AREA", (0, 4.6, 8), 500 if N_ else 3200, (0.6, 0.7, 1.0) if N_ else (1.0, 0.8, 0.5), (0, 14, -1), 5); lamp("AREA", (wx, y + 1.6, 4.6), moon * (2.4 if not N_ else 1), (0.6, 0.72, 1.0) if kind == "night" else (1.0, 0.72, 0.5) if kind == "dawn" else (1.0, 0.72, 0.3), (0.3, -0.6, 0.4), 2.2)
    else: box("wa", (18, 0.3, 11), (0, y, 5), W); BG.inputs[0].default_value = (0.09, 0.1, 0.24, 1) if N_ else (1.0, 0.82, 0.55, 1); BG.inputs[1].default_value = 0.8
    box("wsc", (18, 0.08, 0.95), (0, y - 0.18, 0.47), mat("wsc17", (0.95, 0.88, 0.76), 0.8)) if False else None; box("bb", (18, 0.08, 0.24), (0, y - 0.18, 0.12), D_, bevel=0.01)
    lamp("AREA", (-2.2, -6.5, 5.2), key * (1.15 if not N_ else 1.6), (1.0, 0.88, 0.76) if N_ else (1.0, 0.92, 0.78), (0, 0, 1.2), 4)
    if warm: lamp("AREA", (3.0, -2.0, 4.4), warm, (1.0, 0.66, 0.36), (0, 0.2, 0.9), 2.0)
    if clock_: wall_clock((1.35, y - 0.2, 3.35), clock_)


def wall_clock(loc, hm, s=0.5):
    """Round clock; hm = (hour, minute). Returns (empty, set(h, m))."""
    e = empty("wclk", loc); e.scale = (s,) * 3; disc(1.0, (0, 0, 0), (0.12, 0.3, 0.55), 0.0, e, 0.14); disc(0.86, (0, -0.06, 0), (0.98, 0.96, 0.9), 0.25, e, 0.1); K = mat("ckk", (0.05, 0.05, 0.1), 0.6); H = []
    for i in range(12): a = i * math.tau / 12; o = box("ct", (0.05, 0.02, 0.16 if i % 3 == 0 else 0.08), (0.72 * math.sin(a), -0.12, 0.72 * math.cos(a)), K, e); o.rotation_euler = (0, a, 0)
    for l, w in ((0.42, 0.09), (0.64, 0.055)): q = empty("chd", (0, -0.14, 0), e); box("chb", (w, 0.02, l), (0, 0, l / 2 - 0.04), K, q); H.append(q)
    sphere("ccn", (0.06, 0.04, 0.06), (0, -0.15, 0), mat("ckr", (0.9, 0.1, 0.1), 0.5), e, seg=12)
    def set_(h, m): H[0].rotation_euler = (0, (h % 12 + m / 60) / 12 * math.tau, 0); H[1].rotation_euler = (0, m / 60 * math.tau, 0)
    set_(*hm); return e, set_


def chart(x=0.0, y=2.86, upto=9, hers=True, twelve=False):
    """Pencil marks on a wooden strip: his go up every year, hers never moves."""
    B = mat("chw", (0.96, 0.86, 0.62), 0.7); K = mat("chk", (0.12, 0.35, 0.75), 0.6); R = mat("chr", (0.85, 0.06, 0.15), 0.6); box("ch0", (0.62, 0.08, 3.6), (x, y, 1.9), B, bevel=0.03); top = lambda s: 2.95 * s
    for a in (6, 7, 8, 9, 11) if not twelve else (6, 7, 8, 9, 11, 12):
        if a <= upto: z = top(SIZE[a]); box("chm", (0.27, 0.02, 0.05), (x + 0.17, y - 0.05, z), K); text_obj("cht", str(a), 0.2, (x + 0.17, y - 0.055, z + 0.1), K, extrude=0.004)
    if hers: z = top(0.8); box("chm", (0.27, 0.02, 0.05), (x - 0.17, y - 0.05, z), R); text_obj("cht", "11", 0.2, (x - 0.17, y - 0.055, z + 0.12), R, extrude=0.004)
    if twelve: z = top(0.85); box("chm", (0.27, 0.02, 0.05), (x - 0.17, y - 0.05, z), R); text_obj("cht", "12", 0.2, (x - 0.17, y - 0.055, z + 0.12), R, extrude=0.004)


def wrap(c, k=1.0):
    """Somebody put a blanket round her."""
    F = floral("peony17", (0.98, 0.55, 0.62), ((1.0, 0.95, 0.9), (1.0, 0.8, 0.3), (0.95, 0.25, 0.4)), 2.6, 0.3); o = cyl("wrp", 1.12, 1.15, (0, -0.06, 1.42), F, c.body, r2=0.66, seg=40); o.scale = (1, 0.84, 1); r = cyl("wrr", 0.72, 0.2, (0, -0.04, 1.98), F, c.body, r2=0.66, seg=40); r.scale = (1, 0.84, 1); return o, r


def smug(c, look=(0, 0)):
    """A plan. Smile + slanted eyebrows (friendlier than the evil face)."""
    c.face("happy", 0.62, look)
    for b in c.brows: b.rotation_euler = (0, -0.36 if b.location.x > 0 else 0.36, 0); b.location.z -= 0.03


def cop(s=0.95):
    c = Char("Cop", (0.2, 0.42, 0.85), (0.06, 0.09, 0.22), s, hair_dad, (0.05, 0.035, 0.03)); reskin(c, KSKIN); N = mat("cnavy", (0.05, 0.08, 0.25), 0.6); h = c.head; cyl("cp0", 0.56, 0.2, (0, 0.02, 0.5), N, h, seg=28); cyl("cp1", 0.72, 0.16, (0, 0.02, 0.66), N, h, r2=0.6, seg=28); box("cp2", (0.8, 0.36, 0.05), (0, -0.55, 0.42), BLACK, h, bevel=0.02).rotation_euler = (0.25, 0, 0)
    sphere("cp3", (0.11, 0.05, 0.12), (0, -0.62, 0.66), GOLD, h, seg=8); box("cp4", (0.2, 0.04, 0.22), (0.27, -0.27, 1.62), GOLD, c.body, bevel=0.03); box("cp5", (0.12, 0.04, 0.5), (0, -0.275, 1.6), N, c.body, bevel=0.02); mega(c); shut(c); c.fr = frost(c, 0.17); return c
