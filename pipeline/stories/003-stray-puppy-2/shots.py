"""Story 003 - The Stray Puppy (Part 2). Who took him away? Wordless: music, SFX and short text cards."""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", ".."))
from lib3d import *  # noqa: F401,F403

# seconds per shot - keep in sync with config.json
DUR = [5.5, 6.0, 6.5, 5.0, 6.0, 6.0, 8.0, 8.5]
TEX = os.path.join(ROOT, "tex")


def ramp(t, a, b):
    return smooth((t - a) / (b - a))


def no_scarf(leo):
    for o in leo.scarf.children_recursive:
        o.hide_render = True


def lantern_energy(lan, v):
    bpy.data.objects[lan["light"]].data.energy = v


def set_road():
    """Night road running away from the camera between dark houses with a few lit windows."""
    BG.inputs[0].default_value = (0.008, 0.012, 0.04, 1)
    BG.inputs[1].default_value = 1.0
    box("road", (60, 90, 0.2), (0, 30, -0.1), mat("asph", (0.07, 0.07, 0.08), 0.3))
    for i in range(14):
        box("dash", (0.14, 1.6, 0.01), (0, -4 + i * 4.0, 0.006), mat("dash", (0.8, 0.8, 0.7), 0.6))
    rnd = random.Random(4)
    for side in (-1, 1):
        box("walk", (3, 90, 0.2), (side * 4.6, 30, 0.1), mat("sidew", (0.4, 0.4, 0.42), 0.55))
        for i in range(9):
            h = rnd.uniform(4.5, 8.0)
            y = 1 + i * 5.6
            box("house", (5, 5.0, h), (side * 8.3, y, h / 2), mat(f"house{i % 3}", ((0.35, 0.16, 0.12), (0.2, 0.2, 0.28), (0.28, 0.22, 0.17))[i % 3], 0.9))
            for z in (1.8, 3.9):
                lit = rnd.random() < 0.45
                box("win", (0.06, 1.1, 1.1), (side * 5.78, y, z), mat("winlit" if lit else "windark", (1, 0.75, 0.4) if lit else (0.05, 0.06, 0.1), 0.3, emit=2.2 if lit else 0.0))
        for i in range(4):
            y = 4 + i * 10
            cyl("lp", 0.07, 4.6, (side * 3.4, y, 2.3), mat("polec", (0.12, 0.13, 0.15), 0.4, metal=0.6))
            sphere("lb", (0.2, 0.2, 0.16), (side * 3.4, y, 4.65), mat("lampg", (1, 0.85, 0.55), 0.3, emit=9.0, emit_col=(1, 0.78, 0.45)))
            if i < 3:
                bpy.ops.object.light_add(type="POINT", location=(side * 3.2, y, 4.3))
                o = bpy.context.object; o.data.energy = 170; o.data.color = (1, 0.72, 0.42); o.data.shadow_soft_size = 0.3
    bpy.ops.object.light_add(type="SUN", location=(0, 0, 10))
    s = bpy.context.object; s.data.energy = 0.6; s.data.color = (0.55, 0.65, 1.0); s.rotation_euler = (0.7, -0.3, 0.3)


def build(shot):
    S = {}
    if shot == 0:  # hook: the hooded man finds the puppy's cardboard box
        set_street(night=True)
        P = precip("rain", ymin=-0.2, ymax=4.0, n=800)
        cardboard_box("shelter", (-0.55, 2.6, 0.22), 0.0)
        blanket("blk", (-0.55, 2.55, 0.3))
        pup = Dog("Pup", 0.42); pup.add_scarf()
        man = make_oldman()
        lan = lantern("lan", man.sh["L"], (0, -0.15, -1.15), energy=130)
        bpy.ops.object.light_add(type="AREA", location=(-3, -4, 7))
        bolt = bpy.context.object; bolt.data.size = 3; bolt.data.color = (0.75, 0.85, 1.0); look_at(bolt, (0.3, 2, 1))

        def up(t):
            precip_update(P, t)
            k = ramp(t, 0.0, 1.9)
            man.place((lerp(2.7, 1.0, k), lerp(1.0, 1.5, k), 0.22), lerp(-1.35, -0.95, k))
            bend = ramp(t, 2.7, 4.2)
            if k < 0.99:
                man.walk(t, 0.55, head=(0.15, 0, 0))
                man.sh["L"].rotation_euler = (-0.75, 0, 0.1)
            else:
                man.pose(armL=(-0.75 - 0.35 * bend, 0, 0.1), armR=(-1.25 * bend, 0, 0), head=(0.2 + 0.1 * bend, 0, 0),
                         body_rot=(0.3 * bend, 0, 0))
            man.expr("neutral", t)
            pup.place((-0.45, 2.3 + 0.2 * bend, 0.27), 0.3)
            pup.mood("scared", t)
            pup.pose(t, head=(-0.25, 0, 0.35), shiver=1.0, body_z=-0.06)
            fl = max(math.exp(-abs(t - 0.35) * 9), 0.8 * math.exp(-abs(t - 0.6) * 14), math.exp(-abs(t - 4.4) * 9))
            bolt.data.energy = 5200 * fl if fl > 0.02 else 0
            k2 = smooth(t / DUR[0])
            cam(vlerp((-1.0, -3.4, 1.35), (-0.85, -1.6, 1.1), k2), vlerp((0.25, 2.0, 1.25), (0.1, 2.0, 1.15), k2), lens=26, fstop=3.2, focus=(0.0, 2.0, 1.0))
        S["up"] = up

    elif shot == 1:  # the van drives away, the puppy cries at the rear window
        set_road()
        P = precip("rain", xr=5, ymin=-3.0, ymax=8.0, n=900)
        v = van()
        pup = Dog("Pup", 0.62); pup.add_scarf()
        pup.root.parent = v

        def up(t):
            precip_update(P, t)
            y = 0.9 * t + 0.62 * max(0, t - 2.6) ** 2.2
            v.location = (0, y, 0.02 * math.sin(t * 17))
            pup.place((0, 1.02, 1.05), 0.08 * math.sin(t * 1.4))
            pup.mood("sad", t)
            pup.pose(t, head=(-0.12 - 0.16 * max(0, math.sin(t * 5)), 0.08 * math.sin(t * 2.3), 0), shiver=0.5)
            cy = 0.9 * min(t, 2.6) + 0.25 * ramp(t, 2.6, 4.0)
            cam((0.25, cy - 3.6 - 0.2 * t, 1.75), (0, y, 1.6), lens=34, fstop=3.0, focus=(0, y, 1.9))
        S["up"] = up

    elif shot == 2:  # months behind bars: he will not eat, he only looks at the window
        set_interior(decor=False, wall_col=(0.3, 0.33, 0.4))
        scale_lights(0.17)
        crate("crate", (0, 1.0, 0), (2.3, 2.0, 1.95))
        pup = Dog("Pup", 0.55); pup.add_scarf()
        big = Dog("Max", 0.92); big.add_scarf()
        man = make_oldman(); man.place((-1.55, 3.1, 0), 0.45)
        BOWL = mat("bowl", (0.75, 0.12, 0.12), 0.35)
        cyl("bowl", 0.27, 0.16, (0.72, 0.35, 0.16), BOWL, r2=0.33)
        for i in range(12):
            a = i * 2.4
            sphere("kib", (0.05, 0.05, 0.04), (0.72 + 0.17 * math.cos(a) * (i % 3) / 2, 0.35 + 0.17 * math.sin(a) * (i % 3) / 2, 0.26), mat("kib", (0.45, 0.25, 0.1), 0.8), seg=8)
        bpy.ops.object.light_add(type="SPOT", location=(3.0, -2.6, 5.0))
        sp = bpy.context.object; sp.data.energy = 900; sp.data.color = (0.62, 0.75, 1.0); sp.data.spot_size = 0.75; sp.data.spot_blend = 0.7
        look_at(sp, (0, 0.8, 0.6))

        def up(t):
            grown = t > 3.4
            show(pup.root, not grown); show(big.root, grown)
            dim = 1 - math.exp(-((t - 3.4) / 0.22) ** 2)
            sp.data.energy = 900 * dim + 5
            d = big if grown else pup
            d.mood("sad", t)
            if grown:
                big.place((-0.05, 1.25, 0.08), 0.25)
                big.lie(t, head=(0.1, 0.06 * math.sin(t * 0.8), 0.12))
            else:
                pup.place((-0.15, 0.95, 0.08), 0.25)
                pup.pose(t, head=(-0.1, 0.05 * math.sin(t * 1.5), 0.15 * math.sin(t * 0.9)), shiver=0.4)
            man.expr("neutral", t); man.idle(t, 0.4, head=(0.25, 0, 0.1))
            k = smooth(t / DUR[2])
            cam(vlerp((0.5, -4.6, 1.7), (0.25, -3.5, 2.0), k), (0, 1.2, 1.1), lens=30, fstop=3.0, focus=(0, 0.8, 0.8))
        S["up"] = up

    elif shot == 3:  # one winter night he catches the boy's scent, escapes and runs through the storm
        set_snow()
        P = precip("snow", xr=9, ymin=-2.5, ymax=9, n=1500)
        dog = Dog("Max", 0.95); dog.add_scarf()
        man = make_oldman()
        lan = lantern("lan", man.sh["R"], (0, -0.15, -1.15), energy=160)

        def up(t):
            precip_update(P, t, drift=-0.9)
            if t < 1.7:
                dog.place((0, 1.0, 0), 0.45)
                dog.mood("neutral", t)
                dog.pose(t, wag=0.0, head=(-0.12 - 0.07 * math.sin(t * 16), 0, 0.2 * math.sin(t * 2.2)))
                man.place((40, 40, 0), 0)
                cam((0.95, -2.4, 1.65), (0.1, 0.6, 1.4), lens=32, fstop=2.2, focus=(0.2, 0.1, 1.4))
            else:
                u = t - 1.7
                x = -5.0 + 3.1 * u
                dog.place((x, 1.0, 0), 1.25)
                dog.mood("neutral", t)
                g = math.sin(u * 17)
                dog.pose(t, wag=0.0, head=(0.0, 0, -0.25), legs=(0.8 * g, 0.8 * g + 0.15, -0.8 * g, -0.8 * g + 0.15),
                         body_z=0.12 + 0.13 * abs(math.cos(u * 17)), body_rot=(0.1 * math.sin(u * 17 + 1), 0, 0))
                man.place((x - 3.6, 6.5, 0), 1.2)
                man.walk(t, 1.1); man.sh["R"].rotation_euler = (-1.5, 0, 0)
                cam((x + 1.5, -4.0, 1.25), (x - 0.15, 1.2, 1.25), lens=32, fstop=2.8, focus=(x, 0.8, 1.0))
        S["up"] = up

    elif shot == 4:  # back to the end of part 1: the lantern comes closer behind them
        set_snow()
        P = precip("snow", xr=8, ymin=-1.0, ymax=8, n=1000)
        leo = make_leo(); leo.place((0.4, 0.9, 0), -0.15); no_scarf(leo)
        dog = Dog("Max", 0.95); dog.add_scarf(); dog.place((-0.85, 1.0, 0), 0.25)
        man = make_oldman()
        lan = lantern("lan", man.sh["R"], (0, -0.15, -1.15), energy=260)

        def up(t):
            precip_update(P, t, drift=-0.3)
            k = ramp(t, 0.0, 4.4)
            man.place((lerp(-1.4, -0.35, k), lerp(12.0, 3.1, k), 0), lerp(0.12, 0.0, k))
            if k < 0.995:
                man.walk(t, 0.5, head=(0.15, 0, 0))
            else:
                man.idle(t, 0.3, head=(0.3, 0, 0))
            man.sh["R"].rotation_euler = (-0.95, 0, -0.15)
            man.expr("neutral", t)
            aware = t > 3.6
            leo.sit(t, hug=False, head_down=0.05)
            leo.sh["R"].rotation_euler = (-0.55, 0, -0.75)
            leo.expr("shock" if aware else "happy", t)
            if aware:
                leo.neck.rotation_euler = (0, 0, 0.35 * ramp(t, 3.6, 4.0))
            dog.lie(t, wag=0 if aware else 0.5, head=(-0.1 if aware else 0.05, 0.2, 0.35))
            dog.mood("scared" if aware else "happy", t)
            cam(vlerp((-0.2, -4.6, 1.5), (-0.15, -3.5, 1.05), smooth(t / DUR[4])), (-0.1, 1.6, 1.45), lens=30, fstop=4.0, focus=(-0.1, 0.9, 1.0))
        S["up"] = up

    elif shot in (5, 6):  # stand-off, then the truth
        set_snow()
        P = precip("snow", xr=8, ymin=-1.0, ymax=8, n=1000)
        leo = make_leo(); no_scarf(leo)
        dog = Dog("Max", 0.95); dog.add_scarf()
        man = make_oldman()
        lan = lantern("lan", None, (0.45, -0.35, 0.24), energy=70)
        if shot == 6:
            po = poster("po", os.path.join(TEX, "poster.png"), 1.0, 1.31)

        if shot == 5:
            def up(t):
                precip_update(P, t, drift=-0.4)
                k = ramp(t, 0.0, 0.7)
                sob = 0.03 * math.sin(t * 15)
                leo.place((-0.62, lerp(0.9, 0.35, k), 0), 0.85)
                leo.pose(armL=(0, -1.35 * k, 0), armR=(0, 1.35 * k, 0), head=(-0.28 + sob, 0, 0.05 * math.sin(t * 5)), legL=(0.12, 0, 0), legR=(-0.12, 0, 0),
                         body_z=abs(sob) * 0.5)
                leo.expr("cry", t)
                dog.place((-1.45, 1.6, 0), 0.75)
                dog.mood("sad", t); dog.pose(t, head=(0.1, 0, 0.1), shiver=0.5)
                step = ramp(t, 2.6, 3.6)
                man.place((lerp(1.55, 1.2, step), 0.75, 0), -0.95)
                if 0.01 < step < 0.99:
                    man.walk(t, 0.45, head=(0.25, 0, 0))
                else:
                    man.idle(t, 0.4, head=(0.25, 0, 0))
                man.expr("neutral", t)
                k2 = smooth(t / DUR[5])
                cam(vlerp((0.1, -5.8, 1.05), (0.0, -4.7, 1.0), k2), (0.05, 0.8, 1.5), lens=30, fstop=4.0, focus=(-0.4, 0.3, 1.3))
        else:
            def up(t):
                precip_update(P, t, drift=-0.4)
                off = t > 1.5
                man.set_hood(not off)
                kn = ramp(t, 2.0, 2.9)
                close = t > 3.9
                sniff = 0.02 * math.sin(t * 9)
                if not close:
                    man.place((1.2, 0.75, 0), -0.95)
                    lift = ramp(t, 0.6, 1.4) * (1 - ramp(t, 1.6, 2.2))
                    man.pose(armL=(-2.7 * lift, 0, 0.1), armR=(-2.7 * lift, 0, -0.1), legL=(1.45 * kn, 0, 0), legR=(1.45 * kn, 0, 0),
                             head=(0.2 + sniff, 0, 0), body_z=-0.72 * kn)
                    man.expr("sad" if t < 2.6 else "cry", t)
                    leo.place((-0.62, 0.35, 0), 0.85)
                    low = ramp(t, 2.2, 3.2)
                    leo.pose(armL=(0, -1.35 * (1 - low), 0), armR=(0, 1.35 * (1 - low), 0), head=(-0.2 + 0.2 * low, 0, 0))
                    leo.expr("cry" if t < 1.5 else "shock", t)
                    dog.place((-1.45, 1.6, 0), 0.75)
                    dog.mood("neutral" if t > 1.5 else "sad", t); dog.pose(t, head=(0, 0, 0.1))
                    show(po, False)
                    cam(vlerp((0.0, -4.7, 1.0), (0.25, -3.9, 1.0), smooth(t / 3.9)), (0.25, 0.7, 1.4), lens=30, fstop=4.0, focus=(0.6, 0.5, 1.4))
                else:
                    u = t - 3.9
                    man.place((0.25, 1.1, 0), -0.05)
                    man.pose(armL=(-1.25, 0, 0.12), armR=(-1.25, 0, -0.12), legL=(1.45, 0, 0), legR=(1.45, 0, 0),
                             head=(0.08 + sniff, 0, 0.06 * math.sin(t * 1.5)), body_z=-0.72)
                    man.expr("cry", t)
                    show(po, True)
                    po.location = (0.25, 0.0, lerp(0.55, 0.78, ramp(u, 0.0, 0.5)))
                    po.rotation_euler = (-0.12, 0, 0.02 * math.sin(t * 2))
                    leo.place((-1.2, -0.1, 0), 2.1)
                    leo.pose(head=(0.12, 0, 0)); leo.expr("shock", t)
                    dog.place((1.6, 0.9, 0), -0.55)
                    dog.mood("happy", t); dog.pose(t, wag=0.9, head=(0.1, 0, -0.1))
                    lan.location = (1.2, -0.5, 0.24)
                    cam(vlerp((0.2, -5.9, 1.45), (0.22, -4.3, 1.3), smooth(u / 4.1)), (0.2, 0.6, 1.15), lens=32, fstop=5.0, focus=(0.25, 0.1, 1.0))
        S["up"] = up

    elif shot == 7:  # warm home, half a sandwich again... and a photo on the mantel
        set_interior(decor=False, wall_col=(0.5, 0.34, 0.22))
        scale_lights(0.27)
        fire = fireplace((0, 3.55, 0))
        cyl("rug", 2.4, 0.02, (0, 1.0, 0.01), mat("rug2", (0.55, 0.12, 0.12), 0.95), seg=48)
        fr = empty("frame", (0.62, 3.2, 2.82))
        box("fr_b", (0.86, 0.06, 0.86), (0, 0.03, 0), mat("gold", (0.75, 0.5, 0.15), 0.35, metal=0.6), fr, bevel=0.02)
        plane("fr_p", 0.72, 0.72, (0, -0.012, 0), img_mat("photo", os.path.join(TEX, "photo.png"), emit=0.35), parent=fr)
        cyl("candle", 0.07, 0.35, (-0.75, 3.3, 2.55), mat("wax", (0.95, 0.9, 0.8), 0.5))
        sphere("cfl", (0.035, 0.035, 0.08), (-0.75, 3.3, 2.8), FLAME, seg=10)
        leo = make_leo(); no_scarf(leo)
        blk = box("lblk", (1.15, 0.62, 0.55), (0, 0.06, 1.72), mat("blanket", (0.35, 0.55, 0.95), 0.95), leo.body, bevel=0.1)
        dog = Dog("Max", 0.95); dog.add_scarf()
        man = make_oldman(); man.set_hood(False)
        half_a = sandwich("sa", (0, -0.25, -0.62), leo.sh["L"], 0.95)
        half_b = sandwich("sb", (0, -0.25, -0.62), leo.sh["R"], 0.95)
        dogs = sandwich("sg", (0.12, 0.0, 0.03), None, 0.8)

        def up(t):
            fire(t)
            given = t > 2.3
            show(half_a, not given); show(half_b, True); show(dogs, given)
            if t < 4.7:
                reach = ramp(t, 1.0, 2.1) * (1 - ramp(t, 2.4, 3.0))
                leo.place((-0.85, 1.0, 0), 0.4)
                leo.sit(t, hug=False, head_down=0.12)
                leo.sh["L"].rotation_euler = (-1.0 - 0.3 * reach, 0, 0.1 + 0.6 * reach)
                leo.sh["R"].rotation_euler = (-1.25, 0, 0.1)
                leo.expr("happy", t)
                dog.place((0.25, 1.35, 0), -0.1)
                eat = max(0.0, t - 2.5)
                dog.lie(t, wag=1.0, head=(0.45 + 0.13 * math.sin(eat * 12) if eat else 0.05, 0, -0.35 if not given else 0))
                dog.mood("happy", t)
                man.place((1.3, 1.6, 0), -0.4)
                man.sit(t, hug=False, head_down=0.12)
                man.expr("happy", t)
                cam(vlerp((0.1, -4.6, 1.7), (0.1, -3.8, 1.55), smooth(t / 4.7)), (0.1, 1.6, 1.25), lens=30, fstop=4.0, focus=(0, 1.1, 1.0))
            elif t < 6.4:  # the photo
                man.place((30, 30, 0), 0)
                leo.place((-20, 1, 0), 0); dog.place((-20, 4, 0), 0)
                u = (t - 4.7) / 1.7
                cam(vlerp((0.35, 0.3, 2.5), (0.55, 1.6, 2.75), smooth(u)), (0.62, 3.2, 2.8), lens=38, fstop=4.0, focus=(0.62, 3.2, 2.82))
            else:  # his face, the photo behind him
                u = (t - 6.4) / 2.1
                leo.place((-0.35, 1.7, 0.45), 0.12)
                leo.pose(armL=(-0.3, 0, 0.1), armR=(-0.3, 0, -0.1), head=(-0.05, 0, 0.03 * math.sin(t * 3)))
                leo.expr("shock", t)
                show(half_b, False); show(dogs, False)
                dog.place((-20, 4, 0), 0); man.place((30, 30, 0), 0)
                cam(vlerp((0.1, -1.5, 2.15), (0.0, -0.75, 2.2), smooth(u)), (0.12, 2.2, 2.35), lens=32, fstop=6.0, focus=(-0.3, 1.5, 2.2))
        S["up"] = up
    return S


run(build, DUR)
