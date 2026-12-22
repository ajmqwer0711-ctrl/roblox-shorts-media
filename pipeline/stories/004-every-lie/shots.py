"""Story 004 - EVERY LIE MAKES MY HEAD BIGGER (series "EVERY ...", ep. 1). Bright, fast, wordless comedy with a loop twist."""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", ".."))
from lib3d import *  # noqa: F401,F403

# seconds per shot - keep in sync with config.json
DUR = [4.6, 4.2, 5.0, 5.2, 5.2]


def ramp(t, a, b):
    return smooth((t - a) / (b - a))


def head(c, k):
    c.neck.scale = (k, k, k)


def build(shot):
    S = {}
    if shot == 0:  # kitchen: empty cookie jar, crumbs on his face, two lies
        set_interior(decor=False, wall_col=(1.0, 0.83, 0.5)); day_window(); scale_lights(0.5)
        CAB = mat("cab", (0.96, 0.96, 0.98), 0.5)
        box("counter", (4.2, 1.0, 1.35), (-1.7, 3.2, 0.68), CAB, bevel=0.03)
        box("ctop", (4.4, 1.15, 0.12), (-1.7, 3.15, 1.4), mat("ctop", (0.4, 0.26, 0.17), 0.4), bevel=0.02)
        for x in (-3.2, -2.2, -1.2, -0.2):
            box("cdoor", (0.86, 0.05, 1.0), (x, 2.68, 0.68), mat("cabd", (0.55, 0.82, 0.86), 0.5), bevel=0.02)
        box("shelf", (1.7, 0.5, 0.09), (-0.75, 3.6, 3.3), mat("ctop", (0.4, 0.26, 0.17), 0.4), bevel=0.02)
        cyl("jar", 0.42, 0.8, (-0.75, 3.45, 3.76), mat("jar", (0.95, 0.35, 0.3), 0.3))
        text_obj("jt", "COOKIES", 0.19, (-0.75, 3.0, 3.76), mat("jtx", (1, 1, 1), 0.5), extrude=0.005)
        CK, CH = mat("cookie", (0.78, 0.5, 0.2), 0.8), mat("choc", (0.2, 0.09, 0.03), 0.6)
        milo = make_milo(); mom = make_milo_mom()
        ck = cyl("cookie", 0.24, 0.07, (0.0, -0.3, -0.85), CK, milo.sh["R"], rot=(math.pi / 2, 0, 0))
        for a in range(5):
            sphere("chip", (0.035, 0.035, 0.03), (0.12 * math.cos(a * 1.26), -0.35, -0.85 + 0.12 * math.sin(a * 1.26)), CH, milo.sh["R"], seg=8)
        for i in range(9):
            sphere("crumb", (0.026, 0.02, 0.022), (-0.24 + 0.06 * i, -0.475, -0.27 - 0.05 * (i % 3)), CK, milo.head, seg=8)
        rnd = random.Random(1)
        for i in range(14):
            sphere("crumbf", (0.05, 0.05, 0.03), (-0.7 + rnd.uniform(-0.7, 0.7), rnd.uniform(-0.4, 0.5), 0.03), CK, seg=8)

        def up(t):
            k = elastic(t, 0.5, 1.0, 1.6) if t < 2.95 else elastic(t, 2.95, 1.6, 2.35)
            head(milo, k)
            milo.place((-0.65, 0.3, 0), 0.3)
            hop = 0.12 * max(0, math.sin((t - 0.5) * 9)) * math.exp(-3 * max(0, t - 0.5)) if t > 0.5 else 0
            shake_no = 0.35 * math.sin(t * 17) if 0.1 < t < 0.5 or 2.5 < t < 3.0 else 0
            milo.pose(armL=(-0.5, 0, 0.1), armR=(0.45, 0, 0.0), head=(0, 0, shake_no), body_z=hop)
            milo.expr("grin" if t < 0.55 else "shock" if t < 1.9 else "grin" if t < 3.05 else "shock", t)
            mom.place((1.0, 0.55, 0), -0.55)
            surprised = 0.65 < t < 1.7 or t > 3.15
            mom.pose(armL=(0, -0.5, 0), armR=((-1.35 if not surprised else -2.3), 0, -0.15), head=(0.12, 0, 0.0))
            mom.expr("shock" if surprised else "neutral", t)
            for b, sg in zip(mom.brows, (1, -1)):
                if not surprised:
                    b.rotation_euler = (0, -0.35 * sg, 0)
            z = ramp(t, 0.0, 4.6)
            cam(vlerp((0.1, -4.9, 1.9), (0.1, -4.5, 2.0), z), (0.12, 0.6, 1.75), lens=29, fstop=6.0, focus=(0, 0.3, 1.6))
        S["up"] = up

    elif shot == 1:  # classroom: the head crushes the desk
        set_interior(decor=False, wall_col=(0.62, 0.86, 0.72)); day_window(); scale_lights(0.5)
        box("bframe", (3.9, 0.1, 2.1), (-0.9, 3.78, 3.3), mat("bfr", (0.55, 0.34, 0.18), 0.6), bevel=0.02)
        box("board", (3.65, 0.1, 1.85), (-0.9, 3.72, 3.3), mat("brd", (0.05, 0.25, 0.16), 0.8))
        text_obj("bt", "HOMEWORK\nDUE TODAY!", 0.42, (-0.9, 3.65, 3.3), mat("chalk", (0.95, 0.95, 0.9), 0.9), extrude=0.003)
        W = mat("desk", (0.85, 0.6, 0.32), 0.5); L = mat("metal", (0.5, 0.5, 0.55), 0.3, metal=0.6)
        milo = make_milo()
        desk = empty("deskM", (-0.45, 0.0, 0))
        box("dt", (1.5, 0.8, 0.09), (0, 0, 1.02), W, desk, bevel=0.02)
        for x in (-0.65, 0.65):
            for y in (-0.3, 0.3):
                box("dl", (0.07, 0.07, 1.0), (x, y, 0.5), L, desk)
        teach = Char("Teach", (0.85, 0.25, 0.25), (0.2, 0.2, 0.28), 1.0, hair_dad, (0.5, 0.5, 0.52))
        G = mat("glass_fr", (0.05, 0.05, 0.06), 0.3)
        for x in (0.19, -0.19):
            for dz in (0.15, -0.15):
                box("gl", (0.3, 0.03, 0.03), (x, -0.47, 0.04 + dz), G, teach.head)
            for dx in (0.15, -0.15):
                box("gl", (0.03, 0.03, 0.3), (x + dx, -0.47, 0.04), G, teach.head)
        kid = Char("KidB", (0.2, 0.75, 0.35), (0.3, 0.25, 0.2), 0.76, hair_girl, (0.95, 0.55, 0.15), shoes=(1, 1, 1))

        def up(t):
            head(milo, elastic(t, 1.35, 2.35, 3.7, 0.7))
            big = t > 1.35
            milo.place((-0.45, 0.75, 0), 0.05)
            milo.pose(armL=(-0.8, 0, 0.1), armR=(-0.8, 0, -0.1), legL=(-1.4, 0, 0), legR=(-1.4, 0, 0), body_z=-0.32,
                      head=(0.02 * math.sin(t * 9), 0, 0.12 * math.sin(t * 16) if 0.8 < t < 1.35 else 0))
            milo.expr("grin" if t < 1.45 else "shock", t)
            q = ramp(t, 1.45, 1.75)
            desk.scale = (1 + 0.05 * q, 1, 1 - 0.22 * q); desk.rotation_euler = (0, 0.12 * q, 0)
            teach.place((1.45, 1.7, 0), -0.75)
            teach.pose(armL=(0, -0.45, 0), armR=((-1.4 if not big else -2.6), 0, 0), head=(0.1 if not big else -0.15, 0, 0))
            teach.expr("neutral" if not big else "shock", t)
            fly = ramp(t, 1.4, 1.85)
            kid.place((-1.65 - 1.2 * fly, 1.9, 0.9 * math.sin(math.pi * fly)), 0.5 - 2 * fly)
            kid.idle(t); kid.expr("happy" if not big else "shock", t)
            z = ramp(t, 1.2, 2.2)
            cam(vlerp((0.25, -4.6, 2.0), (0.2, -6.3, 2.3), z), vlerp((0.15, 0.9, 1.75), (0.0, 0.9, 2.15), z), lens=29, fstop=7.0, focus=(-0.3, 0.3, 1.8))
        S["up"] = up

    elif shot == 2:  # outside: two show-off lies in front of friends, then he lifts off
        set_day_town()
        milo = make_milo()
        a = Char("FrA", (0.95, 0.75, 0.1), (0.2, 0.3, 0.6), 0.78, hair_boy, (0.1, 0.55, 0.9))
        b = Char("FrB", (0.95, 0.4, 0.6), (0.9, 0.9, 0.95), 0.74, hair_girl, (0.3, 0.13, 0.05), shoes=(1, 0.5, 0.7))

        def up(t):
            k = elastic(t, 0.9, 3.0, 4.6, 0.7) if t < 2.6 else elastic(t, 2.6, 4.6, 7.0, 0.8)
            head(milo, k)
            lift = 3.6 * ramp(t, 3.3, 5.6) + (0.1 * math.sin(t * 6) if t > 3.3 else 0)
            milo.place((0, 1.6, lift), 0.0)
            boast = t < 0.95 or 1.9 < t < 2.65
            kick = 0.5 * math.sin(t * 14) if t > 3.4 else 0
            milo.pose(armL=(0, -2.2 if boast else (-1.2 + 0.4 * math.sin(t * 13) if t > 3.3 else -0.3), 0), armR=(0, 2.2 if boast else (1.2 + 0.4 * math.sin(t * 13) if t > 3.3 else 0.3), 0),
                      legL=(kick, 0, 0), legR=(-kick, 0, 0))
            milo.expr("grin" if boast else "shock", t)
            sh = t > 1.0
            for c, x, rz in ((a, -1.75, 2.35), (b, 1.75, -2.35)):
                c.place((x * (1 + 0.12 * ramp(t, 0.95, 1.3)), -0.2, 0), rz)
                c.pose(armL=(-0.2 if not sh else -2.4, 0, 0), armR=(-0.2 if not sh else -2.4, 0, 0), head=(-0.25 - 0.3 * ramp(t, 2.6, 4.5), 0, 0),
                       body_z=0.08 * abs(math.sin(t * 9 + x)) if sh else 0)
                c.expr("shock" if sh else "neutral", t)
            z = ramp(t, 0.7, 3.2); z2 = ramp(t, 3.3, 5.0)
            cam(vlerp((0.0, -7.2, 1.5), (0.0, -11.5, 1.6), z), vlerp(vlerp((0, 1.4, 2.4), (0, 1.4, 3.6), z), (0, 1.4, 5.4), z2), lens=27, fstop=11, focus=(0, 0.8, 2.5))
        S["up"] = up

    elif shot == 3:  # above the town: he confesses and deflates like a balloon
        set_day_town()
        milo = make_milo()
        CL = mat("cloud", (1, 1, 1), 0.9, emit=0.5)
        cl = []
        for i, (x, y, z) in enumerate(((-7, 8, 21), (8, 10, 25), (-9, 14, 29), (6, 4, 16), (-5, 12, 13))):
            e = empty("clg", (x, y, z)); cl.append((e, x))
            for q in (-1, 0, 1):
                sphere("c", (1.7, 1.2, 1.0 + 0.4 * (q == 0)), (q * 1.5, 0, 0.3 * (q == 0)), CL, e, seg=14)
        bird = empty("bird")
        BW = mat("birdc", (0.98, 0.98, 1.0), 0.7)
        box("bb", (0.5, 0.9, 0.45), (0, 0, 0), BW, bird, bevel=0.1)
        sphere("be", (0.05, 0.05, 0.07), (0.16, -0.45, 0.08), BLACK, bird, seg=8); sphere("be2", (0.05, 0.05, 0.07), (-0.16, -0.45, 0.08), BLACK, bird, seg=8)
        box("bk", (0.12, 0.25, 0.08), (0, -0.55, -0.04), mat("beak", (1, 0.6, 0.1), 0.5), bird, bevel=0.02)
        wings = []
        for sg in (1, -1):
            w = empty("wg", (0.22 * sg, 0, 0.1), bird); box("w", (0.8, 0.45, 0.07), (0.4 * sg, 0, 0), BW, w, bevel=0.02); wings.append((w, sg))

        def up(t):
            sorry = 3.2
            u = max(0.0, t - sorry)
            k = 7.0 if u <= 0 else max(1.0, 7.0 * math.exp(-1.35 * u) + 0.12 * math.sin(u * 40) * (u < 1.5))
            head(milo, k)
            base = 17 + 0.35 * math.sin(t * 1.8)
            if u <= 0:
                x, z, ry = 0.25 * math.sin(t * 1.3), base, 0.06 * math.sin(t * 1.5)
            else:  # zips around while the air rushes out
                x = 2.6 * math.sin(u * 7.0) * min(1, u * 1.6); z = base + 1.6 * math.sin(u * 5.2) - 1.3 * u * u; ry = u * 9.0
            milo.place((x, 2.0, z), 0.0)
            milo.root.rotation_euler = (0, ry, 0)
            sw = 0.5 * math.sin(t * 8)
            milo.pose(armL=(0, -1.6 + 0.3 * sw, 0), armR=(0, 1.6 - 0.3 * sw, 0), legL=(sw * 0.6, 0, 0), legR=(-sw * 0.6, 0, 0))
            milo.expr("cry" if u <= 0 else "shock", t)
            bx = lerp(-6.5, -3.4, ramp(t, 0.3, 1.4)) if t < 2.9 else lerp(-3.4, -9, ramp(t, 2.9, 3.6))
            bird.location = (bx, 0.0, 19.6 + 0.2 * math.sin(t * 5)); bird.rotation_euler = (0, 0, 1.0 if t < 2.9 else -1.2)
            for w, sg in wings:
                w.rotation_euler = (0, -sg * 0.7 * math.sin(t * 22), 0)
            for e, x0 in cl:
                e.location.x = x0 + 0.25 * t
            z2 = ramp(t, 0, 3.2)
            cam(vlerp((0, -16.5, 25.0), (0, -14.0, 24.0), z2), (0, 2.0, 18.4), lens=30, fstop=16, focus=(0, 2, 18))
        S["up"] = up

    elif shot == 4:  # home lawn: hug... and then Mom's head grows
        set_day_town()
        milo = make_milo(); mom = make_milo_mom()

        def up(t):
            land = min(1, t / 0.45)
            sq = 1 - 0.28 * math.exp(-((t - 0.5) / 0.09) ** 2)
            mz = 5.5 * (1 - land * land)
            milo.place((-0.72, 0.25, mz), 0.5)
            milo.root.scale = (0.78 * (2 - sq), 0.78 * (2 - sq), 0.78 * sq)
            hug = ramp(t, 0.9, 1.4) * (1 - ramp(t, 2.95, 3.2))
            milo.pose(armL=(-1.4 * hug, 0, 0.35 * hug), armR=(-1.4 * hug - (0 if t < 3.1 else 0.2), 0, -0.2 * hug), head=(-0.12, 0, 0.1))
            milo.expr("shock" if t < 0.8 else "joy" if t < 3.05 else "shock", t)
            pop = 2.9
            head(mom, elastic(t, pop, 1.0, 2.9, 0.75))
            mom.place((0.75, 0.55, 0), -0.6)
            mom.pose(armL=(-1.2 * hug, 0, 0.2 * hug), armR=(-1.2 * hug, 0, -0.35 * hug), head=(0.12 if t < pop else 0.0, 0, 0.1 * math.sin(t * 3)))
            mom.expr("happy" if t < pop + 0.1 else "shock" if t < 4.2 else "grin", t)
            z = ramp(t, 2.8, 3.4)
            cam(vlerp((0.05, -4.7, 1.7), (0.35, -7.6, 1.9), z), vlerp((0.05, 0.5, 1.6), (0.45, 0.5, 2.3), z), lens=29, fstop=6.0, focus=(0, 0.3, 1.6))
        S["up"] = up
    return S


run(build, DUR)
