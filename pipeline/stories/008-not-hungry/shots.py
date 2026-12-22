"""Story 008 - HE SAID HE WASN'T HUNGRY. A dad gives everything away; 25 years later it comes back.
Quiet details to find: dad's plate is always empty, his sweater gets one more patch each scene, and the grown son wears that same sweater."""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", ".."))
from comedy import *  # noqa: F401,F403

DUR = [1.5, 1.2, 1.6, 1.4, 1.4, 1.2, 2.2, 1.3, 1.6, 1.1, 1.5, 1.3, 1.8]
BLUE = (0.13, 0.36, 0.72); GINGER = (0.72, 0.24, 0.04); CLOTH = (0.1, 0.45, 0.5)
PATCH = [((-0.27, -0.272, 1.72), (1.0, 0.75, 0.15)), ((0.25, -0.272, 1.3), (0.9, 0.3, 0.3)), ((-0.2, -0.272, 1.2), (0.3, 0.75, 0.4)), ((0.28, -0.272, 1.74), (0.95, 0.9, 0.85))]


def patches(c, n):
    for (loc, col) in PATCH[:n]:
        box("patch", (0.26, 0.03, 0.26), loc, mat("pt" + str(col), col, 0.9), c.body, bevel=0.01).rotation_euler = (0, 0.12, 0)
        for dx, dz in ((0.13, 0), (-0.13, 0), (0, 0.13), (0, -0.13)):
            box("stitch", (0.05 if dz == 0 else 0.02, 0.02, 0.02 if dz == 0 else 0.05), (loc[0] + dx, loc[1] - 0.012, loc[2] + dz), BLACK, c.body)


def stache(c, col):
    M = mat(c.name + "stache", col, 0.7)
    for x in (0.115, -0.115):
        box("st", (0.25, 0.09, 0.085), (x, -0.475, -0.1), M, c.head, bevel=0.03).rotation_euler = (0, 0.28 if x > 0 else -0.28, 0)


def pop(n=1):
    c = Char("Pop", BLUE, (0.3, 0.25, 0.2), 1.04, hair_dad, (0.1, 0.05, 0.03)); stache(c, (0.1, 0.05, 0.03)); patches(c, n); return mega(c, my=-0.25)


def theo():
    return mega(Char("Theo", (0.95, 0.2, 0.16), (0.2, 0.25, 0.4), 0.76, hair_messy, GINGER, shoes=(1, 1, 1)))


def theo_big():
    c = Char("TheoBig", BLUE, (0.12, 0.13, 0.18), 0.99, hair_messy, GINGER); patches(c, 4); return mega(c)


def pop_old():
    c = Char("PopOld", (0.62, 0.1, 0.14), (0.35, 0.3, 0.28), 0.97, hair_dad, (0.82, 0.82, 0.86)); stache(c, (0.85, 0.85, 0.88)); glasses(c, (0.12, 0.1, 0.1))
    for b in c.brows: b.data.materials[0] = mat("gbrow", (0.8, 0.8, 0.84), 0.7)
    return mega(c, my=-0.25)


def pip():
    return mega(Char("Pip", (0.35, 0.8, 0.3), (0.2, 0.3, 0.6), 0.6, hair_girl, GINGER, shoes=(1, 1, 1)))


def drum(parent=None, loc=(0, 0, 0), s=1.0):
    """One fried drumstick lying on its side."""
    e = empty("drum", loc, parent); e.scale = (s,) * 3
    B = mat("crust", (0.8, 0.36, 0.07), 0.55); sphere("dm", (0.24, 0.17, 0.17), (0.08, 0, 0.16), B, e); sphere("dm2", (0.13, 0.1, 0.1), (-0.14, 0, 0.14), B, e)
    r = random.Random(3)
    for _ in range(16):
        a, b = r.uniform(0, math.tau), r.uniform(-0.9, 0.9)
        sphere("cr", (0.05,) * 3, (0.08 + 0.22 * b, 0.15 * math.cos(a) * math.sqrt(1 - b * b), 0.16 + 0.15 * math.sin(a) * math.sqrt(1 - b * b)), mat("crust2", (0.92, 0.5, 0.13), 0.6), e, seg=8)
    W = mat("bone", (1, 0.96, 0.85), 0.5); cyl("bn", 0.035, 0.24, (-0.33, 0, 0.13), W, e, rot=(0, math.pi / 2, 0))
    for y in (0.035, -0.035): sphere("bk", (0.05, 0.05, 0.05), (-0.45, y, 0.13), W, e, seg=10)
    return e


def plate(loc, s=0.62):
    return cyl("plt", 0.55 * s, 0.05, loc, mat("plate", (0.97, 0.97, 1), 0.25), r2=0.66 * s)


def bucket(loc, parent=None):
    e = empty("bucket", loc, parent)
    for i in range(8):
        a = math.tau * i / 8
    cyl("bk", 0.3, 0.62, (0, 0, 0.31), mat("bkt", (0.95, 0.93, 0.88), 0.6), e, r2=0.4)
    for i in range(3): cyl("bs", 0.305 + 0.033 * i, 0.07, (0, 0, 0.12 + 0.18 * i), mat("bkts", (0.95, 0.5, 0.05), 0.6), e, r2=0.318 + 0.033 * i)
    cyl("bi", 0.36, 0.02, (0, 0, 0.6), mat("bkin", (0.35, 0.25, 0.16), 0.9), e, r2=0.37)
    return e


def kitchen(k=0.5, later=False):
    set_interior(decor=False, wall_col=(1.0, 0.72, 0.45) if later else (0.62, 0.72, 0.6)); scale_lights(k)
    if later:  # the old dinner, framed
        box("pf", (1.75, 0.08, 1.45), (-0.05, 3.8, 3.95), mat("pfr", (0.95, 0.75, 0.25), 0.4), bevel=0.02); box("pp", (1.5, 0.05, 1.2), (-0.05, 3.75, 3.95), mat("ppb", (0.62, 0.72, 0.6), 0.8))
        for x, s, top, hr in ((-0.38, 0.8, (0.95, 0.2, 0.16), GINGER), (0.3, 1.05, BLUE, (0.1, 0.05, 0.03))):
            x -= 0.05; z = 3.95 - 0.12 * (1.05 - s)
            box("b", (0.42 * s, 0.03, 0.4 * s), (x, 3.71, z - 0.38 * s), mat("pb" + str(x), top, 0.7)); box("h", (0.34 * s, 0.03, 0.32 * s), (x, 3.7, z), SKIN, bevel=0.01); box("hh", (0.36 * s, 0.03, 0.1 * s), (x, 3.69, z + 0.15 * s), mat("ph" + str(x), hr, 0.7))
            for d in (0.07, -0.07): sphere("e", (0.02, 0.01, 0.03), (x + d * s, 3.675, z), BLACK, seg=8)
            arc_curve("s", [(x - 0.06, 3.675, z - 0.06 * s), (x, 3.675, z - 0.1 * s), (x + 0.06, 3.675, z - 0.06 * s)], BLACK, None, 0.009)
    else:  # one crooked shelf, a cracked wall
        box("shelf", (1.9, 0.35, 0.09), (-0.6, 3.65, 3.5), mat("ctop", (0.4, 0.26, 0.17), 0.4)).rotation_euler = (0, 0.05, 0)
        for i, c in enumerate(((0.85, 0.3, 0.2), (0.25, 0.5, 0.7))): cyl("can", 0.14, 0.38, (-1.1 + 0.7 * i, 3.6, 3.75 - 0.035 * i), mat("can" + str(i), c, 0.4))
    return table((0, -0.2, 0), w=3.4, cloth=CLOTH)


SIT = dict(legL=(0, 0, 0), legR=(0, 0, 0))  # behind the table: bent legs would poke through the cloth


def growl(c, t, t0, amp=0.07):
    k = 0.0 if t < t0 else math.sin((t - t0) * 34) * amp
    c.torso.scale = (1 + k, 1 + 1.3 * abs(k), 1 - 0.6 * k)


def arc(a, b, k, h):
    p = vlerp(a, b, k); return (p[0], p[1], p[2] + h * math.sin(math.pi * k))


def cone(parent, loc, s=1.0):
    e = empty("cone", loc, parent); e.scale = (s,) * 3
    cyl("cn", 0.02, 0.42, (0, 0, 0.21), mat("waffle", (0.9, 0.6, 0.25), 0.7), e, r2=0.17); return e, empty("tip", (0, 0, 0.52), e)


def scoop(col, s=1.0):
    e = empty("scoop"); e.scale = (s,) * 3; M = mat("ice" + str(col), col, 0.4)
    sphere("sc", (0.23, 0.23, 0.21), (0, 0, 0), M, e); [sphere("sd", (0.09, 0.09, 0.06), (0.17 * math.cos(a), 0.17 * math.sin(a), -0.1), M, e, seg=10) for a in (0, 1.2, 2.5, 3.8, 5.0)]
    return e


def build(shot):
    S = {}
    if shot in (0, 9):  # the last piece is flicked across the table
        later = shot == 9; kitchen(0.5, later); d = drum(s=1.25)
        kid = pop_old() if later else theo(); dad = theo_big() if later else pop(1)
        plate((-0.95, -0.45, 1.12)); plate((0.95, -0.45, 1.12)); plate((0, -0.3, 1.12), 0.75); bucket((0.0, 0.3, 1.09)) if not later else bucket((0.0, 0.35, 1.09))
        kz = 0.0 if later else 0.5; T = 0.45 if later else 0.78
        def up(t):
            r = 1 if later else 0.45 + 0.55 * ramp(t, 0.0, 0.25); f = ramp(t, T - 0.12, T); k = min(1, max(0, (t - T) / 0.24)); land = t > T + 0.24
            kid.place((-0.95, 0.95, kz), 0.3); dad.place((0.98, 1.0, 0), -0.3)
            bk = 0.0 if t < T else 1 - math.exp(-9 * (t - T))
            kid.pose(armL=(-1.15 * r + 0.0 * bk, 0, -0.35), armR=(-0.7, 0, 0), head=(0.15, 0, -0.2 + 0.3 * k), body_z=0.12 * math.sin(math.pi * min(1, max(0, (t - T - 0.24) / 0.3))), **SIT)
            dad.pose(armR=(-1.15 * r - 0.35 * f, 0, 0.4 - 1.1 * bk), armL=(-0.7, 0, 0), head=(0.12, 0, 0.25), **SIT)
            kid.face("stare" if not land else "joy" if later else "grin", t, look=(0.6, -0.8)); dad.face("stare" if t < T - 0.1 else "happy", t, look=(-0.7, -0.6))
            d.location = arc((0, -0.32, 1.15), (-0.95, -0.45, 1.15), k, 0.95); d.rotation_euler = (0, -k * math.tau, 0.3)
            cam(vlerp((0, -4.5, 2.75), (-0.08, -4.2, 2.6), ramp(t, 0, 1.2)), (0, 0.4, 1.72), lens=29, fstop=8); kick(t, T, 0.05); kick(t, T + 0.24, 0.1)
        S["up"] = up
    elif shot == 1:  # dad's stomach disagrees
        kitchen(); c = pop(1); plate((0.0, -0.45, 1.12), 0.8); bucket((-1.0, -0.1, 1.09))
        def up(t):
            g = t > 0.32; c.place((0, 0.75, 0)); growl(c, t, 0.32)
            q = ramp(t, 0.36, 0.52); c.pose(armL=(-0.75 - 0.3 * q, 0, -0.3 - 0.75 * q), armR=(-0.75 - 0.3 * q, 0, 0.3 + 0.75 * q), head=(0.05, 0, 0.12 * math.sin(t * 9) * q), body_z=-0.05 * q, **SIT)
            c.face("happy" if not g else "stare" if t < 0.75 else "grin", t, look=(0, -0.9 if t < 0.55 else 0))
            cam(vlerp((0.0, -3.5, 2.35), (0, -3.0, 2.3), ramp(t, 0.25, 0.5)), (0, 0.5, 1.9), lens=29, fstop=8); kick(t, 0.32, 0.05, 30)
        S["up"] = up
    elif shot == 2:  # ice cream: his falls, dad's goes across
        set_day_town(seed=4); k = theo(); c = pop(2)
        c1, a1 = cone(k.sh["L"], (0, -0.12, -1.0)); c2, a2 = cone(c.sh["R"], (0, -0.12, -1.0), 0.9); s1 = scoop((1.0, 0.45, 0.65)); s2 = scoop((0.45, 0.85, 0.7))
        for q in (c1, c2): q.rotation_euler = (1.35, 0, 0)
        def up(t):
            k.place((-0.62, -0.1, 0), 0.35); c.place((0.78, 0.3, 0), -0.35); g = ramp(t, 0.72, 0.9)
            k.pose(armL=(-1.35, 0, 0.0), armR=(-0.2, 0, -0.1), head=(0.32 * ramp(t, 0.3, 0.45) * (1 - g), 0, 0)); c.pose(armR=(-1.35 - 0.25 * math.sin(math.pi * ramp(t, 0.72, 1.0)), 0, 0), armL=(0, 0, 0.1), head=(0.22, 0, 0.1))
            bpy.context.view_layer.update(); p1, p2 = a1.matrix_world.translation, a2.matrix_world.translation
            f = max(0, t - 0.22); z = p1.z - 7 * f * f; s1.location = (p1.x - 0.25 * min(f, .55), p1.y - 0.2 * min(f, .55), max(0.1, z)); s1.scale = (1, 1, 1) if z > 0.1 else (1.45, 1.45, 0.4)
            j = min(1, max(0, (t - 0.86) / 0.24)); s2.location = arc(tuple(p2), tuple(p1), j, 0.7); s2.rotation_euler = (0, -6.28 * j, 0)
            k.face("happy" if t < 0.24 else "scream" if t < 0.86 else "stare" if t < 1.1 else "grin", t, look=(0.4, -1) if t < 0.8 else (0.4, 0.5)); c.face("happy" if t < 0.3 else "stare" if t < 0.75 else "happy", t, look=(-0.7, -0.6))
            cam(vlerp((0.05, -5.3, 1.75), (0.0, -4.7, 1.8), ramp(t, 0.6, 1.1)), (0.05, 0, 1.45), lens=29, fstop=9); kick(t, 0.62, 0.05); kick(t, 1.1, 0.07)
        S["up"] = up
    elif shot == 3:  # snow: the only coat
        set_snow(); scale_lights(2.6); BG.inputs[0].default_value = (0.45, 0.62, 0.95, 1); BG.inputs[1].default_value = 0.9
        k = theo(); c = pop(3); P = precip("snow", n=500)
        O = mat("puffy", (1.0, 0.42, 0.05), 0.55)
        for z, r in ((0.75, 0.72), (1.2, 0.82), (1.65, 0.78), (2.02, 0.62)): sphere("pf", (r, r * 0.8, 0.31), (0, 0, z), O, k.body)
        for sd in ("L", "R"):
            for z in (-0.1, -0.42, -0.74): sphere("ps", (0.34, 0.34, 0.24), (0, 0, z), O, k.sh[sd])
        box("hd", (1.2, 0.7, 0.4), (0, 0.18, 0.42), O, k.head, bevel=0.15); box("hd2", (1.2, 0.35, 1.0), (0, 0.42, 0.05), O, k.head, bevel=0.14)
        for x in (0.56, -0.56): box("hd3", (0.16, 0.75, 0.95), (x, 0.1, 0.03), O, k.head, bevel=0.07)
        CO = mat("coldskin", (0.3, 0.62, 1.0), 0.4)
        for o in bpy.data.objects:
            q = o
            while q.parent: q = q.parent
            if q == c.root and o.type == "MESH":
                for i, m in enumerate(o.data.materials):
                    if m == SKIN: o.data.materials[i] = CO
        for i, x in enumerate((0.2, 0.1, -0.02, -0.13, -0.23)): cyl("ici", 0.004, 0.16 + 0.05 * (i % 2), (x, -0.5, -0.21), mat("icic", (0.75, 0.92, 1.0), 0.1, emit=0.2), c.head, r2=0.028)
        box("snh", (0.9, 0.8, 0.12), (0, 0.03, 0.56), mat("snowc", (0.92, 0.95, 1.0), 0.7), c.head, bevel=0.05)
        def up(t):
            precip_update(P, t); j = 0.035 * math.sin(t * 75); k.place((-0.72, 0.0, 0), 0.25); c.place((0.82 + j, 0.2, 0), -0.25)
            k.pose(armL=(0, -0.75, 0), armR=(0, 0.75, 0), head=(-0.12, 0, 0.12 * math.sin(t * 6)), body_z=0.03 * abs(math.sin(t * 7))); c.pose(armL=(-1.25, 0, -0.95), armR=(-1.25, 0, 0.95), head=(0.06, 0.05 * math.sin(t * 70), 0), legL=(0.05 * math.sin(t * 60), 0, 0))
            k.face("happy", t); c.face("grin" if t > 0.55 else "stare", t, look=(-0.6, -0.4))
            cam(vlerp((0.05, -5.0, 1.5), (0.1, -4.4, 1.65), t / 1.4), (0.08, 0, 1.5), lens=29, fstop=9)
        S["up"] = up
    elif shot == 4:  # birthday: he only likes the candle
        kitchen(); k = theo(); c = pop(4); ck = dish("cake", (-0.75, -0.4, 1.09), s=1.0); plate((1.0, -0.45, 1.12))
        cn = cyl("cd", 0.05, 0.42, (0, -0.16, -0.98), mat("candle3", (1, 0.95, 0.4), 0.4), c.sh["R"], rot=(1.2, 0, 0))
        ht = [cyl("hat", 0.3, 0.6, (0, 0.02, 0.82), mat("hat" + str(i), col, 0.5), q.head, r2=0.02) for i, (q, col) in enumerate(((k, (0.2, 0.6, 1.0)), (c, (1.0, 0.35, 0.6))))]
        def up(t):
            k.place((-0.9, 0.95, 0.5), 0.12); c.place((0.92, 1.0, 0), -0.25); r = ramp(t, 0.42, 0.62); ch = math.sin(t * 34) * (t > 0.66)
            k.pose(armL=(-1.2, 0, -0.1), armR=(-1.2, 0, 0.1), head=(0.12, 0, 0.1 * math.sin(t * 9)), body_z=0.05 * abs(math.sin(t * 9)), **SIT)
            c.pose(armR=(-1.25 - 0.47 * r, 0, 0.2 + 0.55 * r), armL=(-0.8, 0, -0.1), head=(0.04 + 0.05 * ch, 0, 0.12), **SIT)
            k.face("joy" if t > 0.5 else "grin", t); c.face("happy" if t < 0.42 else "deadpan" if t < 1.0 else "grin", t, look=(-0.5, -0.5))
            cam((0.02, -4.35 + 0.25 * t, 2.55), (0.02, 0.4, 1.88), lens=29, fstop=8)
        S["up"] = up
    elif shot in (5, 7):  # he wakes up at night and looks around the corner
        set_interior(decor=False, wall_col=(0.62, 0.72, 0.6)); scale_lights(0.035); k = theo()
        box("corner", (4, 0.5, 8), (2.45, 0.1, 4), mat("wallc3", (0.5, 0.6, 0.5), 0.85))
        bpy.ops.object.light_add(type="AREA", location=(-1.4, -4.2, 2.6)); L = bpy.context.object; L.data.energy = 150; L.data.size = 1.0; L.data.color = (1, 0.68, 0.32); look_at(L, (0, 0.6, 1.6))
        def up(t):
            if shot == 5:
                r = ramp(t, 0.12, 0.5); k.place((0.95 - 0.85 * r, 0.75, 0), -0.15); k.pose(head=(0, -0.22 * r, 0), body_rot=(0, -0.1 * r, 0), armL=(-0.3, 0, 0)); k.face("neutral" if t < 0.6 else "stare", t, look=(-0.3, 0))
                cam((-0.25, -3.7, 1.75), (-0.1, 0.6, 1.7), lens=30, fstop=6)
            else:
                k.place((0.1, 0.75, 0), -0.15); k.pose(head=(0.12 * ramp(t, 0.5, 1.0), -0.22, 0), body_rot=(0, -0.1, 0), armL=(-0.3, 0, 0)); k.face("stare" if t < 0.5 else "cry", t, look=(-0.3, 0))
                cam(vlerp((-0.2, -2.7, 1.8), (-0.12, -2.0, 1.82), ramp(t, 0, 1.3)), (-0.05, 0.6, 1.78), lens=30, fstop=6)
        S["up"] = up
    elif shot == 6:  # dad alone, shaking the last crumbs out of the bucket
        kitchen(0.03); c = pop(4); b = bucket((0, 0, 0)); pl = plate((0.0, -0.45, 1.12), 0.8); cr = [sphere("cb", (0.028,) * 3, (0, 0, 0), mat("crust2", (0.92, 0.5, 0.13), 0.6), seg=8) for _ in range(12)]
        bn = [cyl("bn", 0.035, 0.32, (-0.95 + 0.14 * i, -0.45 + 0.1 * (i % 2), 1.16), mat("bone", (1, 0.96, 0.85), 0.5), rot=(1.57, 0, 0.6 * i)) for i in range(3)]
        cyl("shade", 0.55, 0.36, (0, 0.0, 4.02), mat("lsh", (0.9, 0.5, 0.1), 0.5, emit=0.5), r2=0.16); cyl("cord", 0.02, 3, (0, 0, 5.6), BLACK); sphere("bulb", (0.13,) * 3, (0, 0, 3.86), mat("bulb", (1, 0.85, 0.5), 0.4, emit=14))
        bpy.ops.object.light_add(type="AREA", location=(0, -0.5, 3.75)); L = bpy.context.object; L.data.energy = 170; L.data.size = 0.8; L.data.color = (1, 0.74, 0.42)
        bpy.ops.object.light_add(type="AREA", location=(-1.5, -5, 3.2)); L2 = bpy.context.object; L2.data.energy = 60; L2.data.size = 2; L2.data.color = (1, 0.75, 0.5); look_at(L2, (0, 0.7, 1.9))
        r = random.Random(2); of = [(r.uniform(-0.18, 0.18), r.uniform(-0.05, 0.05), r.uniform(0.75, 1.3)) for _ in cr]
        def up(t):
            q = ramp(t, 0.15, 0.5) * (1 - ramp(t, 1.45, 1.7)); sh_ = 0.05 * math.sin(t * 38) * (0.55 < t < 1.4); c.place((0, 0.85, 0))
            c.pose(armL=(-1.1 - 1.15 * q + sh_, 0, -0.42), armR=(-1.1 - 1.15 * q + sh_, 0, 0.42), head=(0.18 - 0.5 * q, 0, 0), **SIT)
            c.face("neutral" if t < 0.3 else "sad" if t > 1.45 else "neutral", t); c.mouths["open"].hide_render = not 0.3 < t < 1.45
            if 0.3 < t < 1.45: c.mouths["flat"].hide_render = True
            b.location = vlerp((0, -0.12, 1.12), (0, 0.02, 3.32), q); b.rotation_euler = (2.5 * q + sh_, 0, 0)
            for i, (o, (x, y, a)) in enumerate(zip(cr, of)):
                f = t - a + 0.1; o.hide_render = not 0 < f < 0.5; o.location = (x, -0.2 + y, 3.05 - 4.5 * f * f - 0.3 * f)
            cam(vlerp((-0.5, -5.2, 2.5), (-0.25, -4.1, 2.35), ramp(t, 0, 2.2)), (0, 0.4, 2.1), lens=30, fstop=8)
        S["up"] = up
    elif shot == 8:  # 25 years later, the last piece again
        kitchen(0.5, True); d = drum(s=1.25); o = pop_old(); y = theo_big(); plate((-0.95, -0.45, 1.12)); plate((0.95, -0.45, 1.12)); plate((0, -0.3, 1.12), 0.75); bucket((0.0, 0.35, 1.09))
        def up(t):
            r = ramp(t, 0.75, 1.0); o.place((-0.95, 0.95, 0), 0.3); y.place((0.98, 1.0, 0), -0.3); d.location = (0, -0.32, 1.15); d.rotation_euler = (0, 0, 0.3)
            o.pose(armL=(-0.7 - 0.45 * r, 0, -0.35 * r), armR=(-0.7, 0, 0), head=(0.15, 0, -0.1), **SIT); y.pose(armR=(-0.7 - 0.45 * r, 0, 0.4 * r), armL=(-0.7, 0, 0), head=(0.12, 0, 0.15), **SIT)
            o.face("happy" if t < 1.0 else "stare", t, look=(0.7, -0.5)); y.face("happy" if t < 1.0 else "stare", t, look=(-0.7, -0.5))
            cam(vlerp((0, -5.0, 2.95), (0, -4.4, 2.7), ramp(t, 0, 1.5)), vlerp((0, 0.5, 2.05), (0, 0.4, 1.76), ramp(t, 0, 1.5)), lens=29, fstop=8)
        S["up"] = up
    elif shot == 10:  # his face
        kitchen(0.5, True); o = pop_old(); plate((0.0, -0.45, 1.12), 0.8); d = drum(loc=(0, -0.45, 1.15), s=1.25)
        def up(t):
            o.place((0, 0.75, 0)); q = ramp(t, 0.55, 0.8); o.pose(armL=(-0.8 - 0.2 * q, 0, -0.2), armR=(-0.8 - 0.2 * q, 0, 0.2), head=(0.22 - 0.2 * q, 0, 0.05 * math.sin(t * 5)), body_z=0.02 * math.sin(t * 16) * q, **SIT)
            o.face("stare" if t < 0.6 else "joy", t, look=(0, -0.9 if t < 0.35 else 0.2))
            cam(vlerp((0, -3.4, 2.35), (0, -2.75, 2.25), t / 1.5), (0, 0.5, 1.88), lens=29, fstop=8)
        S["up"] = up
    else:  # 11: grandkid steals it / 12: we're not hungry
        kitchen(0.5, True); o = pop_old(); y = theo_big(); p = pip(); plate((-0.95, -0.45, 1.12)); plate((0.95, -0.45, 1.12)); d = drum(s=1.2)
        def up(t):
            o.place((-1.02, 1.25, 0), 0.22); y.place((1.04, 1.25, 0), -0.22)
            if shot == 11:
                u = elastic(t, 0.28, 0, 1, 0.5); s = ramp(t, 0.5, 0.62); b = ramp(t, 0.66, 0.85); p.place((0, 0.75, -1.15 + 1.7 * u), 0.0); g = t > 0.3
                p.pose(armR=(-1.25 - 1.6 * b, 0, -0.5 * (1 - b) * s + 0.12 * b), armL=(-1.2 - 1.65 * b, 0, -0.12 * b), head=(0.05, 0, 0.3 * (1 - b)))
                d.location = (-0.95, -0.45, 1.15) if t < 0.56 else vlerp((-0.95, -0.45, 1.15), (-0.19, 0.5, 2.5), ramp(t, 0.56, 0.82)); d.rotation_euler = (0, 1.35 * ramp(t, 0.56, 0.82), 0.3)
                p.face("evil" if t < 0.7 else "scream", t, look=(-0.6, -0.4)); o.face("joy" if not g else "stare" if t < 0.6 else "scream", t, look=(0.7, 0)); y.face("happy" if not g else "stare" if t < 0.6 else "scream", t, look=(-0.7, 0))
                for c, sg in ((o, 1), (y, -1)): c.pose(armL=(-0.8 - 0.9 * (t > 0.6), 0, 0), armR=(-0.8 - 0.9 * (t > 0.6), 0, 0), head=(0.1, 0, 0), body_rot=(-0.12 * ramp(t, 0.3, 0.4), 0, 0), **SIT)
                cam((0, -4.4, 2.6), (0, 0.4, 1.8), lens=29, fstop=8); kick(t, 0.3, 0.1); kick(t, 0.6, 0.12)
            else:
                ch = math.sin(t * 30); p.place((0, 0.75, 0.55)); p.pose(armR=(-2.85, 0, 0.12), armL=(-2.85, 0, -0.12), head=(0.05 + 0.06 * ch, 0, 0)); p.face("happy", t); d.location = (-0.19, 0.5, 2.5 + 0.03 * ch); d.rotation_euler = (0, 1.35, 0.3)
                look = t < 0.6; gr = t > 1.05; q = ramp(t, 1.08, 1.2); growl(o, t, 1.05); growl(y, t, 1.05)
                for c, sg in ((o, 1), (y, -1)):
                    c.pose(armL=(-0.25 - 0.85 * q, 0, -0.75 * q), armR=(-0.25 - 0.85 * q, 0, 0.75 * q), head=(0.05, 0, sg * 0.55 * ramp(t, 0.05, 0.2) * (1 - ramp(t, 0.55, 0.7))), **SIT)
                    c.face("deadpan" if t < 0.6 else "happy" if not gr else "stare" if t < 1.35 else "grin", t, look=(sg * 0.7 if look else 0, -0.8 if gr and t < 1.35 else 0))
                cam(vlerp((0, -4.4, 2.6), (0, -4.05, 2.55), t / 1.8), (0, 0.4, 1.8), lens=29, fstop=8); kick(t, 1.05, 0.06, 30)
        S["up"] = up
    return S


run2(build, DUR)
