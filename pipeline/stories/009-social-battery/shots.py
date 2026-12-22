"""Story 009 - HER SOCIAL BATTERY. Family party, a 3D battery over every head, 12 fast shots.
Words are solid 3D letters that fly out of mouths and hit her. Quiet detail: Dad has stood at 0% with the same smile since the first frame."""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", ".."))
from comedy import *  # noqa: F401,F403

DUR = [1.5, 1.1, 1.7, 1.5, 1.3, 1.4, 1.7, 1.5, 1.8, 1.1, 1.2, 2.2]
SHELL = mat("bshell", (0.95, 0.95, 1.0), 0.4, emit=0.9); INNER = mat("binner", (0.03, 0.03, 0.05), 0.6); NUM = mat("bnum", (1, 1, 1), 0.5, emit=2.2)
FILL = [mat("bfill" + str(i), c, 0.5, emit=0.85) for i, c in enumerate(((1.0, 0.06, 0.05), (1.0, 0.6, 0.02), (0.08, 0.85, 0.2), (0.1, 0.75, 1.0)))]
WORD = mat("word", (1.0, 0.85, 0.1), 0.45, emit=1.2); BOLT = mat("bolt", (1.0, 0.95, 0.3), 0.4, emit=6.0)


class Battery:
    """Battery floating over a head. set(percent) redraws it; blinks under 5%."""

    def __init__(self, c, z=3.55, s=1.0):
        self.c = c; k = s / c.root.scale[0]; self.e = empty("bat", (0, 0, z), c.root); self.e.scale = (k,) * 3; self.z = z
        self.sh = box("bs", (1.24, 0.14, 0.6), (0, 0, 0), SHELL, self.e, bevel=0.06); box("bc", (0.1, 0.12, 0.26), (0.67, 0, 0), SHELL, self.e, bevel=0.02)
        box("bi", (1.1, 0.16, 0.46), (0, -0.01, 0), INNER, self.e, bevel=0.03)
        self.f = box("bf", (1.0, 0.16, 0.37), (0, -0.025, 0), FILL[2], self.e, bevel=0.02)
        self.n = text_obj("bn", "", 0.36, (0, -0.135, -0.005), NUM, parent=self.e, extrude=0.012)

    def set(self, p, t=0.0, txt=None, bob=True):
        self.e.rotation_euler = (0, 0, -self.c.root.rotation_euler.z); self.e.location.z = self.z + (0.04 * math.sin(t * 5) if bob else 0)
        k = min(1.0, max(0.03, p / 100)); self.f.scale = (k, 1, 1); self.f.location.x = -0.5 * (1 - k)
        self.f.data.materials[0] = FILL[3 if p > 100 else 2 if p > 50 else 1 if p > 20 else 0]
        self.f.hide_render = p < 1 or (p <= 5 and int(t * 6) % 2 == 1)
        self.n.data.body = txt or f"{int(p)}%"


def own_mats(c):
    """Gives a character its own copies of its materials; returns sat(k): 0 = grey low-power look, 1 = full colour."""
    M = {}; keep = {EYEW.name, BLACK.name, RED.name, TEETH.name}
    for o in c.root.children_recursive:
        if o.type not in ("MESH", "CURVE") or not o.data.materials: continue
        for i, m in enumerate(o.data.materials):
            if m is None or m.name in keep: continue
            if m.name not in M: q = m.copy(); M[m.name] = (q, tuple(q.node_tree.nodes["Principled BSDF"].inputs["Base Color"].default_value))
            o.data.materials[i] = M[m.name][0]
    def sat(k):
        for q, col in M.values():
            g = 0.9 * (0.3 * col[0] + 0.59 * col[1] + 0.11 * col[2]) + 0.03
            q.node_tree.nodes["Principled BSDF"].inputs["Base Color"].default_value = (*[lerp(g, v, k) for v in col[:3]], 1)
    return sat


def juno():
    c = Char("Juno", (0.5, 0.33, 0.95), (0.13, 0.13, 0.2), 0.86, hair_mom, (0.03, 0.03, 0.06), shoes=(1, 1, 1))
    H = mat("phones", (0.1, 0.9, 0.75), 0.35); ring("hp", 0.56, (0, 0.02, 0.1), H, c.head, 0.045)
    for x in (0.57, -0.57): cyl("hpc", 0.2, 0.14, (x, -0.02, 0.0), H, c.head, rot=(0, math.pi / 2, 0))
    return mega(c)


def aunt():
    def hair(c, m):
        h = c.head; box("ah", (1.08, 1.0, 0.34), (0, 0.04, 0.4), m, h, bevel=0.13, seg=4); box("ahb", (1.08, 0.34, 0.8), (0, 0.34, 0.05), m, h, bevel=0.12, seg=4)
        for z, r in ((0.7, 0.44), (0.98, 0.34), (1.2, 0.22)): sphere("ahs", (r, r, 0.22), (0, 0.06, z), m, h)
    c = Char("Aunt", (0.95, 0.1, 0.42), (0.5, 0.05, 0.25), 1.05, hair, (0.95, 0.5, 0.1), shoes=(1.0, 0.8, 0.2)); G = mat("gold", (1.0, 0.72, 0.1), 0.25, metal=0.6)
    box("ask", (1.08, 0.62, 0.62), (0, 0, 0.78), mat("askirt", (0.8, 0.06, 0.35), 0.8), c.body, bevel=0.07)
    for i in range(7):
        a = -1.2 + 0.4 * i; sphere("neck", (0.085,) * 3, (0.36 * math.sin(a), -0.29, 1.86 - 0.2 * math.cos(a)), G, c.body, seg=12)
    for x in (0.52, -0.52): sphere("ear", (0.06, 0.06, 0.14), (x, -0.1, -0.22), G, c.head, seg=12)
    return mega(c)


def dad0():
    c = Char("DadZ", (0.75, 0.68, 0.5), (0.3, 0.25, 0.22), 1.02, hair_dad, (0.2, 0.1, 0.05)); return mega(c)


def uncle():
    c = Char("Uncle", (0.1, 0.55, 0.25), (0.2, 0.2, 0.3), 1.0, hair_boy, (0.9, 0.2, 0.15)); return mega(c)


def grandpa():
    c = Char("GPa", (0.35, 0.45, 0.6), (0.4, 0.33, 0.25), 0.94, hair_dad, (0.85, 0.85, 0.9)); glasses(c, (0.2, 0.15, 0.1)); return mega(c)


def cousin(i):
    return mega(Char("Cz" + str(i), ((1, 0.8, 0.1), (0.1, 0.7, 0.95), (1.0, 0.4, 0.15))[i], (0.2, 0.25, 0.45), 0.5, (hair_messy, hair_girl, hair_messy)[i], ((0.3, 0.15, 0.05), (0.1, 0.06, 0.03), (0.8, 0.35, 0.05))[i]))


def party(k=0.46):
    set_interior(decor=False, wall_col=(0.3, 0.2, 0.62)); scale_lights(k)
    cyl("rug", 3.2, 0.02, (0, 0.4, 0.01), mat("prug", (0.85, 0.25, 0.5), 0.95), seg=48)
    C = ((1, 0.25, 0.3), (1, 0.8, 0.15), (0.25, 0.9, 0.5), (0.3, 0.7, 1), (1, 0.45, 0.9)); bulbs = []
    for row in range(2):
        for i in range(17):
            x = -5 + i * 0.62; z = 5.3 - row * 0.9 - 0.45 * math.sin(math.pi * ((i + row * 3) % 6) / 6)
            bulbs.append(sphere("bulb", (0.1, 0.1, 0.13), (x, 3.65, z), mat("lb" + str(i % 5), C[i % 5], 0.4, emit=4.5), seg=10))
    box("bt", (3.4, 0.8, 1.0), (-2.2, 3.1, 0.5), mat("btc", (0.98, 0.9, 0.75), 0.8), bevel=0.03); cake((-2.4, 3.0, 1.0)); cyl("bowl", 0.3, 0.3, (-1.4, 3.0, 1.15), mat("bowl", (0.3, 0.8, 1), 0.3), r2=0.45)
    for x, c in ((3.3, (1, 0.3, 0.3)), (3.8, (0.3, 0.9, 0.5)), (-3.9, (1, 0.8, 0.2))): balloon((x, 3.0, 0), c, h=2.8)


def zero_dad(x=1.55, y=2.6):
    """Dad in the background: 0%, same smile, never moves."""
    d = dad0(); d.place((x, y, 0), -0.1); d.pose(armL=(0, 0, 0.03), armR=(-0.85, 0, 0.1)); d.face("happy", 0.5)
    cyl("cup", 0.09, 0.26, (0, -0.12, -0.98), mat("cup", (1, 0.2, 0.2), 0.4), d.sh["R"], rot=(0.85, 0, 0), r2=0.12); b = Battery(d); b.set(0); return d, b


def word(txt, size=0.46, m=None):
    """Solid 3D word with a dark outline behind it. Returns an empty; use vis()."""
    e = empty("w" + txt); e["w"] = 1
    d = 0.075 * size  # outline = four shifted dark copies (curve offset makes spikes on M and W)
    dark = mat("wout", (0.02, 0.01, 0.05), 0.8)
    for mm, x, y, z, ex in [(m or WORD, 0, 0, 0, 0.03)] + [(dark, a * d, 0.07, b * d, 0.04) for a in (1, -1) for b in (1, -1)]:
        o = text_obj("wf", txt, size, (x, y, z), mm, extrude=ex, parent=e); o.data.space_character = 1.14
    return e


def slam(o, t, t0, hit, nxt, x=-0.85, z=3.72):
    """Word pops up at the top, drops on the battery at `hit`, sits there, and is knocked off at `nxt`."""
    show(o, t >= t0 and t < nxt + 0.35); k = max(0.01, elastic(t, t0, 0.01, 1, 0.28)); o.rotation_euler = (0, 0, 0)
    if t < hit - 0.1: o.location = (0, -0.5, 4.95)
    elif t < nxt: q = min(1, (t - hit + 0.1) / 0.1) ** 2; o.location = vlerp((0, -0.5, 4.95), (x, -0.3, z), q); o.rotation_euler = (0, 0.1 * q, 0); k *= 1 - 0.22 * q
    else: u = t - nxt; o.location = (x - 2.5 * u, -0.6, z + 1.5 * u - 12 * u * u); o.rotation_euler = (0, 0.1 - 6 * u, 0); k *= 0.78
    o.scale = (k,) * 3


def bolts(n=5):
    os_ = []
    for i in range(n):
        cu = bpy.data.curves.new("bl", "CURVE"); cu.dimensions = "3D"; cu.bevel_depth = 0.022; sp = cu.splines.new("POLY"); sp.points.add(5); o = bpy.data.objects.new("bl", cu); cu.materials.append(BOLT); link(o); os_.append((o, sp))
    def up(t, pairs, on=True):
        r = random.Random(int(t * 12))
        for (o, sp), pr in zip(os_, pairs):
            o.hide_render = not on
            for j in range(6):
                p = vlerp(pr[0], pr[1], j / 5); w = 0 if j in (0, 5) else 0.11; sp.points[j].co = (p[0] + r.uniform(-w, w), p[1], p[2] + r.uniform(-w, w), 1)
    return up


def closet():
    BG.inputs[0].default_value = (0.03, 0.02, 0.05, 1); L3._interior_lights(); scale_lights(0.4); W = mat("clw", (0.42, 0.28, 0.2), 0.85)
    box("fl", (12, 12, 0.2), (0, 0, -0.1), mat("wood", (0.62, 0.42, 0.25), 0.55)); box("bk", (4.4, 0.2, 6), (0, 1.9, 3), W)
    for x in (2.2, -2.2): box("sd", (0.2, 3.2, 6), (x, 0.4, 3), W)
    box("cl", (4.4, 3.2, 0.2), (0, 0.4, 5.9), W)
    cyl("rail", 0.04, 4.2, (0, 1.2, 4.35), mat("rail", (0.8, 0.8, 0.85), 0.3), rot=(0, math.pi / 2, 0))
    for i, c in enumerate(((0.8, 0.2, 0.2), (0.2, 0.4, 0.8), (0.9, 0.7, 0.2), (0.3, 0.6, 0.35), (0.6, 0.3, 0.7), (0.85, 0.85, 0.8), (0.2, 0.2, 0.25))): box("coat", (0.36, 0.6, 1.5), (-1.7 + i * 0.57, 1.4, 3.6), mat("cc" + str(i), c, 0.9), bevel=0.08)


def build(shot):
    S = {}
    if shot in (0, 2):  # aunt fires words, battery drops
        party(); zd, zb = zero_dad(0.0, 2.9); j = juno(); a = aunt(); bj = Battery(j); ba = Battery(a, 4.15)
        ws = [word("SO TALL!", 0.56)] if shot == 0 else [word("GRADES?", 0.56), word("JOB?", 0.62), word("PLANS?", 0.56)]
        T = [0.3] if shot == 0 else [0.04, 0.56, 1.08]; lv = [100, 74] if shot == 0 else [62, 51, 40, 29]
        def up(t):
            hits = [t0 + 0.34 for t0 in T]; n = sum(t >= h for h in hits); last = max([h for h in hits if t >= h], default=-9); rec = math.exp(-7 * (t - last)) if n else 0
            j.place((-0.92, 0.1, 0), 0.32); a.place((0.88 - (0.12 * ramp(t, 0.8, 1.3) if shot == 0 else 0), 0.25, 0), -0.38)
            j.pose(armL=(0, 0, 0.05), armR=(0, 0, -0.05), head=(0.2 * rec, 0, -0.1), body_z=-0.1 * rec); j.face("happy" if n == 0 and shot == 0 else "stare" if rec > 0.12 or shot == 0 else "deadpan", t, look=(0.6, 0.3))
            f = max(math.exp(-((t - t0) / 0.13) ** 2) for t0 in T); a.pose(armL=(-1.2 - 0.6 * f, 0, 0.35), armR=(-1.2 - 0.6 * f, 0, -0.1), head=(0.12 - 0.25 * f, 0.1 * math.sin(t * 9), 0.1), body_z=0.05 * abs(math.sin(t * 9))); a.face("scream" if f > 0.12 else "joy", t, look=(-0.6, -0.2))
            for i, (w, t0) in enumerate(zip(ws, T)): slam(w, t, t0, hits[i], hits[i + 1] if i + 1 < len(hits) else 9)
            p0, p1 = lv[max(0, n - 1)] if n else lv[0], lv[n]; bj.set(lerp(p0, p1, ramp(t, last, last + 0.25)) if n else lv[0] - (6 * t if shot == 0 else 0), t); ba.set((90 if shot == 0 else 100 + 60 * t) + 8 * n, t); zb.set(0); bj.e.location.z -= 0.32 * rec
            cam(vlerp((0, -5.8, 2.15), (0, -5.5, 2.2), t / 1.6), (0, 0, 2.5), lens=29, fstop=11)
            for h in hits: kick(t, h, 0.07) if t < h + 0.4 else None
        S["up"] = up
    elif shot == 1:  # she watches her own battery
        party(); zero_dad(1.5, 2.6); j = juno(); b = Battery(j, 3.42)
        def up(t):
            j.place((-0.15, 0, 0)); r = ramp(t, 0.12, 0.28); j.pose(armL=(-0.25, 0, 0.1), armR=(-0.25, 0, -0.1), head=(-0.3 * r, 0, 0)); j.face("neutral" if t < 0.15 else "stare", t, look=(0, 1.0)); b.set(74 - 12 * ramp(t, 0.3, 1.0), t)
            cam(vlerp((0, -4.0, 1.95), (0, -3.5, 2.1), ramp(t, 0.1, 0.5)), (-0.08, 0, 2.2), lens=30, fstop=8)
        S["up"] = up
    elif shot == 3:  # uncle's holiday photos
        party(); zero_dad(0.25, 2.9); j = juno(); u = uncle(); b = Battery(j); bu = Battery(u, 3.6); ph = empty("ph"); box("pb", (0.95, 0.09, 1.6), (0, 0, 0), BLACK, ph, bevel=0.05)
        sc = [box("ps", (0.84, 0.03, 1.1), (0, -0.05, 0.14), mat("ps" + str(i), c, 0.6, emit=0.8), ph) for i, c in enumerate(((0.3, 0.7, 1), (1, 0.6, 0.3), (0.4, 0.85, 0.45), (0.9, 0.5, 0.9)))]
        hd = sphere("ph1", (0.2, 0.02, 0.22), (0.05, -0.075, 0.05), SKIN, ph, seg=16); sphere("ph2", (0.3, 0.02, 0.24), (0.05, -0.07, -0.32), mat("ph2", (0.1, 0.5, 0.25), 0.7), ph, seg=16)
        n1 = text_obj("pn", "", 0.17, (0, -0.07, -0.55), NUM, parent=ph); n2 = text_obj("pn2", "OF 4,206", 0.17, (0, -0.07, -0.7), NUM, parent=ph)
        def up(t):
            sw = int(t / 0.17); j.place((-0.88, 0.2, 0), 0.25); u.place((0.92, 0.45, 0), -0.3); s_ = math.sin(t * 37) * 0.12
            j.pose(head=(0.12, 0, -0.1), armL=(0, 0, 0.03), armR=(0, 0, -0.03), body_rot=(0.05, 0, 0)); j.face("deadpan", t, look=(0.7, -0.5)); u.pose(armR=(-1.35 + s_ * 0.4, 0, 0.15), armL=(-1.5 + s_, 0, -0.6), head=(0.1, 0.06 * math.sin(t * 8), 0)); u.face("joy" if t > 0.4 else "grin", t)
            ph.location = (0.18, -0.8, 1.55); ph.rotation_euler = (-0.05, 0.05 * math.sin(t * 9), -0.12); [show(o, i == sw % 4) for i, o in enumerate(sc)]; hd.location.x = 0.05 + 0.14 * math.sin(sw * 2.1); n1.data.body = f"PHOTO {sw + 1}"
            b.set(29 - 15 * ramp(t, 0.1, 1.4), t); bu.set(88, t); cam(vlerp((0.05, -5.0, 1.95), (0.05, -4.5, 1.95), t / 1.5), (0, 0, 2.15), lens=29, fstop=11)
        S["up"] = up
    elif shot == 4:  # three little cousins
        party(); zero_dad(-1.6, 2.6); j = juno(); b = Battery(j); cs = [cousin(i) for i in range(3)]; bs = [Battery(c, 3.6, 0.55) for c in cs]
        def up(t):
            a = t * 9.5; j.place((0, 0.4, 0), 0.25 * math.sin(a)); sw = math.sin(a); j.pose(armL=(0, -1.35 + 0.15 * sw, 0), armR=(0, 1.35 + 0.15 * sw, 0), head=(0.05, 0.22 * sw, 0), body_z=0.05 * abs(sw), body_rot=(0, 0.1 * sw, 0)); j.face("scream" if t > 0.25 else "stare", t)
            for i, (c, bt) in enumerate(zip(cs, bs)):
                if i < 2: sg = 1 if i == 0 else -1; c.place((sg * 1.3 + 0.12 * sw, 0.15 - 0.2 * sg * sw, 0.25 + 0.32 * sg * sw), 0.3 * sw); c.pose(armL=(-2.9, 0, 0), armR=(-2.9, 0, 0), legL=(0.7 * math.sin(a * 2), 0, 0), legR=(-0.7 * math.sin(a * 2), 0, 0))
                else: c.place((-0.1, -0.75, 0.4 * abs(math.sin(a))), 0); c.pose(armL=(-2.8, 0, 0.2), armR=(-2.8, 0, -0.2))
                c.face("joy" if i != 1 else "scream", t + i); show(bt.e, i < 2); 
                if i < 2: bt.set(100, t)
            b.set(14 - 6 * ramp(t, 0.1, 1.2), t); cam((0, -5.4, 1.75), (0, 0, 2.0), lens=29, fstop=11); kick(t, 0.02, 0.05, 30)
        S["up"] = up
    elif shot == 5:  # everyone turns: SING!
        party(0.25); zero_dad(1.55, 2.4); j = juno(); b = Battery(j); w = word("SING FOR US!", 0.6); bpy.ops.object.light_add(type="SPOT", location=(0, -2.4, 7)); L = bpy.context.object; L.data.energy = 1500; L.data.spot_size = 0.5; look_at(L, (0, 0.8, 1.2))
        bk = [(aunt(), -1.6), (uncle(), 1.5), (cousin(1), -0.45), (cousin(2), 0.5)]
        def up(t):
            j.place((0, 0.9, 0)); q = ramp(t, 0.35, 0.5); j.pose(armL=(-0.5 * q, 0, -0.3 * q), armR=(-0.5 * q, 0, 0.3 * q), head=(0, 0, 0.03 * math.sin(t * 50) * q), body_z=-0.02 * q); j.face("neutral" if t < 0.35 else "stare", t, look=(0, 0))
            for i, (c, x) in enumerate(bk): c.place((x, -1.25 if i < 2 else -1.5, -0.35 if i < 2 else 0), math.pi + 0.35 * (1 if x < 0 else -1)); f = abs(math.sin(t * 8 + i)); c.pose(armL=(-2.7, 0, 0.25 * f), armR=(-2.7, 0, -0.25 * f), body_z=0.1 * f)
            k = elastic(t, 0.28, 0.01, 1, 0.4); show(w, t >= 0.28); w.scale = (max(0.01, k),) * 3; w.location = (0, 0.4, 4.35)
            b.set(8 - 7 * ramp(t, 0.35, 0.9), t); cam(vlerp((0, -6.0, 2.3), (0, -5.0, 2.45), t / 1.4), (0, 0.6, 2.35), lens=29, fstop=11); kick(t, 0.3, 0.09)
        S["up"] = up
    elif shot == 6:  # low power mode: grey, laggy, crawling away
        party(0.33); zero_dad(1.5, 2.5); j = juno(); sat = own_mats(j); b = Battery(j); sat(0); w = word("LOW POWER MODE", 0.36, mat("wred", (1.0, 0.12, 0.08), 0.45, emit=1.6)); D = mat("cdoor", (0.92, 0.88, 0.8), 0.6)
        def up(t):
            q = int(t * 6) / 6 if t > 0.25 else 0; j.place((1.25 - 1.5 * q, 0.2, 0), -1.15); s = math.sin(q * 10); j.pose(armL=(-1.4 + 0.12 * s, 0, 0), armR=(-1.4 - 0.12 * s, 0, 0), legL=(0.35 * s, 0, 0), legR=(-0.35 * s, 0, 0), head=(0.35, 0.15 * s, 0.75), body_rot=(0.18, 0, 0)); j.face("deadpan", 0.5, look=(-0.4, -0.4))
            sat(1 - ramp(t, 0.05, 0.3)); b.set(1, t); show(w, t >= 0.3); w.location = (0, 0.6, 4.35); w.scale = (max(0.01, elastic(t, 0.3, 0.01, 1, 0.4)),) * 3
            cam((0, -5.1, 1.8), (0, 0, 2.25), lens=29, fstop=11)
        S["up"] = up
    elif shot in (7, 8, 9, 10):  # the closet
        closet(); g = grandpa(); u = uncle(); mo = mega(make_milo_mom()); cast = [(g, -1.5, 0.75), (mo, -0.55, 1.05), (u, 1.5, 0.75)]; bt = [Battery(c, 3.6, 0.82) for c, *_ in cast]
        if shot == 7:
            D = mat("cdoor", (0.92, 0.88, 0.8), 0.6); hs = [empty("hinge", (sg * 2.1, -1.2, 0)) for sg in (1, -1)]
            for h, sg in zip(hs, (1, -1)): box("dr", (2.1, 0.1, 5.6), (-sg * 1.05, 0, 2.8), D, h, bevel=0.03); [box("pn", (1.4, 0.05, 2.1), (-sg * 1.05, -0.05, z), mat("cdoor2", (0.82, 0.76, 0.66), 0.7), h, bevel=0.03) for z in (1.5, 4.1)]; sphere("kn", (0.1,) * 3, (-sg * 1.85, -0.12, 2.6), mat("gold", (1.0, 0.72, 0.1), 0.25, metal=0.6), h)
            PW = mat("pw", (0.3, 0.2, 0.62), 0.8); box("ftop", (12, 0.2, 4), (0, -1.05, 7.6), PW); [box("fsd", (4, 0.2, 9), (sg * 4.1, -1.05, 4.5), PW) for sg in (1, -1)]; w = word("SHHH!", 0.62, mat("wwh", (1, 1, 1), 0.4, emit=1.6))
            def up(t):
                o = ramp(t, 0.18, 0.36); hs[0].rotation_euler = (0, 0, 1.75 * o); hs[1].rotation_euler = (0, 0, -1.75 * o); sh_ = t > 0.72
                for i, (c, x, y) in enumerate(cast): c.place((x, y, 0), -0.12 * x); c.pose(armL=(-0.6, 0, -0.3), armR=((-2.05, 0, 0.62) if sh_ else (-0.6, 0, 0.3)), head=(0.05, 0, 0)); c.face("stare" if not sh_ else "deadpan", t + i); bt[i].set((2, 3, 1)[i], t + i * 0.1)
                show(w, sh_); w.location = (0, -1.3, 4.95); w.scale = (max(0.01, elastic(t, 0.72, 0.01, 1, 0.35)),) * 3
                cam(vlerp((0, -7.0, 2.3), (0, -6.0, 2.35), ramp(t, 0.2, 0.7)), (0, 0, 2.45), lens=29, fstop=11); kick(t, 0.34, 0.07)
        elif shot in (8, 10):
            j = juno(); sat = own_mats(j); b = Battery(j, 3.5, 0.82); d = Dog("Volt", 0.72, (0.95, 0.95, 0.97), (1.0, 0.85, 0.7)); bd = Battery(d, 2.55, 0.8); bl = bolts(4); w = word("PHOTO TIME!", 0.54)
            bpy.ops.object.light_add(type="AREA", location=(0, -5, 3)); L = bpy.context.object; L.data.size = 4; look_at(L, (0, 0, 1.6)); L.data.energy = 0; allc = cast + [(j, 0.5, 0.62)]; ab = bt + [b]
            def up(t):
                hot = shot == 10 and t > 0.22; n = ramp(t, 0.55, 1.45) if shot == 8 else 1; d.place((0, -1.45, 0), 0.0); L.data.energy = 320 if hot else 0
                d.pose(t, wag=1.0 if not hot else 0, head=(-0.12, 0.12 * math.sin(t * 9) * (not hot), 0)); d.mood("happy" if not hot else "scared", t); bd.set(100, t)
                for i, ((c, x, y), q) in enumerate(zip(allc, ab)):
                    c.place((x, y - 0.25, 0), -0.12 * x); r = ramp(t, 0.3, 0.5) if shot == 8 else 1; sd = 1 if x < 0 else -1
                    if hot: c.pose(armL=(-2.6, 0, 0.3), armR=(-2.6, 0, -0.3), body_z=0.18 * math.sin(math.pi * min(1, (t - 0.22) / 0.25))); c.face("scream", t)
                    else: c.pose(armL=(-1.05 * r, 0, -0.35 * r * (x < 0)), armR=(-1.05 * r, 0, 0.35 * r * (x > 0)), head=(0.28 * (1 - n), 0.08 * math.sin(t * 6 + i) * n, 0)); c.face("deadpan" if t < 0.55 and shot == 8 else "stare" if n < 0.5 else "happy", t + i)
                    q.set(lerp((2, 3, 1, 1)[i], 100, n), t + i * 0.1)
                sat(n); bl(t, [((0.1 * (1 if x > 0 else -1), -1.55, 1.2), (x * 0.95, y - 0.95, 1.7 + 0.08 * i)) for i, (c, x, y) in enumerate(allc)], on=0.5 < t < 1.5 and shot == 8)
                show(w, hot); w.location = (0, -0.9, 4.85); w.scale = (max(0.01, elastic(t, 0.22, 0.01, 1, 0.35)),) * 3
                cam(vlerp((0, -6.0, 2.3), (0, -5.6, 2.35), t / 1.8), (0, 0, 2.45), lens=29, fstop=11); kick(t, 0.24, 0.13) if shot == 10 else None
        else:
            for c, *_ in cast: show(c.root, False)
            j = juno(); b = Battery(j, 3.42); d = Dog("Volt", 0.72, (0.95, 0.95, 0.97), (1.0, 0.85, 0.7)); box("trunk", (1.25, 1.3, 0.6), (-0.62, -0.1, 0.3), mat("trunk", (0.3, 0.5, 0.75), 0.7), bevel=0.05); box("trl", (1.32, 1.36, 0.12), (-0.62, -0.1, 0.56), mat("trunk2", (0.95, 0.9, 0.8), 0.7), bevel=0.04)
            def up(t):
                j.place((0.35, 0.3, 0), -0.1); d.place((-0.62, -0.15, 0.62), 0.25); d.pose(t, wag=1, head=(-0.1, 0.25 + 0.08 * math.sin(t * 8), 0)); d.mood("happy", t); j.pose(armR=(-1.1, 0, -0.35), armL=(-0.6, 0, -0.3), head=(0.0, -0.25 - 0.05 * math.sin(t * 8), 0)); j.face("happy", t); b.set(100, t)
                cam(vlerp((0, -4.1, 2.05), (0, -3.6, 2.1), t / 1.1), (0, 0, 2.2), lens=30, fstop=8)
        S["up"] = up
    else:  # 11: the family photo empties everyone, dog included
        party(); a = aunt(); ba = Battery(a, 4.15); j = juno(); g = grandpa(); mo = mega(make_milo_mom()); d = Dog("Volt", 0.72, (0.95, 0.95, 0.97), (1.0, 0.85, 0.7)); bd = Battery(d, 2.2, 0.75); zd, zb = zero_dad(-0.02, 1.15); w = word("SO...", 0.6)
        row = [(mo, -1.55, 1.1), (j, -0.78, 0.0), (g, 1.75, 1.2)]; bs = [Battery(c, 3.55, 0.8) for c, *_ in row]; base = [o.data.energy for o in SC.collection.objects if o.type == "LIGHT"]; ls = [o for o in SC.collection.objects if o.type == "LIGHT"]
        def up(t):
            fl = math.exp(-9 * (t - 0.42)) if t > 0.42 else 0; n = 1 - ramp(t, 0.5, 1.15); lk = ramp(t, 1.45, 1.65)
            for o, e in zip(ls, base): o.data.energy = e * (1 + 7 * fl)
            a.place((0.8, 0.1, 0), -0.1 - 0.35 * lk); a.pose(armL=(-2.8, 0, 0.15), armR=(-1.0 * (1 - lk) - 1.3 * lk, 0, 0.3 - 0.5 * lk), head=(0.0, 0.06 * math.sin(t * 9), -0.35 * lk)); a.face("joy" if t < 1.5 else "scream", t, look=(-0.7, -0.3)); ba.set(999, t)
            for i, ((c, x, y), q) in enumerate(zip(row, bs)): c.place((x, y, 0), -0.05 * x); c.pose(armL=(0, 0, 0.04), armR=(0, 0, -0.04), head=(0.3 * (1 - n) * (1 - (lk if c is j else 0)), 0, 0.45 * lk if c is j else 0)); c.face("grin" if t < 0.55 else "deadpan" if not (c is j and lk > 0.5) else "stare", t + i, look=(0.6 * lk, 0)); q.set(100 * n, t + i * 0.1)
            d.place((0.0, -1.25, 0), 0); d.pose(t, wag=n) if t < 0.95 else d.lie(t, 0, (0.35, 0, 0)); d.mood("happy" if t < 0.6 else "sad", t); bd.set(100 * (1 - ramp(t, 0.7, 1.2)), t); bd.e.location.z = 2.35 - 0.5 * ramp(t, 0.9, 1.0); zb.set(0)
            show(w, t >= 1.62); w.location = (-0.6, -0.4, 4.65); w.scale = (max(0.01, elastic(t, 1.62, 0.01, 1, 0.35)),) * 3
            cam(vlerp((0, -5.9, 2.0), (0, -5.5, 2.05), t / 2.2), (0, 0, 2.3), lens=29, fstop=11)
        S["up"] = up
    return S


run2(build, DUR)
