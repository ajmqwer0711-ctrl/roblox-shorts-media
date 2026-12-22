"""Story 005 - TELLING GRANDMA "I'M A LITTLE HUNGRY". Family comedy, 14 fast shots."""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", ".."))
from comedy import *  # noqa: F401,F403

DUR = [1.6, 1.0, 1.3, 1.4, 1.1, 2.0, 1.5, 1.6, 1.2, 1.1, 1.6, 1.3, 1.6, 2.0]
PURPLE = (0.42, 0.2, 0.9)


def diner(t_z=0.0):
    room((0.98, 0.8, 0.55))
    return table((0, -0.2, 0))


def build(shot):
    S = {}
    if shot == 0:  # grandma inspects his arm
        room(); g = make_grandma(); m = milo_m()
        def up(t):
            z = ramp(t, 0.4, 0.62)
            m.place((-0.95, 0.0, 0), 0.6); g.place((0.72, 0.3, 0), -0.7)
            tug = 0.12 * math.sin(t * 24) if t > 0.45 else 0.05 * math.sin(t * 9)
            m.pose(armL=(-1.45, 0, -0.35 + tug), armR=(0, 0, -0.05), head=(-0.12, 0, 0.25 * math.sin(t * 5)))
            m.face("neutral" if t < 0.45 else "stare", t, look=(0.6, 0.6))
            g.pose(armL=(0, -0.3, 0), armR=(-1.25, 0, 0.35 + tug), head=(0.3 - 0.3 * z, 0, 0), body_rot=(0.16 - 0.12 * z, 0, 0), body_z=0.1 * math.sin(math.pi * ramp(t, 0.4, 0.7)))
            g.face("deadpan" if t < 0.42 else "scream", t, look=(-0.6, -0.8))
            cam(vlerp((-0.1, -4.5, 1.7), (-0.1, -4.1, 1.75), z), vlerp((-0.12, 0.2, 1.72), (-0.12, 0.2, 1.78), z), lens=30, fstop=8)
            kick(t, 0.42, 0.08)
        S["up"] = up; S["labels"] = [("ME", m.head, 0.68), ("GRANDMA", g.head, 1.0)]
    elif shot == 1:  # me: perfectly normal
        b = burst((0.25, 0.55, 0.95), (0.4, 0.7, 1.0), z=1.9); m = milo_m()
        def up(t):
            b.rotation_euler = (0, t * 0.5, 0)
            dn = 1 - ramp(t, 0.45, 0.6)
            m.place((0, 0, 0)); m.pose(armL=(-0.9 * dn, 0, 0.1 + 0.9 * (1 - dn)), armR=(-0.9 * dn, 0, -0.1 - 0.9 * (1 - dn)), head=(0.55 * dn, 0, 0), body_z=0.05 * (1 - dn))
            m.face("neutral" if t < 0.5 else "deadpan", t)
            cam((0, -3.0 + 0.4 * t, 1.75), (0, 0, 1.68), lens=33, fstop=8)
        S["up"] = up; S["labels"] = [("ME", m.head, 0.72)]
    elif shot == 2:  # SLAM: turkey
        diner(); m = milo_m(); g = make_grandma(); d = dish("turkey", s=1.05)
        def up(t):
            q = drop(t, 0.32, 2.2); hit = t > 0.32
            d.location = (-0.1, -0.35, 1.1 + q)
            m.place((-0.35, 1.0, 0.45)); hop = 0.35 * math.sin(math.pi * min(1, max(0, (t - 0.32) / 0.35)))
            m.pose(armL=(-1.2, 0, 0.1), armR=(-1.2, 0, -0.1), legL=(-1.4, 0, 0), legR=(-1.4, 0, 0), body_z=-0.05 + hop)
            m.face("neutral" if not hit else "stare", t, look=(0, -0.7))
            g.place((1.35, 0.75, 0), -0.55); g.pose(armR=(-2.5 + 1.5 * ramp(t, 0.18, 0.32), 0, 0.2), armL=(-2.5 + 1.5 * ramp(t, 0.18, 0.32), 0, 0.1), head=(0.1, 0, 0))
            g.face("angry" if t < 0.7 else "evil", t, look=(-0.7, -0.2))
            cam((0.0, -4.4, 2.75), (0.2, 0.4, 1.75), lens=29, fstop=8); kick(t, 0.32, 0.16)
        S["up"] = up; S["labels"] = [("ME", m.head, 0.68), ("GRANDMA", g.head, 1.0)]
    elif shot == 3:  # eats it, belly pops
        diner(); m = milo_m(); fat = fatten(m, PURPLE); d = dish("turkey", s=1.15); food = bpy.data.objects[d["food"]]
        def up(t):
            k = max(0.001, 1 - ramp(t, 0.1, 0.6)); food.scale = (k,) * 3; food.location.z = 0.06 + (1 - k) * 0.9; food.location.y = (1 - k) * 0.75
            d.location = (0, -0.25, 1.1)
            f = elastic(t, 0.8, 0.0, 0.55) if t > 0.8 else 0; fat(max(0, f))
            m.place((0, 0.95 + 0.25 * ramp(t, 0.8, 0.95), 0)); ch = math.sin(t * 40) * 0.06 if t < 0.65 else 0
            m.pose(armL=(-1.5, 0, -0.3 + ch), armR=(-1.5, 0, 0.3 - ch), legL=(-1.4, 0, 0), legR=(-1.4, 0, 0), head=(0.12 + ch, 0, 0))
            m.face("scream" if t < 0.62 else "happy" if t < 0.8 else "stare", t, look=(0, -1))
            cam((0.1, -3.2, 2.0), (0, 0.6, 1.75), lens=31, fstop=8); kick(t, 0.8, 0.07)
        S["up"] = up
    elif shot == 4:  # grandma goes evil
        b = burst((0.95, 0.12, 0.08), (1.0, 0.45, 0.08), z=2.4); g = make_grandma()
        d1 = dish("spaghetti", (0, -0.1, -0.95), g.sh["L"], 0.6); d2 = dish("burger", (0, -0.1, -0.95), g.sh["R"], 0.55)
        for d in (d1, d2): d.rotation_euler = (0.95, 0, 0)
        def up(t):
            b.rotation_euler = (0, -t * 0.9, 0); z = ramp(t, 0, 1.0); r = ramp(t, 0.0, 0.25)
            g.place((0, 0, 0)); g.pose(armL=(-0.95 * r, 0, 0.12), armR=(-0.95 * r, 0, -0.12), head=(0.18, 0.08 * math.sin(t * 7), 0), body_z=0.03 * math.sin(t * 20))
            g.face("evil", t)
            cam(vlerp((0, -5.2, 1.7), (0, -4.1, 1.95), z), (0, 0, 2.0), lens=30, fstop=11)
        S["up"] = up; S["labels"] = [("GRANDMA", g.head, 1.02)]
    elif shot == 5:  # slam slam slam slam
        diner(); m = milo_m(); fat = fatten(m, PURPLE); g = make_grandma()
        T = (0.18, 0.62, 1.02, 1.36); K = (0.5, 0.62, 0.74, 0.87, 1.0)
        ds = [dish(k, s=0.95) for k in ("spaghetti", "burger", "pancake", "cake")]; X = ((-0.95, -0.3), (0.95, -0.35), (-0.5, -0.5), (0.45, -0.5))
        def up(t):
            n = sum(t >= a for a in T); k = K[0]
            for i, a in enumerate(T):
                ds[i].location = (X[i][0], X[i][1], 1.1 + drop(t, a, 2.4, 0.16)); show(ds[i], t > a - 0.17)
                if t >= a: k = elastic(t, a, K[i], K[i + 1], 0.4)
            fat(k); m.place((0, 1.35, 0.0)); w = 0.1 * math.sin(t * 30)
            m.pose(armL=(-1.2, 0, 0.3 + w), armR=(-1.2, 0, -0.3 - w), legL=(-1.4, 0, 0), legR=(-1.4, 0, 0), head=(0.03, w, 0))
            m.face("scream" if n > 1 else "stare", t, look=(0, -0.5))
            s = 1 if n % 2 else -1; g.place((1.75 * s, 1.3, 0), -0.5 * s)
            p = min((abs(t - a) for a in T)); g.pose(armL=(-1.3 - 1.2 * min(1, p * 5), 0, 0.1), armR=(-1.3 - 1.2 * min(1, p * 5), 0, -0.1)); g.face("evil", t, look=(-0.6 * s, -0.2))
            cam((0.0, -4.7, 2.45), (0.0, 0.6, 1.8), lens=29, fstop=8)
            for a in T:
                if a <= t < a + 0.35: kick(t, a, 0.13)
        S["up"] = up
    elif shot == 6:  # as if nothing happened: dessert?
        room(); m = milo_m(); fat = fatten(m, PURPLE); g = make_grandma()
        ck = dish("cake", s=0.75)
        def up(t):
            fat(1.0); m.place((-0.45, 0.6, 0), 0.15); m.pose(armL=(0, -1.25, 0), armR=(0, 1.25, 0), head=(0, 0.05 * math.sin(t * 8), 0)); m.face("deadpan", t, look=(0.8, 0.1))
            r = ramp(t, 0.5, 0.68); g.place((1.15, 0.0, 0), -0.55)
            g.pose(armL=(-1.3 * r, 0, 0.1), armR=(-1.3 * r, 0, 0.0), head=(0.05, 0.12 * math.sin(t * 6), 0)); ck.location = (0.72, -0.85, 0.1 + 1.0 * r); show(ck, t > 0.53)
            g.face("neutral" if t < 0.5 else "joy", t, look=(-0.6, 0))
            cam((0.25, -5.1, 1.95), (0.28, 0.3, 1.7), lens=30, fstop=9)
        S["up"] = up; S["labels"] = [("ME", m.head, 0.7), ("GRANDMA", g.head, 1.0)]
    elif shot == 7:  # stuck in the front door (seen from outside)
        set_day_town(houses=True); H = mat("hw", (0.95, 0.75, 0.3), 0.8)
        box("wl", (6, 0.4, 5.2), (-3.86, 0.2, 2.6), H); box("wr", (6, 0.4, 5.2), (3.86, 0.2, 2.6), H); box("wt", (1.72, 0.4, 2.4), (0, 0.2, 4.05), H)
        FR = mat("frame", (1, 1, 1), 0.4); fr = [box("fr", (0.14, 0.5, 2.85), (x, 0.1, 1.42), FR) for x in (0.86, -0.86)] + [box("fr", (1.86, 0.5, 0.14), (0, 0.1, 2.85), FR)]
        box("in", (6, 0.2, 5), (0, 3.5, 2.5), mat("ind", (0.5, 0.32, 0.2), 0.9)); m = milo_m(); fat = fatten(m, PURPLE)
        def up(t):
            y = 2.0 - 1.95 * ramp(t, 0, 0.3) if t < 0.3 else 0.05
            sq = 1 + 0.08 * math.sin(t * 22) * (t > 0.3); fat(0.95 * sq); m.place((0, y, 0.25), 0)
            a = t * 26; m.pose(armL=(-1.5 + 0.7 * math.sin(a), 0, 0.2), armR=(-1.5 - 0.7 * math.sin(a), 0, -0.2), legL=(0.7 * math.sin(a), 0, 0), legR=(-0.7 * math.sin(a), 0, 0), head=(0, 0, 0.25 * math.sin(t * 13)))
            m.face("happy" if t < 0.3 else "scream", t)
            for f, x in zip(fr[:2], (0.86, -0.86)): f.location.x = x + 0.03 * math.sin(a) * (t > 0.3)
            cam((0.5, -4.6, 1.5), (0, 0, 1.75), lens=29, fstop=9); kick(t, 0.3, 0.12)
        S["up"] = up; S["labels"] = [("ME", m.head, 0.7)]
    elif shot == 8:  # grandma bats a meatball with a giant spoon
        room((1.0, 0.7, 0.55)); g = make_grandma(); W = mat("spoon", (0.62, 0.38, 0.18), 0.6)
        cyl("sph", 0.05, 1.6, (0, -0.05, -1.4), W, g.sh["R"]); sphere("spb", (0.32, 0.1, 0.42), (0, -0.05, -2.3), W, g.sh["R"])
        mb = sphere("mb", (0.2, 0.2, 0.2), (0, 0, 0), mat("meat", (0.36, 0.15, 0.06), 0.6)); sphere("mbs", (1.02, 1.02, 0.6), (0, 0, 0.45), mat("sauce", (0.85, 0.1, 0.03), 0.3), mb)
        def up(t):
            sw = ramp(t, 0.55, 0.72); g.place((0.35, 0.5, 0), -0.25 + 0.5 * sw)
            g.pose(armR=(-2.9 + 1.75 * sw, 0, -0.9 + 1.3 * sw), armL=(-1.2, 0, -0.4), head=(0.1, 0, 0), legL=(-0.35, 0, 0), legR=(0.35, 0, 0))
            g.face("angry" if t < 0.5 else "evil", t)
            if t < 0.68: mb.location = (-0.35, -0.55, 1.15 + 1.6 * math.sin(math.pi * min(1, 0.25 + t * 1.05)))
            else: mb.location = vlerp((-0.35, -0.55, 1.35), (-0.05, -4.2, 1.72), min(1, (t - 0.68) / 0.36))
            mb.rotation_euler = (t * 9, t * 5, 0)
            cam((-0.1, -4.4, 1.7), (0.05, 0.3, 1.85), lens=29, fstop=11); kick(t, 0.68, 0.1)
        S["up"] = up; S["labels"] = [("GRANDMA", g.head, 1.02, 0, 0.68)]
    elif shot == 9:  # from inside: bonk, he pops out of the door like a cork
        room((0.98, 0.8, 0.55), frames=False); BG.inputs[0].default_value = (0.4, 0.7, 1, 1)
        H = mat("hw2", (0.98, 0.8, 0.55), 0.8)
        box("wl", (5, 0.3, 6), (-3.36, 2.2, 3), H); box("wr", (5, 0.3, 6), (3.36, 2.2, 3), H); box("wt", (1.72, 0.3, 3.2), (0, 2.2, 4.45), H)
        plane("sky", 3, 5, (0, 3.5, 2.0), mat("skyo", (0.45, 0.75, 1), 1, emit=1.7)); box("gr", (3, 0.05, 0.9), (0, 3.45, 0.4), mat("grs", (0.25, 0.65, 0.18), 1, emit=0.5))
        FR = mat("frame", (1, 1, 1), 0.4); [box("fr", (0.14, 0.45, 2.85), (x, 2.1, 1.42), FR) for x in (0.86, -0.86)]; box("fr", (1.86, 0.45, 0.14), (0, 2.1, 2.85), FR)
        m = milo_m(); fat = fatten(m, PURPLE); pf = puffs(14)
        mb = sphere("mb", (0.24, 0.24, 0.24), (0, 0, 0), mat("meat", (0.36, 0.15, 0.06), 0.6)); sphere("mbs", (1.02, 1.02, 0.6), (0, 0, 0.45), mat("sauce", (0.85, 0.1, 0.03), 0.3), mb)
        def up(t):
            h = ramp(t, 0.5, 0.75); fat(0.95 - 0.12 * math.sin(math.pi * min(1, max(0, (t - 0.38) / 0.2))))
            m.place((0, 2.05 + 1.2 * h, 0.25 + 0.6 * h), math.pi); a = t * 26
            show(m.root, t < 0.74); fat(0.95) if t < 0.74 else None
            m.pose(armL=(-1.4, 0, 0.4), armR=(-1.4, 0, -0.4), legL=(0.8 * math.sin(a), 0, 0), legR=(-0.8 * math.sin(a), 0, 0)) if t < 0.74 else None
            mb.location = vlerp((0.5, -3.6, 2.0), (0, 1.0, 1.2), min(1, t / 0.4)) if t < 0.4 else (0.25 * (t - 0.4) * 4, 1.0 - 2.2 * (t - 0.4), max(0.24, 1.2 + 2 * (t - 0.4) - 9 * (t - 0.4) ** 2))
            mb.rotation_euler = (t * 14, 0, 0); pf((0, 2.0, 0.9), (t - 0.52) / 0.6, 1.1)
            cam((0.15, -3.6, 1.8), (0, 2, 1.5), lens=31, fstop=9); kick(t, 0.4, 0.1); kick(t, 0.52, 0.12)
        S["up"] = up
    elif shot == 10:  # rolls through the neighbourhood
        set_day_town(); m = milo_m(); fat = fatten(m, PURPLE); pf = puffs(10)
        mail = mega(Char("Mail", (0.2, 0.4, 0.8), (0.25, 0.28, 0.4), 0.95, hair_boy, (0.2, 0.4, 0.8)))
        def up(t):
            fat(1.0); x = -4.5 + 7.2 * t; bz = 0.45 * abs(math.sin(t * 7))
            c, s = math.cos(-t * 9), math.sin(-t * 9)
            # spin about the belly centre (local z 1.42 * 0.78)
            R = 1.42 * 0.78; m.root.rotation_euler = (0, t * 9, 0); an = t * 9
            m.root.location = (x - R * math.sin(an), 0.6, R + 0.3 + bz - R * math.cos(an))
            m.pose(armL=(0, -1.3, 0), armR=(0, 1.3, 0), legL=(0, 0.3, 0), legR=(0, -0.3, 0)); m.face("scream", t)
            j = max(0, t - 0.62); mail.place((0.4 + 1.2 * j, 0.7, 3.4 * math.sin(math.pi * min(1, j / 0.95))), -0.9 + 7 * j)
            mail.pose(armL=(-2.8 if j else 0, 0, 0.2), armR=(-2.8 if j else 0, 0, -0.2)); mail.face("scream" if j else "neutral", t)
            pf((x - 1.3, 0.6, 0.1), (t * 2.5) % 1.0, 0.8)
            cx = lerp(-2.2, 2.6, ramp(t, 0, 1.6)); cam((cx, -7.2, 1.7), (cx + 0.3, 0.6, 1.8), lens=29, fstop=11); kick(t, 0.62, 0.12)
        S["up"] = up; S["labels"] = []
    elif shot == 11:  # one tiny hand stops him: great-grandma
        set_day_town(seed=5); m = milo_m(); fat = fatten(m, PURPLE); gg = make_great(); pf = puffs(12)
        def up(t):
            fat(1.0); go = ramp(t, 0, 0.35); an = -6 * (1 - go); R = 1.42 * 0.78; x = lerp(-5.5, -1.05, min(1, t / 0.35))
            m.root.rotation_euler = (0, an, 0); m.root.location = (x - R * math.sin(an), 0.3, R - R * math.cos(an))
            m.pose(armL=(0, -1.3, 0), armR=(0, 1.3, 0)); m.face("scream" if t < 0.4 else "stare", t, look=(0.9, -0.2))
            gg.place((0.75, 0.0, 0), -0.75); gg.pose(armR=(0, 0, -0.1), armL=(0, 0, 0)); gg.sh["R"].rotation_euler = (-1.5, 0, 0.1); gg.face("deadpan", t, look=(-0.3, 0))
            pf((-0.3, 0.2, 0.1), (t - 0.35) / 0.6, 0.8)
            z = ramp(t, 0.5, 1.0); cam(vlerp((-0.1, -5.2, 0.9), (-0.05, -4.5, 0.8), z), vlerp((-0.1, 0, 1.5), (-0.1, 0, 1.5), z), lens=29, fstop=9); kick(t, 0.35, 0.16)
        S["up"] = up; S["labels"] = [("GRANDMA'S MOM", gg.head, 0.72)]
    elif shot == 12:  # ...who points at grandma
        set_day_town(seed=5); g = make_grandma(); gg = make_great()
        def up(t):
            p = ramp(t, 0.35, 0.5); g.place((-0.75, 0.9 - 0.0, 0), 0.65 - 0.2 * p); 
            pant = math.sin(t * 20) * 0.04 if t < 0.4 else 0
            g.pose(armL=(-0.9 * p, 0, 0), armR=(-0.9 * p, 0, 0), head=(0.1 - 0.15 * p, 0, 0), body_z=pant, body_rot=(0.12 * (1 - p), 0, 0)); g.face("happy" if t < 0.45 else "stare", t, look=(0.8, -0.9))
            gg.place((0.95, 0.1, 0), -0.95); gg.pose(armL=(0, 0, 0), head=(-0.2, 0, 0)); gg.sh["R"].rotation_euler = (-0.2 - 1.6 * p, 0, 0.15); gg.face("deadpan" if t < 0.35 else "scream", t, look=(-0.6, 0.7))
            cam((0.25, -4.3, 1.35), (0.0, 0.5, 1.6), lens=30, fstop=9); kick(t, 0.45, 0.1)
        S["up"] = up; S["labels"] = [("GRANDMA", g.head, 1.0), ("GRANDMA'S MOM", gg.head, 0.72)]
    elif shot == 13:  # both round, one more turkey
        diner(); m = milo_m(); fat = fatten(m, PURPLE); g = make_grandma(); fg = fatten(g, (0.62, 0.3, 0.85)); gg = make_great(); d = dish("turkey", s=1.3)
        e = [dish("burger", (-1.1, -0.35, 1.1), s=0.7), dish("cake", (1.1, -0.35, 1.1), s=0.8)]
        st = box("stool", (0.7, 0.7, 1.35), (0, 1.75, 0.68), mat("ctop", (0.4, 0.26, 0.17), 0.4), bevel=0.03)
        def up(t):
            fat(1.0); fg(0.95); m.place((-1.05, 1.25, 0), 0.15); g.place((1.15, 1.35, -0.25), -0.15); w = 0.05 * math.sin(t * 25) * (t > 1.0)
            for c, sg in ((m, 1), (g, -1)): c.pose(armL=(-1.2, 0, 0.3), armR=(-1.2, 0, -0.3), legL=(-1.4, 0, 0), legR=(-1.4, 0, 0), head=(0, w, 0.5 * sg * (1 - ramp(t, 0.35, 0.5)) * ramp(t, 0.02, 0.2)))
            q = t > 1.0; m.face("deadpan" if not q else "scream", t, look=(0.7 if t < 0.4 else 0, 0)); g.face("deadpan" if not q else "scream", t, look=(-0.7 if t < 0.4 else 0, 0))
            gg.place((0, 1.75, 1.36), 0); r = ramp(t, 0.72, 1.0); gg.pose(armL=(-2.9 + 1.6 * r, 0, 0.1), armR=(-2.9 + 1.6 * r, 0, -0.1)); gg.face("evil" if t > 0.55 else "deadpan", t)
            d.location = (0, -0.3 + 0.8 * (1 - r), 1.1 + (2.2 * (1 - r) if t < 1.0 else 0))
            cam(vlerp((0, -5.6, 2.3), (0, -5.0, 2.3), t / 2), (0, 0.8, 2.0), lens=28, fstop=9); kick(t, 1.0, 0.18)
        S["up"] = up; S["labels"] = [("ME", m.head, 0.68), ("GRANDMA", g.head, 0.98)]
    return S


run2(build, DUR)
