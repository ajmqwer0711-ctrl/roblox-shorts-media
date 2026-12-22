"""Kit for fast family-comedy Shorts: extreme faces, grandma cast, food, burst backgrounds, tracked name labels.
A story does `from comedy import *` (this re-exports lib3d) and calls run2(build, DUR)."""
import json
from lib3d import *  # noqa: F401,F403
import lib3d as L3
from bpy_extras.object_utils import world_to_camera_view

BASE = ("neutral", "happy", "sad", "cry", "shock", "grin", "joy")
EYEW = mat("eyew", (1, 1, 1), 0.35, emit=0.35)
RED = mat("mouthred", (0.55, 0.03, 0.05), 0.5)
TONG = mat("tongue2", (1.0, 0.35, 0.42), 0.45)
TEETH = mat("teeth", (1, 1, 0.97), 0.3, emit=0.25)


def ramp(t, a, b):
    return smooth((t - a) / (b - a))


def ring(name, r, loc, m, parent, depth=0.022, sx=1.0, rot=(0, 0, 0)):
    cu = bpy.data.curves.new(name, "CURVE"); cu.dimensions = "3D"; cu.bevel_depth = depth; cu.bevel_resolution = 3
    sp = cu.splines.new("POLY"); n = 28; sp.points.add(n - 1); sp.use_cyclic_u = True
    for i in range(n):
        a = math.tau * i / n
        sp.points[i].co = (math.cos(a) * r * sx, 0, math.sin(a) * r, 1)
    o = bpy.data.objects.new(name, cu); o.data.materials.append(m); o.location = loc; o.rotation_euler = rot
    return link(o, parent)


def mega(c, head=None, fy=-0.452, ex=0.21, ez=0.06, my=-0.2, s=1.0):
    """Adds c.face(kind, t). Extra kinds: scream, evil, stare, deadpan, angry."""
    h = head or c.head
    P = {}
    P["white"] = [sphere("mw", (0.175 * s, 0.035, 0.205 * s), (x, fy, ez), EYEW, h) for x in (ex, -ex)]
    P["pup"] = [sphere("mp", (0.05 * s, 0.02, 0.058 * s), (x, fy - 0.032, ez), BLACK, h, seg=12) for x in (ex, -ex)]
    P["lid"] = [box("ml", (0.37 * s, 0.09, 0.21 * s), (x, fy, ez + 0.115 * s), h.data.materials[0], h, bevel=0.02) for x in (ex, -ex)]
    P["scream"] = [sphere("ms", (0.27 * s, 0.03, 0.2 * s), (0, fy, my - 0.03), RED, h),
                   sphere("mt", (0.17 * s, 0.02, 0.085 * s), (0, fy - 0.022, my - 0.12 * s), TONG, h),
                   box("mth", (0.36 * s, 0.03, 0.055 * s), (0, fy - 0.02, my + 0.09 * s), TEETH, h, bevel=0.012)]
    P["evil"] = [sphere("me", (0.31 * s, 0.03, 0.125 * s), (0, fy, my), RED, h),
                 box("met", (0.5 * s, 0.03, 0.1 * s), (0, fy - 0.02, my), TEETH, h, bevel=0.03)]
    P["evil"] += [box("mel", (0.012, 0.01, 0.1 * s), (x * s, fy - 0.038, my), mat("tline", (0.55, 0.5, 0.45), 0.8), h) for x in (-0.15, -0.05, 0.05, 0.15)]
    brows = c.brows

    def face(kind, t=0.0, look=(0, 0)):
        base = kind in BASE
        c.expr(kind if base else "neutral", t) if hasattr(c, "expr") else c.mood("neutral", t)
        for k, v in P.items():
            for o in v:
                o.hide_render = True
        for e in c.eyes:
            show(e, base)
        for b in brows:
            b.hide_render = False; b.scale = (1, 1, 1)
        if base:
            return
        if hasattr(c, "mouths"):
            for m in c.mouths.values():
                m.hide_render = True
        for o in P["white"] + P["pup"]:
            o.hide_render = False
        jx = 0.006 * math.sin(t * 61) if kind in ("scream", "stare") else 0
        for p, x in zip(P["pup"], (ex, -ex)):
            p.location.x = x + look[0] * 0.09 * s + jx; p.location.z = ez + look[1] * 0.1 * s
            k = 0.6 if kind in ("stare", "scream") else 1.5
            p.scale = (0.05 * s * k, 0.02, 0.058 * s * k)
        rot, bz, bs = {"scream": (0.35, 0.36, 1.3), "stare": (0.0, 0.38, 1.1), "evil": (-0.5, 0.25, 1.8),
                       "deadpan": (0.0, 0.2, 1.5), "angry": (-0.55, 0.22, 2.0)}[kind]
        for b, sg in zip(brows, (1, -1)):
            b.rotation_euler = (0, sg * rot, 0); b.location.z = bz; b.scale = (bs, 2.2, bs)
        if kind in ("deadpan", "evil"):
            for o in P["lid"]:
                o.hide_render = False
                o.location.z = ez + (0.13 if kind == "deadpan" else 0.17) * s
        if hasattr(c, "mouths"):
            if kind == "scream":
                for o in P["scream"]: o.hide_render = False
            elif kind == "evil":
                for o in P["evil"]: o.hide_render = False
            elif kind == "stare":
                c.mouths["open"].hide_render = False
            elif kind == "deadpan":
                c.mouths["flat"].hide_render = False
            else:
                c.mouths["frown"].hide_render = False
    c.face = face
    face("neutral", 0.5)
    return c


# ---------------- cast ----------------
def hair_gran(c, m):
    h = c.head
    box("gh_cap", (1.05, 0.98, 0.3), (0, 0.03, 0.38), m, h, bevel=0.13, seg=4)
    box("gh_back", (1.05, 0.34, 0.7), (0, 0.33, 0.08), m, h, bevel=0.12, seg=4)
    for x in (0.52, -0.52):
        sphere("gh_side", (0.13, 0.26, 0.24), (x, -0.02, 0.16), m, h)
    sphere("gh_bun", (0.3, 0.3, 0.27), (0, 0.12, 0.68), m, h)


def glasses(c, col=(0.85, 0.12, 0.3), r=0.235):
    G = mat("gfr", col, 0.3)
    for x in (0.23, -0.23):
        ring("gl", r, (x, -0.51, 0.06), G, c.head, 0.024)
    box("glb", (0.09, 0.03, 0.03), (0, -0.51, 0.09), G, c.head)


def make_grandma(name="Grandma", top=(0.62, 0.3, 0.85), s=0.97, frame=(0.9, 0.15, 0.35), hair=(0.8, 0.8, 0.84), apron=True):
    c = Char(name, top, (0.42, 0.3, 0.45), s, hair_gran, hair, shoes=(1.0, 0.55, 0.7))
    glasses(c, frame)
    SK = mat(name + "skirt", tuple(v * 0.7 for v in top), 0.8)
    c.skirt = box("skirt", (1.08, 0.62, 0.62), (0, 0, 0.78), SK, c.body, bevel=0.07)
    if apron:
        A = mat("apron", (1, 0.97, 0.92), 0.8)
        c.apron = [box("ap1", (0.72, 0.05, 0.75), (0, -0.28, 1.5), A, c.body, bevel=0.02), box("ap2", (0.9, 0.05, 0.66), (0, -0.33, 0.8), A, c.body, bevel=0.02)]
    return mega(c)


def make_great():
    """Tiny, terrifying great-grandma."""
    c = make_grandma("Great", (0.1, 0.45, 0.42), 0.62, (0.95, 0.75, 0.2), (0.97, 0.97, 1.0), apron=False)
    cyl("cane", 0.05, 1.7, (0, -0.1, -0.85 - 0.45), mat("canem", (0.4, 0.2, 0.08), 0.5), c.sh["R"], rot=(0, 0, 0))
    return c


def milo_m():
    return mega(make_milo())


def mom_m():
    return mega(make_milo_mom())


def fatten(c, col):
    """Cartoon round belly. Returns set(k): 0 normal .. 1 ball."""
    b = sphere(c.name + "_belly", (0.5, 0.3, 0.5), (0, 0, 1.4), mat(c.name + "fat", col, 0.6), c.body, seg=36)
    def setk(k):
        b.hide_render = k < 0.02
        b.scale = (0.5 + 0.78 * k, 0.27 + 0.98 * k, 0.5 + 0.72 * k)
        b.location.z = 1.42 + 0.02 * k
        for sd, sg in (("L", 1), ("R", -1)):
            c.sh[sd].location = (sg * (0.74 + 0.42 * k), 0, 1.9 + 0.08 * k)
        c.neck.location.z = 2.0 + 0.56 * k
        for o in getattr(c, "apron", []) + ([c.skirt] if hasattr(c, "skirt") else []):
            o.hide_render = k > 0.3
    setk(0)
    return setk


# ---------------- props ----------------
def dish(kind, loc=(0, 0, 0), parent=None, s=1.0):
    e = empty("dish_" + kind, loc, parent); e.scale = (s,) * 3
    cyl("plate", 0.55, 0.06, (0, 0, 0.03), mat("plate", (0.97, 0.97, 1), 0.25), e, r2=0.66)
    f = empty("food", (0, 0, 0.06), e); e["food"] = f.name
    if kind == "turkey":
        B = mat("turkey", (0.72, 0.32, 0.08), 0.35)
        sphere("tb", (0.42, 0.5, 0.34), (0, 0, 0.32), B, f)
        for x in (0.36, -0.36):
            sphere("dr", (0.15, 0.24, 0.17), (x, -0.25, 0.34), B, f)
            cyl("bone", 0.045, 0.34, (x * 1.05, -0.52, 0.45), mat("bone", (1, 0.96, 0.85), 0.5), f, rot=(1.1, 0, 0))
        for i in range(7):
            a = i / 7 * math.tau
            sphere("gr", (0.13, 0.13, 0.05), (0.48 * math.cos(a), 0.48 * math.sin(a), 0.03), mat("lett", (0.25, 0.7, 0.15), 0.7), f, seg=10)
    elif kind == "spaghetti":
        N = mat("noodle", (1.0, 0.78, 0.32), 0.45)
        sphere("nb", (0.45, 0.45, 0.24), (0, 0, 0.12), N, f)
        r = random.Random(4)
        for i in range(22):
            ring("nd", r.uniform(0.2, 0.4), (r.uniform(-0.1, 0.1), r.uniform(-0.1, 0.1), r.uniform(0.1, 0.28)), N, f, 0.03, rot=(math.pi / 2 + r.uniform(-0.45, 0.45), r.uniform(-0.4, 0.4), 0))
        sphere("sauce", (0.3, 0.3, 0.12), (0, 0, 0.32), mat("sauce", (0.85, 0.1, 0.03), 0.3), f)
        for x, y in ((0, -0.05), (0.18, 0.08), (-0.16, 0.1)):
            sphere("mb", (0.13, 0.13, 0.13), (x, y, 0.44), mat("meat", (0.36, 0.15, 0.06), 0.6), f, seg=16)
    elif kind == "pancake":
        for i in range(8):
            cyl("pc", 0.42, 0.1, (0.03 * math.sin(i * 2), 0.03 * math.cos(i * 3), 0.05 + i * 0.11), mat("panc", (0.9, 0.6, 0.25), 0.7), f)
        cyl("syr", 0.33, 0.03, (0, 0, 0.94), mat("syrup", (0.45, 0.17, 0.02), 0.1), f)
        box("but", (0.2, 0.2, 0.09), (0, 0, 1.0), mat("butter", (1, 0.9, 0.35), 0.4), f, bevel=0.02)
    elif kind == "burger":
        BN = mat("bun", (0.9, 0.55, 0.2), 0.5)
        cyl("b1", 0.45, 0.16, (0, 0, 0.08), BN, f)
        for i in range(3):
            cyl("pt", 0.47, 0.13, (0, 0, 0.24 + i * 0.24), mat("meat", (0.36, 0.15, 0.06), 0.6), f)
            box("chz", (0.78, 0.78, 0.04), (0, 0, 0.33 + i * 0.24), mat("cheese", (1, 0.75, 0.1), 0.45), f, bevel=0.01).rotation_euler = (0, 0, 0.4 * i)
        cyl("lt", 0.5, 0.05, (0, 0, 0.93), mat("lett", (0.25, 0.7, 0.15), 0.7), f)
        sphere("b2", (0.47, 0.47, 0.32), (0, 0, 0.96), BN, f)
    elif kind == "cake":
        k, _ = cake((0, 0, 0), f)
    return e


def table(loc=(0, 0, 0), w=3.0, d=1.3, h=1.05, cloth=(0.92, 0.22, 0.2)):
    e = empty("table", loc)
    box("tt", (w, d, 0.09), (0, 0, h), mat("cloth", cloth, 0.75), e, bevel=0.03)
    box("tf", (w, 0.03, 0.32), (0, -d / 2 - 0.005, h - 0.17), mat("cloth", cloth, 0.75), e, bevel=0.01)
    for i in range(int(w / 0.32)):
        box("ck", (0.15, 0.012, 0.32), (-w / 2 + 0.16 + i * 0.32, -d / 2 - 0.02, h - 0.17), mat("clothw", (1, 0.96, 0.92), 0.75), e)
    for x in (-w / 2 + 0.15, w / 2 - 0.15):
        for y in (-d / 2 + 0.12, d / 2 - 0.12):
            box("tl", (0.11, 0.11, h), (x, y, h / 2), mat("ctop", (0.4, 0.26, 0.17), 0.4), e)
    return e


def room(wall=(1.0, 0.86, 0.6), k=0.5, frames=True):
    set_interior(decor=False, wall_col=wall); day_window(); scale_lights(k)
    cyl("rug", 2.8, 0.02, (0, 0.4, 0.01), mat("rug2", (0.4, 0.62, 0.85), 0.95), seg=48)
    if frames:
        for x, z, c1 in ((-2.2, 3.4, (0.95, 0.5, 0.55)), (-0.9, 3.8, (0.4, 0.7, 0.9)), (0.2, 3.3, (0.6, 0.8, 0.45))):
            box("pf", (0.95, 0.08, 1.05), (x, 3.8, z), mat("pfr", (0.5, 0.3, 0.14), 0.5), bevel=0.02)
            box("pp", (0.75, 0.05, 0.85), (x, 3.75, z), mat("pp" + str(x), c1, 0.7))
            sphere("ph", (0.17, 0.02, 0.19), (x, 3.72, z + 0.08), SKIN, seg=14); sphere("pb", (0.27, 0.02, 0.17), (x, 3.72, z - 0.26), mat("pbx", (0.3, 0.3, 0.5), 0.7), seg=14)


def burst(c1, c2, y=3.0, z=2.0, n=28, R=9.0):
    """Comic sunburst backdrop behind a reaction close-up. Returns the spinning object."""
    BG.inputs[0].default_value = (*c1, 1); BG.inputs[1].default_value = 0.9
    me = bpy.data.meshes.new("burst"); vs = [(0, 0, 0)]; fs = []
    for i in range(n):
        a = math.tau * i / n; vs.append((R * math.cos(a), 0, R * math.sin(a)))
    for i in range(n):
        fs.append((0, 1 + i, 1 + (i + 1) % n))
    me.from_pydata(vs, [], fs)
    me.materials.append(mat("bu1", c1, 1, emit=1.6)); me.materials.append(mat("bu2", c2, 1, emit=1.6))
    for i, p in enumerate(me.polygons):
        p.material_index = i % 2
    o = bpy.data.objects.new("burst", me); o.location = (0, y, z); link(o)
    L3._interior_lights(); scale_lights(0.5)
    return o


def puffs(n=12, col=(0.93, 0.88, 0.8), seed=3, name="puff"):
    """Dust cloud: returns up(center, k, size); k 0..1 grows and thins out."""
    r = random.Random(seed); M = mat(name, col, 1.0, emit=0.15)
    ps = [(sphere(name, (0.1,) * 3, (0, 0, 0), M, seg=12), r.uniform(0, math.tau), r.uniform(0.4, 1.0), r.uniform(0.2, 1.0)) for _ in range(n)]
    def up(c, k, size=1.0):
        for o, a, d, h in ps:
            o.hide_render = k <= 0 or k >= 1
            q = 1 - (1 - min(max(k, 0), 1)) ** 2
            o.location = (c[0] + math.cos(a) * d * q * 1.5 * size, c[1] + math.sin(a) * d * q * size, c[2] + h * q * 0.9 * size)
            o.scale = (0.34 * size * d * (0.4 + q) * (1 - max(0, k - 0.55) / 0.45),) * 3
    return up


def tint(name, col):
    for k, m in L3._mats.items():
        if k[0] == name:
            m.node_tree.nodes["Principled BSDF"].inputs["Base Color"].default_value = (*col, 1)


def kick(t, t0, amp=0.12, f=46):
    """Camera impact shake after cam()."""
    if t >= t0:
        a = amp * math.exp(-7 * (t - t0))
        CAM.location.x += a * math.sin((t - t0) * f); CAM.location.z += a * math.cos((t - t0) * f * 1.13)


def drop(t, t0, h=3.0, dur=0.14):
    """Height of something slammed down so that it lands at t0."""
    if t >= t0:
        return 0.0
    return h * min(1.0, (t0 - t) / dur)


def run2(build, DUR):
    """run(), plus --labels: write tracked label positions (no rendering)."""
    if "--labels" not in sys.argv:
        return run(build, DUR)
    S = build(SHOT); out = []
    n = int(round(DUR[SHOT] * FPS))
    for f in range(n):
        S["up"](f / FPS); bpy.context.view_layer.update()
        row = []
        for lab in S.get("labels", []):
            txt, obj, dz = lab[:3]
            if len(lab) > 3 and not lab[3] <= f / FPS <= lab[4]:
                continue
            p = world_to_camera_view(SC, CAM, obj.matrix_world.translation + Vector((0, 0, dz)))
            if p.z > 0 and -0.1 < p.x < 1.1 and 0 < p.y < 1.05:
                row.append([txt, round(p.x * 1080), round((1 - p.y) * 1920)])
        out.append(row)
    os.makedirs(os.path.join(ROOT, "build"), exist_ok=True)
    json.dump(out, open(os.path.join(ROOT, f"build/labels{SHOT}.json"), "w"))
