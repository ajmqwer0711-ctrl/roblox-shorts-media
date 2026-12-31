"""Kit for Gus and his dog Biscuit (006 snack-dog, 018 resolution): the yellow man with the moustache, the dog that wants what he eats, chips, a donut, a fridge,
an ice-cream truck, a burger on a parachute, confetti, a trophy.  `from snack import *` re-exports rice (and with it every older kit)."""
from rice import *  # noqa: F401,F403

BLUE_H = (0.08, 0.28, 0.75); WALL_G = (0.62, 0.85, 0.78); GOLDM = mat("goldm", (1.0, 0.72, 0.12), 0.22, metal=0.85, emit=0.12)


# ---------------- the two ----------------
def make_gus(s=0.8):
    c = Char("Gus", BLUE_H, (0.16, 0.2, 0.3), s, hair_boy, (0.5, 0.2, 0.06), shoes=(1, 1, 1)); style2(mega(c), (0.26, 0.12, 0.04), lash=False, k=(1.5, 1.28)); T = c.torso.data.materials[0]; W = mat("cord", (0.97, 0.97, 0.97), 0.7)
    for x in (1, -1): box("st", (0.27, 0.08, 0.085), (0.13 * x, -0.478, -0.09), mat("stache", (0.4, 0.15, 0.05), 0.85), c.head, bevel=0.03).rotation_euler = (0, 0.2 * x, 0); cyl("crd", 0.02, 0.3, (0.12 * x, -0.285, 1.78), W, c.body, seg=8); sphere("cre", (0.03, 0.03, 0.04), (0.12 * x, -0.29, 1.62), W, c.body, seg=8)
    c.extra = [box("pck", (0.62, 0.06, 0.34), (0, -0.265, 1.24), T, c.body, bevel=0.03), box("hoo", (0.86, 0.5, 0.2), (0, 0.12, 2.0), T, c.body, bevel=0.08)]
    c.drops = [sphere("swt", (0.045, 0.03, 0.07), (x, -0.47, z), TEAR, c.head, seg=12) for x, z in ((0.42, 0.24), (-0.42, 0.16), (0.36, -0.05), (-0.37, -0.12))]
    def sweat(t, k=1.0):
        for i, o in enumerate(c.drops): u = (t * 0.9 + i * 0.27) % 1.0; o.hide_render = k <= i / 4; o.location.z = (0.24, 0.16, -0.02, -0.08)[i] - 0.24 * u; o.scale = tuple(v * (0.5 + 0.7 * min(1, u * 4)) for v in (0.045, 0.03, 0.07))
    f0 = c.face
    def face(kind, t=0.0, look=(0, 0)):
        f0(kind, t, look)
        if kind in ("stare", "scream"): [setattr(b, "hide_render", True) for b in c.brows]  # they would sit on the cap
    c.face = face; c.sweat = sweat; sweat(0, 0); return c


def grin_mesh(parent, loc, w=0.2, h=0.085, tilt=0.35, name="gnm"):
    """A sly smile full of teeth, flat, facing -y.  Returns its parts."""
    def cres(k, y, m, n=18):
        up = [(-1 + 2 * i / n) for i in range(n + 1)]; z = lambda u: 0.5 * h * u * u + tilt * h * u; vs = [(u * w * k, y, z(u) + (k - 1) * h * 0.9 * (1 - u * u)) for u in up] + [(u * w * k, y, z(u) - (h + (k - 1) * h * 0.9) * (1 - u * u)) for u in up]; fs = [(i, i + 1, n + 2 + i, n + 1 + i) for i in range(n)]; me = bpy.data.meshes.new(name); me.from_pydata(vs, [], fs); me.materials.append(m); o = bpy.data.objects.new(name, me); o.location = loc; return link(o, parent)
    K = cres(1.16, 0.0, BLACK); T = cres(1.0, -0.008, TEETH); L = []
    for u in (-0.55, -0.2, 0.15, 0.5): L.append(box(name + "l", (0.012, 0.006, h * (1 - u * u) * 1.05), (loc[0] + u * w, loc[1] - 0.012, loc[2] + 0.5 * h * u * u + tilt * h * u - 0.5 * h * (1 - u * u)), mat("tline2", (0.35, 0.3, 0.28), 0.8), parent))
    return [K, T] + L


def make_biscuit(s=0.78):
    """d.face(kind, t, look): happy sad scared neutral joy flat (glossy eyes) or stare evil angry scream deadpan (big white eyes)."""
    d = make_max(s, "Biscuit", False); tint("Biscuitcoat", (0.88, 0.8, 0.68)); tint("Biscuitlight", (0.97, 0.93, 0.86)); B = mat("bear", (0.42, 0.2, 0.08), 0.8)
    for p, _ in d.ears: p.children[0].data.materials[0] = B
    sphere("patch", (0.245, 0.05, 0.27), (0.225, -0.362, 0.13), B, d.head); box("collar", (0.8, 0.62, 0.13), (0, -0.05, 0.02), mat("collar", (0.1, 0.5, 0.95), 0.4), d.neck, bevel=0.04); sphere("tag", (0.09, 0.04, 0.09), (0, -0.4, -0.1), GOLDM, d.neck, seg=12); mega(d, fy=-0.40, ex=0.21, ez=0.12, my=-0.3, s=0.95); f0 = d.face; G = grin_mesh(d.head, (0.01, -0.69, -0.13)); LID = [o for o in d.head.children if o.name.startswith("ml")]
    def face(kind, t=0.0, look=(0, 0)):
        d.look("neutral", t); [setattr(o, "hide_render", kind != "evil") for o in G]; [setattr(o, "rotation_euler", (0, (-0.26 if o.location.x > 0 else 0.26) * (kind == "evil"), 0)) for o in LID]
        if kind in ("happy", "sad", "scared", "neutral", "joy", "flat"): f0("neutral", t); d.look(kind, t, look)
        else: f0(kind, t, look); d.tongue.hide_render = True
    d.face = face; return d


def ears(d, k): [setattr(p, "rotation_euler", (0, sg * k, 0)) for p, sg in d.ears]


# ---------------- snacks ----------------
def chip_mat():
    if "chipt" in bpy.data.materials: return bpy.data.materials["chipt"]
    m = mat("chipt", (1.0, 0.72, 0.2), 0.62); N, L = m.node_tree.nodes, m.node_tree.links; b = N["Principled BSDF"]; tc = N.new("ShaderNodeTexCoord"); v = N.new("ShaderNodeTexNoise"); v.inputs["Scale"].default_value = 9; v.inputs["Detail"].default_value = 3; L.new(tc.outputs["Object"], v.inputs["Vector"]); r = N.new("ShaderNodeValToRGB"); E = r.color_ramp.elements; E[0].position = 0.36; E[0].color = (0.78, 0.36, 0.05, 1); E[1].position = 0.56; E[1].color = (1.0, 0.7, 0.18, 1); L.new(v.outputs[0], r.inputs[0]); L.new(r.outputs[0], b.inputs["Base Color"]); return m


def chip(parent=None, loc=(0, 0, 0), s=1.0, bite=0.0):
    """bite > 0: a round piece is missing on the left."""
    R, S_ = 7, 34; vs, fs = [], []; f = lambda x, z: 0.34 * (x * x - z * z * 1.2) + 0.035 * math.sin(x * 21)
    for sd in (0, 1):
        for i in range(R + 1):
            for j in range(S_):
                a = j / S_ * math.tau; q = i / R * (1 + 0.035 * math.sin(3 * a) + 0.02 * math.sin(7 * a + 1)); x, z = q * math.cos(a), 0.84 * q * math.sin(a)
                if bite: d_ = math.hypot(x + 1.05, z); x += max(0, bite - d_) * (x + 1.05) / max(d_, 1e-3); z += max(0, bite - d_) * z / max(d_, 1e-3) * 0.5
                vs.append((x * 0.19, (f(x, z) + 0.1 * sd - 0.05) * 0.19, z * 0.19))
    n = (R + 1) * S_
    for i in range(R):
        for j in range(S_): a, b, c, d = i * S_ + j, i * S_ + (j + 1) % S_, (i + 1) * S_ + (j + 1) % S_, (i + 1) * S_ + j; fs += [(a, b, c, d), (n + d, n + c, n + b, n + a)]
    for j in range(S_): a, b = R * S_ + j, R * S_ + (j + 1) % S_; fs.append((a, b, n + b, n + a))
    me = bpy.data.meshes.new("chip"); me.from_pydata(vs, [], fs); [setattr(p, "use_smooth", True) for p in me.polygons]; me.materials.append(chip_mat()); o = bpy.data.objects.new("chip", me); o.location = loc; o.scale = (s,) * 3; o.rotation_euler = (0.3, 2.0 * loc[0], 0); return link(o, parent)


def tune(col, i=0):
    """A music note that floats out of the truck."""
    e = empty("tun", (0, 0, 0)); M = mat("tun" + str(i), col, 0.5, emit=0.7); sphere("tn1", (0.17, 0.07, 0.125), (0, 0, 0), M, e, seg=16).rotation_euler = (0, -0.35, 0); box("tn2", (0.05, 0.06, 0.62), (0.145, 0, 0.32), M, e, bevel=0.01); box("tn3", (0.3, 0.06, 0.11), (0.27, 0, 0.56), M, e, bevel=0.02).rotation_euler = (0, 0.5, 0); return e


def bag(parent=None, loc=(0, 0, 0), s=1.0, open_=True):
    e = empty("bag", loc, parent); e.scale = (s,) * 3; R = mat("bagr", (0.95, 0.08, 0.06), 0.3); Y = mat("bagy", (1, 0.82, 0.1), 0.35); box("bg", (0.85, 0.34, 1.05), (0, 0, 0), R, e, bevel=0.12); box("bs", (0.86, 0.1, 0.09), (0, 0, -0.55), Y, e); cyl("lab", 0.3, 0.03, (0, -0.17, 0), Y, e, rot=(PI2, 0, 0)); text_obj("btx", "CHIPS", 0.17, (0, -0.2, 0), mat("btxm", (0.6, 0.02, 0.02), 0.5), extrude=0.004, parent=e)
    top = box("bt", (0.86, 0.1, 0.09), (0, 0, 0.55), Y, e); ch = [chip(e, (-0.24 + 0.12 * i, 0.05 * (i % 2), 0.56 + 0.05 * (i % 3)), 0.8) for i in range(5)]; [setattr(q, "hide_render", not open_) for q in ch]; top.hide_render = open_; return e, top, ch


def donut(parent=None, loc=(0, 0, 0), s=1.0):
    e = empty("dnt", loc, parent); e.scale = (s,) * 3; ring("dn", 0.3, (0, 0, 0), mat("dough", (0.85, 0.52, 0.2), 0.7), e, 0.15); ring("di", 0.3, (0, -0.045, 0), mat("icing", (1.0, 0.36, 0.6), 0.3), e, 0.135); r = random.Random(2)
    for i in range(22): a = r.uniform(0, math.tau); q = 0.3 + r.uniform(-0.09, 0.09); o = box("spr", (0.055, 0.02, 0.018), (q * math.cos(a), -0.175, q * math.sin(a)), mat("spr" + str(i % 4), ((1, 1, 1), (0.3, 0.7, 1.0), (1.0, 0.85, 0.1), (0.4, 0.9, 0.3))[i % 4], 0.5), e, bevel=0.005); o.rotation_euler = (0, r.uniform(0, 3), 0)
    return e


def crumbs(n=26, seed=4, name="crb"):
    """Bits of chip that fly out of a bite: returns up(centre, t since the bite, size)."""
    r = random.Random(seed); M = mat("chipm", (1.0, 0.72, 0.2), 0.6); C = [(box(name, (0.07, 0.03, 0.055), (0, 0, 0), M, bevel=0.01), r.uniform(-1.6, 1.6), r.uniform(-1.4, -0.2), r.uniform(0.6, 2.8), r.uniform(-9, 9), r.uniform(0.5, 1.3)) for _ in range(n)]
    def up(c, t, s=1.0):
        for o, vx, vy, vz, w, q in C: o.hide_render = not 0 <= t < 0.9; o.location = (c[0] + vx * t * s, c[1] + vy * t * s, c[2] + (vz * t - 4.5 * t * t) * s); o.rotation_euler = (w * t, w * t * 0.7, w * t * 1.3); o.scale = (q * s,) * 3
    return up


# ---------------- places and machines ----------------
def lounge(k=0.5, wall=WALL_G, sofa=True, frames=True):
    room(wall, k, frames); S = mat("sofa", (0.95, 0.5, 0.16), 0.85)
    if sofa: box("s1", (3.4, 1.3, 0.6), (0, 1.5, 0.4), S, bevel=0.12); box("s2", (3.4, 0.4, 1.7), (0, 2.1, 1.0), S, bevel=0.14); [box("s3", (0.4, 1.35, 1.05), (x, 1.5, 0.6), S, bevel=0.12) for x in (1.75, -1.75)]


def fridge(loc=(0, 0, 0), w=2.1, h=3.9, d=1.35):
    """Returns (empty, door): door.rotation_euler.z = 0 shut .. 2.0 open (hinge on the right)."""
    e = empty("frg", loc); M = mat("frm", (0.32, 0.78, 0.72), 0.3); I = mat("fri", (0.62, 0.78, 0.9), 0.6, emit=0.12); G = mat("frs", (0.6, 0.82, 0.95), 0.2, emit=0.15)
    box("fb", (w, 0.1, h), (0, d / 2, h / 2), I, e); [box("fs", (0.12, d, h), (x * w / 2, 0, h / 2), M, e, bevel=0.03) for x in (1, -1)]; [box("fi", (0.04, d - 0.1, h - 0.1), (x * (w / 2 - 0.08), 0, h / 2), I, e) for x in (1, -1)]; box("ft", (w + 0.12, d, 0.14), (0, 0, h), M, e, bevel=0.04); box("fu", (w + 0.12, d, 0.3), (0, 0, 0.15), M, e, bevel=0.04)
    for z in (0.95, 3.05): box("fsh", (w - 0.16, d - 0.16, 0.05), (0, 0.02, z), G, e)
    box("mlk", (0.3, 0.3, 0.5), (-0.7, 0.05, 0.55), mat("mlk", (0.96, 0.97, 1.0), 0.5), e, bevel=0.02); box("mlt", (0.3, 0.3, 0.1), (-0.7, 0.05, 0.84), mat("mlb", (0.15, 0.4, 0.95), 0.5), e, bevel=0.03); cyl("jam", 0.16, 0.36, (-0.25, 0.0, 0.48), mat("jam", (0.8, 0.05, 0.12), 0.2), e); cyl("jml", 0.17, 0.07, (-0.25, 0.0, 0.69), GOLDM, e); [sphere("apl", (0.15, 0.15, 0.14), (0.25 + 0.3 * i, -0.1, 0.44), mat("apl" + str(i), ((0.85, 0.1, 0.08), (0.35, 0.75, 0.15))[i % 2], 0.35), e, seg=16) for i in range(3)]
    [box("chz", (0.36, 0.3, 0.22), (-0.55 + 0.4 * i, 0.1, 3.2), mat("chz" + str(i), ((1.0, 0.75, 0.1), (0.95, 0.5, 0.3), (0.5, 0.8, 0.3))[i], 0.5), e, bevel=0.03) for i in range(3)]
    D = empty("fdr", (w / 2 + 0.05, -d / 2 - 0.02, 0), e); box("fd", (w + 0.12, 0.18, h + 0.05), (-w / 2 - 0.05, -0.09, h / 2 + 0.03), M, D, bevel=0.06); box("fdi", (w - 0.1, 0.05, h - 0.2), (-w / 2 - 0.05, 0.02, h / 2), I, D); cyl("fh", 0.045, 1.1, (-w + 0.1, -0.28, 2.2), mat("chrm", (0.9, 0.92, 0.95), 0.2, metal=0.7), D, seg=14); return e, D


def truck(loc=(0, 0, 0)):
    """Ice-cream truck, nose at y=0 towards the camera.  The driver sits at (0, 1.05, 1.02)."""
    e = empty("trk", loc); P = mat("trp", (1.0, 0.3, 0.5), 0.35); W = mat("trw", (1.0, 0.95, 0.86), 0.45); K = mat("trk", (0.03, 0.03, 0.05), 0.5); box("tb", (2.6, 4.2, 2.35), (0, 2.75, 2.0), W, e, bevel=0.14, seg=4); box("tb2", (2.64, 4.24, 0.62), (0, 2.75, 0.92), P, e, bevel=0.1); box("tn", (2.5, 0.95, 0.95), (0, 0.42, 0.98), P, e, bevel=0.2, seg=4); box("tg", (1.2, 0.08, 0.34), (0, -0.06, 0.92), K, e, bevel=0.04); box("tbm", (2.7, 0.24, 0.22), (0, -0.06, 0.52), mat("chrm", (0.9, 0.92, 0.95), 0.2, metal=0.7), e, bevel=0.06)
    box("twf", (2.34, 0.1, 1.22), (0, 0.645, 2.12), P, e, bevel=0.05); box("tw", (2.12, 0.1, 1.02), (0, 0.61, 2.12), mat("trg", (0.05, 0.08, 0.16), 0.15), e, bevel=0.03); [disc(0.22, (x * 0.88, -0.07, 1.12), (1.0, 0.95, 0.7), 5.0, e, 0.1, 24) for x in (1, -1)]; ring("tst", 0.36, (0, 0.2, 1.66), K, e, 0.045).rotation_euler = (-0.35, 0, 0)
    box("tsg", (2.3, 0.14, 0.56), (0, 0.66, 3.5), P, e, bevel=0.08); text_obj("tsx", "ICE CREAM", 0.36, (0, 0.57, 3.49), mat("trx", (1, 1, 1), 0.5, emit=0.6), extrude=0.01, parent=e).data.offset = 0.012; C = empty("cne", (0, 1.9, 3.15), e); cyl("cn1", 0.1, 1.45, (0, 0, 0.72), mat("wafer", (0.9, 0.6, 0.25), 0.8), C, r2=0.62, seg=12)
    for (x, y, z), c, q in (((-0.3, 0, 1.6), (1.0, 0.5, 0.68), 0.46), ((0.32, 0, 1.62), (0.98, 0.93, 0.8), 0.46), ((0, 0, 2.12), (0.36, 0.17, 0.08), 0.48)): sphere("ics", (q, q, q * 0.92), (x, y, z), mat("ice" + str(c), c, 0.45), C, seg=20)
    sphere("ich", (0.15,) * 3, (0, 0, 2.66), mat("cherry", (0.9, 0.05, 0.1), 0.2), C, seg=14); wh = []
    for x in (1, -1): wh.append(cyl("whl", 0.46, 0.3, (1.2 * x, 0.75, 0.46), K, e, rot=(0, PI2, 0), seg=20)); cyl("whh", 0.2, 0.32, (1.21 * x, 0.75, 0.46), W, e, rot=(0, PI2, 0), seg=14)
    e["cone"] = C.name; return e, C


def dome(r=1.7, h=1.15, n=12, cols=((0.95, 0.1, 0.12), (1.0, 0.95, 0.88)), parent=None, loc=(0, 0, 0)):
    """Striped parachute."""
    vs, fs, mi, m = [(0, 0, h)], [], [], 7
    for j in range(1, m + 1): a = j / m * PI2; vs += [(r * math.sin(a) * math.cos(i / n * math.tau), r * math.sin(a) * math.sin(i / n * math.tau), h * math.cos(a)) for i in range(n)]
    for i in range(n): fs.append((0, 1 + i, 1 + (i + 1) % n)); mi.append(i % 2)
    for j in range(m - 1):
        for i in range(n): p, q = 1 + j * n, 1 + (j + 1) * n; fs.append((p + i, q + i, q + (i + 1) % n, p + (i + 1) % n)); mi.append(i % 2)
    me = bpy.data.meshes.new("dome"); me.from_pydata(vs, [], fs); [me.materials.append(mat("dome" + str(i), c, 0.7, emit=0.1)) for i, c in enumerate(cols)]; [setattr(p, "material_index", k) for p, k in zip(me.polygons, mi)]; o = bpy.data.objects.new("dome", me); o.location = loc; return link(o, parent)


def confetti(n=70, seed=6, x=(-2.4, 2.4), y=(-2.0, 2.6), z0=6.2):
    r = random.Random(seed); C = [mat("cft" + str(i), c, 0.5, emit=0.35) for i, c in enumerate(((1.0, 0.15, 0.2), (1.0, 0.82, 0.1), (0.15, 0.6, 1.0), (0.3, 0.85, 0.3), (1.0, 0.45, 0.8), (1, 1, 1)))]; P = [(box("cft", (0.11, 0.012, 0.07), (0, 0, 0), C[i % 6]), r.uniform(*x), r.uniform(*y), r.uniform(0, 5.0), r.uniform(1.6, 3.0), r.uniform(-8, 8), r.uniform(0, 6)) for i in range(n)]
    def up(t):
        for o, px, py, h, v, w, ph in P: o.hide_render = t < 0; o.location = (px + 0.25 * math.sin(t * 3 + ph), py, z0 + 1.2 - h + 0.0 - v * t if z0 + 1.2 - h - v * t > 0.03 else 0.03); o.rotation_euler = (w * t + ph, 0.6 * w * t, ph)
    return up


def trophy(parent=None, loc=(0, 0, 0), s=1.0):
    e = empty("tro", loc, parent); e.scale = (s,) * 3; box("tr0", (0.42, 0.42, 0.2), (0, 0, 0.1), mat("trbk", (0.12, 0.05, 0.03), 0.4), e, bevel=0.03); cyl("tr1", 0.07, 0.3, (0, 0, 0.33), GOLDM, e); cyl("tr2", 0.12, 0.42, (0, 0, 0.66), GOLDM, e, r2=0.34, seg=28); [ring("tr3", 0.15, (0.33 * x, 0, 0.7), GOLDM, e, 0.035) for x in (1, -1)]; chip(e, (0, 0, 1.02), 1.7); return e


def sign(text=("2027", "NO SNACKS"), w=2.7, h=1.3, name="sgn"):
    """Board with text on the front (-y) and plain cardboard on the back."""
    e = empty(name); box(name + "f", (w, 0.07, h), (0, 0, 0), mat("sgb", (0.12, 0.36, 0.95), 0.5), e, bevel=0.05); box(name + "w", (w - 0.16, 0.05, h - 0.16), (0, -0.025, 0), mat("sgw", (1.0, 0.99, 0.95), 0.6, emit=0.12), e, bevel=0.03); box(name + "k", (w - 0.1, 0.04, h - 0.1), (0, 0.03, 0), mat("cardboard", (0.62, 0.43, 0.24), 0.9), e, bevel=0.03)
    if text: a = text_obj(name + "a", text[0], 0.5, (0, -0.06, 0.33), mat("sgr", (0.9, 0.04, 0.06), 0.5, emit=0.25), extrude=0.008, parent=e); b = text_obj(name + "b", text[1], 0.55, (0, -0.06, -0.2), mat("sgk", (0.02, 0.02, 0.04), 0.6), extrude=0.008, parent=e); a.data.offset = 0.014; b.data.offset = 0.014
    return e


def note(text, loc, w=1.02, h=0.4, rz=0.0, col=(1.0, 0.95, 0.6), size=0.2, star=False):
    """Small paper on the wall: one line."""
    e = empty("nte", loc); e.rotation_euler = (0, rz, 0); box("nt", (w, 0.03, h), (0, 0, 0), mat("nt" + str(col), col, 0.85), e, bevel=0.008); text_obj("ntx", text, size, (0, -0.03, 0), mat("ntk", (0.08, 0.05, 0.1), 0.7), extrude=0.004, parent=e).data.offset = 0.005; sphere("pin", (0.04, 0.04, 0.04), (0, -0.04, h / 2 - 0.05), mat("pin", (0.9, 0.08, 0.1), 0.3), e, seg=10); return e
