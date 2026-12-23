"""Several free voices for a narrated story, with word timings.  Kokoro (Apache-2.0 model, runs offline: fine for a monetized channel).
Usage: <ttsenv>/bin/python voices.py <story_dir> [line numbers to redo]
script.json = {"cast": {"N": {"voice": "af_heart", "speed": 1.05, "semi": 1.5}, ...},
               "lines": [["N", "Text to say.", "optional caption text", {"gaps": {"3": 0.3}, "speed": 0.9}], ...]}   (gaps: extra silence before word 3; "cuts": {"3": 0.99} sets by hand where the speech is cut for it)
Writes audio/v<i>.wav and voices.json: [{who, dur, words: [[start, end, word], ...]}].
Models (GitHub releases of thewh1teagle/kokoro-onnx and k2-fsa/sherpa-onnx) live in $TTS_MODELS (default /home/user/tts-models)."""
import difflib, json, os, re, subprocess, sys
import numpy as np
import soundfile as sf
from kokoro_onnx import Kokoro
import sherpa_onnx

M = os.environ.get("TTS_MODELS", "/home/user/tts-models") + "/"
S = sys.argv[1]
J = json.load(open(os.path.join(S, "script.json")))
only = {int(a) for a in sys.argv[2:]}
os.makedirs(os.path.join(S, "audio"), exist_ok=True)
K = Kokoro(M + "kokoro-v1.0.onnx", M + "voices-v1.0.bin")
A = M + "asr/"
R = sherpa_onnx.OfflineRecognizer.from_transducer(encoder=A + "encoder-epoch-30-avg-1.int8.onnx", decoder=A + "decoder-epoch-30-avg-1.onnx",
                                                  joiner=A + "joiner-epoch-30-avg-1.int8.onnx", tokens=A + "tokens.txt", num_threads=2)
norm = lambda w: re.sub(r"[^a-z0-9]", "", w.lower())


def heard(x, sr):
    """What a speech recogniser hears: [(start, word)]. Checks that viewers can understand it and gives the timing."""
    n = int(len(x) * 16000 / sr); F = np.fft.rfft(x)[: n // 2 + 1]; x = np.fft.irfft(F, n) * n / len(x)  # to 16 kHz
    x = np.concatenate([np.zeros(4800), x, np.zeros(4800)])  # 0.3 s of silence around it: the recogniser misses short lines without it
    st = R.create_stream(); st.accept_waveform(16000, x.astype(np.float32)); R.decode_stream(st)
    out = []
    for tok, t in zip(st.result.tokens, st.result.timestamps):
        if tok.startswith("▁") or tok.startswith(" ") or not out:
            out.append([t, tok.strip("▁ ")])
        else:
            out[-1][1] += tok
    return [(max(0.0, t - 0.3), norm(w)) for t, w in out if norm(w)]


def speech(x, sr, th=0.012):
    e = np.convolve(np.abs(x), np.ones(int(.02 * sr)) / int(.02 * sr), "same"); i = np.where(e > th)[0]
    return (i[0] / sr, i[-1] / sr) if len(i) else (0, len(x) / sr)


def level(y):
    """Same loudness for every line (ffmpeg loudnorm returned silence after vibrato)."""
    y = y * 0.14 / (np.sqrt((y[np.abs(y) > 0.02] ** 2).mean()) + 1e-9); return np.tanh(y / 0.9) * 0.9


def speak(text, c, p):
    """One stretch of speech in the voice of a character, trimmed: (samples, rate)."""
    k = 2 ** (c.get("semi", 0) / 12); x, sr = K.create(text, voice=c["voice"], speed=c.get("speed", 1.0) / (k if c.get("formant", True) else 1), lang="en-us", is_phonemes=c.get("ph", False))
    raw, q = p + ".raw.wav", p + ".part.wav"; sf.write(raw, x, sr)
    # raising the sample rate moves pitch and vocal-tract size together (smaller or bigger speaker), and speeds up: compensated above
    f = f"asetrate={int(sr * k)},aresample=44100" if c.get("formant", True) else f"rubberband=pitch={k},aresample=44100"
    f += "," + c["fx"] if c.get("fx") else ""
    subprocess.run(["ffmpeg", "-loglevel", "error", "-y", "-i", raw, "-af", f, "-ac", "1", q], check=True); os.remove(raw)
    y, sr = sf.read(q); os.remove(q); y = np.nan_to_num(y); assert np.sqrt((y ** 2).mean()) > 0.005, f"silent: {text}"
    y = level(y); a, b = speech(y, sr); y = y[max(0, int((a - 0.02) * sr)): int((b + 0.08) * sr)].copy(); f = int(.006 * sr); y[:f] *= np.linspace(0, 1, f); y[-f:] *= np.linspace(1, 0, f); return y, sr


def times(y, sr, W, words):
    """Start time of every caption word: from the recogniser where the word matches, the rest spread by length.  (times, matched words, heard)"""
    dur = len(y) / sr; h = heard(y, sr); sm = difflib.SequenceMatcher(None, W, [w for _, w in h], autojunk=False); st = {0: 0.02}
    for m in sm.get_matching_blocks():
        for q in range(m.size): st[m.a + q] = max(0.0, h[m.b + q][0] - 0.04)
    st[0] = min(st[0], 0.06); keys = sorted(st); T = []
    for q in range(len(words)):
        if q in st: T.append(st[q]); continue
        lo = max(z for z in keys if z < q); hi = min((z for z in keys if z > q), default=None); hi_t = st[hi] if hi is not None else dur - 0.05
        seg = W[lo:hi] if hi is not None else W[lo:]; tot = sum(len(z) + 2 for z in seg); T.append(st[lo] + (hi_t - st[lo]) * sum(len(z) + 2 for z in W[lo:q]) / tot)
    for q in range(1, len(T)): T[q] = max(T[q], T[q - 1] + 0.05)
    HEARD.extend(w for _, w in h); return T, sum(m.size for m in sm.get_matching_blocks()), h


def join(y, sr, cut, gap):
    """Silence of `gap` seconds at `cut`, with short fades: (samples, index where speech goes on)."""
    f = int(.006 * sr); a, b = y[:cut].copy(), y[cut:].copy(); a[-f:] *= np.linspace(1, 0, f); b[:f] *= np.linspace(0, 1, f); n = int(gap * sr); return np.concatenate([a, np.zeros(n), b]), cut + n


def dist(a, b):
    """Letters to change to get from a to b."""
    d = list(range(len(b) + 1))
    for i, x in enumerate(a, 1):
        p, d[0] = d[0], i
        for j, z in enumerate(b, 1): p, d[j] = d[j], min(d[j] + 1, d[j - 1] + 1, p + (x != z))
    return d[-1]


def miss(h, w):
    """Letters that differ between heard and written words.  The recogniser likes to invent a little word at the start or the end of a short piece: nearly free."""
    f = lambda q: dist("".join(q), "".join(w)); return min(f(h), f(h[1:]) + 0.5 if len(h) > 1 and h[0] not in w else 99, f(h[:-1]) + 0.5 if len(h) > 1 and h[-1] not in w else 99)


HEARD = []
out_p = os.path.join(S, "voices.json"); old = json.load(open(out_p)) if os.path.exists(out_p) else []
res = []
for i, ln in enumerate(J["lines"]):
    who, say = ln[0], ln[1]; cap = ln[2] if len(ln) > 2 and ln[2] else say
    p = os.path.join(S, f"audio/v{i}.wav")
    if only and i not in only and i < len(old) and os.path.exists(p):
        res.append(old[i]); continue
    HEARD.clear()
    c = {**J["cast"][who], **(ln[3] if len(ln) > 3 else {})}; words = cap.split(); W = [norm(w) for w in words]; g = {int(q): v for q, v in c.get("gaps", {}).items()}
    y, sr = speak(say, c, p); T, ok, h = times(y, sr, W, words); ok /= max(1, len(W))
    # Pauses: cut the finished speech between two words.  The quietest point near the guessed time can lie INSIDE a word (015: "poi-son", "one whisk-er"),
    # so every candidate is cut, joined with silence and read by the recogniser; the cut that keeps all words whole wins.
    fixed, prev = {}, 0.05
    for q in sorted(g):
        e = np.convolve(np.abs(y), np.ones(int(.02 * sr)) / int(.02 * sr), "same"); nx = T[q + 1] if q + 1 < len(T) else len(y) / sr; lo, hi = int(max(prev + 0.12, T[q] - .4) * sr), int(min(len(y) / sr - .12, max(T[q] + .6, nx + 0.1)) * sr); st = int(.005 * sr); en = e[lo:hi:st]
        mins = [j for j in range(1, len(en) - 1) if en[j] < en[j - 1] and en[j] <= en[j + 1]] or [int(np.argmin(en))]; best = None
        if str(q) in c.get("cuts", {}):  # set by hand (seconds in the line without pauses): snap to the quietest point within 0.03 s
            t0 = int((c["cuts"][str(q)] + sum(g[v] for v in g if v < q)) * sr); lo = t0 - int(.03 * sr); en = e[lo:t0 + int(.03 * sr):st]; mins = [int(np.argmin(en))]
        for j in sorted(mins, key=lambda j: en[j])[:16]:
            cut = lo + j * st; z, w0 = join(y, sr, cut, g[q]); left, right = [x for _, x in heard(z[:cut], sr)], [x for _, x in heard(z[w0:], sr)]; whole = [x for _, x in heard(z, sr)]
            cost = min(5, miss(whole, W) + 0.5 * miss(left, W[:q]) + 0.5 * miss(right, W[q:])) + 60 * en[j]
            if best is None or cost < best[0]: best = (cost, cut, z, w0, left[-2:], right[:2])
        cost, cut, z, w0, l_, r_ = best; print(f"      pause before '{words[q]}': cut at {cut / sr:.2f} s (loudness there {1000 * np.sqrt((y[cut - int(.01 * sr):cut + int(.01 * sr)] ** 2).mean()):.0f}), cost {cost:.1f}   ...{' '.join(l_)} | {' '.join(r_)}...")
        y = z; fixed[q] = w0 / sr + 0.01; prev = w0 / sr; Tn = times(y, sr, W, words)[0]; qs = sorted(fixed)
        T = [fixed[k] if k in fixed else min(max(t, max([fixed[v] for v in qs if v < k], default=0.0) + 0.05), min([cut / sr if v == q else fixed[v] - g[v] for v in qs if v > k], default=1e9) - 0.05) for k, t in enumerate(Tn)]
        for k in range(1, len(T)): T[k] = max(T[k], T[k - 1] + 0.05)
    sf.write(p, y, sr); dur = len(y) / sr
    res.append({"who": who, "dur": round(dur, 3), "words": [[round(T[q], 3), round(T[q + 1] if q + 1 < len(T) else dur, 3), words[q]] for q in range(len(words))]})
    print(f"{i:3} {who} {dur:5.2f}s understood {ok:4.0%}  {cap}" + ("" if ok > 0.99 else "   HEARD: " + " ".join(HEARD)), flush=True)
json.dump(res, open(out_p, "w"))
print("total speech", round(sum(r["dur"] for r in res), 1), "s, words", sum(len(r["words"]) for r in res))
