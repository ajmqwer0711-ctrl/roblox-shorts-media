"""Story 006 - SNACK ALERT. Cross-cut chase with a live distance counter; no name labels, no premise line."""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", ".."))
from comedy import *  # noqa: F401,F403

DUR = [1.5, 1.2, 0.9, 1.1, 1.4, 1.2, 1.1, 1.2, 1.2, 1.3, 1.4, 1.3, 1.2, 1.2, 2.0]


def biscuit(name="Biscuit"):
    d = Dog(name, 0.78, coat=(0.86, 0.76, 0.62), light=(0.95, 0.9, 0.82))
    for p, _ in d.ears:
        for o in p.children: o.data.materials[0] = mat("bear", (0.42, 0.2, 0.08), 0.8)
    sphere("patch", (0.24, 0.05, 0.26), (0.24, -0.37, 0.12), mat("bear", (0.42, 0.2, 0.08), 0.8), d.head)
    box("collar", (0.8, 0.62, 0.13), (0, -0.05, 0.02), mat("collar", (0.1, 0.5, 0.95), 0.4), d.neck, bevel=0.04)
    sphere("tag", (0.09, 0.04, 0.09), (0, -0.4, -0.1), mat("gold", (1, 0.8, 0.3), 0.2, metal=1.0), d.neck, seg=12)
    mega(d, fy=-0.40, ex=0.21, ez=0.12, my=-0.3, s=0.95)
    f0 = d.face
    def face(kind, t=0, look=(0, 0)):
        if kind in ("happy", "sad", "scared", "neutral"):
            f0("neutral", t); d.mood(kind, t)
        else:
            f0(kind, t, look); d.tongue.hide_render = True
    d.face = face
    return d


def owner():
    """The snack owner: a grown-up in a blue hoodie, with a moustache."""
    c = Char("Gus", (0.08, 0.28, 0.75), (0.16, 0.2, 0.3), 0.8, hair_boy, (0.5, 0.2, 0.06), shoes=(1, 1, 1)); mega(c)
    for x in (0.13, -0.13): o = box("st", (0.26, 0.08, 0.08), (x, -0.46, -0.09), mat("stache", (0.4, 0.15, 0.05), 0.85), c.head, bevel=0.03); o.rotation_euler = (0, 0.18 if x > 0 else -0.18, 0)
    return c


def bag(parent=None, loc=(0, 0, 0), s=1.0):
    e = empty("bag", loc, parent); e.scale = (s,) * 3
    R = mat("bagr", (0.95, 0.12, 0.1), 0.3); Y = mat("bagy", (1, 0.82, 0.1), 0.35)
    box("bg", (0.85, 0.34, 1.05), (0, 0, 0), R, e, bevel=0.12); box("bs", (0.86, 0.1, 0.09), (0, 0, -0.55), Y, e)
    cyl("lab", 0.3, 0.03, (0, -0.17, 0), Y, e, rot=(math.pi / 2, 0, 0)); text_obj("btx", "CHIPS", 0.17, (0, -0.2, 0), mat("btxm", (0.6, 0.02, 0.02), 0.5), extrude=0.004, parent=e)
    top = box("bt", (0.86, 0.1, 0.09), (0, 0, 0.55), Y, e)
    ch = [chip(e, (-0.24 + 0.12 * i, 0.05 * (i % 2), 0.56 + 0.05 * (i % 3)), 0.8) for i in range(5)]
    return e, top, ch


def chip(parent, loc, s=1.0):
    o = sphere("chip", (0.17 * s, 0.045 * s, 0.14 * s), loc, mat("chipm", (1.0, 0.72, 0.2), 0.6), parent, seg=14); o.rotation_euler = (0.3, 0.4 * loc[0] * 5, 0)
    return o


def lounge():
    room((0.62, 0.85, 0.78))
    S = mat("sofa", (0.95, 0.55, 0.2), 0.85)
    box("s1", (3.4, 1.3, 0.6), (0, 1.5, 0.4), S, bevel=0.12); box("s2", (3.4, 0.4, 1.7), (0, 2.1, 1.0), S, bevel=0.14)
    for x in (1.75, -1.75): box("s3", (0.4, 1.35, 1.05), (x, 1.5, 0.6), S, bevel=0.12)


def sitm(m, t, armL=(-1.2, 0, -0.3), armR=(-1.2, 0, 0.3), head=(0, 0, 0), x=0.0, z=0.0, rz=0.0):
    m.place((x, 1.15, 0.05 + z), rz); m.pose(armL=armL, armR=armR, legL=(-1.45, 0, 0), legR=(-1.45, 0, 0), head=head)


def gallop(d, t, sp=1.0):
    s = math.sin(t * 26 * sp); d.pose(t, 0.6, (-0.05, 0, 0), (s * 1.0, s * 0.8, -s * 1.0, -s * 0.8), 0.18 * abs(math.cos(t * 13 * sp)), (0.14 * math.cos(t * 26 * sp), 0, 0))
    for p, sg in d.ears: p.rotation_euler = (0.5, sg * (1.5 + 0.3 * s), 0)


def build(shot):
    S = {}
    if shot == 0:  # sneaky opening
        lounge(); m = owner(); e, top, ch = bag(None, (0, 0, 0), 0.72)
        def up(t):
            op = t > 0.85; lk = -0.8 if t < 0.35 else 0.8 if t < 0.7 else 0
            sitm(m, t, (-1.25, 0, -0.45 + (0.25 if op else 0)), (-1.25, 0, 0.45 - (0.25 if op else 0)), (0.05, 0, lk * 0.6)); m.face("deadpan" if t < 0.72 else "neutral" if not op else "grin", t, look=(lk, 0))
            e.location = (0, 0.12, 1.25 + 0.01 * math.sin(t * 40)); e.rotation_euler = (0.1, 0, 0)
            top.location = (0, 0, 0.55) if not op else (0.55, -0.1, 0.62); top.rotation_euler = (0, 0 if not op else 0.7, 0)
            for i, c in enumerate(ch): c.hide_render = not op; c.location.z = 0.56 + 0.05 * (i % 3) + (0.25 * math.sin(math.pi * min(1, max(0, (t - 0.85) / 0.35))) if op else 0)
            cam((0, -3.0, 1.9), (0, 0.8, 1.72), lens=31, fstop=8); kick(t, 0.85, 0.05)
        S["up"] = up
    elif shot == 1:  # far away hill, one ear pops up
        set_day_town(houses=False); d = biscuit(); G = mat("lawn", (0.15, 0.46, 0.11), 0.9); sphere("hill", (5, 4, 1.2), (0, 1, -0.35), G, seg=40)
        for x, y, h in ((-3.6, 5, 1.6), (4.0, 6, 1.9), (-6, 9, 1.8)):
            cyl("dtrunk", 0.18 * h, 1.6 * h, (x, y, 0.8 * h), mat("bark2", (0.42, 0.25, 0.12), 0.9), seg=10); sphere("dtree", (h, h, h), (x, y, 2.2 * h), mat("leaf", (0.16, 0.5, 0.14), 0.9), seg=16)
        def up(t):
            d.place((0, 0.2, 0.8), 0.75); up1 = t > 0.55; d.lie(t, 0, (0.45 - 0.7 * ramp(t, 0.75, 0.85), 0, 0)); d.face("sad", 0.5)
            for e in d.eyes: e.scale = (0.085, 0.03, 0.014 if t < 0.8 else 0.13)
            for i, (p, sg) in enumerate(d.ears):
                if up1 and (i == 0 or t > 0.72): p.rotation_euler = (0, sg * elastic(t, 0.55 + 0.17 * i, 0.4, 2.75, 0.3), 0)
            cam((0.5, -3.6, 1.7), (0.1, 0, 1.55), lens=30, fstop=8)
        S["up"] = up
    elif shot == 2:
        set_day_town(houses=False); d = biscuit()
        def up(t):
            d.place((0, 0, 0), 0); d.pose(t, 0, (0, 0, 0), shiver=1.5); d.face("stare", t)
            for p, sg in d.ears: p.rotation_euler = (0, sg * 2.8, 0)
            z = ramp(t, 0, 0.7); cam(vlerp((0, -4.2, 1.4), (0, -2.75, 1.45), z), (0, -0.5, 1.42), lens=30, fstop=11); kick(t, 0.02, 0.1)
        S["up"] = up
    elif shot == 3:  # launch toward camera
        set_day_town(houses=False); d = biscuit(); pf = puffs(16)
        def up(t):
            go = max(0, t - 0.22); y = 6 - 10.8 * go ** 1.2; d.place((0.25 * math.sin(t * 9), y, 0), 0)
            if go: gallop(d, t); d.face("evil", t)
            else: d.pose(t, 0, (0.2, 0, 0), (-0.5, -0.5, 0.5, 0.5), -0.15); d.face("angry", t)
            pf((0, 6.2, 0.1), (t - 0.2) / 0.8, 2.0); cam((0.3, -4.0, 0.75), (0, 3, 1.35), lens=27, fstop=11)
        S["up"] = up
    elif shot == 4:  # through town: mail guy spins, laundry
        set_day_town(); d = biscuit(); pf = puffs(12); a = mega(Char("Jog", (0.95, 0.75, 0.1), (0.2, 0.3, 0.6), 0.9, hair_boy, (0.1, 0.55, 0.9)))
        sheet = box("sheet", (1.1, 0.05, 0.9), (0, 0, 0), mat("sheet", (0.95, 0.25, 0.5), 0.9), bevel=0.02)
        def up(t):
            x = -5.0 + 9.4 * t; d.place((x, 0.2, 0), -math.pi / 2 + math.pi); gallop(d, t); d.face("evil", t)
            d.root.rotation_euler.z = math.pi / 2; j = max(0, t - 0.55); a.place((0.4 + 0.5 * j, 1.0, 0.7 * math.sin(math.pi * min(1, j / 0.6))), -0.5 + 22 * min(j, 0.6)); a.pose(armL=(0, -1.4 if j else 0, 0), armR=(0, 1.4 if j else 0, 0)); a.face("scream" if j else "happy", t)
            sheet.location = (0.4, 1.4, 2.9) if not j else (x - 0.9, 0.2, 1.45); sheet.rotation_euler = (0, 0, 0) if not j else (1.4, 0.2 * math.sin(t * 30), math.pi / 2); sheet.hide_render = not j
            pf((x - 1.2, 0.2, 0.05), (t * 4) % 1, 0.9); cx = lerp(-3.2, 3.6, t / 1.4); cam((cx, -6.2, 1.3), (cx + 0.6, 0.4, 1.55), lens=29, fstop=11); kick(t, 0.55, 0.1)
        S["up"] = up
    elif shot == 5:  # brick wall
        set_day_town(); d = biscuit(); r = random.Random(2); B = mat("brick", (0.72, 0.25, 0.17), 0.85); M = mat("mortar2", (0.85, 0.8, 0.74), 0.9); br = []
        for row in range(11):
            for i in range(-6, 7):
                x, z = i * 0.62 + (0.31 if row % 2 else 0), 0.17 + row * 0.33
                inside = abs(x) < 0.95 and z < 2.1
                o = box("bk", (0.58, 0.36, 0.29), (x, 1.2, z), B, bevel=0.02)
                if inside: br.append((o, x, z, r.uniform(-1.5, 1.5), r.uniform(-9, -4), r.uniform(0.5, 4), r.uniform(-12, 12)))
        pf = puffs(18)
        def up(t):
            j = max(0, t - 0.38)
            for o, x, z, vx, vy, vz, w in br:
                sh_ = 0.02 * math.sin(t * 70 + x * 9) if t < 0.38 else 0
                o.location = (x + vx * j + (x * 1.5) * j, 1.2 + vy * j + sh_, max(0.15, z + vz * j - 6 * j * j)); o.rotation_euler = (w * j, w * j * 0.6, 0)
            d.place((0, 4.2 - 6.0 * t, 0.25 * math.sin(math.pi * min(1, t))), 0); gallop(d, t); d.face("evil", t); d.root.scale = (0.78,) * 3
            pf((0, 0.9, 0.6), j / 0.7, 1.7); cam((0.3, -5.2, 1.1), (0, 1.0, 1.55), lens=28, fstop=11); kick(t, 0.38, 0.2)
        S["up"] = up
    elif shot == 6:  # meanwhile: one slow chip
        lounge(); m = owner(); c = chip(m.sh["R"], (0.05, -0.12, -1.04), 1.2)
        def up(t):
            z = ramp(t, 0.0, 1.1); sitm(m, t, (-1.2, 0, -0.3), (-1.15 - 0.72 * z, 0, 0.15 + 0.4 * z), (-0.08, 0, 0)); m.face("happy" if t < 0.3 else "scream", t, look=(-0.1, -0.9))
            cam((0.05, -2.2 + 0.25 * z, 1.95), (0, 0.8, 1.86), lens=33, fstop=5.6, focus=(0, 0.75, 1.8))
        S["up"] = up
    elif shot == 7:  # superhero flight
        set_day_town(); d = biscuit(); cape = [box("cape", (1.0 + 0.1 * i, 0.42, 0.05), (0, 0, 0), mat("sheet", (0.95, 0.25, 0.5), 0.9), d.body, bevel=0.015) for i in range(4)]
        def up(t):
            d.place((-1.2 + 2.0 * t, -1.0, 9 + 0.35 * math.sin(t * 5)), 0.5); d.pose(t, 0.3, (-0.25, 0, 0), (-1.5, -1.5, 1.4, 1.4), 0, (0.1, 0.15 * math.sin(t * 6), 0)); d.face("evil", t, look=(0, -0.3))
            for p, sg in d.ears: p.rotation_euler = (1.2, sg * (1.4 + 0.25 * math.sin(t * 34)), 0)
            for i, c in enumerate(cape): c.location = (0, -0.35 + 0.42 * i, 1.55 + 0.1 * i + 0.1 * i * math.sin(t * 20 - i)); c.rotation_euler = (0.2 * math.sin(t * 20 - i), 0, 0)
            cam((0.6, -5.2, 9.4), (-0.05, -1, 9.9), lens=28, fstop=16)
        S["up"] = up
    elif shot == 8:  # room shakes
        lounge(); m = owner(); table((0, -0.7, 0), 1.9, 0.7, 0.8, (0.3, 0.6, 0.9)); gl = cyl("gls", 0.14, 0.34, (0.6, -0.7, 1.02), mat("glass", (0.6, 0.85, 1), 0.1)); e, top, ch = bag(None, (-0.5, -0.7, 1.27), 0.65); c = chip(None, (0, 0, 0), 1.0); vase = cyl("vase", 0.16, 0.5, (0.05, -0.6, 1.1), mat("vase", (0.2, 0.65, 0.4), 0.3), r2=0.1)
        def up(t):
            a = 0.02 + 0.09 * ramp(t, 0.1, 1.0); q = math.sin(t * 60) * a; sitm(m, t, (-1.0, 0, -0.2), (-1.7, 0, 0.45), (0, 0, q), z=abs(q)); m.face("neutral" if t < 0.3 else "stare", t, look=(math.sin(t * 7) * 0.8, 0))
            gl.location.z = 1.02 + abs(q) * 1.5; vase.location.z = 1.1 + abs(math.cos(t * 55)) * a * 1.5; e.location.z = 1.27 + abs(math.sin(t * 50)) * a; c.location = (-0.32, 0.12, 1.5 + q * 0.3)
            cam((q * 0.6, -4.2, 2.0 + 0.5 * math.cos(t * 57) * a), (q * 0.3, 0.8, 1.6), lens=29, fstop=8)
        S["up"] = up
    elif shot == 9:  # door blows in
        room((0.62, 0.85, 0.78), frames=False); BG.inputs[0].default_value = (0.9, 0.9, 0.85, 1); H = mat("hw3", (0.62, 0.85, 0.78), 0.8)
        box("wl", (5, 0.3, 6), (-3.45, 2.2, 3), H); box("wr", (5, 0.3, 6), (3.45, 2.2, 3), H); box("wt", (1.9, 0.3, 3.2), (0, 2.2, 4.5), H)
        plane("sky", 4, 6, (0, 3.7, 2.0), mat("skyw", (1, 0.95, 0.8), 1, emit=5.0)); dr = empty("dr", (0, 2.0, 0)); box("dor", (1.86, 0.14, 2.86), (0, 0, 1.45), mat("doorc", (0.5, 0.24, 0.12), 0.5), dr, bevel=0.03); sphere("kn", (0.09,) * 3, (0.7, -0.14, 1.4), mat("gold", (1, 0.8, 0.3), 0.2, metal=1.0), dr, seg=12)
        d = biscuit(); pf = puffs(20)
        def up(t):
            j = max(0, t - 0.25); f = min(1, j / 0.28); dr.rotation_euler = (1.5 * f ** 2 if j else 0.02 * math.sin(t * 80), 0, 0); dr.location = (0, 2.0 - 0.5 * f, 0.05)
            show(d.root, t > 0.25); d.place((0, 3.0 - 1.3 * ramp(t, 0.55, 1.1), 0), 0); br_ = math.sin(t * 16) * 0.04
            if t > 0.25: d.pose(t, 0, (0.1, 0, 0), body_z=br_); d.face("evil" if t < 0.95 else "stare", t)
            pf((0, 1.6, 0.2), j / 0.6, 1.5); cam((0, -4.0, 0.95), (0, 2, 1.55), lens=28, fstop=11); kick(t, 0.25, 0.22)
        S["up"] = up
    elif shot == 10:  # innocent next to me
        lounge(); m = owner(); d = biscuit(); e, top, ch = bag(None, (0, 0, 0), 0.6)
        def up(t):
            sitm(m, t, head=(0, 0, 0.55 * ramp(t, 0.35, 0.5)), x=-0.75); m.face("stare" if t < 0.5 else "deadpan", t, look=(0.8 * ramp(t, 0.3, 0.45), 0)); e.location = (-0.75, 0.15, 1.2)
            d.place((0.85, 1.0, 0.72), -0.25); d.pose(t, 1.0, (-0.1, 0.32 * ramp(t, 0.6, 0.8), -0.25), (-0.35, -0.35, -1.2, -1.2), -0.1, (0.0, 0, 0)); d.face("sad", t)
            for ey in d.eyes: ey.scale = (0.12, 0.03, 0.155)
            cam((0.05, -3.7, 2.0), (0.05, 1, 1.75), lens=30, fstop=8)
        S["up"] = up
    elif shot in (11, 12):  # offers a chip... he turns away
        lounge(); m = owner(); d = biscuit(); c = chip(None, (0, 0, 0), 1.0)
        def up(t):
            T = t + (1.3 if shot == 12 else 0); sitm(m, t, (-1.5, 0, 0.55), (-0.9, 0, 0.2), (0, 0, 0.55), x=-0.95, rz=0.35); m.face("happy" if T < 1.75 else "deadpan", t, look=(0.7, 0))
            d.place((0.85, 0.95, 0.72), -0.55); sn = 0.05 * math.sin(T * 26) if 0.35 < T < 1.3 else 0; aw = ramp(T, 1.5, 1.72)
            d.pose(t, 0.8 * (1 - aw), (0.15 * (1 - aw) - 0.35 * aw + sn, 0, 1.15 * aw), (-0.35, -0.35, -1.2, -1.2), -0.1); d.face("deadpan" if aw > 0.5 else "happy" if T < 0.35 else "neutral", t)
            c.location = (0.12, 0.05, 1.42)
            if shot == 11: cam((0.3, -3.0, 1.9), (0.1, 0.7, 1.6), lens=31, fstop=8)
            else: cam((0.55, -2.4, 1.7), (0.5, 0.8, 1.65), lens=31, fstop=8)
        S["up"] = up
    elif shot == 13:  # fine, mine
        room((0.62, 0.85, 0.78)); m = owner(); c = chip(m.sh["R"], (0.05, -0.12, -1.04), 1.2)
        def up(t):
            z = ramp(t, 0.65, 1.1); m.place((0, 0, 0)); m.pose(armR=(-1.92 * ramp(t, 0.45, 0.9), 0, 0.58 * ramp(t, 0.45, 0.9))); m.face("deadpan" if t < 0.72 else "scream", t, look=(0, -0.6 * z))
            cam((0, -2.7, 1.85), (0, 0, 1.8), lens=33, fstop=9)
        S["up"] = up
    elif shot == 14:  # he wants THAT one
        lounge(); m = owner(); d = biscuit(); c = chip(m.sh["R"], (0.05, -0.12, -1.04), 1.2)
        def up(t):
            nr = ramp(t, 0.35, 0.5); sitm(m, t, (-1.0, 0, -0.2), (-1.7, 0, 0.6), (0, 0, 0.5 * ramp(t, 0.6, 0.75)), x=-0.6); m.face("scream" if t < 0.4 else "deadpan" if t > 0.8 else "stare", t, look=(0.8 * nr, 0))
            x = lerp(2.8, 1.0, nr); d.place((x, 0.75, 0.72), -0.95); d.pose(t, 1.2, (0.02, 0, -0.1), (-0.35, -0.35, -1.2, -1.2), -0.05); d.face("stare", t, look=(-0.6, -0.2))
            for p, sg in d.ears: p.rotation_euler = (0, sg * 2.6, 0)
            z = ramp(t, 0.7, 1.8); cam(vlerp((0.0, -4.0, 1.95), (0.0, -3.4, 1.9), z), (-0.02, 0.8, 1.72), lens=31, fstop=8); kick(t, 0.45, 0.08)
        S["up"] = up
    return S


run2(build, DUR)
