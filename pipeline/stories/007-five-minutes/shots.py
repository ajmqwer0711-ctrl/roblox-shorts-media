"""Story 007 - HOW LONG IS MOM'S 5 MINUTES? Locked-camera time-lapse of one street with a waiting clock."""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", ".."))
from comedy import *  # noqa: F401,F403

DUR = [1.6, 1.1, 1.2, 1.0, 1.0, 1.0, 1.1, 1.3, 1.4, 1.1, 1.4, 1.3, 1.4, 2.1]


def friend():
    c = Char("Friend", (1.0, 0.5, 0.15), (0.2, 0.25, 0.5), 0.98, hair_girl, (0.95, 0.75, 0.25), shoes=(1, 1, 1))
    return mega(c)


def beard(c, col, big):
    M = mat("beard" + str(big), col, 0.85); h = c.head
    p = [box("bd", (0.84, 0.2, 0.3), (0, -0.4, -0.42), M, h, bevel=0.08)]
    if big: p += [box("bd2", (0.66, 0.2, 0.7), (0, -0.44, -0.75), M, h, bevel=0.09), box("bd3", (0.4, 0.17, 0.6), (0, -0.44, -1.15), M, h, bevel=0.08)]
    for x in (0.13, -0.13): p.append(box("st", (0.27, 0.09, 0.09), (x, -0.47, -0.1), M, h, bevel=0.03))
    for b in c.brows: b.data.materials[0] = M
    return p


def old_milo(name="Milo", top=(0.42, 0.2, 0.9), pants=(0.12, 0.14, 0.3), cane=True):
    W = (0.93, 0.93, 0.96); c = Char(name, top, pants, 0.8, None, None, shoes=(1, 1, 1)); h = c.head; M = mat("oldhair", W, 0.8)
    box("oh_b", (1.05, 0.3, 0.45), (0, 0.33, 0.1), M, h, bevel=0.1)
    for x in (0.52, -0.52): sphere("oh_s", (0.14, 0.28, 0.24), (x, 0.05, 0.12), M, h)
    mega(c, my=-0.24, s=0.95); beard(c, W, True)
    if cane: cyl("cane", 0.05, 1.45, (0, -0.1, -1.35), mat("canem", (0.4, 0.2, 0.08), 0.5), c.sh["R"])
    return c


def street(season="summer", seed=2):
    set_day_town(seed=seed)
    lawn, leaf, sky = {"summer": ((0.15, 0.46, 0.11), (0.16, 0.5, 0.14), (0.36, 0.64, 1.0)), "autumn": ((0.55, 0.36, 0.1), (0.95, 0.4, 0.05), (0.75, 0.7, 0.62)),
                       "winter": ((0.86, 0.9, 1.0), (0.85, 0.9, 1.0), (0.55, 0.65, 0.8)), "spring": ((0.3, 0.68, 0.2), (1.0, 0.55, 0.75), (0.5, 0.8, 1.0)),
                       "sunset": ((0.25, 0.35, 0.12), (0.3, 0.38, 0.1), (1.0, 0.45, 0.25)), "future": ((0.5, 0.35, 0.75), (0.2, 0.9, 0.85), (0.45, 0.25, 0.75))}[season]
    tint("lawn", lawn); tint("leaf", leaf); BG.inputs[0].default_value = (*sky, 1)
    if season == "future":
        for i, c in enumerate(((0.15, 0.8, 0.95), (0.95, 0.3, 0.8), (0.6, 0.65, 0.95), (0.9, 0.9, 1.0), (0.3, 0.35, 0.8))): tint(f"dh{i}", c)
        for i in range(9):
            x = -18 + i * 4.6; H = 11 + 5 * ((i * 7) % 4)
            cyl("tower", 1.5, H, (x, 26 + (i % 3) * 3, H / 2), mat(f"tw{i % 3}", ((0.3, 0.5, 0.95), (0.8, 0.4, 0.95), (0.3, 0.85, 0.9))[i % 3], 0.2, emit=0.25), r2=0.9, seg=20)
            for q in range(5): ring("twr", 1.35 - q * 0.08, (x, 26 + (i % 3) * 3, 3 + q * H / 6), mat("neon", (1, 1, 0.7), 0.3, emit=3.0), None, 0.1, rot=(math.pi / 2, 0, 0))


def cars(n=4):
    out = []
    for i in range(n):
        e = empty("car"); C = mat(f"fc{i % 3}", ((1, 0.35, 0.2), (0.2, 0.9, 0.5), (1, 0.85, 0.2))[i % 3], 0.25)
        box("cb", (2.2, 1.0, 0.45), (0, 0, 0), C, e, bevel=0.18); sphere("cd", (0.65, 0.45, 0.45), (0, 0, 0.25), mat("dome", (0.7, 0.95, 1), 0.05), e); sphere("cg", (0.8, 0.4, 0.1), (0, 0, -0.3), mat("neon2", (0.3, 1, 1), 0.3, emit=5.0), e)
        out.append((e, i))
    def up(t):
        for e, i in out: s = 1 if i % 2 else -1; e.location = (s * (-9 + ((t * 9 + i * 4.3) % 18)), 6 + i * 1.8, 4.4 + i * 1.15)
    return up


def talk(a, b, t, x0=0.0, y=1.6, gap=0.85, happy=True):
    """Two people chatting with big gestures; they face each other but cheat to camera."""
    for c, sg, ph in ((a, -1, 0.0), (b, 1, 1.9)):
        w = math.sin(t * 11 + ph); v = math.sin(t * 7.3 + ph * 2)
        c.place((x0 + sg * gap, y, 0), -sg * -0.0 + (0.75 if sg < 0 else -0.75))
        c.pose(armL=(-1.1 + 0.6 * w, 0, 0.1), armR=(-1.1 - 0.6 * v, 0, -0.1), head=(0.08 * w, 0.1 * v, 0), body_z=0.04 * abs(w))
        c.face("scream" if (int(t * 6.6) + (sg > 0)) % 2 else "happy", t)


def wait(m, t, x=0.0, y=-0.1, head=(0.05, 0, 0), arms=True):
    m.place((x, y, 0), 0); m.pose(armL=(-1.15, 0, -0.45) if arms else (0, 0, 0), armR=(-1.15, 0, 0.45) if arms else (0, 0, 0), head=head, body_z=0.01 * math.sin(t * 3))


def flakes(kind, n=60, seed=1):
    r = random.Random(seed); M = [mat("lf" + str(i), c, 0.8) for i, c in enumerate(((1, 0.35, 0.03), (1, 0.65, 0.05), (0.8, 0.15, 0.05)))] if kind == "leaf" else [mat("snowf", (1, 1, 1), 0.7, emit=0.6)]
    P = [(box("lfb", (0.15, 0.02, 0.12), (0, 0, 0), M[i % len(M)]) if kind == "leaf" else sphere("snf", (0.05,) * 3, (0, 0, 0), M[0], seg=8), r.uniform(-2.4, 2.4), r.uniform(-1.6, 3), r.uniform(0, 5), r.uniform(0, 6)) for i in range(n)]
    def up(t):
        for o, x, y, z, p in P: o.location = (x + 0.3 * math.sin(t * 3 + p), y, 5 - ((z + t * (2.2 if kind == "leaf" else 1.8)) % 5)); o.rotation_euler = (t * 3 + p, t * 2 + p, p)
    return up


def build(shot):
    S = {}
    if shot == 0:  # the scream of recognition
        street(); a = mom_m(); b = friend(); m = milo_m()
        def up(t):
            hi = t < 0.75; ho = abs(math.sin(t * 13)) * 0.18 * hi
            for c, x, rz in ((a, -0.35, 0.55), (b, 1.05, -0.8)):
                c.place((x, 1.0, ho), rz); c.pose(armL=(-2.7 + 0.3 * math.sin(t * 25), 0, 0.2) if hi else (-0.9, 0, 0), armR=(-2.7 - 0.3 * math.sin(t * 25), 0, -0.2) if hi else (-0.9, 0, 0)); c.face("scream" if hi else "happy", t)
            tg = 0.06 * math.sin(t * 22) * hi; m.place((-1.25, 0.15 + tg, 0), -0.35 if hi else 0.35)
            m.pose(armL=(-1.6, 0, -0.3), armR=(0, 0, 0), head=(-0.15, 0, 0)); m.face("happy" if t < 0.25 else "deadpan" if t > 1.1 else "stare", t, look=(0.6, 0.6))
            if not hi:  # mom turns: palm out, five minutes
                a.place((-0.35, 0.85, 0), -0.35); a.pose(armL=(0, 0, 0), armR=(-1.75, 0, -0.1), head=(0.15, 0, -0.15))
            cam((-0.12, -5.1, 1.7), (-0.14, 0.6, 1.75), lens=29, fstop=9)
        S["up"] = up
    elif shot == 1:
        street("summer"); m = milo_m()
        def up(t):
            wait(m, t, 0, 0, (0.12 * ramp(t, 0.5, 0.8), 0, 0)); m.body.location.z = 0.05 * math.sin(math.pi * ramp(t, 0.3, 0.9)); m.face("neutral" if t < 0.3 else "deadpan", t, look=(0, 0.6 if t < 0.8 else 0))
            cam((0, -2.9 + 0.35 * t, 1.8), (0, 0, 1.75), lens=33, fstop=9)
        S["up"] = up
    elif shot in (2, 3, 4, 5, 6):
        season = {2: "sunset", 3: "autumn", 4: "winter", 5: "spring", 6: "summer"}[shot]; street(season); a = mom_m(); b = friend(); m = milo_m(); fx = None
        SN = mat("snowc", (0.95, 0.97, 1.0), 0.8)
        if shot == 3:
            fx = flakes("leaf", 70); r = random.Random(5)
            for i in range(150):
                q = r.uniform(0, 1); an = r.uniform(0, math.tau); o = box("pile", (0.24, 0.03, 0.2), (math.cos(an) * q * 1.05, -0.1 + math.sin(an) * q * 0.8, 0.95 * (1 - q * q) * r.uniform(0.6, 1.0) + 0.04), mat("lf" + str(i % 3), ((1, 0.35, 0.03), (1, 0.65, 0.05), (0.8, 0.15, 0.05))[i % 3], 0.8)); o.rotation_euler = (r.uniform(-1, 1), r.uniform(-1, 1), an)
        if shot == 4:
            fx = flakes("snow", 80); sphere("sb", (0.95, 0.85, 0.85), (0, -0.05, 0.62), SN, seg=32); sphere("cap", (0.52, 0.5, 0.2), (0, 0.02, 0.52), SN, m.head); cyl("carrot", 0.08, 0.42, (0, -0.62, -0.05), mat("carrot", (1, 0.45, 0.05), 0.6), m.head, r2=0.01, rot=(math.pi / 2, 0, 0))
            for x in (0.95, -0.95): cyl("twig", 0.035, 0.9, (x, -0.2, 1.1), mat("bark2", (0.42, 0.25, 0.12), 0.9), rot=(0, 0.9 if x > 0 else -0.9, 0))
            m.head.data.materials[0] = mat("frozen", (0.55, 0.8, 1.0), 0.3); sphere("snb1", (0.05,) * 3, (0, -0.88, 0.8), BLACK, seg=10); sphere("snb2", (0.05,) * 3, (0, -0.87, 0.55), BLACK, seg=10)
        if shot == 5:
            cyl("nest", 0.42, 0.2, (0, 0, 0.58), mat("nest", (0.5, 0.3, 0.12), 1), m.head, r2=0.52); bird = empty("bird", (0, 0, 0.82), m.head); sphere("bb", (0.24, 0.28, 0.24), (0, 0, 0), mat("birdy", (0.2, 0.6, 1), 0.7), bird); sphere("b1", (0.04, 0.03, 0.05), (0.1, -0.25, 0.07), BLACK, bird, seg=8); sphere("b2", (0.04, 0.03, 0.05), (-0.1, -0.25, 0.07), BLACK, bird, seg=8); cyl("bk", 0.06, 0.16, (0, -0.33, 0), mat("beak", (1, 0.6, 0.1), 0.5), bird, r2=0.005, rot=(math.pi / 2, 0, 0))
            for i in range(26): r = random.Random(i); sphere("fl", (0.09, 0.09, 0.05), (r.uniform(-2, 2), r.uniform(-1.2, 0.8), 0.12), mat("flw" + str(i % 3), ((1, 0.4, 0.6), (1, 0.9, 0.3), (1, 1, 1))[i % 3], 0.7), seg=8)
        if shot == 6: beard(m, (0.05, 0.035, 0.03), True)
        def up(t):
            talk(a, b, t + shot, 0.0, 1.7, 0.95); wait(m, t, arms=shot not in (3, 4))
            m.face("deadpan", t, look=(0.7 * math.sin(t * 3) if shot in (3, 5) else 0, 0.8 if shot == 5 else 0))
            if shot == 4: m.pose(head=(0, 0.02 * math.sin(t * 60), 0)); m.face("stare", t)
            if shot == 5: bird.location.z = 0.82 + 0.06 * abs(math.sin(t * 14))
            if shot == 6: m.pose(armL=(0, 0, 0.05), armR=(0, 0, -0.05), head=(0, 0, 0.3 * math.sin(t * 5)))
            if fx: fx(t)
            cam((0.0, -4.5, 1.75), (0, 0.6, 1.72), lens=29, fstop=9)
        S["up"] = up
    elif shot == 7:  # an old man now
        street("summer"); a = mom_m(); b = friend(); m = old_milo()
        def up(t):
            talk(a, b, t + 7, 0, 1.7, 0.95); sh_ = 0.03 * math.sin(t * 32); m.place((0, -0.1, 0), 0); m.pose(armR=(-0.75, 0, 0.0), armL=(0, 0, 0.05), head=(0.12 + sh_, 0, sh_), body_rot=(0.12, 0, 0)); m.face("deadpan", t)
            z = ramp(t, 0.3, 1.2); cam(vlerp((0.0, -4.5, 1.75), (0, -3.7, 1.8), z), (0, 0.4, 1.65), lens=29, fstop=9)
        S["up"] = up
    elif shot == 8:  # the future; still talking
        street("future"); a = mom_m(); b = friend(); m = old_milo(); cu = cars()
        def up(t):
            talk(a, b, t + 2, 0, 1.5, 0.95); cu(t); m.place((0, -0.3, 0), 0); m.pose(armR=(-0.75, 0, 0), head=(-0.35 * ramp(t, 0.2, 0.5), 0, 0.3 * math.sin(t * 4)), body_rot=(0.1, 0, 0)); m.face("stare", t, look=(0.6 * math.sin(t * 5), 0.7))
            cam((0.0, -6.4, 1.3), (0, 0.8, 2.75), lens=27, fstop=11)
        S["up"] = up
    elif shot == 9:  # ok byeee
        street("future"); a = mom_m(); b = friend(); cu = cars()
        def up(t):
            cu(t + 2); a.place((-0.45, 0.6, 0), 0.7 - 0.7 * ramp(t, 0.55, 0.75)); a.pose(armL=(0, 0, 0), armR=(-2.7, 0.35 * math.sin(t * 20), -0.1)); a.face("scream" if t < 0.5 else "joy" if t < 0.4 else "happy", t)
            b.place((1.0 + 1.6 * ramp(t, 0.4, 1.1), 1.4, 0), -0.6 + 2.2 * ramp(t, 0.4, 0.6)); b.walk(t); b.face("happy", t); cam((0.0, -3.7, 1.9), (0, 0.6, 1.95), lens=30, fstop=8)
        S["up"] = up
    elif shot == 10:  # sweetie?!
        street("future"); a = mom_m(); m = old_milo()
        def up(t):
            s = ramp(t, 0.5, 0.6); a.place((0.75, 0.5, 0), -0.75); hop = 0.25 * math.sin(math.pi * ramp(t, 0.5, 0.85)); a.pose(armL=(-0.3 - 2.3 * s, 0, 0.2), armR=(-1.0 - 1.6 * s, 0, -0.1), head=(0.25 - 0.2 * s, 0, 0), body_z=hop); a.face("happy" if t < 0.52 else "scream", t, look=(-0.8, -0.6))
            sh_ = 0.03 * math.sin(t * 32); m.place((-0.75, 0.1, 0), 0.5); m.pose(armR=(-0.75, 0, 0), head=(-0.1 + sh_, 0, 0.2), body_rot=(0.1, 0, 0)); m.face("deadpan", t, look=(0.7, 0.5))
            cam((0.0, -4.2, 1.75), (0, 0.3, 1.75), lens=29, fstop=8); kick(t, 0.52, 0.12)
        S["up"] = up
    elif shot == 11:  # wait... Kevin?!
        street("future"); a = mom_m(); m = old_milo(); k = old_milo("Kev", (0.15, 0.7, 0.35), (0.35, 0.25, 0.2))
        def up(t):
            hi = t > 0.45; ho = 0.14 * abs(math.sin(t * 13)) * hi; k.place((lerp(2.6, 0.95, ramp(t, 0, 0.4)), 0.5, ho), -0.7)
            k.pose(armL=(-2.7 + 0.3 * math.sin(t * 25), 0, 0) if hi else (0, 0, 0), armR=(-2.6, 0, -0.3) if hi else (-0.7, 0, 0)); k.face("scream" if hi else "neutral", t)
            m.place((-0.45, 0.2, ho), 0.8 * ramp(t, 0.2, 0.4)); m.pose(armL=(-2.7 - 0.3 * math.sin(t * 25), 0, 0) if hi else (0, 0, 0), armR=(-2.6, 0, -0.4) if hi else (-0.75, 0, 0)); m.face("scream" if hi else "stare", t, look=(0.7, 0))
            a.place((-1.45, 1.2, 0), 0.6); a.idle(t); a.face("stare" if hi else "cry", t, look=(0.6, -0.3)); cam((0.1, -4.6, 1.75), (0.05, 0.4, 1.75), lens=29, fstop=9); kick(t, 0.45, 0.06)
        S["up"] = up
    elif shot == 12:  # just 5 minutes, mom
        street("future"); m = old_milo(); cu = cars()
        def up(t):
            cu(t); m.place((0, 0, 0), 0); p = ramp(t, 0.1, 0.25); m.pose(armL=(-1.75 * p, 0, -0.1), armR=(-0.6, 0, -0.1), head=(0.06, 0.06 * math.sin(t * 9), 0)); m.face("happy" if t < 0.35 else "evil", t)
            z = ramp(t, 0.3, 1.1); cam(vlerp((0.05, -4.2, 1.7), (0.0, -3.2, 1.8), z), (0.05, 0, 1.75), lens=31, fstop=11)
        S["up"] = up
    elif shot == 13:  # now SHE waits
        street("future"); a = mom_m(); m = old_milo(); k = old_milo("Kev", (0.15, 0.7, 0.35), (0.35, 0.25, 0.2)); cu = cars(); fx = flakes("snow", 60)
        def up(t):
            talk(m, k, t, 0, 1.4, 0.8); cu(t + 1); fx(t); a.place((0, -0.35, 0), 0); a.pose(armL=(-1.15, 0, -0.45), armR=(-1.15, 0, 0.45), head=(0.1 * ramp(t, 0.8, 1.2), 0, 0)); a.face("deadpan", t, look=(0.8 if t < 0.5 else -0.8 if t < 0.95 else 0, 0.2 if t < 0.95 else 0))
            z = ramp(t, 0.8, 2.0); cam(vlerp((0, -5.2, 1.9), (0, -4.0, 2.0), z), (0, 0.4, 2.0), lens=28, fstop=9)
        S["up"] = up
    return S


run2(build, DUR)
