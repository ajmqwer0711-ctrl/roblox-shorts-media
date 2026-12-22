"""Modern Korean home kit: grandma with a perm and flowery trousers, an electric fan with a personality, bedroom with a
mother-of-pearl wardrobe, low table, taegeuk paper fan.  `from korea_home import *` re-exports joseon + comedy + lib3d."""
from joseon import *  # noqa: F401,F403
import numpy as np
from mathutils import Euler, Matrix, Vector
from PIL import Image


def floral(name, base, cols, scale=3.2, size=0.24, rough=0.85):
    """Cloth with scattered flowers (procedural)."""
    if name in bpy.data.materials: return bpy.data.materials[name]
    m = mat(name, base, rough); nt = m.node_tree; N, L = nt.nodes, nt.links; b = next(n for n in N if n.type == "BSDF_PRINCIPLED")
    tc = N.new("ShaderNodeTexCoord"); v = N.new("ShaderNodeTexVoronoi"); v.inputs["Scale"].default_value = scale; L.new(tc.outputs["Object"], v.inputs["Vector"])
    r = N.new("ShaderNodeValToRGB"); r.color_ramp.interpolation = "CONSTANT"; e = r.color_ramp.elements; e[0].color = (1.0, 0.85, 0.2, 1); e[1].position = size * 0.35; e[1].color = (1, 1, 1, 1); q = e.new(size); q.color = (0, 0, 0, 1)
    pick = N.new("ShaderNodeValToRGB"); pick.color_ramp.interpolation = "CONSTANT"; pe = pick.color_ramp.elements; pe[0].color = (*cols[0], 1); pe[1].position = 0.5; pe[1].color = (*cols[1 % len(cols)], 1)
    if len(cols) > 2: x = pe.new(0.75); x.color = (*cols[2], 1)
    sep = N.new("ShaderNodeSeparateColor"); L.new(v.outputs["Color"], sep.inputs[0]); L.new(sep.outputs[0], pick.inputs[0]); L.new(v.outputs["Distance"], r.inputs[0])
    lt = N.new("ShaderNodeMath"); lt.operation = "LESS_THAN"; lt.inputs[1].default_value = size; L.new(v.outputs["Distance"], lt.inputs[0])
    ct = N.new("ShaderNodeMath"); ct.operation = "LESS_THAN"; ct.inputs[1].default_value = size * 0.35; L.new(v.outputs["Distance"], ct.inputs[0])
    a = N.new("ShaderNodeMix"); a.data_type = "RGBA"; a.inputs[6].default_value = (*base, 1); L.new(pick.outputs[0], a.inputs[7]); L.new(lt.outputs[0], a.inputs[0])
    c = N.new("ShaderNodeMix"); c.data_type = "RGBA"; c.inputs[7].default_value = (1.0, 0.82, 0.15, 1); L.new(a.outputs[2], c.inputs[6]); L.new(ct.outputs[0], c.inputs[0]); L.new(c.outputs[2], b.inputs["Base Color"]); return m


def ghost(name, col, k=0.3, e=0.0):
    """See-through material (k = how solid)."""
    if name in bpy.data.materials: return bpy.data.materials[name]
    m = mat(name, col, 0.6, emit=e); nt = m.node_tree; o = next(n for n in nt.nodes if n.type == "OUTPUT_MATERIAL"); s = o.inputs[0].links[0].from_socket; t = nt.nodes.new("ShaderNodeBsdfTransparent"); x = nt.nodes.new("ShaderNodeMixShader")
    x.inputs[0].default_value = k; nt.links.new(t.outputs[0], x.inputs[1]); nt.links.new(s, x.inputs[2]); nt.links.new(x.outputs[0], o.inputs[0]); return m


# ---------------- grandma ----------------
GREY = (0.5, 0.49, 0.55)


def hair_perm(c, m):
    """The one and only grandma perm: tight round curls."""
    h = c.head; r = random.Random(4); box("pm0", (1.0, 0.86, 0.3), (0, 0.06, 0.34), m, h, bevel=0.14, seg=4); box("pmb", (1.0, 0.3, 0.72), (0, 0.33, 0.06), m, h, bevel=0.12, seg=4)
    P = [(0.46 * math.cos(a) * 1.08, 0.04 + 0.42 * math.sin(a), 0.42) for a in [i * math.tau / 13 for i in range(13)]] + [(0.27 * math.cos(a), 0.05 + 0.26 * math.sin(a), 0.6) for a in [i * math.tau / 7 for i in range(7)]] + [(0, 0.05, 0.68)]
    P += [(x, y, z) for x in (0.54, -0.54) for y, z in ((-0.1, 0.24), (0.14, 0.22), (0.02, 0.06), (0.25, 0.02))] + [(x, 0.46, z) for x in (-0.33, 0, 0.33) for z in (0.3, 0.05, -0.2)]
    for x, y, z in P: q = r.uniform(0.17, 0.21); sphere("curl", (q, q, q * 0.92), (x, y, z), m, h, seg=14)


def make_halmi(hair=GREY, s=0.76, vest=(0.05, 0.45, 0.42), name="Halmi"):
    """Small, round-haired and not to be argued with. Has .fan (paper fan in the hand), .tucked (paper fan in the waistband), .patches(n) (turns of bandage on the wrist)."""
    c = Char(name, (0.98, 0.72, 0.8), (0.36, 0.08, 0.5), s, hair_perm, hair, shoes=(0.96, 0.3, 0.45)); reskin(c, KSKIN); F = floral("momppe", (0.32, 0.06, 0.46), ((1.0, 0.3, 0.5), (1.0, 0.75, 0.2), (0.4, 0.85, 0.9)), 5.0, 0.2)
    for p in c.hip.values():
        for o in p.children:
            if "_leg" in o.name: o.data.materials[0] = F; o.scale = (1.1, 1.12, 1)
    V = mat("vest" + str(vest), vest, 0.9); box("vb", (1.06, 0.58, 0.98), (0, 0.0, 1.49), V, c.body, bevel=0.09); box("vs", (0.16, 0.04, 0.95), (0, -0.29, 1.5), mat(name + "top", (0.98, 0.72, 0.8), 0.6), c.body, bevel=0.01)
    for z in (1.22, 1.5, 1.78): box("vq", (1.075, 0.595, 0.018), (0, 0, z), mat("vq" + str(vest), tuple(v * 0.55 for v in vest), 0.9), c.body)
    for sd in "LR": box("slv", (0.5, 0.53, 0.42), (0, 0, -0.38), mat(name + "top", (0.98, 0.72, 0.8), 0.6), c.sh[sd], bevel=0.06)
    BD, LN = mat("wrap", (0.97, 0.95, 0.9), 0.85, emit=0.08), mat("wrapl", (0.72, 0.66, 0.58), 0.9); c.patch = []
    for i in range(4):  # a bandage round the wrist, one more turn each time
        w = box("pat", (0.535, 0.565, 0.085), (0, 0, -0.63 - 0.075 * i), BD, c.sh["R"], bevel=0.02); w.rotation_euler = (0.05 * (-1) ** i, 0.07 * (-1) ** i, 0); box("patl", (0.54, 0.57, 0.01), (0, 0, -0.04), LN, w); c.patch.append(w)
    style2(mega(c), (0.12, 0.06, 0.04), lash=False, k=(1.3, 1.1)); c.fan = paper_fan(c.sh["R"], (0, -0.12, -0.95)); c.fan.rotation_euler = (math.pi, 0, 0); c.tucked = paper_fan(c.body, (0.3, -0.36, 1.0)); c.tucked.scale = (0.72,) * 3; c.tucked.rotation_euler = (0, 0.42, 0)
    show(c.fan, False); show(c.tucked, False)

    def patches(n):
        for i, o in enumerate(c.patch): [setattr(q, "hide_render", i >= n) for q in (o, *o.children)]
    c.patches = patches; patches(0); f0 = c.face

    def face(kind, t=0.0, look=(0, 0)):
        f0(kind, t, look)
        for b in c.blush: b.hide_render = False
    c.face = face; return c


def wave_fan(c, fan, rot, grip=(0, -0.12, -0.93)):
    """Holds a paper fan in c's right hand with its own world direction, so the picture side can face the camera. Call after posing."""
    bpy.context.view_layer.update(); M = c.sh["R"].matrix_world; fan.matrix_world = Matrix.LocRotScale(M @ Vector(grip), Euler(rot), (0.9 * M.to_scale().x,) * 3)


def squint(c, k=0.35):
    """Western-duel eyes: only a slit open. Call after face()."""
    for e in c.eyes: e.scale = (e.scale[0] * 1.08, e.scale[1], e.scale[2] * k)
    for b, s in zip(c.brows, (1, -1)): b.location.z = 0.165; b.rotation_euler = (0, -0.18 * s, 0); b.scale = (1.7, 1.6, 1.8)


def sleep_eyes(c):
    """Gives c two soft closed-eye curves; use shut(c) after face()."""
    c.lids = [arc_curve("sleepeye", [(x - 0.1, -0.462, 0.035), (x, -0.468, -0.03), (x + 0.1, -0.462, 0.035)], BLACK, c.head, 0.021) for x in (0.21, -0.21)]
    for a in c.lids: a.hide_render = True
    return c


def shut(c, both=True, smile=False):
    """Fast asleep: closed eyes (both=False leaves c's left eye, eyes[1], as it is)."""
    if not hasattr(c, "lids"): sleep_eyes(c)
    c.face("happy" if smile else "neutral", 0.5)
    for i, (e, a) in enumerate(zip(c.eyes, c.lids)):
        off = both or i == 0; a.hide_render = not off
        if off: show(e, False)


def wake(c):
    """Open the eyes again (call before face())."""
    for a in getattr(c, "lids", []): a.hide_render = True
    for e in c.eyes: show(e, True)


# ---------------- fans ----------------
def paper_fan(parent=None, loc=(0, 0, 0), s=1.0):
    """Round paper fan with the three-colour swirl. Local origin = grip, fan points up +z, face -y."""
    p = os.path.join(ROOT, "tex"); os.makedirs(p, exist_ok=True); p += "/taegeuk.png"
    if not os.path.exists(p):
        n = 512; y, x = np.mgrid[0:n, 0:n] / (n / 2) - 1; r = np.hypot(x, y); a = np.arctan2(y, x) + 2.4 * r; i = np.floor(((a / math.tau) % 1) * 3).astype(int) % 3
        im = np.array([(214, 24, 38), (22, 70, 190), (250, 196, 30)], np.uint8)[i]; im[r > 0.93] = (250, 240, 215); Image.fromarray(im).save(p)
    e = empty("pfan", loc, parent); e.scale = (s,) * 3; M = img_mat("taegeukm", p); W = mat("pfw", (0.75, 0.52, 0.28), 0.6)
    cyl("pfs", 0.035, 0.62, (0, 0, 0.12), W, e, seg=10); d = cyl("pfd", 0.4, 0.02, (0, 0, 0.72), mat("pfr", (0.96, 0.9, 0.75), 0.8), e, rot=(math.pi / 2, 0, 0), seg=40); d.scale = (1, 1.06, 1)
    for y, rz in ((-0.013, 0), (0.013, math.pi)): plane("pfp", 0.74, 0.78, (0, y, 0.72), ghost_disc(M), rot=(0, 0, rz), parent=e)
    return e


def ghost_disc(M):
    """Cut the picture to a circle (transparent outside)."""
    if M.get("disc"): return M
    nt = M.node_tree; N, L = nt.nodes, nt.links; o = next(n for n in N if n.type == "OUTPUT_MATERIAL"); s = o.inputs[0].links[0].from_socket; tc = N.new("ShaderNodeTexCoord"); d = N.new("ShaderNodeVectorMath"); d.operation = "DISTANCE"; d.inputs[1].default_value = (0.5, 0.5, 0)
    L.new(tc.outputs["UV"], d.inputs[0]); g = N.new("ShaderNodeMath"); g.operation = "GREATER_THAN"; g.inputs[1].default_value = 0.485; L.new(d.outputs["Value"], g.inputs[0]); x = N.new("ShaderNodeMixShader"); t = N.new("ShaderNodeBsdfTransparent")
    L.new(g.outputs[0], x.inputs[0]); L.new(s, x.inputs[1]); L.new(t.outputs[0], x.inputs[2]); L.new(x.outputs[0], o.inputs[0]); M["disc"] = 1; return M


class EFan:
    """Electric fan. up(t, on, pan, tilt): on 0..1 = blade speed and red eyes; .button = where a toe has to land (local)."""

    def __init__(self, loc=(0, 0, 0), s=1.0, col=(0.35, 0.8, 0.82), h=1.3):
        r = self.root = empty("efan", loc); r.scale = (s,) * 3; B = mat("fanb", (0.93, 0.93, 0.88), 0.35); C = mat("fanc" + str(col), col, 0.35); G = mat("fang_", (0.88, 0.9, 0.9), 0.3, metal=0.3); self.h = h
        cyl("fb", 0.5, 0.13, (0, 0, 0.065), B, r, r2=0.44, seg=32); cyl("fp", 0.06, h - 0.1, (0, 0.02, h / 2), B, r, seg=14); self.keys = []
        for i, k in enumerate(((0.92, 0.1, 0.12), (0.3, 0.65, 0.9), (0.3, 0.65, 0.9), (0.3, 0.65, 0.9))): self.keys.append(box("fk", (0.13, 0.15, 0.09), (-0.235 + 0.157 * i, -0.27, 0.155), mat("fk" + str(k), k, 0.4), r, bevel=0.02))
        self.neck = empty("fn", (0, 0.05, h), r); n = self.neck; cyl("fm", 0.2, 0.34, (0, 0.24, 0), B, n, r2=0.14, rot=(math.pi / 2, 0, 0), seg=24); self.spin = empty("fs", (0, -0.03, 0), n)
        for i in range(5):
            q = empty("fbl", (0, 0, 0), self.spin); q.rotation_euler = (0, i * math.tau / 5, 0); b = sphere("bl", (0.17, 0.025, 0.24), (0.05, 0, 0.32), C, q, seg=18); b.rotation_euler = (0, 0.3, 0.45)
        self.blur = cyl("fblur", 0.57, 0.02, (0, -0.03, 0), ghost("fblur" + str(col), col, 0.38), n, rot=(math.pi / 2, 0, 0), seg=36)
        for y in (-0.15, 0.1): ring("cg", 0.63, (0, y, 0), G, n, 0.022)
        ring("cg", 0.4, (0, -0.19, 0), G, n, 0.009); ring("cg", 0.635, (0, -0.02, 0), G, n, 0.012)
        for i in range(20):
            a = i * math.tau / 20; w = cyl("cw", 0.0085, 0.47, (0.39 * math.sin(a), -0.175, 0.39 * math.cos(a)), G, n, seg=6); w.rotation_euler = (0, a, 0)
        cyl("cap", 0.17, 0.06, (0, -0.2, 0), C, n, rot=(math.pi / 2, 0, 0), seg=28); self.eyes = [box("fe", (0.095, 0.02, 0.05), (0.065 * x, -0.238, 0.015), mat("fled", (1.0, 0.02, 0.02), 0.5, emit=6.0), n, bevel=0.012) for x in (1, -1)]
        self.off = [box("fo", (0.095, 0.02, 0.012), (0.065 * x, -0.238, 0.0), mat("fled0", (0.1, 0.02, 0.02), 0.5), n) for x in (1, -1)]; self.a = 0.0; self.up(0, 0)

    def up(self, t, on=1.0, pan=0.0, tilt=0.0, mean=1.0):
        self.spin.rotation_euler.y = t * 21.0 if on > 0.8 else 4.0 * t * on + self.a; self.blur.hide_render = on < 0.8; self.neck.rotation_euler = (tilt, 0, pan)
        for e, x in zip(self.eyes, (1, -1)): e.hide_render = on < 0.5; e.rotation_euler = (0, -0.42 * x * mean, 0)
        for o in self.off: o.hide_render = on >= 0.5
        for i, k in enumerate(self.keys): k.location.z = 0.155 - (0.045 if (i == 3 and on > 0.5) or (i == 0 and on <= 0.5) else 0)


# ---------------- rooms ----------------
def pearl_wardrobe(loc, w=2.4, h=3.4):
    """Black lacquer wardrobe with mother-of-pearl flowers and cranes."""
    e = empty("ward", loc); K = mat("lacq", (0.018, 0.012, 0.014), 0.18); box("wb", (w, 0.8, h), (0, 0, h / 2), K, e, bevel=0.03); r = random.Random(9); G = mat("brass", (0.95, 0.65, 0.2), 0.3, metal=0.8)
    M = [mat("prl" + str(i), c, 0.25, emit=0.35) for i, c in enumerate(((0.75, 0.95, 0.95), (0.95, 0.75, 0.9), (0.8, 0.9, 0.7)))]
    for d in (-1, 1):
        cx = d * w / 4
        for z0 in (0.85, 1.75, 2.6):
            x0 = cx + r.uniform(-0.15, 0.15)
            for k in range(5): a = k * math.tau / 5; sphere("ptl", (0.075, 0.012, 0.075), (x0 + 0.1 * math.sin(a), -0.405, z0 + 0.1 * math.cos(a)), M[(k + d) % 2], e, seg=10)
            sphere("ptc", (0.045, 0.014, 0.045), (x0, -0.408, z0), M[2], e, seg=10)
            for k in range(4): q = box("lf", (0.03, 0.01, 0.17), (x0 + r.uniform(-0.28, 0.28), -0.404, z0 - 0.3 + r.uniform(-0.12, 0.1)), M[2], e); q.rotation_euler = (0, r.uniform(-1.1, 1.1), 0)
        cyl("wk", 0.05, 0.06, (0.09 * d, -0.42, h * 0.5), G, e, rot=(math.pi / 2, 0, 0), seg=14)
    box("wl", (0.02, 0.02, h - 0.1), (0, -0.405, h / 2), G, e); return e


def window(loc=(0, 3.02, 2.7), w=1.9, h=1.9, night_=True):
    """Window with sky behind; returns the moon (move its x/z)."""
    F = mat("winf", (0.9, 0.86, 0.78), 0.5); x, y, z = loc
    for a, b, c, d in ((w + 0.3, 0.16, 0, h / 2 + 0.07), (w + 0.3, 0.16, 0, -h / 2 - 0.07), (0.16, h, w / 2 + 0.07, 0), (0.16, h, -w / 2 - 0.07, 0)): box("wf", (a, 0.2, b), (x + c, y - 0.06, z + d), F, bevel=0.02)
    plane("wsky", w, h, (x, y + 0.004, z), mat("wsky" + str(night_), (0.05, 0.09, 0.32) if night_ else (0.55, 0.85, 1.0), 1, emit=0.6 if night_ else 1.6)); m = None
    if night_: m = sphere("wmoon", (0.27, 0.02, 0.27), (x + 0.4, y - 0.02, z + 0.4), mat("wmoon", (1.0, 0.95, 0.78), 1, emit=2.4), None)
    return m


def bedroom(fill=150, moon=170, warm=0, wall=(0.4, 0.62, 0.6), win=(-1.05, 3.02, 3.0), ward=True, amb=0.8, day=False):
    """Grandma's room. Night: blue moonlight. Returns the moon."""
    BG.inputs[0].default_value = (0.05, 0.07, 0.16, 1) if not day else (0.85, 0.9, 1.0, 1); BG.inputs[1].default_value = amb; W = mat("wallp" + str(wall), wall, 0.95); box("floor", (16, 16, 0.2), (0, 0, -0.1), mat("jang", (0.78, 0.55, 0.24), 0.35)); box("wall", (16, 0.3, 11), (0, 3.2, 5.0), W)
    box("bb", (16, 0.1, 0.22), (0, 3.02, 0.11), mat("bboard", (0.45, 0.28, 0.14), 0.6)); r = random.Random(2); Q = mat("wallq" + str(wall), tuple(min(1, v * 1.18) for v in wall), 0.95)
    for i in range(7): box("ws", (0.05, 0.02, 11), (-3.9 + 1.3 * i, 3.045, 5), Q)
    m = window(win, night_=not day)
    if ward: pearl_wardrobe((1.35, 2.62, 0))
    lamp("AREA", (-1.5, -6.5, 5.0), fill, (0.72, 0.8, 1.0) if not day else (1.0, 0.95, 0.88), (0, 0, 1.4), 5)
    if moon: lamp("AREA", (win[0] - 0.6, 1.9, win[2] + 1.6), moon, (0.62, 0.76, 1.0) if not day else (1.0, 0.92, 0.75), (0.4, 0.2, 0.4), 1.6)
    if warm: lamp("AREA", (2.6, -3.5, 3.4), warm, (1.0, 0.72, 0.45), (0, 0, 1.3), 2.5)
    return m


def bedding(x=0.0, y=0.6, quilt=True):
    """Floor mattress, pillow and grandma's peony quilt. The head goes to (x, y+1.0, 0.55)."""
    box("yo", (1.7, 3.5, 0.2), (x, y - 0.7, 0.1), mat("yo", (0.93, 0.9, 0.95), 0.95), bevel=0.08); box("pil", (1.15, 0.55, 0.34), (x, y + 1.08, 0.36), mat("pilw", (0.98, 0.96, 0.9), 0.9), bevel=0.14); q = None
    if quilt:
        q = box("quilt", (1.86, 2.55, 0.5), (x, y - 1.02, 0.36), floral("peony", (0.95, 0.32, 0.5), ((1.0, 0.9, 0.92), (1.0, 0.72, 0.3), (0.98, 0.95, 0.75)), 2.3, 0.3), bevel=0.2, seg=5); box("qh", (1.88, 0.42, 0.54), (x, y + 0.2, 0.37), mat("qhem", (0.25, 0.7, 0.75), 0.9), bevel=0.2, seg=5)
    return q


def low_table(loc=(0, 0, 0), food=True):
    """Round breakfast table with rice, soup and kimchi."""
    e = empty("bap", loc); W = mat("bapw", (0.5, 0.22, 0.08), 0.35); cyl("bt", 1.05, 0.09, (0, 0, 0.72), W, e, seg=40); [cyl("bl", 0.06, 0.7, (0.7 * x, 0.7 * y, 0.35), W, e, seg=10) for x in (1, -1) for y in (1, -1)]
    if food:
        S = mat("steel", (0.8, 0.82, 0.85), 0.2, metal=0.9)
        for x, y, r, c, k in ((-0.45, -0.35, 0.2, (0.98, 0.97, 0.94), 1), (0.45, -0.35, 0.2, (0.98, 0.97, 0.94), 1), (0, 0.05, 0.26, (0.75, 0.25, 0.08), 0), (0.42, 0.35, 0.17, (0.9, 0.12, 0.05), 1), (-0.42, 0.35, 0.17, (0.3, 0.6, 0.15), 1), (0, 0.55, 0.17, (1.0, 0.8, 0.2), 1)):
            cyl("bw", r * 0.75, 0.15, (x, y, 0.84), S, e, r2=r, seg=24); sphere("fd", (r * 0.86, r * 0.86, 0.09 if k else 0.02), (x, y, 0.91), mat("fd" + str(c), c, 0.7), e, seg=16)
    return e


def make_boy(s=0.98, name="Min", top=(0.97, 0.97, 0.95), pants=(0.12, 0.3, 0.75)):
    """Teenager in a vest and shorts."""
    c = Char(name, top, pants, s, hair_messy, (0.05, 0.035, 0.03), shoes=(0.98, 0.7, 0.5)); reskin(c, KSKIN); K = KSKIN
    for sd in "LR":
        for o in c.hip[sd].children:
            if "_leg" in o.name: box("shin", (0.46, 0.47, 0.42), (0, 0, -0.63), K, c.hip[sd], bevel=0.05); o.scale = (1.06, 1.06, 0.62); o.location.z = -0.27
            if "_shoe" in o.name: o.data.materials[0] = K
        for o in c.sh[sd].children:
            if "_sleeve" in o.name: o.data.materials[0] = K if sd in "LR" and top[0] > 0.9 else o.data.materials[0]
    return style2(mega(c), (0.25, 0.12, 0.05), lash=False)


def head_only(c):
    """For people under a quilt: keep the head, hide the rest."""
    keep = set(c.neck.children_recursive)
    for o in c.body.children_recursive:
        if o not in keep: o.hide_render = True


def clock(loc=(0, 0, 0), s=1.0, parent=None):
    """Glowing alarm clock; set(text)."""
    e = empty("clk", loc, parent); e.scale = (s,) * 3; box("cb", (1.7, 0.6, 0.85), (0, 0, 0.42), mat("clkb", (0.85, 0.12, 0.15), 0.35), e, bevel=0.14, seg=5); box("cs", (1.42, 0.06, 0.58), (0, -0.3, 0.43), mat("clks", (0.01, 0.02, 0.015), 0.3), e, bevel=0.04); T = {}

    def set_(txt):
        for k, o in T.items(): o.hide_render = k != txt
        if txt not in T: T[txt] = text_obj("ct", txt, 0.46, (0, -0.34, 0.43), mat("clkt", (0.1, 1.0, 0.3), 1, emit=1.5), parent=e)
    return e, set_
