"""Story 001 - Forgotten Birthday. Shots for lib3d (see pipeline/README.md)."""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", ".."))
from lib3d import *  # noqa: F401,F403

# shot lengths in seconds (narration + breathing room) - keep in sync with config.json
DUR = [4.2, 4.1, 5.8, 4.7, 5.2, 5.4, 3.0]

def build(shot):
    S = {}
    if shot == 0:  # hook: Benny alone with one cupcake, party blurred behind
        set_interior()
        b = make_benny(); b.place((0, -1.2, 0), 0)
        box("table", (1.8, 1.1, 0.08), (0, -2.0, 1.3), mat("tablec", (0.95, 0.95, 0.95), 0.4), bevel=0.02)
        for x in (-0.8, 0.8):
            for y in (-2.45, -1.55):
                box("tleg", (0.08, 0.08, 1.3), (x, y, 0.65), mat("tablec", (0.95, 0.95, 0.95), 0.4))
        cc, fl = cupcake((0.38, -2.2, 1.34))
        mia, mom, dad = make_mia(), make_mom(), make_dad()
        mia.place((-2.3, 2.6, 0), 0.3); mom.place((-3.4, 3.0, 0), 0.6); dad.place((-1.3, 3.2, 0), -0.2)
        g = gift((-2.0, 1.9, 0), 0.9)

        def up(t):
            k = smooth(t / DUR[0])
            hw = b.head_world()
            cam(vlerp((0.35, -5.6, 2.55), (0.25, -4.6, 2.45), k), (hw.x - 0.1, hw.y, hw.z - 0.25), lens=42, fstop=2.0, focus=hw)
            b.expr("sad" if t < 1.6 else "cry", t)
            b.idle(t, 0.6, head=(0.25, 0, 0), arms=((-0.35, 0, 0.05), (-0.35, 0, -0.05)))
            fl.scale = (0.025, 0.025, 0.05 * (1 + 0.15 * math.sin(t * 30)))
            for c, ph in ((mia, 0), (mom, 1), (dad, 2)):
                c.expr("grin", t)
                c.pose(armL=(-2.6 + 0.3 * math.sin(t * 8 + ph), 0, 0.3), armR=(-2.6 + 0.3 * math.sin(t * 8 + ph + 1), 0, -0.3),
                       body_z=abs(math.sin(t * 6 + ph)) * 0.12)
        S["up"] = up

    elif shot == 1:  # sister showered with gifts, Benny ignored at the edge
        set_interior()
        mia, mom, dad, b = make_mia(), make_mom(), make_dad(), make_benny()
        mia.place((-0.3, 0.6, 0), -0.1); mom.place((-1.7, 1.0, 0), 0.5); dad.place((1.1, 1.1, 0), -0.5)
        b.place((2.6, -0.3, 0), -0.6)
        gift((-0.25, -0.2, 0), 1.25)
        gift((0.75, -0.05, 0), 0.7, (0.2, 0.55, 1.0))
        gift((-1.2, -0.15, 0), 0.6, (0.4, 0.85, 0.35))
        cc, fl = cupcake((0, 0, 0))
        cc.parent = b.sh["L"]; cc.location = (0, -0.25, -1.05); cc.scale = (1.3,) * 3

        def up(t):
            k = smooth(t / DUR[1])
            cam(vlerp((-1.0, -7.5, 2.6), (1.4, -6.2, 2.4), k), vlerp((-0.3, 0.6, 1.6), (1.6, 0.2, 1.6), k), lens=32, fstop=4.0,
                focus=vlerp((-0.3, 0.6, 1.6), (2.4, -0.2, 1.6), k))
            mia.expr("grin", t)
            mia.pose(armL=(-2.8, 0, 0.4 + 0.2 * math.sin(t * 9)), armR=(-2.8, 0, -0.4 - 0.2 * math.sin(t * 9)),
                     body_z=abs(math.sin(t * 7)) * 0.25)
            for c, ph in ((mom, 0.0), (dad, 1.0)):
                c.expr("happy", t)
                clap = math.sin(t * 14 + ph)
                c.pose(armL=(-1.3, 0, -0.35 - 0.25 * clap), armR=(-1.3, 0, 0.35 + 0.25 * clap), head=(-0.05, 0, 0))
            b.expr("sad", t)
            b.idle(t, 0.5, head=(0.3, 0, 0.25), arms=((-0.55, 0, 0.05), (0, 0, -0.05)))
            fl.scale = (0.025, 0.025, 0.05 * (1 + 0.15 * math.sin(t * 30)))
        S["up"] = up

    elif shot == 2:  # Benny draws, offers the drawing, Mom turns away
        set_interior()
        b, mom = make_benny(), make_mom()
        box("table", (2.0, 1.2, 0.08), (-1.6, -1.05, 1.0), mat("tablec", (0.95, 0.95, 0.95), 0.4), bevel=0.02)
        for x in (-2.5, -0.7):
            for y in (-1.55, -0.55):
                box("tleg", (0.08, 0.08, 1.0), (x, y, 0.5), mat("tablec", (0.95, 0.95, 0.95), 0.4))
        cr = [cyl("crayon", 0.03, 0.3, (-2.3 + i * 0.12, -1.2, 1.06), mat(f"cr{i}", c, 0.5), rot=(0, math.pi / 2, 0.3 * i))
              for i, c in enumerate([(1, 0.2, 0.2), (0.2, 0.5, 1), (1, 0.85, 0.1), (0.3, 0.8, 0.3)])]
        pap = paper("drawing")
        mom.place((1.6, 0.4, 0), -0.9)
        phone = box("phone", (0.22, 0.04, 0.4), (0, -0.2, -1.05), mat("phonec", (0.1, 0.1, 0.12), 0.2, emit=0.0), mom.sh["R"], bevel=0.02)

        def up(t):
            T1, T2 = 2.3, 3.7
            if t < T1:  # drawing at the table
                b.place((-1.6, -0.25, 0), 0)
                b.expr("happy", t)
                s = math.sin(t * 16)
                b.pose(armL=(-1.2 + 0.05 * s, 0, 0.1), armR=(-1.2, 0, -0.35 + 0.12 * s), head=(0.45, 0, 0))
                pap.parent = None
                pap.location = (-1.6, -0.95, 1.045); pap.rotation_euler = (-math.pi / 2, 0, 0)
                cam((-1.2, -3.9, 2.6), (-1.6, -0.5, 1.6), lens=40, fstop=3.0, focus=(-1.6, -0.6, 1.8))
                mom.expr("neutral", t); mom.pose(armR=(-1.6, 0, 0.3), head=(0.35, 0, 0))
            else:
                k = smooth((t - T1) / 0.9)
                b.place(vlerp((-1.6, -0.25, 0), (0.2, -0.1, 0), k), lerp(0, 1.25, k))
                b.root.location.y = -0.25 + 0.05 * k
                if k < 1:
                    b.walk(t, 1.0, arms=False)
                    b.pose(armL=(-1.3, 0, 0.15), armR=(-1.3, 0, -0.15), legL=b.hip["L"].rotation_euler, legR=b.hip["R"].rotation_euler)
                else:
                    b.pose(armL=(-1.75, 0, 0.12), armR=(-1.75, 0, -0.12), head=(-0.15, 0, 0))
                pap.parent = b.root
                pap.location = (0, -1.0, 1.85); pap.rotation_euler = (0, 0, -0.7)
                b.expr("happy" if t < T2 else "sad", t)
                turn = smooth((t - T2) / 0.5)
                mom.place((1.6, 0.4, 0), lerp(-0.9, 2.4, turn))
                mom.expr("neutral", t)
                mom.pose(armR=(-1.6, 0, 0.3), head=(0.35 - 0.1 * turn, 0, 0))
                cam((0.6, -5.0, 2.2), (0.9, 0.1, 1.75), lens=32, fstop=4.0, focus=(0.9, 0.1, 1.8))
        S["up"] = up

    elif shot == 3:  # rain, Benny alone on the steps
        E = set_exterior(rain_ymin=-0.6)
        b = make_benny()
        b.place((0, 2.35, 0.5), 0)
        pap = paper("drawing", None, (0.85, 2.1, 0.53)); pap.rotation_euler = (math.pi / 2 - 0.15, 0, 0.4); pap.scale = (0.8,) * 3

        def up(t):
            k = smooth(t / DUR[3])
            rain_update(E["rain"], t)
            b.expr("cry", t)
            b.sit(t, hug=True, head_down=0.35)
            hw = b.head_world()
            cam(vlerp((2.5, -4.5, 2.2), (0.9, -1.6, 1.7), k), (hw.x, hw.y, hw.z - 0.3), lens=lerp(32, 45, k), fstop=2.8, focus=hw)
        S["up"] = up

    elif shot == 4:  # Mom picks up the drawing and flips it: the message
        set_interior()
        mom = make_mom()
        mom.place((0, 0.4, 0), 0)
        pap = paper("drawing")

        def up(t):
            T1 = 2.9
            if t < T1:
                flip = smooth((t - 0.9) / 0.9)
                pap.location = (0, -0.55, 2.0 + 0.03 * math.sin(t * 2))
                pap.rotation_euler = (0.05, 0, math.pi * flip)
                mom.expr("neutral" if flip < 0.5 else "shock", t)
                mom.pose(armL=(-1.4, 0, 0.35), armR=(-1.4, 0, -0.35), head=(0.35, 0, 0))
                cam((0.15, -2.05, 2.15), (0, -0.55, 2.0), lens=42, fstop=2.2, focus=(0, -0.55, 2.0))
            else:
                k = smooth((t - T1) / 2.0)
                pap.location = (0, -0.6, 1.7); pap.rotation_euler = (0.2, 0, math.pi)
                mom.expr("cry" if t > T1 + 0.9 else "shock", t)
                mom.pose(armL=(-1.2, 0, 0.35), armR=(-2.3, 0, 0.55), head=(-0.08, 0, 0))
                hw = mom.head_world()
                cam(vlerp((0.25, -3.3, 2.65), (0.1, -2.5, 2.6), k), hw, lens=50, fstop=2.0)
        S["up"] = up

    elif shot == 5:  # family comes out with umbrella + cake, hug
        E = set_exterior(rain_ymin=-3.5)
        b, mom, dad, mia = make_benny(), make_mom(), make_dad(), make_mia()
        b.place((0.6, 2.35, 0.5), 0)
        um = umbrella(dad.root, (-0.75, -0.35, 1.5)); um.scale = (1.1,) * 3
        ck, flames = cake((0, -0.7, 1.1))

        def up(t):
            rain_update(E["rain"], t)
            T1, T2 = 2.0, 3.2
            k = smooth(t / T1)
            mom.place(vlerp((-4.0, 0.2, 0), (-0.75, 1.95, 0), k)); mom.root.rotation_euler.z = face_to(mom, (0.6, 2.35, 0)) - 0.5
            dad.place(vlerp((-5.0, 1.2, 0), (-1.75, 2.45, 0), k)); dad.root.rotation_euler.z = face_to(dad, (0.6, 2.35, 0)) - 0.6
            mia.place(vlerp((4.0, 0.2, 0), (1.85, 1.75, 0), k)); mia.root.rotation_euler.z = face_to(mia, (0.6, 2.35, 0)) + 0.5
            for c in (mom, mia):
                if k < 1:
                    c.walk(t, 1.1, arms=False)
            if k < 1:
                dad.walk(t, 1.1)
            mom.pose(armL=(-1.45, 0, 0.1), armR=(-1.45, 0, -0.1), legL=mom.hip["L"].rotation_euler, legR=mom.hip["R"].rotation_euler)
            dad.pose(armL=dad.sh["L"].rotation_euler, armR=(-1.2, 0, 0.0), legL=dad.hip["L"].rotation_euler, legR=dad.hip["R"].rotation_euler)
            ck.parent = mom.root; ck.location = (0, -0.75, 1.25); ck.scale = (0.75,) * 3
            mia.pose(armL=(-1.0, 0, 0.1), armR=(-2.7 + 0.3 * math.sin(t * 10), 0, -0.3), legL=mia.hip["L"].rotation_euler, legR=mia.hip["R"].rotation_euler)
            for c in (mom, dad, mia):
                c.expr("happy", t)
            if t < T1:
                b.sit(t, hug=True, head_down=0.35); b.expr("cry", t)
            elif t < T2:
                b.sit(t, hug=False, head_down=-0.15); b.expr("shock", t)
            else:
                st = smooth((t - T2) / 0.6)
                b.pose(armL=(lerp(0, -1.6, st), 0, -0.2), armR=(lerp(0, -1.6, st), 0, 0.2),
                       legL=(lerp(-1.45, 0, st), 0, 0), legR=(lerp(-1.45, 0, st), 0, 0), head=(-0.1, 0, 0),
                       body_z=lerp(-0.72, 0.05 * abs(math.sin(t * 6)), st))
                b.expr("joy", t)
                b.place((0.6, lerp(2.35, 2.0, st), 0.5), lerp(0, -0.35, st))
                mom.pose(armL=(-1.5, 0, 0.1), armR=(-1.6, 0, 0.5))
            for f in flames:
                f.scale = (0.025, 0.025, 0.05 * (1 + 0.2 * math.sin(t * 31 + f.location.x * 10)))
            kc = smooth(t / DUR[5])
            cam(vlerp((1.2, -4.6, 2.6), (0.9, -3.4, 2.3), kc), (0.1, 2.0, 1.4), lens=30, fstop=4.0, focus=(0.4, 2.2, 1.4))
        S["up"] = up

    elif shot == 6:  # close-up: Benny happy with the cake glowing
        E = set_exterior(rain_ymin=0.0)
        b, mom = make_benny(), make_mom()
        b.place((0, 2.0, 0.5), 0)
        mom.place((-1.2, 1.4, 0), 0.6)
        E["rain"][0].scale.y = 1.0
        ck, flames = cake((0.1, 1.15, 0.95)); ck.scale = (0.7,) * 3

        def up(t):
            rain_update(E["rain"], t)
            b.expr("joy", t)
            b.idle(t, 0.8, head=(-0.12, 0, 0), arms=((-0.4, 0, 0.1), (-0.4, 0, -0.1)))
            mom.expr("happy", t); mom.pose(armL=(-1.7, 0, -0.6), armR=(-1.2, 0, 0.3), head=(0.1, 0, -0.3))
            for f in flames:
                f.scale = (0.025, 0.025, 0.05 * (1 + 0.2 * math.sin(t * 31 + f.location.x * 10)))
            hw = b.head_world()
            k = smooth(t / DUR[6])
            cam(vlerp((0.5, -1.9, 2.3), (0.35, -1.35, 2.2), k), (hw.x, hw.y, hw.z - 0.45), lens=40, fstop=2.0, focus=hw)
        S["up"] = up
    return S


run(build, DUR)
