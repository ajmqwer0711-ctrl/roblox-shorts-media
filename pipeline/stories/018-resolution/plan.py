"""Timeline of story 018: no voices, every cut on a quarter of a second (music at 120 beats a minute).  The stopwatch starts at 1.0 s and stops at 12.0 s = eleven seconds.
Writes plan.json (for render_plan.sh and compose_plan.py) and hud.json (the stopwatch, drawn as a seven-segment display)."""
import json, os
D = os.path.dirname(os.path.abspath(__file__)) + "/"; FPS = 24
F = [30, 24, 30, 30, 36, 30, 36, 36, 36, 12, 42, 30]; START, CRACK, RECORD, RESET = 1.0, 12.0, 12.75, 14.75
if __name__ == "__main__":
    st = [sum(F[:i]) / FPS for i in range(len(F))]; END = sum(F) / FPS; json.dump({"env": {}, "starts": st, "dur": [f / FPS for f in F], "line": [], "len": [], "who": [], "words": []}, open(D + "plan.json", "w")); json.dump({"cast": {}, "lines": []}, open(D + "script.json", "w"))
    SEG = {"0": "abcdef", "1": "bc", "2": "abged", "3": "abgcd", "4": "fgbc", "5": "afgcd", "6": "afgedc", "7": "abc", "8": "abcdefg", "9": "abcdfg"}; W, H, T, SL = 66, 118, 17, 10  # digit size, stroke, slant
    def digit(c, x, y):
        g = 2.5; h = H / 2; P = {"a": [(g, 0), (W - g, 0), (W - T, T), (T, T)], "d": [(T, H - T), (W - T, H - T), (W - g, H), (g, H)], "g": [(g + T * .5, h), (T + g, h - T / 2), (W - T - g, h - T / 2), (W - g - T * .5, h), (W - T - g, h + T / 2), (T + g, h + T / 2)],
             "f": [(0, g), (T, T + g), (T, h - T / 2 - g), (0, h - g)], "b": [(W, g), (W, h - g), (W - T, h - T / 2 - g), (W - T, T + g)], "e": [(0, h + g), (T, h + T / 2 + g), (T, H - T - g), (0, H - g)], "c": [(W, h + g), (W, H - g), (W - T, H - T - g), (W - T, h + T / 2 + g)]}
        return " ".join("m " + " l ".join(f"{x + a + SL * (1 - b / H):.0f} {y + b:.0f}" for a, b in P[s]) for s in SEG[c])
    def sq(x, y, s=T): return f"m {x} {y} l {x + s} {y} l {x + s} {y + s} l {x} {y + s}"
    X0, Y0 = 264, 262; XS = [X0, X0 + 84, X0 + 196, X0 + 280, X0 + 392, X0 + 476]; dots = " ".join((sq(X0 + 168, Y0 + 32), sq(X0 + 165, Y0 + 74), sq(X0 + 363, Y0 + H - T)))
    def face(t): c = max(0, int(round(t * 100))); return f"{c // 6000:02d}{c // 100 % 60:02d}{c % 100:02d}"
    draw = lambda s: " ".join(digit(c, x, Y0) for c, x in zip(s, XS)) + " " + dots
    pre = lambda col, al="00", ly="": "{\\an7\\pos(0,0)\\bord0\\shad0\\1c&H%s&\\1a&H%s&%s\\p1}" % (col, al, ly); E = []
    def rr(x0, y0, x1, y1, r): k = r * .45; return f"m {x0 + r} {y0} l {x1 - r} {y0} b {x1 - k} {y0} {x1} {y0 + k} {x1} {y0 + r} l {x1} {y1 - r} b {x1} {y1 - k} {x1 - k} {y1} {x1 - r} {y1} l {x0 + r} {y1} b {x0 + k} {y1} {x0} {y1 - k} {x0} {y1 - r} l {x0} {y0 + r} b {x0} {y0 + k} {x0 + k} {y0} {x0 + r} {y0}"
    E.append([0, END, pre("F4F4F4", "00") + rr(212, 158, 868, 416, 40)]); E.append([0, END, pre("181210", "00") + rr(222, 168, 858, 406, 32)]); E.append([0, END, pre("3A2E2A", "00") + " ".join(digit("8", x, Y0) for x in XS)])
    lab = lambda a, b, t, col, fs=54, fx="": E.append([a, b, "{\\an5\\pos(540,214)\\fs%d\\bord0\\shad0\\1c&H%s&%s}%s" % (fs, col, fx, t)])
    lab(0, CRACK, "NO SNACKS", "FFFFFF"); lab(CRACK, RECORD, "OOPS.", "3C32FF", 60); lab(RECORD, RESET, "NEW RECORD!", "00E1FF", 62, "\\fscx150\\fscy150\\t(0,140,\\fscx100\\fscy100)"); lab(RESET, END, "NO SNACKS", "FFFFFF")
    E.append([RECORD, RESET, "{\\an5\\pos(540,482)\\fs70\\bord11\\shad3\\1c&HFFFFFF&}LAST YEAR: 9 SECONDS"])
    pop = "\\fscx40\\fscy40\\t(0,70,\\fscx112\\fscy112)\\t(70,130,\\fscx100\\fscy100)"
    for t, x, y, r, f in ((3.83, 800, 1240, -8, 78), (4.2, 850, 1350, 6, 66), (4.5, 780, 1440, -5, 66)): E.append([t, t + 0.33, "{\\an5\\pos(%d,%d)\\frz%d\\fs%d\\bord9\\1c&HFFFFFF&%s}crunch" % (x, y, r, f, pop)])  # in the ear
    E.append([CRACK, CRACK + 0.5, "{\\an5\\pos(540,1420)\\frz5\\fs230\\bord18\\1c&H00E1FF&%s}CRUNCH!" % pop])
    G, Y, O, R = "5CF07A", "00E1FF", "1E9BFF", "3C32FF"  # green, yellow, orange, red (BGR)
    for f in range(round(END * FPS)):
        t = f / FPS; r = t - START
        if t < START: s, col = "000000", G
        elif t < CRACK: s, col = face(r + (0.013 * (f % 3))), G if r < 3 else Y if r < 6.5 else O if r < 9 else R
        elif t < RESET: s, col = "001100", (R if t < RECORD else Y)
        else: k = (t - RESET) / 0.35; s, col = (face(11 * (1 - k)), G) if k < 1 else ("000000", G)
        if CRACK <= t < RECORD and f % 6 >= 4: continue  # blinks when it stops
        E.append([round(f / FPS, 4), round((f + 1) / FPS, 4), pre(col) + draw(s)])
    json.dump(E, open(D + "hud.json", "w")); print(len(F), "shots", END, "s,", len(E), "display events;", " ".join(f"{i}:{a:.2f}" for i, a in enumerate(st)))
