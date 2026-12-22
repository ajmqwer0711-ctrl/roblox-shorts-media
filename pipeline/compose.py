"""Assemble a story Short: frames -> 1080x1920 video, narration + synthesized music + rain, ASS captions.
All music and SFX are synthesized here (no third-party audio).
Usage: python3 compose.py <story_dir>      (AUDIO_ONLY=1 to build only audio + captions)"""
import json, math, os, subprocess, sys, wave
import numpy as np

ROOT = os.path.abspath(sys.argv[1])
os.chdir(ROOT)
CFG = json.load(open("config.json"))
FPS = 24
DUR = CFG["dur"]
STARTS = np.cumsum([0] + DUR[:-1]).tolist()
TOTAL = sum(DUR)
SR = 44100
LEAD = CFG.get("lead", [0] * len(CFG["dur"]))  # narration offset inside each shot
VOICE = CFG.get("voice") is not None
NL = len(json.load(open("lines.json"))) if VOICE else 0
words = json.load(open("words.json")) if VOICE else []


def sh(*a):
    subprocess.run(a, check=True, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)


# ---------- music (simple piano-like synth) ----------
def note_hz(n):  # midi -> Hz
    return 440 * 2 ** ((n - 69) / 12)


def piano(f, dur, vel=0.3):
    t = np.arange(int(dur * SR)) / SR
    env = np.exp(-t * 2.2) * (1 - np.exp(-t * 300))
    s = sum(a * np.sin(2 * np.pi * f * h * t) for h, a in ((1, 1), (2, 0.45), (3, 0.2), (4, 0.08)))
    return vel * env * s


def pad(f, dur, vel=0.05):
    t = np.arange(int(dur * SR)) / SR
    env = np.minimum(1, t / 0.8) * np.minimum(1, (dur - t) / 0.8).clip(0)
    return vel * env * (np.sin(2 * np.pi * f * t) + 0.5 * np.sin(2 * np.pi * f * 2.003 * t))


music = np.zeros(int((TOTAL + 2) * SR))


def add(buf, sig, at):
    i = int(at * SR)
    j = min(len(buf), i + len(sig))
    buf[i:j] += sig[: j - i]


SAD = [[57, 60, 64], [53, 57, 60], [48, 52, 55], [55, 59, 62]]       # Am F C G
HAPPY = [[48, 52, 55], [55, 59, 62], [57, 60, 64], [53, 57, 60]]     # C G Am F


def bell(f, dur, vel=0.08):
    t = np.arange(int(dur * SR)) / SR
    env = np.exp(-t * 3.0) * (1 - np.exp(-t * 400))
    return vel * env * (np.sin(2 * np.pi * f * t) + 0.35 * np.sin(2 * np.pi * f * 2.76 * t) + 0.15 * np.sin(2 * np.pi * f * 5.4 * t))


def pluck(f, dur, vel=0.1):
    t = np.arange(int(dur * SR)) / SR
    env = np.exp(-t * (9 / max(dur, 0.1)) * 0.6) * (1 - np.exp(-t * 900))
    return vel * env * (np.sin(2 * np.pi * f * t) + 0.5 * np.sin(4 * np.pi * f * t) + 0.22 * np.sin(6 * np.pi * f * t))


def section(mood, t0, t1):
    """Fill music[t0:t1] with one mood. Bars are counted on a global grid so sections join cleanly."""
    bpm = {"sad": 72, "warm": 80, "tense": 60, "swell": 84, "funny": 132, "silence": 60}[mood]
    beat = 60 / bpm
    bar = 4 * beat
    prog = SAD if mood in ("sad", "tense") else HAPPY
    seg = np.zeros(int((t1 - t0 + 3) * SR))
    t = 0.0
    ci = int(t0 // bar)
    while t < t1 - t0:
        if mood == "silence":
            break
        ch = prog[ci % 4]
        if mood == "funny":  # bouncy pizzicato: oom-pah bass, off-beat chords, a cheeky lead
            for b in range(4):
                add(seg, pluck(note_hz(ch[0] - 12 if b % 2 == 0 else ch[2] - 12), 0.35, 0.26), t + b * beat)
                for n in ch:
                    add(seg, pluck(note_hz(n + 12), 0.16, 0.07), t + (b + 0.5) * beat)
            for off, i in ((0, 0), (0.5, 1), (1, 2), (2, 1), (2.5, 2), (3.25, 0)):
                add(seg, pluck(note_hz(ch[(i + ci) % 3] + 24), 0.25, 0.12), t + off * beat)
            t += bar; ci += 1
            continue
        if mood == "tense":
            add(seg, pad(note_hz(ch[0] - 24), bar + 0.6, 0.06), t)
            add(seg, pad(note_hz(ch[0] - 12), bar + 0.6, 0.03), t)
            add(seg, bell(note_hz(ch[2] + 12), 2.0, 0.05), t + beat * 2)
            add(seg, piano(note_hz(ch[0]), 2.5, 0.1), t)
            add(seg, piano(note_hz(ch[1]), 2.5, 0.08), t + beat * 2)
        else:
            vel = {"sad": 0.11, "warm": 0.11, "swell": 0.14}[mood]
            for k in range(8):
                n = ch[k % 3] + (12 if k in (3, 7) else 0)
                add(seg, piano(note_hz(n + 12), 1.5, vel), t + k * beat / 2)
            for n in ch:
                add(seg, pad(note_hz(n - 12), bar + 0.4, 0.035 if mood != "swell" else 0.06), t)
            # music-box lead: chord tone on beats 1 and 3, an octave up
            if mood in ("sad", "swell", "warm"):
                add(seg, bell(note_hz(ch[(ci % 3)] + 24), 1.6, 0.05), t)
                add(seg, bell(note_hz(ch[(ci + 1) % 3] + 24), 1.6, 0.04), t + 2 * beat)
            if mood == "swell":
                add(seg, pad(note_hz(ch[0]), bar + 0.4, 0.04), t)
        t += bar; ci += 1
    n = int((t1 - t0) * SR)
    x = seg[:n]
    xf = int(0.35 * SR)
    if t0 > 0:
        x[:xf] *= np.linspace(0, 1, xf)
    if t1 < TOTAL:
        x[-xf:] *= np.linspace(1, 0, xf)
    return x


if CFG.get("music"):
    plan = CFG["music"]
    for i, (mood, shot) in enumerate(plan):
        t0 = STARTS[shot]
        t1 = STARTS[shot] + DUR[shot]
        # merge runs of the same mood into one section
        if i > 0 and plan[i - 1][0] == mood:
            continue
        j = i
        while j + 1 < len(plan) and plan[j + 1][0] == mood:
            j += 1
        t1 = STARTS[plan[j][1]] + DUR[plan[j][1]]
        x = section(mood, t0, t1)
        ov = int(0.35 * SR) if t0 > 0 else 0
        add(music, x, max(0, t0 - 0.35 * (t0 > 0)))
else:
    turn = STARTS[CFG.get('mood_switch_shot', len(DUR) - 2)]
    beat = 60 / 72
    t = 0.0
    ci = 0
    while t < turn - 0.01:
        ch = SAD[ci % 4]
        bar = 4 * beat
        for k in range(8):  # gentle arpeggio
            n = ch[k % 3] + (12 if k in (3, 7) else 0)
            if t + k * beat / 2 < turn:
                add(music, piano(note_hz(n + 12), 1.6, 0.11), t + k * beat / 2)
        for n in ch:
            add(music, pad(note_hz(n - 12), min(bar, turn - t) + 0.4, 0.035), t)
        t += bar; ci += 1
    beat = 60 / 96
    t = turn
    ci = 0
    while t < TOTAL:
        ch = HAPPY[ci % 4]
        bar = 4 * beat
        for k in range(8):
            n = ch[k % 3] + (12 if k % 4 == 3 else 0)
            add(music, piano(note_hz(n + 12), 1.2, 0.13), t + k * beat / 2)
        for n in ch:
            add(music, pad(note_hz(n - 12), bar + 0.4, 0.04), t)
        t += bar; ci += 1
music = music[: int(TOTAL * SR)]
music /= np.abs(music).max() + 1e-9
music *= 0.22
fade = int(1.2 * SR)
music[-fade:] *= np.linspace(1, 0, fade)

# ---------- rain ambience on exterior shots ----------
rng = np.random.default_rng(1)
noise = rng.standard_normal(len(music))
# one-pole low-pass for a soft rain hiss
y = np.zeros_like(noise); a = 0.12
for i in range(1, len(noise)):
    y[i] = y[i - 1] + a * (noise[i] - y[i - 1])
y /= np.abs(y).max()
mask = np.zeros_like(y)
for s in CFG.get('rain_shots', []):
    i0, i1 = int(STARTS[s] * SR), int((STARTS[s] + DUR[s]) * SR)
    ramp = int(0.25 * SR)
    m = np.ones(i1 - i0); m[:ramp] = np.linspace(0, 1, ramp); m[-ramp:] = np.linspace(1, 0, ramp)
    mask[i0:i1] = m
rain = y * mask * 0.08
# wind: slowly modulated band of low noise on snow shots
wmask = np.zeros_like(y)
for s_ in CFG.get('wind_shots', []):
    i0, i1 = int(STARTS[s_] * SR), int((STARTS[s_] + DUR[s_]) * SR)
    ramp = int(0.4 * SR)
    m = np.ones(i1 - i0); m[:ramp] = np.linspace(0, 1, ramp); m[-ramp:] = np.linspace(1, 0, ramp)
    wmask[i0:i1] = m
if wmask.any():
    w = np.zeros_like(noise); a2 = 0.02
    for i in range(1, len(noise)):
        w[i] = w[i - 1] + a2 * (noise[i] - w[i - 1])
    w /= np.abs(w).max() + 1e-9
    tt = np.arange(len(w)) / SR
    rain = rain + w * wmask * 0.09 * (0.6 + 0.4 * np.sin(tt * 0.9) * np.sin(tt * 0.37))


# ---------- sound effects (synthesized) ----------
def sfx(kind, dur=1.0):
    if kind == "heartbeat":
        out = np.zeros(int(dur * SR))
        for k in range(int(dur / 0.9)):
            for off, amp in ((0.0, 1.0), (0.22, 0.7)):
                t = np.arange(int(0.18 * SR)) / SR
                th = amp * np.sin(2 * np.pi * (55 - 60 * t) * t) * np.exp(-t * 28)
                add(out, th * 0.9, k * 0.9 + off)
        return out
    t = np.arange(int({"yip": 0.16, "whimper": 0.7, "chime": 2.5, "thunder": 2.6, "boom": 1.6, "bark": 0.2, "pop": 0.5, "deflate": dur, "boing": 0.7, "thud": 0.4, "gasp": 0.35}[kind] * SR)) / SR
    if kind == "thunder":  # low rumble: heavily smoothed noise with a sharp start
        nz = np.random.default_rng(int(3)).standard_normal(len(t))
        lo = np.convolve(nz, np.hanning(260) / 40, mode="same")
        mid = np.convolve(nz, np.hanning(40) / 14, mode="same")
        lo /= np.abs(lo).max(); mid /= np.abs(mid).max()
        return (0.55 * lo * np.exp(-t * 1.5) + 0.3 * mid * np.exp(-t * 7)) * (1 - np.exp(-t * 90))
    if kind == "boom":  # soft cinematic hit
        return 0.6 * np.sin(2 * np.pi * (48 * t + 9 * (1 - np.exp(-t * 9)))) * np.exp(-t * 3.2) * (1 - np.exp(-t * 200))
    if kind == "pop":  # rubbery stretch up, then a pop
        f = 170 + 900 * np.clip(t / 0.2, 0, 1) ** 1.6
        x = 0.4 * np.sin(2 * np.pi * np.cumsum(f) / SR) * (t < 0.2) * np.sin(np.pi * np.clip(t / 0.2, 0, 1)) ** 0.4
        u = np.clip(t - 0.2, 0, None)
        return x + (t >= 0.2) * 0.75 * np.sin(2 * np.pi * (420 * u - 500 * u * u)) * np.exp(-u * 26)
    if kind == "deflate":  # balloon letting its air out
        nz = np.random.default_rng(5).standard_normal(len(t))
        f = 620 - 380 * t / t[-1] + 90 * np.sin(2 * np.pi * 6.5 * t)
        saw = np.tanh(3 * np.sin(2 * np.pi * np.cumsum(f) / SR)) * (0.6 + 0.4 * np.sin(2 * np.pi * 34 * t))
        return (0.2 * saw + 0.05 * nz) * np.minimum(1, (t[-1] - t) * 6) * np.minimum(1, t * 30)
    if kind == "boing":
        f = 260 + 120 * np.sin(2 * np.pi * 9 * t) * np.exp(-t * 3)
        return 0.35 * np.sin(2 * np.pi * np.cumsum(f) / SR) * np.exp(-t * 5)
    if kind == "thud":
        return 0.7 * np.sin(2 * np.pi * (90 * t - 70 * t * t)) * np.exp(-t * 14)
    if kind == "gasp":
        nz = np.random.default_rng(9).standard_normal(len(t))
        return 0.12 * np.convolve(nz, np.ones(6) / 3, mode="same") * np.sin(np.pi * t / t[-1]) ** 2
    if kind == "bark":
        f = 520 - 1100 * t
        ph = 2 * np.pi * np.cumsum(f) / SR
        env = np.sin(np.pi * t / t[-1]) ** 0.5
        return 0.3 * env * np.tanh(2.5 * (np.sin(ph) + 0.6 * np.sin(2 * ph) + 0.4 * np.sin(3 * ph)))
    if kind == "yip":
        f = 950 + 2600 * t
        ph = 2 * np.pi * np.cumsum(f) / SR
        env = np.sin(np.pi * t / t[-1]) ** 0.7
        return 0.35 * env * (np.sin(ph) + 0.4 * np.sin(2 * ph) + 0.15 * np.sin(3 * ph))
    if kind == "whimper":
        f = 1150 - 450 * t / t[-1] + 25 * np.sin(2 * np.pi * 7 * t)
        ph = 2 * np.pi * np.cumsum(f) / SR
        env = np.sin(np.pi * t / t[-1]) ** 1.2
        return 0.18 * env * (np.sin(ph) + 0.3 * np.sin(2 * ph))
    if kind == "chime":
        x = np.zeros_like(t)
        for k, n in enumerate((84, 88, 91, 96)):
            add(x, bell(note_hz(n), 2.0, 0.09), k * 0.12)
        return x
    return np.zeros(1)


fx = np.zeros_like(music)
for e in CFG.get("sfx", []):
    kind, at = e[0], e[1]
    add(fx, sfx(kind, e[2] if len(e) > 2 else 1.0), at)
rain = rain + fx


def write_wav(path, x):
    x = np.clip(x, -1, 1)
    st = np.stack([x, x], 1)
    with wave.open(path, "wb") as w:
        w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR)
        w.writeframes((st * 32767).astype(np.int16).tobytes())


os.makedirs("build", exist_ok=True)
write_wav("build/music_rain.wav", music + rain)

# ---------- narration timeline ----------
if not VOICE:
    sh("ffmpeg", "-y", "-i", "build/music_rain.wav", "-af", "loudnorm=I=-14:TP=-1.5", "-ar", str(SR), "-t", str(TOTAL), "build/mix.wav")
inputs, filt = [], []
for i in range(NL):
    inputs += ["-i", f"audio/l{i}.mp3"]
    ms = int((STARTS[i] + LEAD[i]) * 1000)
    filt.append(f"[{i}]adelay={ms}|{ms},aformat=channel_layouts=stereo[v{i}]")
if VOICE:
  filt.append("".join(f"[v{i}]" for i in range(NL)) + f"amix=inputs={NL}:normalize=0,apad=whole_dur={TOTAL}[voice]")
  sh("ffmpeg", "-y", *inputs, "-filter_complex", ";".join(filt), "-map", "[voice]", "-ar", str(SR), "build/voice.wav")
  # duck music under the voice, then loudness-normalize for Shorts
  sh("ffmpeg", "-y", "-i", "build/voice.wav", "-i", "build/music_rain.wav", "-filter_complex",
   "[1][0]sidechaincompress=threshold=0.03:ratio=6:attack=20:release=300[bg];[0][bg]amix=inputs=2:normalize=0,loudnorm=I=-14:TP=-1.5[a]",
     "-map", "[a]", "-ar", str(SR), "-t", str(TOTAL), "build/mix.wav")


# ---------- captions (ASS, word-by-word pop with yellow current word) ----------
def ts(x):
    h = int(x // 3600); m = int(x % 3600 // 60); s = x % 60
    return f"{h}:{m:02d}:{s:05.2f}"


hdr = """[Script Info]
ScriptType: v4.00+
PlayResX: 1080
PlayResY: 1920
WrapStyle: 2

[V4+ Styles]
Format: Name, Fontname, Fontsize, PrimaryColour, SecondaryColour, OutlineColour, BackColour, Bold, Italic, Underline, StrikeOut, ScaleX, ScaleY, Spacing, Angle, BorderStyle, Outline, Shadow, Alignment, MarginL, MarginR, MarginV, Encoding
Style: Cap,Inter Black,104,&H00FFFFFF,&H00FFFFFF,&H00000000,&H64000000,1,0,0,0,100,100,0,0,1,9,4,5,60,60,0
Style: Hook,Inter Black,78,&H00FFFFFF,&H00FFFFFF,&H003C14E6,&H003C14E6,1,0,0,0,100,100,0,0,3,22,0,8,60,60,170
Style: Card,Inter Black,76,&H00FFFFFF,&H00FFFFFF,&H00000000,&H78000000,1,0,0,0,100,100,0,0,1,8,4,8,70,70,300
Style: End,Inter Black,84,&H0000E1FF,&H00FFFFFF,&H00000000,&H64000000,1,0,0,0,100,100,0,0,1,9,4,8,60,60,240

[Events]
Format: Layer, Start, End, Style, Name, MarginL, MarginR, MarginV, Effect, Text
"""
ev = []
CAP_Y = 1250
for i, wl in enumerate(words):
    base = STARTS[i] + LEAD[i]
    # group into chunks of <= 3 words, breaking on pauses
    chunks, cur = [], []
    for w in wl:
        if cur and (len(cur) == 3 or w[0] - cur[-1][1] > 0.35):
            chunks.append(cur); cur = []
        cur.append(w)
    if cur:
        chunks.append(cur)
    for ci, ch in enumerate(chunks):
        c_end = chunks[ci + 1][0][0] if ci + 1 < len(chunks) else ch[-1][1] + 0.35
        for wi, w in enumerate(ch):
            st = base + w[0]
            en = base + (ch[wi + 1][0] if wi + 1 < len(ch) else c_end)
            txt = []
            for k, w2 in enumerate(ch):
                word = w2[2].upper()
                txt.append("{\\c&H00E1FF&}" + word + "{\\c&HFFFFFF&}" if k == wi else word)
            pop = "{\\fscx115\\fscy115\\t(0,90,\\fscx100\\fscy100)}" if wi == 0 else ""
            ev.append(f"Dialogue: 1,{ts(st)},{ts(en)},Cap,,0,0,0,,{{\\pos(540,{CAP_Y})}}{pop}{' '.join(txt)}")
if CFG.get("cards"):
    for st, en, style, txt in CFG["cards"]:
        pop = "{\\fad(180,180)\\fscx108\\fscy108\\t(0,160,\\fscx100\\fscy100)}"
        ev.append(f"Dialogue: 2,{ts(st)},{ts(en)},{style},,0,0,0,,{pop}{txt}")
else:
    ev.append(f"Dialogue: 2,{ts(0)},{ts(3.2)},Hook,,0,0,0,,{{\\fad(0,250)}}" + CFG["hook_text"])
    ev.append(f"Dialogue: 2,{ts(STARTS[-1] + 0.2)},{ts(TOTAL)},End,,0,0,0,,{{\\fad(200,0)}}" + CFG["end_text"])
open("build/captions.ass", "w").write(hdr + "\n".join(ev) + "\n")

# ---------- video ----------
if os.environ.get('AUDIO_ONLY'):
    raise SystemExit('audio+captions only')
lst = []
for s in range(len(DUR)):
    n = int(round(DUR[s] * FPS))
    for f in range(n):
        lst.append(f"file '{ROOT}/renders/S{s}/{f:05d}.png'\nduration {1/FPS:.6f}")
open("build/frames.txt", "w").write("\n".join(lst) + "\n")
out = os.path.join(ROOT, "final.mp4")
sh("ffmpeg", "-y", "-f", "concat", "-safe", "0", "-i", "build/frames.txt", "-i", "build/mix.wav",
   "-vf", f"fps={FPS},scale=1080:1920:flags=lanczos,unsharp=5:5:0.6,ass=build/captions.ass:fontsdir=/usr/share/fonts/opentype/inter",
   "-c:v", "libx264", "-pix_fmt", "yuv420p", "-preset", "slow", "-crf", "17", "-r", str(FPS),
   "-c:a", "aac", "-b:a", "192k", "-t", f"{TOTAL:.3f}", "-movflags", "+faststart", out)
print("done", out, TOTAL)
