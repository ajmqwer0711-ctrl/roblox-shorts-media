"""Shared 3D library for blocky-character story Shorts (Blender bpy, Cycles CPU).

A story's shots.py does `from lib3d import *`, defines DUR (seconds per shot) and build(shot),
then calls run(build, DUR). Run it as:
    STORY_DIR=<story folder> python <story>/shots.py -- <shot> [--still t] [--res 540] [--samples 6]
Frames go to $STORY_DIR/renders/S<shot>/#####.png, stills to $STORY_DIR/stills/.
Everything is built from primitives: no third-party assets, logos or existing characters.
"""
import bpy, bmesh, math, os, sys, random
from mathutils import Vector, Euler

ROOT = os.environ.get("STORY_DIR") or os.getcwd()
FPS = 24
argv = sys.argv[sys.argv.index("--") + 1:] if "--" in sys.argv else []
SHOT = int(argv[0]) if argv else 0
STILL = float(argv[argv.index("--still") + 1]) if "--still" in argv else None
RESX = int(argv[argv.index("--res") + 1]) if "--res" in argv else 720
SAMPLES = int(argv[argv.index("--samples") + 1]) if "--samples" in argv else 16


bpy.ops.wm.read_factory_settings(use_empty=True)
SC = bpy.context.scene
SC.render.engine = "CYCLES"
SC.cycles.device = "CPU"
SC.cycles.samples = SAMPLES
SC.cycles.use_denoising = True
SC.cycles.use_adaptive_sampling = False
SC.cycles.denoising_input_passes = "RGB_ALBEDO_NORMAL"
SC.cycles.denoising_quality = "FAST"; SC.cycles.denoising_prefilter = "FAST"  # looks the same here, 2.5x faster
SC.cycles.max_bounces = 4
SC.cycles.diffuse_bounces = 2
SC.cycles.glossy_bounces = 1
SC.cycles.transparent_max_bounces = 4
SC.render.use_persistent_data = True
SC.render.resolution_x = RESX
SC.render.resolution_y = int(RESX * 16 / 9)
SC.render.image_settings.file_format = "PNG"
SC.render.film_transparent = False
SC.view_settings.view_transform = "Standard"
SC.view_settings.exposure = -1.1

WORLD = bpy.data.worlds.new("W")
SC.world = WORLD
WORLD.use_nodes = True
BG = WORLD.node_tree.nodes["Background"]

random.seed(7)


# ---------------- helpers ----------------
_mats = {}


def mat(name, col, rough=0.5, emit=0.0, emit_col=None, metal=0.0, spec=0.3):
    key = (name, col, rough, emit)
    if key in _mats:
        return _mats[key]
    m = bpy.data.materials.new(name)
    m.use_nodes = True
    b = m.node_tree.nodes["Principled BSDF"]
    b.inputs["Base Color"].default_value = (*col, 1)
    b.inputs["Roughness"].default_value = rough
    b.inputs["Metallic"].default_value = metal
    try:
        b.inputs["Specular IOR Level"].default_value = spec
    except Exception:
        pass
    if emit:
        b.inputs["Emission Color"].default_value = (*(emit_col or col), 1)
        b.inputs["Emission Strength"].default_value = emit
    _mats[key] = m
    return m


def img_mat(name, path, emit=0.0):
    m = bpy.data.materials.new(name)
    m.use_nodes = True
    nt = m.node_tree
    b = nt.nodes["Principled BSDF"]
    tex = nt.nodes.new("ShaderNodeTexImage")
    tex.image = bpy.data.images.load(path)
    nt.links.new(tex.outputs["Color"], b.inputs["Base Color"])
    b.inputs["Roughness"].default_value = 0.8
    if emit:
        nt.links.new(tex.outputs["Color"], b.inputs["Emission Color"])
        b.inputs["Emission Strength"].default_value = emit
    return m


def link(obj, parent=None):
    if obj.name not in SC.collection.objects:
        SC.collection.objects.link(obj)
    if parent:
        obj.parent = parent
    return obj


def empty(name, loc=(0, 0, 0), parent=None):
    e = bpy.data.objects.new(name, None)
    e.location = loc
    return link(e, parent)


def box(name, size, loc, m, parent=None, bevel=0.0, seg=3):
    me = bpy.data.meshes.new(name)
    bm = bmesh.new()
    bmesh.ops.create_cube(bm, size=1.0)
    for v in bm.verts:
        v.co.x *= size[0]; v.co.y *= size[1]; v.co.z *= size[2]
    if bevel:
        bmesh.ops.bevel(bm, geom=list(bm.edges), offset=bevel, segments=seg, affect="EDGES", profile=0.5)
    bm.to_mesh(me); bm.free()
    for p in me.polygons:
        p.use_smooth = True
    o = bpy.data.objects.new(name, me)
    o.location = loc
    o.data.materials.append(m)
    return link(o, parent)


def sphere(name, scale, loc, m, parent=None, seg=24):
    me = bpy.data.meshes.new(name)
    bm = bmesh.new()
    bmesh.ops.create_uvsphere(bm, u_segments=seg, v_segments=seg // 2, radius=1.0)
    bm.to_mesh(me); bm.free()
    for p in me.polygons:
        p.use_smooth = True
    o = bpy.data.objects.new(name, me)
    o.location = loc
    o.scale = scale
    o.data.materials.append(m)
    return link(o, parent)


def cyl(name, r, h, loc, m, parent=None, r2=None, seg=32, rot=(0, 0, 0)):
    me = bpy.data.meshes.new(name)
    bm = bmesh.new()
    bmesh.ops.create_cone(bm, cap_ends=True, segments=seg, radius1=r, radius2=r if r2 is None else r2, depth=h)
    bm.to_mesh(me); bm.free()
    for p in me.polygons:
        p.use_smooth = len(p.vertices) == 4
    o = bpy.data.objects.new(name, me)
    o.location = loc
    o.rotation_euler = rot
    o.data.materials.append(m)
    return link(o, parent)


def arc_curve(name, pts, m, parent, depth=0.022):
    cu = bpy.data.curves.new(name, "CURVE")
    cu.dimensions = "3D"
    cu.bevel_depth = depth
    cu.bevel_resolution = 4
    cu.use_fill_caps = True
    (x0, y0, z0), (xm, ym, zm), (x1, y1, z1) = pts
    n = 9
    sp = cu.splines.new("POLY")
    sp.points.add(n - 1)
    for i in range(n):
        u = i / (n - 1)
        x = x0 + (x1 - x0) * u
        z = z0 + (zm - z0) * (1 - (2 * u - 1) ** 2)
        sp.points[i].co = (x, ym, z, 1)
    o = bpy.data.objects.new(name, cu)
    o.data.materials.append(m)
    return link(o, parent)


def plane(name, w, h, loc, m, rot=(0, 0, 0), parent=None):
    me = bpy.data.meshes.new(name)
    hw, hh = w / 2, h / 2
    me.from_pydata([(-hw, 0, -hh), (hw, 0, -hh), (hw, 0, hh), (-hw, 0, hh)], [], [(0, 1, 2, 3)])
    me.uv_layers.new()
    uv = me.uv_layers[0].data
    for i, c in enumerate([(0, 0), (1, 0), (1, 1), (0, 1)]):
        uv[i].uv = c
    o = bpy.data.objects.new(name, me)
    o.location = loc
    o.rotation_euler = rot
    o.data.materials.append(m)
    return link(o, parent)


def text_obj(name, body, size, loc, m, rot=(math.radians(90), 0, 0), extrude=0.02, parent=None):
    cu = bpy.data.curves.new(name, "FONT")
    cu.body = body
    cu.size = size
    cu.extrude = extrude
    cu.align_x = "CENTER"
    cu.align_y = "CENTER"
    try:
        cu.font = bpy.data.fonts.load("/usr/share/fonts/opentype/inter/Inter-Black.otf")
    except Exception:
        pass
    o = bpy.data.objects.new(name, cu)
    o.location = loc
    o.rotation_euler = rot
    o.data.materials.append(m)
    return link(o, parent)


def show(o, vis):
    o.hide_render = not vis
    for c in o.children_recursive:
        c.hide_render = not vis


def smooth(x):
    x = min(max(x, 0.0), 1.0)
    return x * x * (3 - 2 * x)


def lerp(a, b, t):
    return a + (b - a) * t


def vlerp(a, b, t):
    return tuple(lerp(x, y, t) for x, y in zip(a, b))


def face_to(c, target):
    d = Vector(target) - c.root.location
    return math.atan2(d.x, -d.y)


def look_at(obj, target):
    d = Vector(target) - obj.location
    obj.rotation_euler = d.to_track_quat("-Z", "Y").to_euler()


# ---------------- materials ----------------
SKIN = mat("skin", (1.0, 0.78, 0.05), 0.45)
BLACK = mat("black", (0.01, 0.01, 0.012), 0.25)
WHITE_E = mat("white_e", (1, 1, 1), 0.2, emit=3.0)
TEAR = mat("tear", (0.35, 0.7, 1.0), 0.05, emit=0.8)
BLUSH = mat("blush", (1.0, 0.35, 0.45), 0.6)
FLAME = mat("flame", (1.0, 0.55, 0.1), 0.5, emit=25.0)


# ---------------- character ----------------
class Char:
    def __init__(self, name, top, pants, scale=1.0, hair=None, hair_col=None, shoes=(0.12, 0.12, 0.15)):
        self.name = name
        self.root = empty(name)
        self.root.scale = (scale,) * 3
        self.body = empty(name + "_body", (0, 0, 0), self.root)
        TOP = mat(name + "top", top, 0.6)
        PANTS = mat(name + "pants", pants, 0.7)
        SHOE = mat(name + "shoe", shoes, 0.5)
        self.torso = box(name + "_torso", (1.0, 0.52, 1.0), (0, 0, 1.5), TOP, self.body, bevel=0.06)
        self.hip = {}
        for side, x in (("L", 0.26), ("R", -0.26)):
            p = empty(f"{name}_hip{side}", (x, 0, 1.0), self.body)
            box(f"{name}_leg{side}", (0.49, 0.5, 0.86), (0, 0, -0.43), PANTS, p, bevel=0.05)
            box(f"{name}_shoe{side}", (0.5, 0.56, 0.16), (0, -0.02, -0.92), SHOE, p, bevel=0.05)
            self.hip[side] = p
        self.sh = {}
        for side, x in (("L", 0.74), ("R", -0.74)):
            p = empty(f"{name}_sh{side}", (x, 0, 1.9), self.body)
            box(f"{name}_sleeve{side}", (0.47, 0.5, 0.42), (0, 0, -0.12), TOP, p, bevel=0.05)
            box(f"{name}_arm{side}", (0.44, 0.47, 0.62), (0, 0, -0.6), SKIN, p, bevel=0.06)
            self.sh[side] = p
        self.neck = empty(name + "_neck", (0, 0, 2.0), self.body)
        self.head = box(name + "_head", (0.98, 0.9, 0.9), (0, 0, 0.47), SKIN, self.neck, bevel=0.24, seg=6)
        h = self.head
        fy = -0.452
        self.eyes = []
        for x in (0.19, -0.19):
            e = sphere(f"{name}_eye", (0.095, 0.03, 0.135), (x, fy, 0.04), BLACK, h)
            sphere(f"{name}_hl", (0.032, 0.012, 0.032), (0.035, -0.5, 0.35), WHITE_E, e, seg=12)
            self.eyes.append(e)
        self.brows = []
        for x in (0.19, -0.19):
            b = box(f"{name}_brow", (0.17, 0.03, 0.04), (x, fy - 0.005, 0.235), BLACK, h, bevel=0.012)
            self.brows.append(b)
        z = -0.2
        self.mouths = {
            "smile": arc_curve(name + "_smile", [(-0.15, fy, z + 0.04), (0, fy - 0.004, z - 0.06), (0.15, fy, z + 0.04)], BLACK, h),
            "frown": arc_curve(name + "_frown", [(-0.12, fy, z - 0.05), (0, fy - 0.004, z + 0.03), (0.12, fy, z - 0.05)], BLACK, h),
            "flat": arc_curve(name + "_flat", [(-0.09, fy, z - 0.01), (0, fy - 0.004, z - 0.01), (0.09, fy, z - 0.01)], BLACK, h),
            "open": sphere(name + "_open", (0.075, 0.02, 0.1), (0, fy, z - 0.03), BLACK, h),
            "grin": sphere(name + "_grin", (0.16, 0.02, 0.075), (0, fy, z - 0.01), BLACK, h),
        }
        self.blush = [sphere(f"{name}_blush", (0.08, 0.01, 0.045), (x, fy + 0.005, -0.1), BLUSH, h) for x in (0.3, -0.3)]
        self.tears = [sphere(f"{name}_tear", (0.035, 0.03, 0.05), (x, fy - 0.02, -0.1), TEAR, h) for x in (0.2, -0.2, 0.18, -0.18)]
        if hair:
            hair(self, mat(name + "hair", hair_col, 0.55))
        self.expr("neutral", 0)
        self.pose()

    # ---- face ----
    def expr(self, kind, t):
        for k, m in self.mouths.items():
            m.hide_render = True
        mouth = {"neutral": "flat", "happy": "smile", "sad": "frown", "cry": "frown", "shock": "open",
                 "grin": "grin", "joy": "grin"}[kind]
        self.mouths[mouth].hide_render = False
        brow_rot = {"neutral": 0, "happy": 0.1, "grin": 0.12, "joy": 0.25, "sad": 0.38, "cry": 0.45, "shock": 0.0}[kind]
        brow_z = {"shock": 0.31, "happy": 0.25, "grin": 0.26}.get(kind, 0.235)
        for b, s in zip(self.brows, (1, -1)):
            b.rotation_euler = (0, s * brow_rot, 0)
            b.location.z = brow_z
        es = 1.25 if kind == "shock" else (0.6 if kind in ("grin", "joy") else 1.0)
        blink = 1.0
        ph = (t * 0.33 + hash(self.name) % 7 * 0.13) % 1.0
        if ph < 0.04 and kind not in ("shock",):
            blink = 0.12
        for e in self.eyes:
            e.scale = (0.095 * (1.1 if kind == "shock" else 1), 0.03, 0.135 * es * blink)
        for b in self.blush:
            b.hide_render = kind not in ("happy", "grin", "joy")
        crying = kind in ("cry", "joy")
        for i, tr in enumerate(self.tears):
            tr.hide_render = not crying
            ph = (t * 0.8 + i * 0.5) % 1.0
            tr.location.z = -0.02 - 0.42 * ph
            tr.scale = (0.035, 0.03, 0.05 * (1 - 0.3 * ph))

    # ---- body ----
    def pose(self, armL=(0, 0, 0), armR=(0, 0, 0), legL=(0, 0, 0), legR=(0, 0, 0), head=(0, 0, 0), body_z=0.0, body_rot=(0, 0, 0)):
        self.sh["L"].rotation_euler = armL
        self.sh["R"].rotation_euler = armR
        self.hip["L"].rotation_euler = legL
        self.hip["R"].rotation_euler = legR
        self.neck.rotation_euler = head
        self.body.location = (0, 0, body_z)
        self.body.rotation_euler = body_rot

    def idle(self, t, amp=1.0, head=(0, 0, 0), arms=None):
        b = math.sin(t * 2.2 + hash(self.name) % 5) * 0.015 * amp
        hx, hy, hz = head
        a = arms or ((0, 0, 0.05), (0, 0, -0.05))
        self.pose(armL=a[0], armR=a[1], head=(hx + math.sin(t * 1.3) * 0.03 * amp, hy + math.sin(t * 0.9) * 0.04 * amp, hz), body_z=b)

    def walk(self, t, speed=1.0, head=(0, 0, 0), arms=True):
        s = math.sin(t * 9 * speed)
        self.pose(armL=(s * 0.6 if arms else -1.0, 0, 0.05), armR=(-s * 0.6 if arms else -1.0, 0, -0.05),
                  legL=(-s * 0.55, 0, 0), legR=(s * 0.55, 0, 0), head=head, body_z=abs(math.cos(t * 9 * speed)) * 0.06)

    def sit(self, t, hug=True, head_down=0.45):
        b = math.sin(t * 2.0) * 0.01
        arms = (-1.15, 0, -0.25) if hug else (0, 0, 0.1)
        armsR = (-1.15, 0, 0.25) if hug else (0, 0, -0.1)
        self.pose(armL=arms, armR=armsR, legL=(-1.45, 0, 0.05), legR=(-1.45, 0, -0.05),
                  head=(head_down + math.sin(t * 3.1) * 0.02, 0, 0), body_z=-0.72 + b, body_rot=(0.08, 0, 0))

    def place(self, loc, rz=0.0):
        self.root.location = loc
        self.root.rotation_euler = (0, 0, rz)

    def head_world(self):
        bpy.context.view_layer.update()
        return self.head.matrix_world.translation.copy()


def hair_girl(c, m):
    h = c.head
    box(c.name + "_hcap", (1.04, 0.96, 0.32), (0, 0.02, 0.36), m, h, bevel=0.12, seg=4)
    box(c.name + "_hback", (1.04, 0.32, 0.7), (0, 0.33, 0.05), m, h, bevel=0.1, seg=4)
    box(c.name + "_bangs", (0.9, 0.12, 0.18), (0, -0.44, 0.3), m, h, bevel=0.05)
    for x in (0.6, -0.6):
        sphere(c.name + "_tail", (0.2, 0.2, 0.3), (x, 0.15, 0.05), m, h)
    sphere(c.name + "_bow", (0.12, 0.06, 0.08), (0.36, -0.2, 0.47), mat("bow", (1, 0.95, 0.3), 0.4), h)


def hair_mom(c, m):
    h = c.head
    box(c.name + "_hcap", (1.05, 0.98, 0.3), (0, 0.02, 0.37), m, h, bevel=0.12, seg=4)
    box(c.name + "_hback", (1.06, 0.36, 1.05), (0, 0.32, -0.1), m, h, bevel=0.12, seg=4)
    for x in (0.5, -0.5):
        box(c.name + "_hside", (0.1, 0.6, 0.85), (x, 0.0, -0.02), m, h, bevel=0.04)
    box(c.name + "_bangs", (0.95, 0.12, 0.16), (0.08, -0.45, 0.31), m, h, bevel=0.05)


def hair_dad(c, m):
    h = c.head
    box(c.name + "_hcap", (1.03, 0.95, 0.2), (0, 0.03, 0.42), m, h, bevel=0.08, seg=4)
    box(c.name + "_hback", (1.03, 0.22, 0.45), (0, 0.36, 0.22), m, h, bevel=0.07)


def hair_boy(c, m):
    h = c.head
    # orange cap: original look for Benny
    box(c.name + "_cap", (1.04, 0.98, 0.26), (0, 0.02, 0.38), m, h, bevel=0.1, seg=4)
    box(c.name + "_brim", (0.8, 0.45, 0.06), (0, -0.55, 0.28), m, h, bevel=0.025)


# ---------------- props ----------------
def cupcake(loc, parent=None):
    e = empty("cupcake", loc, parent)
    cyl("cc_base", 0.13, 0.14, (0, 0, 0.07), mat("cc_paper", (0.3, 0.6, 1.0), 0.6), e, r2=0.16)
    sphere("cc_top", (0.17, 0.17, 0.11), (0, 0, 0.16), mat("frost", (1, 0.55, 0.75), 0.35), e)
    cyl("cc_candle", 0.018, 0.14, (0, 0, 0.32), mat("candle", (0.95, 0.95, 1), 0.4), e)
    fl = sphere("cc_flame", (0.025, 0.025, 0.05), (0, 0, 0.42), FLAME, e, seg=12)
    return e, fl


def cake(loc, parent=None):
    e = empty("cake", loc, parent)
    cyl("cake1", 0.45, 0.32, (0, 0, 0.16), mat("cakew", (1, 0.97, 0.92), 0.45), e)
    cyl("cake1i", 0.46, 0.06, (0, 0, 0.3), mat("cakep", (1, 0.5, 0.7), 0.35), e)
    cyl("cake2", 0.3, 0.26, (0, 0, 0.45), mat("cakew", (1, 0.97, 0.92), 0.45), e)
    cyl("cake2i", 0.31, 0.05, (0, 0, 0.57), mat("cakep", (1, 0.5, 0.7), 0.35), e)
    sphere("cherry", (0.06, 0.06, 0.06), (0, 0, 0.64), mat("cherry", (0.9, 0.05, 0.1), 0.2), e)
    flames = []
    for i in range(6):
        a = i / 6 * math.tau
        x, y = math.cos(a) * 0.2, math.sin(a) * 0.2
        cyl("candle", 0.018, 0.14, (x, y, 0.66), mat("candle2", (0.5, 0.8, 1), 0.4), e)
        flames.append(sphere("flame", (0.025, 0.025, 0.05), (x, y, 0.76), FLAME, e, seg=12))
    return e, flames


def gift(loc, s=1.0, col=(0.9, 0.1, 0.15)):
    e = empty("gift", loc)
    e.scale = (s,) * 3
    box("g", (0.8, 0.8, 0.7), (0, 0, 0.35), mat("gift", col, 0.4), e, bevel=0.02)
    R = mat("ribbon", (1, 0.85, 0.1), 0.3)
    box("r1", (0.14, 0.82, 0.72), (0, 0, 0.35), R, e)
    box("r2", (0.82, 0.14, 0.72), (0, 0, 0.35), R, e)
    for r in (0.6, -0.6):
        sphere("bow", (0.16, 0.08, 0.1), (0.12 * (1 if r > 0 else -1), 0, 0.74), R, e).rotation_euler = (0, r, 0)
    return e


def balloon(loc, col, h=1.4):
    e = empty("balloon", loc)
    sphere("bl", (0.26, 0.26, 0.32), (0, 0, h), mat("bal" + str(col), col, 0.15), e)
    cyl("str", 0.006, h, (0, 0, h / 2), mat("string", (0.9, 0.9, 0.9), 0.5), e)
    return e


def paper(name, parent=None, loc=(0, 0, 0)):
    e = empty(name, loc, parent)
    front = plane(name + "_f", 0.6, 0.8, (0, -0.002, 0), img_mat("front", os.path.join(ROOT, "tex/drawing_front.png"), emit=0.15), parent=e)
    back = plane(name + "_b", 0.6, 0.8, (0, 0.002, 0), img_mat("back", os.path.join(ROOT, "tex/drawing_back.png"), emit=0.15),
                 rot=(0, 0, math.pi), parent=e)
    return e


def umbrella(parent=None, loc=(0, 0, 0)):
    e = empty("umbrella", loc, parent)
    cyl("canopy", 1.5, 0.55, (0, 0, 1.75), mat("umb", (0.15, 0.45, 1.0), 0.35), e, r2=0.05, seg=8)
    cyl("pole", 0.03, 1.9, (0, 0, 0.95), mat("pole", (0.2, 0.2, 0.2), 0.3), e)
    return e


# ---------------- sets ----------------
def set_interior(night_window=True, decor=True, wall_col=(0.55, 0.78, 0.82)):
    BG.inputs[0].default_value = (0.02, 0.02, 0.03, 1)
    BG.inputs[1].default_value = 1.0
    floor = box("floor", (30, 30, 0.2), (0, 0, -0.1), mat("wood", (0.62, 0.42, 0.25), 0.55))
    wall = box("wall", (30, 0.3, 12), (0, 4, 6), mat("wallc", wall_col, 0.8))
    box("wall2", (0.3, 30, 12), (-6, 0, 6), mat("wallc2", (0.5, 0.72, 0.78), 0.8))
    box("skirt", (30, 0.35, 0.35), (0, 3.85, 0.17), mat("skirt", (1, 1, 1), 0.5))
    # window with night + rain streaks
    box("winframe", (2.6, 0.25, 2.2), (2.6, 3.86, 3.2), mat("frame", (1, 1, 1), 0.4))
    plane("winglass", 2.3, 1.9, (2.6, 3.72, 3.2), mat("night", (0.05, 0.08, 0.2), 0.1, emit=1.2, emit_col=(0.08, 0.12, 0.35)))
    box("winbar", (0.08, 0.05, 1.9), (2.6, 3.7, 3.2), mat("frame", (1, 1, 1), 0.4))
    box("winbar2", (2.3, 0.05, 0.08), (2.6, 3.7, 3.2), mat("frame", (1, 1, 1), 0.4))
    if not decor:
        return _interior_lights()
    cyl("rug", 2.6, 0.02, (0, 0.5, 0.01), mat("rug", (0.95, 0.75, 0.3), 0.9), seg=48)
    # banner
    ban = text_obj("banner", "HAPPY BIRTHDAY MIA", 0.42, (-1.2, 3.8, 5.0), mat("bantext", (1, 0.3, 0.55), 0.4))
    for i, col in enumerate([(1, 0.3, 0.3), (0.3, 0.6, 1), (1, 0.85, 0.2), (0.4, 0.9, 0.4), (0.8, 0.4, 1)] * 3):
        sphere("flag", (0.12, 0.03, 0.16), (-4.2 + i * 0.42, 3.75, 4.5 + 0.12 * math.sin(i * 0.7)), mat(f"flag{i%5}", col, 0.5), seg=8)
    for p, col in [((-3.8, 3.2, 0), (1, 0.2, 0.3)), ((-3.3, 3.4, 0), (0.25, 0.55, 1)), ((3.9, 3.0, 0), (1, 0.8, 0.1)), ((4.4, 3.3, 0), (0.6, 0.3, 1))]:
        balloon(p, col, h=2.2)
    return _interior_lights()


def _interior_lights():
    bpy.ops.object.light_add(type="AREA", location=(-2.5, -6, 7))
    key = bpy.context.object; key.data.energy = 2600; key.data.size = 6; key.data.color = (1, 0.92, 0.82)
    look_at(key, (0, 0, 1.5))
    bpy.ops.object.light_add(type="AREA", location=(5, -3, 4))
    fill = bpy.context.object; fill.data.energy = 700; fill.data.size = 4; fill.data.color = (0.8, 0.88, 1)
    look_at(fill, (0, 0, 1.5))
    bpy.ops.object.light_add(type="AREA", location=(0, 2, 8))
    top = bpy.context.object; top.data.energy = 600; top.data.size = 8
    return dict(key=key)


def set_exterior(rain_ymin=-1.0):
    BG.inputs[0].default_value = (0.006, 0.01, 0.035, 1)
    BG.inputs[1].default_value = 1.0
    box("ground", (40, 40, 0.2), (0, 0, -0.1), mat("grass", (0.08, 0.22, 0.1), 0.9))
    box("path", (2.4, 8, 0.05), (0, -1, 0.02), mat("path", (0.35, 0.35, 0.38), 0.7))
    # house front
    box("house", (12, 1, 9), (0, 4.5, 4.5), mat("housec", (0.85, 0.65, 0.5), 0.8))
    box("roof", (13, 3, 0.6), (0, 4.2, 9.2), mat("roofc", (0.55, 0.15, 0.15), 0.6), bevel=0.05)
    box("door", (1.6, 0.2, 3.0), (0, 3.95, 1.5), mat("doorc", (0.4, 0.2, 0.1), 0.5), bevel=0.03)
    sphere("knob", (0.06, 0.06, 0.06), (0.55, 3.82, 1.5), mat("gold", (1, 0.8, 0.3), 0.2, metal=1.0))
    WIN = mat("winlit", (1, 0.75, 0.35), 0.3, emit=6.0, emit_col=(1, 0.7, 0.3))
    for x in (-3.4, 3.4):
        box("winf", (2.2, 0.15, 1.9), (x, 3.98, 3.2), mat("frame", (1, 1, 1), 0.4))
        plane("winl", 1.9, 1.6, (x, 3.88, 3.2), WIN)
    # porch steps
    box("step1", (3.2, 1.0, 0.5), (0, 3.4, 0.25), mat("stone", (0.5, 0.5, 0.52), 0.8), bevel=0.03)
    box("step2", (3.2, 0.9, 0.25), (0, 2.6, 0.125), mat("stone", (0.5, 0.5, 0.52), 0.8), bevel=0.03)
    # porch lamp
    sphere("lamp", (0.18, 0.18, 0.25), (1.3, 3.85, 3.4), mat("lampc", (1, 0.85, 0.5), 0.3, emit=5.0))
    bpy.ops.object.light_add(type="POINT", location=(1.3, 3.2, 3.3))
    pl = bpy.context.object; pl.data.energy = 160; pl.data.color = (1, 0.75, 0.45); pl.data.shadow_soft_size = 0.4
    # moon light
    bpy.ops.object.light_add(type="SUN", location=(0, 0, 10))
    sun = bpy.context.object; sun.data.energy = 0.7; sun.data.color = (0.55, 0.65, 1.0); sun.rotation_euler = (0.9, -0.3, 0.4)
    bpy.ops.object.light_add(type="AREA", location=(0, -8, 5))
    f = bpy.context.object; f.data.energy = 380; f.data.size = 8; f.data.color = (0.6, 0.7, 1.0)
    look_at(f, (0, 0, 1.2))
    # trees / bushes
    for x in (-5.5, 5.5):
        sphere("bush", (1.1, 0.9, 0.9), (x, 3.2, 0.7), mat("bushc", (0.06, 0.3, 0.12), 0.8))
    # rain: one mesh of many thin streaks, scrolled down and wrapped
    rain = []
    RM = mat("rain", (0.7, 0.8, 1.0), 0.1, emit=0.9, emit_col=(0.6, 0.75, 1.0))
    for k in range(2):
        me = bpy.data.meshes.new("rain")
        bm = bmesh.new()
        for i in range(900):
            x, y, z = random.uniform(-7, 7), random.uniform(rain_ymin, 3.6), random.uniform(0, 12)
            res = bmesh.ops.create_cube(bm, size=1.0)
            for v in res["verts"]:
                v.co.x = v.co.x * 0.008 + x
                v.co.y = v.co.y * 0.008 + y
                v.co.z = v.co.z * 0.35 + z
        bm.to_mesh(me); bm.free()
        o = bpy.data.objects.new("rain", me)
        o.data.materials.append(RM)
        link(o)
        rain.append(o)
    return dict(rain=rain)


def rain_update(rain, t):
    off = (t * 9.0) % 12.0
    rain[0].location.z = -off
    rain[1].location.z = 12 - off


# ---------------- camera ----------------
bpy.ops.object.camera_add()
CAM = bpy.context.object
SC.camera = CAM
CAM.data.lens = 40
CAM.data.dof.use_dof = True
CAM.data.dof.aperture_fstop = 2.8


def cam(loc, target, lens=40, fstop=2.8, focus=None):
    CAM.location = loc
    look_at(CAM, target)
    CAM.data.lens = lens
    CAM.data.dof.aperture_fstop = fstop
    CAM.data.dof.focus_distance = (Vector(focus or target) - Vector(loc)).length


def shake(t, a=0.01):
    return (math.sin(t * 1.7) * a, 0, math.sin(t * 1.3) * a)


# ---------------- characters (built per shot as needed) ----------------
def make_benny():
    return Char("Benny", (1.0, 0.45, 0.08), (0.15, 0.25, 0.6), 0.78, hair_boy, (1.0, 0.45, 0.08))


def make_mia():
    return Char("Mia", (1.0, 0.45, 0.72), (1.0, 0.62, 0.82), 0.68, hair_girl, (1.0, 0.35, 0.6), shoes=(1, 1, 1))


def make_mom():
    return Char("Mom", (0.75, 0.12, 0.35), (0.15, 0.15, 0.3), 1.0, hair_mom, (0.35, 0.18, 0.08))


def make_dad():
    return Char("Dad", (0.18, 0.45, 0.85), (0.25, 0.25, 0.28), 1.06, hair_dad, (0.15, 0.08, 0.04))




# ---------------- extra cast & props (story 002+) ----------------
def hair_messy(c, m):
    """Messy brown hair: cap plus a few chunky tufts (no hat)."""
    h = c.head
    box(c.name + "_hcap", (1.04, 0.97, 0.26), (0, 0.02, 0.4), m, h, bevel=0.1, seg=4)
    box(c.name + "_hback", (1.04, 0.24, 0.5), (0, 0.36, 0.18), m, h, bevel=0.08)
    for x, rz in ((-0.28, 0.3), (0.05, -0.2), (0.3, 0.25)):
        t = box(c.name + "_tuft", (0.3, 0.32, 0.2), (x, -0.36, 0.44), m, h, bevel=0.06)
        t.rotation_euler = (0.35, rz, 0)


def scarf(name, parent, loc=(0, 0, 0), size=(1.08, 0.62, 0.2), col=(0.85, 0.06, 0.08)):
    """Red knitted scarf ring + hanging end. Parent to a neck/body empty."""
    e = empty(name, loc, parent)
    M = mat("scarf", col, 0.85)
    box(name + "_ring", size, (0, 0, 0), M, e, bevel=0.07)
    tail = box(name + "_end", (0.2, 0.08, 0.5), (size[0] * 0.25, -size[1] * 0.55, -0.22), M, e, bevel=0.04)
    for k in range(3):  # stripes
        box(name + "_st", (0.205, 0.085, 0.04), (size[0] * 0.25, -size[1] * 0.55, -0.1 - 0.13 * k), mat("scarf2", (1, 0.95, 0.9), 0.8), e)
    return e


class Dog:
    """Blocky original dog. Faces -Y like Char. s=0.55 puppy, 1.0 grown."""

    def __init__(self, name, s=1.0, coat=(0.85, 0.52, 0.22), light=(1.0, 0.9, 0.72)):
        self.name = name
        self.root = empty(name)
        self.root.scale = (s,) * 3
        self.body = empty(name + "_body", (0, 0, 0), self.root)
        C = mat(name + "coat", coat, 0.75)
        L = mat(name + "light", light, 0.75)
        self.torso = box(name + "_torso", (0.9, 1.5, 0.75), (0, 0, 1.0), C, self.body, bevel=0.14, seg=4)
        box(name + "_belly", (0.7, 1.1, 0.1), (0, -0.05, 0.63), L, self.body, bevel=0.04)
        self.legs = []
        for x, y in ((0.28, -0.5), (-0.28, -0.5), (0.28, 0.5), (-0.28, 0.5)):
            p = empty(name + "_hip", (x, y, 0.75), self.body)
            box(name + "_leg", (0.26, 0.28, 0.72), (0, 0, -0.36), C, p, bevel=0.06)
            box(name + "_paw", (0.28, 0.34, 0.12), (0, -0.03, -0.7), L, p, bevel=0.05)
            self.legs.append(p)
        self.neck = empty(name + "_neck", (0, -0.65, 1.25), self.body)
        h = self.head = box(name + "_head", (0.86, 0.78, 0.76), (0, -0.22, 0.32), C, self.neck, bevel=0.2, seg=5)
        box(name + "_snout", (0.48, 0.4, 0.3), (0, -0.48, -0.12), L, h, bevel=0.1, seg=3)
        sphere(name + "_nose", (0.1, 0.07, 0.07), (0, -0.69, -0.02), BLACK, h, seg=12)
        self.eyes = []
        for x in (0.2, -0.2):
            e = sphere(name + "_eye", (0.085, 0.03, 0.11), (x, -0.39, 0.1), BLACK, h)
            sphere(name + "_hl", (0.03, 0.012, 0.03), (0.035, -0.5, 0.35), WHITE_E, e, seg=12)
            self.eyes.append(e)
        self.brows = [box(name + "_brow", (0.15, 0.03, 0.035), (x, -0.395, 0.27), mat(name + "brow", (0.35, 0.18, 0.06), 0.6), h, bevel=0.01)
                      for x in (0.2, -0.2)]
        self.tongue = box(name + "_tongue", (0.16, 0.12, 0.04), (0, -0.62, -0.3), mat("tongue", (1, 0.4, 0.5), 0.4), h, bevel=0.03)
        self.ears = []
        for x, sgn in ((0.4, 1), (-0.4, -1)):
            p = empty(name + "_earp", (x, 0.02, 0.3), h)
            box(name + "_ear", (0.12, 0.3, 0.46), (sgn * 0.05, 0, -0.2), mat(name + "ear", tuple(c * 0.7 for c in coat), 0.8), p, bevel=0.05)
            self.ears.append((p, sgn))
        self.tailp = empty(name + "_tailp", (0, 0.72, 1.25), self.body)
        box(name + "_tail", (0.14, 0.14, 0.55), (0, 0, 0.25), C, self.tailp, bevel=0.06)
        self.scarf = None
        self.mood("happy", 0)

    def add_scarf(self):
        self.scarf = scarf(self.name + "_scarf", self.neck, (0, -0.05, 0.0), size=(0.92, 0.7, 0.18))
        return self.scarf

    def mood(self, kind, t):
        rot = {"happy": -0.05, "sad": 0.35, "scared": 0.45, "neutral": 0.0}.get(kind, 0)
        for b, sgn in zip(self.brows, (1, -1)):
            b.rotation_euler = (0, sgn * rot, 0)
        es = 0.75 if kind == "happy" else (1.15 if kind == "scared" else 1.0)
        blink = 0.15 if ((t * 0.37 + len(self.name) * 0.1) % 1.0) < 0.04 else 1.0
        for e in self.eyes:
            e.scale = (0.085, 0.03, 0.11 * es * blink)
        self.tongue.hide_render = kind != "happy"
        for p, sgn in self.ears:
            p.rotation_euler = (0, sgn * (0.15 if kind == "happy" else 0.55), 0)

    def pose(self, t, wag=0.0, head=(0, 0, 0), legs=(0, 0, 0, 0), body_z=0.0, body_rot=(0, 0, 0), shiver=0.0):
        self.tailp.rotation_euler = (-0.6, math.sin(t * 22) * 0.7 * wag, 0)
        hx, hy, hz = head
        self.neck.rotation_euler = (hx, hy + math.sin(t * 40) * 0.03 * shiver, hz)
        for p, a in zip(self.legs, legs):
            p.rotation_euler = (a, 0, 0)
        self.body.location = (math.sin(t * 45) * 0.012 * shiver, 0, body_z)
        self.body.rotation_euler = body_rot

    def walk(self, t, speed=1.0, wag=0.6, head=(0, 0, 0)):
        s = math.sin(t * 10 * speed) * 0.5
        self.pose(t, wag, head, (s, -s, -s, s), abs(math.cos(t * 10 * speed)) * 0.04)

    def lie(self, t, wag=0.0, head=(0.2, 0, 0)):
        self.pose(t, wag, head, (-1.45, -1.45, 1.45, 1.45), -0.5)

    def place(self, loc, rz=0.0):
        self.root.location = loc
        self.root.rotation_euler = (0, 0, rz)

    def head_world(self):
        bpy.context.view_layer.update()
        return self.head.matrix_world.translation.copy()


def sandwich(name, loc=(0, 0, 0), parent=None, s=1.0):
    e = empty(name, loc, parent)
    e.scale = (s,) * 3
    BREAD = mat("bread", (0.95, 0.78, 0.48), 0.7)
    box(name + "_b1", (0.34, 0.3, 0.07), (0, 0, 0.035), BREAD, e, bevel=0.025)
    box(name + "_lt", (0.36, 0.32, 0.03), (0, 0, 0.08), mat("lettuce", (0.3, 0.8, 0.2), 0.6), e, bevel=0.01)
    box(name + "_ch", (0.33, 0.29, 0.025), (0, 0, 0.105), mat("cheese", (1, 0.8, 0.15), 0.5), e)
    box(name + "_b2", (0.34, 0.3, 0.07), (0, 0, 0.15), BREAD, e, bevel=0.025)
    return e


def cardboard_box(name, loc, rz=0.0, open_front=True):
    e = empty(name, loc)
    e.rotation_euler = (0, 0, rz)
    M = mat("cardboard", (0.62, 0.43, 0.24), 0.9)
    box(name + "_bot", (1.5, 1.1, 0.05), (0, 0, 0.025), M, e)
    box(name + "_back", (1.5, 0.05, 0.9), (0, 0.53, 0.45), M, e)
    box(name + "_l", (0.05, 1.1, 0.9), (0.73, 0, 0.45), M, e)
    box(name + "_r", (0.05, 1.1, 0.9), (-0.73, 0, 0.45), M, e)
    box(name + "_top", (1.5, 1.1, 0.05), (0, 0, 0.9), M, e)
    if not open_front:
        box(name + "_front", (1.5, 0.05, 0.9), (0, -0.53, 0.45), M, e)
    flap = box(name + "_flap", (1.5, 0.05, 0.4), (0, -0.55, 1.05), M, e)
    flap.rotation_euler = (-0.5, 0, 0)
    return e


def blanket(name, loc, parent=None, col=(0.35, 0.55, 0.95)):
    return box(name, (1.2, 0.85, 0.08), loc, mat("blanket", col, 0.95), parent, bevel=0.035)


def precip(kind="rain", xr=7.0, ymin=-1.0, ymax=3.6, n=900, zr=12.0):
    """Two stacked layers of rain streaks or snow flakes, scrolled by precip_update."""
    objs = []
    if kind == "rain":
        M = mat("rain", (0.7, 0.8, 1.0), 0.1, emit=0.9, emit_col=(0.6, 0.75, 1.0))
        sx, sz = 0.008, 0.35
    else:
        M = mat("snow", (1, 1, 1), 0.6, emit=1.2, emit_col=(0.85, 0.9, 1.0))
        sx, sz = 0.045, 0.045
    for k in range(2):
        me = bpy.data.meshes.new(kind)
        bm = bmesh.new()
        for i in range(n):
            x, y, z = random.uniform(-xr, xr), random.uniform(ymin, ymax), random.uniform(0, zr)
            res = bmesh.ops.create_cube(bm, size=1.0)
            j = random.uniform(0.6, 1.3) if kind == "snow" else 1.0
            for v in res["verts"]:
                v.co.x = v.co.x * sx * j + x
                v.co.y = v.co.y * sx * j + y
                v.co.z = v.co.z * sz * j + z
        bm.to_mesh(me); bm.free()
        o = bpy.data.objects.new(kind, me)
        o.data.materials.append(M)
        link(o)
        objs.append(o)
    return dict(objs=objs, kind=kind, zr=zr)


def precip_update(P, t, speed=None, drift=0.0):
    zr = P["zr"]
    sp = speed if speed is not None else (9.0 if P["kind"] == "rain" else 1.3)
    off = (t * sp) % zr
    o0, o1 = P["objs"]
    o0.location.z = -off
    o1.location.z = zr - off
    dx = math.sin(t * 0.7) * 0.4 + t * drift
    o0.location.x = o1.location.x = dx


def set_street(night=True, wet=True):
    """Narrow city alley: brick wall, sidewalk, street lamp, trash can."""
    if night:
        BG.inputs[0].default_value = (0.006, 0.01, 0.035, 1)
    else:
        BG.inputs[0].default_value = (0.35, 0.42, 0.5, 1)
    BG.inputs[1].default_value = 1.0
    box("asphalt", (40, 40, 0.2), (0, 0, -0.1), mat("asph", (0.07, 0.07, 0.08), 0.35 if wet else 0.8))
    box("sidewalk", (40, 4.0, 0.22), (0, 2.2, 0.11), mat("sidew", (0.4, 0.4, 0.42), 0.55 if wet else 0.85))
    BR = mat("brick", (0.55, 0.22, 0.16), 0.85)
    MO = mat("mortar", (0.75, 0.7, 0.65), 0.9)
    box("wallb", (40, 0.4, 12), (0, 4.4, 6), MO)
    for row in range(16):
        off = 0.45 if row % 2 else 0.0
        z = 0.25 + row * 0.38
        for i in range(-12, 12):
            box("brk", (0.82, 0.1, 0.32), (i * 0.9 + off, 4.17, z), BR)
    # street lamp
    POLE = mat("polec", (0.12, 0.13, 0.15), 0.4, metal=0.6)
    cyl("lpole", 0.08, 5.2, (-2.6, 3.2, 2.6), POLE)
    box("larm", (1.0, 0.1, 0.1), (-2.15, 3.2, 5.15), POLE)
    LMP = mat("lampg", (1, 0.85, 0.55), 0.3, emit=12.0 if night else 0.5, emit_col=(1, 0.78, 0.45))
    sphere("lbulb", (0.22, 0.22, 0.14), (-1.7, 3.2, 5.0), LMP)
    lamp = None
    if night:
        bpy.ops.object.light_add(type="SPOT", location=(-1.7, 3.0, 4.9))
        lamp = bpy.context.object; lamp.data.energy = 900; lamp.data.color = (1, 0.75, 0.45)
        lamp.data.spot_size = 1.5; lamp.data.spot_blend = 0.6; lamp.data.shadow_soft_size = 0.3
        lamp.rotation_euler = (0.25, 0, 0)
        bpy.ops.object.light_add(type="SUN", location=(0, 0, 10))
        sun = bpy.context.object; sun.data.energy = 0.5; sun.data.color = (0.55, 0.65, 1.0); sun.rotation_euler = (0.9, -0.3, 0.4)
        bpy.ops.object.light_add(type="AREA", location=(0, -8, 5))
        f = bpy.context.object; f.data.energy = 300; f.data.size = 8; f.data.color = (0.6, 0.7, 1.0)
        look_at(f, (0, 1, 1.2))
    else:
        bpy.ops.object.light_add(type="SUN", location=(0, 0, 10))
        sun = bpy.context.object; sun.data.energy = 2.2; sun.data.color = (0.92, 0.95, 1.0); sun.rotation_euler = (0.7, -0.2, 0.5)
        bpy.ops.object.light_add(type="AREA", location=(0, -8, 5))
        f = bpy.context.object; f.data.energy = 900; f.data.size = 10; f.data.color = (0.85, 0.9, 1.0)
        look_at(f, (0, 1, 1.2))
    # trash can + puddles
    cyl("trash", 0.45, 1.1, (3.2, 3.4, 0.77), mat("trashc", (0.25, 0.35, 0.3), 0.5, metal=0.4))
    cyl("trashlid", 0.5, 0.08, (3.2, 3.4, 1.36), mat("trashc", (0.25, 0.35, 0.3), 0.5, metal=0.4))
    if wet:
        for x, y, r in ((-1.0, -0.8, 0.9), (1.8, -1.6, 0.6)):
            cyl("puddle", r, 0.01, (x, y, 0.005), mat("puddle", (0.02, 0.03, 0.05), 0.02, metal=0.3), seg=24)
    return dict(lamp=lamp)


def pine(loc, s=1.0, snowy=True):
    e = empty("pine", loc)
    e.scale = (s,) * 3
    cyl("trunk", 0.18, 1.0, (0, 0, 0.5), mat("bark", (0.3, 0.18, 0.08), 0.9), e)
    G = mat("pineg", (0.05, 0.22, 0.12), 0.85)
    S = mat("snowc", (0.92, 0.95, 1.0), 0.7)
    for i, (r, z) in enumerate(((1.3, 1.0), (1.0, 2.0), (0.7, 2.9))):
        cyl("cone", r, 1.4, (0, 0, z + 0.7), G, e, r2=0.05, seg=8)
        if snowy:
            cyl("snowcap", r * 0.75, 0.5, (0, 0, z + 1.2), S, e, r2=0.05, seg=8)
    return e


def set_snow():
    """Snowy forest edge at night, cold blue light."""
    BG.inputs[0].default_value = (0.02, 0.03, 0.07, 1)
    BG.inputs[1].default_value = 1.0
    SN = mat("snowg", (0.85, 0.9, 1.0), 0.75)
    box("snowground", (60, 60, 0.2), (0, 0, -0.1), SN)
    random.seed(11)
    for i in range(22):
        x, y = random.uniform(-14, 14), random.uniform(-2, 16)
        sphere("drift", (random.uniform(0.8, 2.2), random.uniform(0.8, 2.0), random.uniform(0.15, 0.4)), (x, y, 0), SN, seg=16)
    for x, y, s in ((-5, 6, 1.4), (-8, 10, 1.8), (6, 7, 1.5), (9, 12, 2.0), (-2, 14, 1.7), (3, 16, 2.1), (-11, 4, 1.3), (12, 3, 1.4)):
        pine((x, y, 0), s)
    bpy.ops.object.light_add(type="SUN", location=(0, 0, 10))
    sun = bpy.context.object; sun.data.energy = 1.1; sun.data.color = (0.6, 0.72, 1.0); sun.rotation_euler = (0.8, -0.3, 0.5)
    bpy.ops.object.light_add(type="AREA", location=(0, -8, 5))
    f = bpy.context.object; f.data.energy = 420; f.data.size = 10; f.data.color = (0.6, 0.72, 1.0)
    look_at(f, (0, 0, 1.0))
    WORLD.node_tree.nodes["Background"].inputs[0].default_value = (0.03, 0.045, 0.1, 1)
    return {}


def make_leo():
    c = Char("Leo", (0.2, 0.55, 0.33), (0.25, 0.27, 0.36), 0.78, hair_messy, (0.33, 0.18, 0.08), shoes=(0.85, 0.85, 0.88))
    c.scarf = scarf("Leo_scarf", c.neck, (0, 0, 0.02))
    return c


def make_oldman():
    """Hooded stranger who turns out to be a kind old man. c.hood parts hide/show with c.set_hood()."""
    c = Char("Walt", (0.05, 0.05, 0.065), (0.09, 0.09, 0.11), 1.0, None, None, shoes=(0.05, 0.04, 0.04))
    h = c.head
    COAT = mat("coat", (0.05, 0.05, 0.065), 0.85)
    GREY = mat("greyhair", (0.75, 0.75, 0.78), 0.7)
    box("coat_skirt", (1.06, 0.6, 0.5), (0, 0, 0.88), COAT, c.body, bevel=0.06)
    for z in (1.25, 1.5, 1.75):
        sphere("button", (0.045, 0.02, 0.045), (0, -0.27, z), mat("btn", (0.5, 0.4, 0.2), 0.3, metal=0.6), c.body, seg=10)
    c.hood = [box("hood_top", (1.16, 1.12, 0.22), (0, 0.02, 0.47), COAT, h, bevel=0.09),
              box("hood_back", (1.16, 0.2, 1.05), (0, 0.5, 0.02), COAT, h, bevel=0.08),
              box("hood_l", (0.14, 1.1, 1.05), (0.54, 0.0, 0.02), COAT, h, bevel=0.06),
              box("hood_r", (0.14, 1.1, 1.05), (-0.54, 0.0, 0.02), COAT, h, bevel=0.06),
              box("hood_brim", (1.1, 0.3, 0.12), (0, -0.55, 0.37), COAT, h, bevel=0.05)]
    c.old = [box("oh_back", (1.04, 0.3, 0.5), (0, 0.33, 0.12), GREY, h, bevel=0.1),
             box("oh_l", (0.1, 0.5, 0.35), (0.5, 0.05, 0.1), GREY, h, bevel=0.04),
             box("oh_r", (0.1, 0.5, 0.35), (-0.5, 0.05, 0.1), GREY, h, bevel=0.04)]
    face = [box("beard", (0.8, 0.16, 0.24), (0, -0.4, -0.38), GREY, h, bevel=0.07)]
    for x in (0.12, -0.12):
        m = box("stache", (0.24, 0.08, 0.08), (x, -0.47, -0.1), GREY, h, bevel=0.03)
        m.rotation_euler = (0, 0.3 if x > 0 else -0.3, 0)
        face.append(m)
    for b in c.brows:
        b.data.materials[0] = GREY
    SHADE = mat("shade", (0.004, 0.004, 0.006), 1.0, spec=0.0)
    GLOW = mat("eyeglow", (0.9, 0.95, 1.0), 0.4, emit=2.2)
    c.hooded = True
    base_expr = c.expr

    def expr(kind, t):
        """While the hood is up the face is a black shadow with two pale eyes."""
        base_expr(kind, t)
        if c.hooded:
            for o in list(c.mouths.values()) + c.blush + c.tears + c.brows:
                o.hide_render = True
            for e in c.eyes:
                e.scale = (0.085, 0.03, 0.05 * (0.15 if (t * 0.4) % 1 < 0.04 else 1))
        else:
            for b in c.brows:
                b.hide_render = False
    c.expr = expr

    def set_hood(on):
        for o in c.hood:
            o.hide_render = not on
        for o in c.old:
            o.hide_render = on
        for o in face:
            o.hide_render = on
        c.hooded = on
        h.data.materials[0] = SHADE if on else SKIN
        for e in c.eyes:
            e.data.materials[0] = GLOW if on else BLACK
            for ch in e.children:
                ch.hide_render = on
        c.expr("neutral", 0)
    c.set_hood = set_hood
    set_hood(True)
    return c


def lantern(name, parent=None, loc=(0, 0, 0), energy=120, col=(1, 0.7, 0.35)):
    """Hand lantern with a real point light."""
    e = empty(name, loc, parent)
    M = mat("lanmetal", (0.12, 0.1, 0.08), 0.4, metal=0.7)
    box(name + "_base", (0.26, 0.26, 0.06), (0, 0, -0.2), M, e, bevel=0.02)
    box(name + "_cap", (0.26, 0.26, 0.06), (0, 0, 0.2), M, e, bevel=0.02)
    for x in (0.11, -0.11):
        for y in (0.11, -0.11):
            box(name + "_bar", (0.025, 0.025, 0.4), (x, y, 0), M, e)
    sphere(name + "_glow", (0.085, 0.085, 0.13), (0, 0, 0), mat("langlow", (1, 0.7, 0.3), 0.3, emit=14.0), e, seg=12)
    ld = bpy.data.lights.new(name + "_l", "POINT")
    ld.energy = energy; ld.color = col; ld.shadow_soft_size = 0.18
    lo = bpy.data.objects.new(name + "_l", ld)
    lo.location = (0, -0.25, 0.05)
    link(lo, e)
    e["light"] = lo.name
    return e


def van(name="van", col=(0.09, 0.1, 0.12)):
    """Back of a plain dark van, rear window facing -Y. Interior is lit so a face shows in the window."""
    e = empty(name)
    M = mat("vanc", col, 0.35, metal=0.3)
    D = mat("vandark", (0.02, 0.02, 0.025), 0.6)
    W, H, L = 2.5, 2.3, 4.2
    box("v_floor", (W, L, 0.12), (0, L / 2, 0.55), M, e)
    box("v_roof", (W, L, 0.12), (0, L / 2, 0.5 + H), M, e, bevel=0.05)
    for x in (W / 2, -W / 2):
        box("v_side", (0.1, L, H), (x, L / 2, 0.5 + H / 2), M, e, bevel=0.03)
    box("v_front", (W, 0.1, H), (0, L, 0.5 + H / 2), D, e)
    # rear face with one wide window opening: z 1.45..2.4, x +-0.95
    box("v_low", (W, 0.1, 0.92), (0, 0, 0.98), M, e, bevel=0.03)
    box("v_high", (W, 0.1, 0.4), (0, 0, 2.6), M, e, bevel=0.03)
    for x in (1.1, -1.1):
        box("v_post", (0.3, 0.1, 1.0), (x, 0, 1.92), M, e)
    box("v_seam", (0.03, 0.03, 0.9), (0, -0.05, 0.98), D, e)
    box("v_bump", (W + 0.1, 0.25, 0.2), (0, -0.1, 0.5), mat("vbump", (0.2, 0.2, 0.22), 0.5), e, bevel=0.05)
    box("v_plate", (0.6, 0.03, 0.2), (0, -0.07, 0.8), mat("vplate", (0.8, 0.8, 0.75), 0.5), e, bevel=0.01)
    for x in (1.05, -1.05):
        box("v_tail", (0.2, 0.06, 0.4), (x, -0.05, 1.15), mat("vtail", (1, 0.05, 0.03), 0.3, emit=5.0), e, bevel=0.03)
        for y in (0.7, L - 0.7):
            cyl("v_wheel", 0.42, 0.3, (x, y, 0.42), D, e, rot=(0, math.pi / 2, 0))
    ld = bpy.data.lights.new("v_in", "POINT")
    ld.energy = 95; ld.color = (1, 0.8, 0.55); ld.shadow_soft_size = 0.3
    lo = bpy.data.objects.new("v_in", ld); lo.location = (0.3, 0.35, 2.5)
    link(lo, e)
    return e


def crate(name, loc, size=(1.7, 1.4, 1.35)):
    """Wire dog crate, bars on the front (-Y) and sides."""
    e = empty(name, loc)
    M = mat("wire", (0.45, 0.47, 0.5), 0.35, metal=0.8)
    w, d, h = size
    box(name + "_bot", (w, d, 0.08), (0, 0, 0.04), mat("cratebot", (0.12, 0.13, 0.15), 0.6), e)
    for z in (0.08, h):
        for y in (-d / 2, d / 2):
            box(name + "_e", (w, 0.05, 0.05), (0, y, z), M, e)
        for x in (-w / 2, w / 2):
            box(name + "_e", (0.05, d, 0.05), (x, 0, z), M, e)
    n = 7
    for i in range(n + 1):
        x = -w / 2 + w * i / n
        for y in (-d / 2, d / 2):
            box(name + "_b", (0.028, 0.028, h), (x, y, h / 2), M, e)
    for i in range(1, 5):
        for x in (-w / 2, w / 2):
            box(name + "_b", (0.028, 0.028, h), (x, -d / 2 + d * i / 5, h / 2), M, e)
    return e


def fireplace(loc=(0, 3.6, 0)):
    """Brick fireplace with a flickering fire. Returns update(t)."""
    e = empty("fireplace", loc)
    BR = mat("fbrick", (0.5, 0.2, 0.14), 0.9)
    box("fp_l", (0.5, 0.7, 1.7), (-1.05, 0, 0.85), BR, e, bevel=0.04)
    box("fp_r", (0.5, 0.7, 1.7), (1.05, 0, 0.85), BR, e, bevel=0.04)
    box("fp_t", (2.6, 0.7, 0.6), (0, 0, 1.95), BR, e, bevel=0.04)
    box("fp_ch", (1.9, 0.55, 5), (0, 0.05, 4.7), BR, e, bevel=0.04)
    box("fp_m", (3.0, 0.95, 0.16), (0, -0.05, 2.3), mat("mantel", (0.3, 0.16, 0.08), 0.6), e, bevel=0.03)
    box("fp_b", (1.7, 0.1, 1.7), (0, 0.3, 0.85), mat("soot", (0.03, 0.02, 0.02), 0.95), e)
    for x, r in ((-0.2, 0.3), (0.2, -0.3)):
        cyl("log", 0.1, 1.0, (x, -0.05, 0.14), mat("bark", (0.3, 0.18, 0.08), 0.9), e, seg=12, rot=(0, math.pi / 2, r))
    fl = [cyl("fire", 0.2 - 0.03 * abs(i), 0.75 - 0.12 * abs(i), (i * 0.2, -0.05, 0.5 - 0.05 * abs(i)),
              mat("firec", (1.0, 0.35 + 0.08 * (i % 2), 0.05), 0.5, emit=7.0), e, r2=0.01, seg=10) for i in (-2, -1, 0, 1, 2)]
    ld = bpy.data.lights.new("fire_l", "POINT")
    ld.color = (1, 0.5, 0.18); ld.shadow_soft_size = 0.35
    lo = bpy.data.objects.new("fire_l", ld); lo.location = (0, -0.75, 0.8)
    link(lo, e)

    def up(t):
        for i, f in enumerate(fl):
            f.scale = (1, 1, 1 + 0.25 * math.sin(t * 11 + i * 1.7) + 0.1 * math.sin(t * 23 + i))
        ld.energy = 330 * (1 + 0.12 * math.sin(t * 13) + 0.07 * math.sin(t * 29))
    return up


def poster(name, path, w=0.95, h=1.25, parent=None, loc=(0, 0, 0)):
    """Sheet of paper with a picture on the side facing -Y."""
    e = empty(name, loc, parent)
    plane(name + "_f", w, h, (0, -0.006, 0), img_mat(name + "_m", path, emit=0.25), parent=e)
    box(name + "_b", (w, 0.008, h), (0, 0.0, 0), mat("paperb", (0.9, 0.88, 0.8), 0.9), e)
    return e


def scale_lights(k):
    """Dim or brighten every light already in the scene."""
    for o in SC.collection.objects:
        if o.type == "LIGHT":
            o.data.energy *= k


def day_window():
    """Turn set_interior's night window into a sunny one."""
    plane("dayglass", 2.3, 1.9, (2.6, 3.715, 3.2), mat("dayg", (0.45, 0.75, 1.0), 0.3, emit=1.6, emit_col=(0.45, 0.75, 1.0)))


def set_day_town(houses=True, seed=2):
    """Bright sunny suburb: lawn, road, colourful houses, round trees, puffy clouds."""
    BG.inputs[0].default_value = (0.36, 0.64, 1.0, 1)
    BG.inputs[1].default_value = 1.8
    box("lawn", (160, 160, 0.2), (0, 0, -0.1), mat("lawn", (0.15, 0.46, 0.11), 0.9))
    box("road", (160, 5, 0.04), (0, 9, 0.0), mat("dasph", (0.2, 0.2, 0.23), 0.9))
    for i in range(-14, 15):
        box("dash", (1.6, 0.16, 0.02), (i * 4, 9, 0.03), mat("dash", (0.95, 0.95, 0.9), 0.7))
    box("path", (2.0, 7, 0.03), (0, 3.4, 0.0), mat("path", (0.8, 0.76, 0.68), 0.9))
    rnd = random.Random(seed)
    cols = [(0.95, 0.75, 0.3), (0.9, 0.42, 0.38), (0.45, 0.7, 0.9), (0.95, 0.92, 0.85), (0.6, 0.8, 0.55)]
    if houses:
        for row, y in enumerate((16, 27, 38, -14, -25)):
            for i in range(-4, 5):
                x = i * 8.5 + (4 if row % 2 else 0)
                c = (i + row * 2) % 5
                box("house", (5.4, 4.6, 3.6), (x, y, 1.8), mat(f"dh{c}", cols[c], 0.8), bevel=0.05)
                r = cyl("roof", 4.3, 2.2, (x, y, 4.7), mat(f"rf{c % 3}", ((0.5, 0.16, 0.12), (0.25, 0.28, 0.4), (0.45, 0.28, 0.16))[c % 3], 0.85), r2=0.3, seg=4)
                r.rotation_euler = (0, 0, math.pi / 4)
                box("door", (0.9, 0.1, 1.8), (x, y - 2.33, 0.9), mat("doorc", (0.4, 0.22, 0.12), 0.6), bevel=0.02)
                for wx in (-1.7, 1.7):
                    box("dwin", (1.1, 0.1, 1.1), (x + wx, y - 2.33, 2.1), mat("dwinc", (0.65, 0.88, 1.0), 0.2), bevel=0.02)
        for i in range(26):
            x, y = rnd.uniform(-32, 32), rnd.choice((5.2, 12.8, 21.5, 32.5, -8.5, -19.5)) + rnd.uniform(-0.6, 0.6)
            if abs(x) < 4 and y < 8:
                continue
            h = rnd.uniform(0.9, 1.5)
            cyl("dtrunk", 0.18 * h, 1.5 * h, (x, y, 0.75 * h), mat("bark2", (0.42, 0.25, 0.12), 0.9), seg=10)
            sphere("dtree", (1.0 * h, 1.0 * h, 1.05 * h), (x, y, 2.1 * h), mat("leaf", (0.16, 0.5, 0.14), 0.9), seg=14)
    CL = mat("cloud", (1, 1, 1), 0.9, emit=0.5)
    for i in range(16):
        x, y, z = rnd.uniform(-40, 40), rnd.uniform(45, 75), rnd.uniform(14, 40)
        for k in range(3):
            sphere("cl", (rnd.uniform(2, 3.6), 1.6, rnd.uniform(1.2, 2.0)), (x + (k - 1) * 2.4, y, z + (0.6 if k == 1 else 0)), CL, seg=14)
    bpy.ops.object.light_add(type="SUN", location=(0, 0, 10))
    sun = bpy.context.object; sun.data.energy = 6.0; sun.data.color = (1, 0.9, 0.75); sun.data.angle = 0.04; sun.rotation_euler = (0.75, 0.25, 0.4)
    bpy.ops.object.light_add(type="AREA", location=(-3, -10, 6))
    f = bpy.context.object; f.data.energy = 1100; f.data.size = 10; f.data.color = (1.0, 0.86, 0.72)
    look_at(f, (0, 0, 1.5))


def elastic(t, t0, a, b, dur=0.55):
    """Cartoon pop from a to b starting at t0: fast overshoot, then wobble to rest."""
    u = (t - t0) / dur
    if u <= 0:
        return a
    return b + (a - b) * math.exp(-5.5 * u) * math.cos(13 * u)


def make_milo():
    """Recurring kid of the 'EVERY ...' comedy series."""
    return Char("Milo", (0.42, 0.2, 0.9), (0.12, 0.14, 0.3), 0.78, hair_messy, (0.05, 0.035, 0.03), shoes=(1, 1, 1))


def make_milo_mom():
    return Char("MiloMom", (0.05, 0.62, 0.58), (0.92, 0.88, 0.8), 0.98, hair_mom, (0.22, 0.09, 0.04), shoes=(0.9, 0.3, 0.3))


def run(build, DUR):
    S = build(SHOT)
    if STILL is not None:
        os.makedirs(os.path.join(ROOT, "stills"), exist_ok=True)
        S["up"](STILL)
        SC.render.filepath = os.path.join(ROOT, f"stills/S{SHOT}_{STILL:.1f}.png")
        bpy.ops.render.render(write_still=True)
        return
    out = os.path.join(ROOT, f"renders/S{SHOT}")
    os.makedirs(out, exist_ok=True)
    n = int(round(DUR[SHOT] * FPS))
    for f in range(n):
        p = os.path.join(out, f"{f:05d}.png")
        if os.path.exists(p):
            continue
        S["up"](f / FPS)
        SC.render.filepath = p
        bpy.ops.render.render(write_still=True)
        print(f"S{SHOT} frame {f+1}/{n}", flush=True)
