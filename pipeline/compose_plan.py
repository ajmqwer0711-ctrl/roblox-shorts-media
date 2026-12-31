"""Assemble a narrated story that has a plan.json (see stories/010-tail).
python3 compose_plan.py <story> [--audio]     --audio: only sound and captions, no picture
Needs: plan.json, script.json, audio/v<i>.wav, build/music.wav + build/fx.wav (score.py), renders/S<shot>/<frame>.png, config.json
config.json: cap_y, colors {speaker: "RRGGBB"}, music_gain, fx_gain, bloom (0 = off), cards [[start, end, text, y, size]]
hud.json (optional): [[start, end, "{ASS tags}text or drawing"]], drawn on top."""
import json, os, re, subprocess, sys, wave
import numpy as np

ROOT = os.path.abspath(sys.argv[1]); os.chdir(ROOT); os.makedirs("build", exist_ok=True)
P = json.load(open("plan.json")); S = json.load(open("script.json")); C = json.load(open("config.json")); FPS, SR = 24, 44100
DUR = P["dur"]; TOTAL = P["starts"][-1] + DUR[-1]; N = int(TOTAL * SR)


def sh(*a): subprocess.run(["ffmpeg", "-loglevel", "error", "-y", *a], check=True)


def load(path):
    w = wave.open(path); x = np.frombuffer(w.readframes(w.getnframes()), np.int16).astype(np.float32) / 32768; r = w.getframerate()
    if w.getnchannels() == 2: x = x.reshape(-1, 2).mean(1)
    if r != SR: n = int(len(x) * SR / r); x = np.interp(np.arange(n) * r / SR, np.arange(len(x)), x)
    return x


def lay(buf, x, at, g=1.0):
    i = int(at * SR); j = min(len(buf), i + len(x)); buf[i:j] += g * x[: j - i]


def rms(x): return float(np.sqrt((x ** 2).mean()) + 1e-9)


# ---------------- sound ----------------
voice = np.zeros(N, np.float32)
for i, at in enumerate(P["line"]):
    x = load(f"audio/v{i}.wav"); loud = x[np.abs(x) > 0.02]; lay(voice, x, at, 0.13 / rms(loud) * C.get("voice_gain", {}).get(P["who"][i], 1.0))
fit = lambda x: np.pad(x[:N], (0, max(0, N - len(x))))
music, fx = fit(load("build/music.wav")) * C.get("music_gain", 0.4), fit(load("build/fx.wav")) * C.get("fx_gain", 0.6)
# duck: music steps back while somebody speaks, effects a little
h = SR // 100; e = np.sqrt((voice[: N // h * h].reshape(-1, h) ** 2).mean(1)); w = np.hanning(38)  # loudness every 10 ms, smoothed over 0.36 s
talk = np.interp(np.arange(N) / h, np.arange(len(e)), np.clip(np.convolve((np.convolve(e, np.ones(5) / 5, "same") > 0.015).astype(float), w / w.sum(), "same") * 1.6, 0, 1))
mix = voice + music * (1 - C.get("duck", 0.55) * talk) + fx * (1 - C.get("fx_duck", 0.45) * talk); mix[-int(0.12 * SR):] *= np.linspace(1, 0, int(0.12 * SR)); mix = mix / max(1.0, np.abs(mix).max() / 0.98)
o = wave.open("build/raw.wav", "wb"); o.setnchannels(1); o.setsampwidth(2); o.setframerate(SR); o.writeframes((mix * 32767).astype(np.int16).tobytes()); o.close()
PRE = "acompressor=threshold=-18dB:ratio=2:attack=8:release=160:makeup=2dB"  # one fixed gain for the whole video, so quiet moments stay quiet
r = subprocess.run(["ffmpeg", "-hide_banner", "-i", "build/raw.wav", "-af", PRE + ",ebur128=framelog=quiet", "-f", "null", "-"], capture_output=True, text=True).stderr; I = float(re.findall(r"I:\s+(-?[\d.]+) LUFS", r)[-1])
sh("-i", "build/raw.wav", "-af", f"{PRE},volume={-14.0 - I:.2f}dB,alimiter=limit=0.86:attack=3:release=60:level=disabled", "-ar", str(SR), "-ac", "2", "-t", f"{TOTAL:.3f}", "build/mix.wav")
# how far the voice stands above everything else, line by line
bg = music * (1 - C.get("duck", 0.55) * talk) + fx * (1 - C.get("fx_duck", 0.45) * talk); low = []
for i, at in enumerate(P["line"]):
    a, b = int(at * SR), int((at + P["len"][i]) * SR); d = 20 * np.log10(rms(voice[a:b]) / rms(bg[a:b])); low += [(round(float(d), 1), i)] if d < 9 else []
print("lines where the background is close to the voice (dB, line):", sorted(low)[:12])


# ---------------- captions: at most 3 words, the spoken word lights up in the speaker's colour ----------------
def ts(x): x = int(x * 100 + 1e-6) / 100; return f"{int(x // 3600)}:{int(x % 3600 // 60):02d}:{x % 60:05.2f}"


bgr = lambda h: f"&H{h[4:6]}{h[2:4]}{h[0:2]}&"; COL = {"N": "FFE100", **C.get("colors", {})}; Y = C.get("cap_y", 1390); ev = []; MAXC = C.get("max_chars", 15)
for i, wl in enumerate(P["words"]):
    base = P["line"][i]; nxt = P["line"][i + 1] if i + 1 < len(P["line"]) else TOTAL; chunks, cur = [], []
    for q in wl:
        t = q[2]
        if cur and (len(cur) == 3 or len(" ".join(c[2] for c in cur) + " " + t) > MAXC or cur[-1][2][-1] in ".?!," or q[0] - cur[-1][1] > 0.35): chunks.append(cur); cur = []
        cur.append(q)
    if cur: chunks.append(cur)
    for ci, ch in enumerate(chunks):
        end = base + (chunks[ci + 1][0][0] if ci + 1 < len(chunks) else ch[-1][1] + 0.3); end = min(end, nxt - 0.01)
        for wi, q in enumerate(ch):
            a = base + q[0]; b = base + ch[wi + 1][0] if wi + 1 < len(ch) else end; f = lambda s: (s if re.search(r"\b[ap]\.m\.$", s, re.I) else re.sub(r"[.,]+$", "", s.replace("...", ""))).upper()
            txt = " \u2009".join(("{\\c" + bgr(COL[P["who"][i]]) + "}" + f(z[2]) + "{\\c&HFFFFFF&}") if j == wi else f(z[2]) for j, z in enumerate(ch)); pop = "{\\fscx114\\fscy114\\t(0,80,\\fscx100\\fscy100)}" if wi == 0 else ""
            if b > a: ev.append(f"Dialogue: 1,{ts(a)},{ts(b)},Cap,,0,0,0,,{{\\pos(540,{Y})}}{pop}{txt}")
for a, b, t, y, size in C.get("cards", []): ev.append(f"Dialogue: 2,{ts(a)},{ts(b)},Cap,,0,0,0,,{{\\pos(540,{y})\\fs{size}\\fad(0,120)}}{t}")
if os.path.exists("hud.json"): ev += [f"Dialogue: 3,{ts(max(0, a - 0.008))},{ts(b - 0.008)},Cap,,0,0,0,,{t}" for a, b, t in json.load(open("hud.json"))]  # ready-made events, one frame at a time if needed (story 018's stopwatch)
open("build/captions.ass", "w").write("[Script Info]\nScriptType: v4.00+\nPlayResX: 1080\nPlayResY: 1920\nWrapStyle: 2\n\n[V4+ Styles]\nFormat: Name, Fontname, Fontsize, PrimaryColour, SecondaryColour, OutlineColour, BackColour, Bold, Italic, Underline, StrikeOut, ScaleX, ScaleY, Spacing, Angle, BorderStyle, Outline, Shadow, Alignment, MarginL, MarginR, MarginV, Encoding\n"
    "Style: Cap,Inter Black,100,&H00FFFFFF,&H00FFFFFF,&H00000000,&H64000000,1,0,0,0,100,100,0,0,1,10,4,5,40,40,0,1\n\n[Events]\nFormat: Layer, Start, End, Style, Name, MarginL, MarginR, MarginV, Effect, Text\n" + "\n".join(ev) + "\n")
print(len(ev), "caption events,", round(TOTAL, 2), "s, voice/music/fx level", round(rms(voice), 3), round(rms(music), 3), round(rms(fx), 3))
if "--audio" in sys.argv: raise SystemExit

# ---------------- picture ----------------
miss = []; lst = []
for s, d in enumerate(DUR):
    for f in range(round(d * FPS)):
        p = f"{ROOT}/renders/S{s}/{f:05d}.png"
        if not os.path.exists(p): miss.append((s, f)); continue
        lst.append(f"file '{p}'\nduration {1 / FPS:.6f}")
if miss and "--partial" not in sys.argv: sys.exit(f"{len(miss)} frames missing, first {miss[:3]}")
open("build/frames.txt", "w").write("\n".join(lst) + "\n"); B = C.get("bloom", 0.35)
vf = f"[0:v]fps={FPS},scale=1080:1920:flags=lanczos,format=gbrp,split[a][b];[b]scale=270:480,curves=all='0/0 0.62/0 1/1',gblur=sigma=11,scale=1080:1920:flags=bilinear,format=gbrp[c];[a][c]blend=all_mode=screen:all_opacity={B},unsharp=5:5:0.5,ass=build/captions.ass:fontsdir=/usr/share/fonts/opentype/inter,format=yuv420p[v]"
sh("-f", "concat", "-safe", "0", "-i", "build/frames.txt", "-i", "build/mix.wav", "-filter_complex", vf, "-map", "[v]", "-map", "1:a", "-c:v", "libx264", "-preset", os.environ.get("PRESET", "slow"), "-crf", "17", "-r", str(FPS), "-c:a", "aac", "-b:a", "192k", "-t", f"{TOTAL:.3f}", "-movflags", "+faststart", "final.mp4")
print("done", ROOT + "/final.mp4")
