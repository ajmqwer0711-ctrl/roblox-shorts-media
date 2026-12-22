"""Story 002 - The Stray Puppy (Part 1). Wordless: music, SFX and short text cards."""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", ".."))
from lib3d import *  # noqa: F401,F403

# seconds per shot - keep in sync with config.json
DUR = [5.0, 5.5, 6.5, 5.5, 5.5, 7.0, 7.0, 6.0]


def build(shot):
    S = {}
    if shot == 0:  # hook: rainy night, Leo shares half his sandwich with a shivering puppy
        set_street(night=True)
        P = precip("rain", ymin=-0.5, ymax=4.0)
        leo = make_leo(); leo.place((0.6, 0.5, 0.22), -0.85)
        pup = Dog("Pup", 0.5); pup.place((-0.7, 0.2, 0.22), 1.0)
        half_a = sandwich("sa", (0, -0.25, -0.62), leo.sh["R"], 0.9)
        half_b = sandwich("sb", (0, -0.25, -0.62), leo.sh["L"], 0.9)
        on_ground = sandwich("sg", (-0.25, -0.05, 0.24), None, 0.6)

        def up(t):
            k = smooth(t / DUR[0])
            cam(vlerp((-0.05, -3.4, 1.1), (-0.05, -2.8, 1.0), k), (-0.05, 0.35, 0.62), lens=28, fstop=2.4, focus=(-0.05, 0.3, 0.62))
            precip_update(P, t)
            reach = smooth(min(1, max(0, (t - 1.4) / 1.0)))
            leo.sit(t, hug=False, head_down=0.3)
            leo.pose(armL=(-1.1, 0, 0.15), armR=(-1.1 - 0.5 * reach, 0, -0.15 - 0.6 * reach),
                     legL=(-1.45, 0, 0.05), legR=(-1.45, 0, -0.05), head=(0.3, 0, -0.35 * reach), body_z=-0.72, body_rot=(0.08, 0, 0))
            given = t > 2.5
            for o in half_a.children_recursive:
                o.hide_render = given
            for o in on_ground.children_recursive:
                o.hide_render = not given
            leo.expr("sad" if t < 2.6 else "happy", t)
            eat = max(0.0, t - 2.7)
            pup.mood("sad" if t < 2.7 else "happy", t)
            pup.pose(t, wag=0 if t < 2.7 else 1.0, head=(0.45 + 0.15 * math.sin(eat * 12) if eat > 0 else -0.1, 0, 0),
                     legs=(0, 0, 0, 0), shiver=1.0 if t < 2.7 else 0.2)
        S["up"] = up

    elif shot == 1:  # school: everyone has lunch, Leo has an empty tray; they laugh at him
        set_interior(decor=False, wall_col=(0.78, 0.68, 0.52))
        box("table", (5.5, 1.6, 0.1), (0, 0.2, 1.25), mat("tablec", (0.92, 0.92, 0.95), 0.4), bevel=0.02)
        for x in (-2.4, 2.4):
            box("tleg", (0.12, 1.3, 1.2), (x, 0.2, 0.6), mat("metal", (0.5, 0.5, 0.55), 0.3, metal=0.6))
        TRAY = mat("tray", (0.3, 0.55, 0.9), 0.4)
        BENCH = mat("bench", (0.55, 0.35, 0.2), 0.6)
        for y in (-0.75, 1.15):
            box("bench", (5.5, 0.5, 0.1), (0, y, 0.6), BENCH, bevel=0.02)
            for x in (-2.4, 2.4):
                box("bleg", (0.1, 0.4, 0.6), (x, y, 0.3), BENCH)
        leo = make_leo(); leo.place((-2.0, -0.6, 0), 0.25)
        kids = [Char("K1", (0.95, 0.2, 0.2), (0.2, 0.2, 0.3), 0.76, hair_dad, (0.1, 0.05, 0.02)),
                Char("K2", (0.6, 0.3, 0.9), (0.9, 0.6, 0.8), 0.72, hair_girl, (0.95, 0.75, 0.2), shoes=(1, 1, 1)),
                Char("K3", (0.15, 0.7, 0.85), (0.25, 0.25, 0.3), 0.78, hair_boy, (0.2, 0.2, 0.9))]
        kids[0].place((0.4, 1.0, 0), math.pi - 0.5)
        kids[1].place((1.7, 1.0, 0), math.pi - 0.7)
        kids[2].place((1.2, -0.6, 0), -0.9)
        box("trayL", (0.8, 0.55, 0.04), (-2.0, -0.15, 1.32), TRAY, bevel=0.015)
        for x, y in ((0.4, 0.6), (1.7, 0.6), (1.2, -0.15)):
            box("tray", (0.8, 0.55, 0.04), (x, y, 1.32), TRAY, bevel=0.015)
            sandwich("ks", (x - 0.15, y, 1.34), None, 0.7)
            sphere("apple", (0.11, 0.11, 0.11), (x + 0.22, y + 0.05, 1.45), mat("applec", (0.9, 0.1, 0.12), 0.3))
            cyl("juice", 0.07, 0.24, (x + 0.25, y - 0.15, 1.46), mat("juicec", (1, 0.6, 0.1), 0.4))

        def up(t):
            k = smooth(t / DUR[1])
            cam(vlerp((-0.2, -6.4, 3.0), (-0.6, -5.2, 2.7), k), (-0.4, 0.3, 1.45), lens=28, fstop=5.0, focus=(-0.4, 0.2, 1.5))
            leo.expr("sad", t)
            leo.pose(armL=(-0.9, 0, 0.1), armR=(-0.9, 0, -0.1), legL=(-1.3, 0, 0.05), legR=(-1.3, 0, -0.05),
                     head=(0.35, 0, 0), body_z=-0.2, body_rot=(0.05, 0, 0))
            for i, c in enumerate(kids):
                laugh = t > 1.2
                c.expr("grin" if laugh else "neutral", t)
                bob = abs(math.sin(t * 10 + i)) * 0.06 if laugh else 0
                point = (-1.6, 0, (0.4 if i == 0 else -0.4)) if laugh and i < 2 else (-0.3, 0, 0.1)
                c.pose(armL=point if i == 0 else (-0.9, 0, 0.2), armR=point if i != 0 else (-0.9, 0, -0.2),
                       legL=(-1.3, 0, 0.05), legR=(-1.3, 0, -0.05), head=(-0.15 * bob * 10, 0, 0),
                       body_z=-0.2 + bob, body_rot=(-0.1 if laugh else 0, 0, 0))
        S["up"] = up

    elif shot == 2:  # every night: cardboard shelter, blanket, Leo ties his red scarf on the puppy
        set_street(night=True)
        P = precip("rain", ymin=0.6, ymax=4.0, n=700)
        cardboard_box("shelter", (-0.4, 2.6, 0.22), 0.0)
        blanket("blk", (-0.4, 2.55, 0.3))
        leo = make_leo(); leo.place((0.75, 1.75, 0.22), 1.05)
        pup = Dog("Pup", 0.42); pup.place((-0.3, 2.2, 0.27), -0.25)
        psc = pup.add_scarf()

        def up(t):
            k = smooth(t / DUR[2])
            cam(vlerp((-1.2, -2.6, 1.6), (-0.8, -1.8, 1.4), k), (0.35, 2.0, 0.7), lens=26, fstop=2.8, focus=(0.2, 2.0, 0.7))
            precip_update(P, t)
            tie = t > 3.0
            for o in leo.scarf.children_recursive:
                o.hide_render = tie
            for o in psc.children_recursive:
                o.hide_render = not tie
            reach = smooth(min(1, max(0, (t - 2.0) / 1.0))) * (1 - smooth(min(1, max(0, (t - 3.6) / 0.8))))
            leo.sit(t, hug=False, head_down=0.25)
            leo.pose(armL=(-1.0 - 0.6 * reach, 0, 0.1), armR=(-1.0 - 0.6 * reach, 0, -0.4 * reach),
                     legL=(-1.45, 0, 0.05), legR=(-1.45, 0, -0.05), head=(0.25, 0, 0), body_z=-0.72, body_rot=(0.08, 0, 0))
            leo.expr("happy" if t > 3.4 else "neutral", t)
            pup.mood("happy", t)
            pup.pose(t, wag=1.0 if t > 3.2 else 0.4, head=(-0.15 + 0.1 * math.sin(t * 3), 0.25 * math.sin(t * 1.5), 0.3))
        S["up"] = up

    elif shot == 3:  # one morning the shelter is empty
        set_street(night=False, wet=False)
        cardboard_box("shelter", (-0.4, 2.6, 0.22), 0.0)
        blk = blanket("blk", (-0.4, 2.55, 0.3))
        leo = make_leo()
        sw = sandwich("lsw", (0, -0.25, -0.62), leo.sh["R"], 0.9)

        def up(t):
            run_k = smooth(min(1, t / 1.6))
            x = lerp(3.8, 0.8, run_k)
            leo.place((x, 1.4, 0.22), lerp(-1.3, 0.75, smooth(min(1, max(0, (t - 1.2) / 0.6)))))
            if t < 1.6:
                leo.walk(t, 1.6)
                leo.expr("happy", t)
            elif t < 3.0:
                leo.idle(t, 0.3, head=(0.15, 0, 0), arms=((-0.25, 0, 0.1), (-0.6, 0, -0.1)))
                leo.expr("shock", t)
            else:
                leo.sit(t, hug=True, head_down=0.55)
                leo.expr("cry", t)
            sw.hide_render = False
            for o in sw.children_recursive:
                o.hide_render = t > 3.0
            hw = leo.head_world()
            cam(vlerp((-0.4, -3.0, 1.8), (-0.2, -2.2, 1.5), smooth(t / DUR[3])), (0.3, 2.0, 0.85),
                lens=26, fstop=3.2, focus=(0.5, 1.6, 0.9))
        S["up"] = up

    elif shot == 4:  # months later: lost in a snowstorm
        set_snow()
        P = precip("snow", xr=9, ymin=-1.5, ymax=8, n=1400)
        leo = make_leo(); leo.place((0, 2.0, 0), 0)
        for o in leo.scarf.children_recursive:
            o.hide_render = True

        def up(t):
            precip_update(P, t, drift=-0.6)
            fall = smooth(min(1, max(0, (t - 3.6) / 0.9)))
            y = lerp(3.4, 1.4, smooth(min(1, t / 3.8)))
            leo.place((0.2 * math.sin(t * 1.3), y, 0), 0.15 * math.sin(t * 0.9))
            if fall < 0.01:
                leo.walk(t, 0.55, head=(0.25, 0, 0), arms=False)
                leo.sh["L"].rotation_euler = (-1.2, 0, -0.6)
                leo.sh["R"].rotation_euler = (-1.2, 0, 0.6)
            else:
                leo.pose(armL=(-0.6, 0, 0.3), armR=(-0.6, 0, -0.3), legL=(-0.6 * fall, 0, 0), legR=(-0.3 * fall, 0, 0),
                         head=(0.3, 0, 0), body_z=-0.55 * fall, body_rot=(0.9 * fall, 0, 0))
            leo.expr("sad", t)
            cam(vlerp((-5.2, -3.6, 2.4), (-4.4, -2.6, 1.9), smooth(t / DUR[4])), (0, y, 1.0 - 0.4 * fall), lens=40, fstop=3.5,
                focus=(0, y, 1.0))
        S["up"] = up

    elif shot == 5:  # lying in the snow; a big dog appears out of the blizzard, wearing the red scarf
        set_snow()
        P = precip("snow", xr=9, ymin=-1.5, ymax=12, n=1500)
        leo = make_leo(); leo.place((0, 0.0, 0), 0)
        for o in leo.scarf.children_recursive:
            o.hide_render = True
        dog = Dog("Max", 0.95); dog.add_scarf()

        def up(t):
            precip_update(P, t, drift=-0.6)
            leo.pose(armL=(0, 0, 0.5), armR=(0, 0, -0.5), head=(0.0, 0, 0.25), body_z=0.3, body_rot=(-math.pi / 2, 0, 0))
            leo.expr("sad" if t < 4.6 else "shock", t)
            if t < 4.6:
                for e in leo.eyes:
                    e.scale = (0.095, 0.03, 0.035)
            k = smooth(min(1, max(0, (t - 0.8) / 3.8)))
            dog.place((lerp(-1.0, 0.0, k), lerp(11.0, 3.25, k), 0), 0.1 * (1 - k))
            if k < 0.999:
                dog.walk(t, 0.7, wag=0.2, head=(0.15, 0, 0))
            else:
                dog.pose(t, wag=0.5, head=(0.55, 0, 0))
            dog.mood("sad", t)
            hw = leo.head_world()
            if t < 4.6:  # ground level next to his face, looking out over the snow
                cam((hw.x + 0.75, hw.y - 0.55, 0.45), (-0.4, 7.0, 1.3), lens=30, fstop=2.0,
                    focus=(lerp(-1.0, 0.0, k), lerp(11.0, 3.25, k), 1.2))
            else:  # side close-up: Leo's face and the dog with the red scarf above him
                cam((1.7, hw.y - 0.6, 1.7), (0, hw.y + 0.55, 0.75), lens=30, fstop=2.4, focus=(0, hw.y + 0.4, 0.7))
        S["up"] = up

    elif shot == 6:  # reunion: the dog licks his face, Leo sits up and hugs him
        set_snow()
        P = precip("snow", xr=8, ymin=-1.0, ymax=8, n=1100)
        leo = make_leo(); leo.place((0, 0.0, 0), 0)
        for o in leo.scarf.children_recursive:
            o.hide_render = True
        dog = Dog("Max", 0.95); dog.add_scarf()

        def up(t):
            precip_update(P, t, drift=-0.4)
            dog.mood("happy", t)
            if t < 2.2:
                leo.place((0, 0.0, 0), 0)
                leo.pose(armL=(0, 0, 0.5), armR=(0, 0, -0.5), head=(0, 0, 0), body_z=0.3, body_rot=(-math.pi / 2, 0, 0))
                leo.expr("shock" if t < 1.2 else "joy", t)
                dog.place((0, 3.15, 0), 0)
                dog.pose(t, wag=1.0, head=(0.65 + 0.12 * math.sin(t * 14), 0, 0))
                cam((2.0, 1.2, 1.15), (0, 2.25, 0.6), lens=30, fstop=2.4, focus=(0, 2.1, 0.55))
            else:
                leo.place((0.5, 0.15, 0), -0.6)
                hug = smooth(min(1, max(0, (t - 2.5) / 0.8)))
                sitk = smooth(min(1, (t - 2.2) / 0.5))
                leo.pose(armL=(-1.3 * hug - 0.2, 0, 0.55 * hug), armR=(-1.3 * hug - 0.2, 0, -0.55 * hug),
                         legL=(-1.45, 0, 0.05), legR=(-1.45, 0, -0.05), head=(lerp(-0.4, 0.15, sitk), 0, 0), body_z=-0.72,
                         body_rot=(0.15 * sitk, 0, 0))
                leo.expr("joy", t)
                dog.place((-1.2, 0.85, 0), 0.7)
                dog.pose(t, wag=1.0, head=(0.0, 0.15 * math.sin(t * 2), -0.35))
                k = smooth((t - 2.2) / 4.8)
                cam(vlerp((0.0, -3.8, 1.4), (0.0, -3.2, 1.35), k), (-0.2, 0.5, 0.95), lens=30, fstop=2.4, focus=(0.0, 0.3, 1.0))
        S["up"] = up

    elif shot == 7:  # ending: the dog curls around Leo to keep him warm; lantern light approaches
        set_snow()
        P = precip("snow", xr=8, ymin=-1.0, ymax=8, n=900)
        leo = make_leo(); leo.place((0.35, 0.9, 0), -0.15)
        for o in leo.scarf.children_recursive:
            o.hide_render = True
        dog = Dog("Max", 0.95); dog.add_scarf(); dog.place((-0.85, 1.0, 0), 0.25)
        bpy.ops.object.light_add(type="POINT", location=(3, 8, 1.6))
        lan = bpy.context.object; lan.data.energy = 0; lan.data.color = (1, 0.7, 0.35); lan.data.shadow_soft_size = 0.2
        glow = sphere("lantern", (0.12, 0.12, 0.16), (3, 8, 1.6), mat("lanternc", (1, 0.75, 0.4), 0.3, emit=0.001))

        def up(t):
            precip_update(P, t, drift=-0.3)
            leo.sit(t, hug=False, head_down=0.05)
            leo.sh["R"].rotation_euler = (-0.55, 0, -0.75)
            leo.expr("happy", t)
            dog.lie(t, wag=0.6, head=(0.05, 0.25, 0.4))
            dog.mood("happy", t)
            k = smooth(min(1, max(0, (t - 2.0) / 4.0)))
            lan.location = (lerp(5, 2.8, k), lerp(11, 6.5, k), 1.6 + 0.08 * math.sin(t * 6))
            glow.location = lan.location
            lan.data.energy = 400 * smooth(min(1, (t - 1.5) / 1.5)) if t > 1.5 else 0
            glow.material_slots[0].material.node_tree.nodes["Principled BSDF"].inputs["Emission Strength"].default_value = 15 * k
            cam(vlerp((-0.3, -3.6, 1.4), (-0.25, -4.6, 1.9), smooth(t / DUR[7])), (-0.3, 1.2, 0.85), lens=30, fstop=2.8,
                focus=(-0.3, 0.9, 0.8))
        S["up"] = up
    return S


run(build, DUR)
