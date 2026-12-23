"""Several free voices for a narrated story, with word timings.  Kokoro (Apache-2.0 model, runs offline: fine for a monetized channel).
Usage: <ttsenv>/bin/python voices.py <story_dir> [line numbers to redo]
script.json = {"cast": {"N": {"voice": "af_heart", "speed": 1.05, "semi": 1.5}, ...},
               "lines": [["N", "Text to say.", "optional caption text", {"gaps": {"3": 0.3}, "speed": 0.9}], ...]}   (gaps: extra silence before word 3)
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


out_p = os.path.join(S, "voices.json"); old = json.load(open(out_p)) if os.path.exists(out_p) else []
res = []
for i, ln in enumerate(J["lines"]):
    who, say = ln[0], ln[1]; cap = ln[2] if len(ln) > 2 and ln[2] else say
    p = os.path.join(S, f"audio/v{i}.wav")
    if only and i not in only and i < len(old) and os.path.exists(p):
        res.append(old[i]); continue
    c = {**J["cast"][who], **(ln[3] if len(ln) > 3 else {})}; k = 2 ** (c.get("semi", 0) / 12)
    x, sr = K.create(say, voice=c["voice"], speed=c.get("speed", 1.0) / (k if c.get("formant", True) else 1), lang="en-us", is_phonemes=c.get("ph", False))
    raw = p + ".raw.wav"; sf.write(raw, x, sr)
    # raising the sample rate moves pitch and vocal-tract size together (smaller or bigger speaker), and speeds up: compensated above
    f = f"asetrate={int(sr * k)},aresample=44100" if c.get("formant", True) else f"rubberband=pitch={k},aresample=44100"
    f += "," + c["fx"] if c.get("fx") else ""
    subprocess.run(["ffmpeg", "-loglevel", "error", "-y", "-i", raw, "-af", f, "-ac", "1", p], check=True); os.remove(raw)
    y, sr = sf.read(p); y = np.nan_to_num(y); y *= 0.14 / (np.sqrt((y[np.abs(y) > 0.02] ** 2).mean()) + 1e-9); y = np.tanh(y / 0.9) * 0.9  # same loudness for every line (ffmpeg loudnorm returned silence after vibrato)
    assert np.sqrt((y ** 2).mean()) > 0.02, f"line {i} is silent"
    a, b = speech(y, sr); y = y[max(0, int((a - 0.02) * sr)): int((b + 0.08) * sr)]; sf.write(p, y, sr)
    dur = len(y) / sr; h = heard(y, sr); words = cap.split(); W = [norm(w) for w in words]
    # start time per caption word: take it from the recogniser where the word matches, spread the rest by length
    sm = difflib.SequenceMatcher(None, W, [w for _, w in h], autojunk=False); st = {0: 0.02}
    for m in sm.get_matching_blocks():
        for q in range(m.size): st[m.a + q] = max(0.0, h[m.b + q][0] - 0.04)
    keys = sorted(st); T = []
    for q in range(len(words)):
        if q in st: T.append(st[q]); continue
        lo = max(z for z in keys if z < q); hi = min((z for z in keys if z > q), default=None); hi_t = st[hi] if hi is not None else dur - 0.05
        seg = W[lo:hi] if hi is not None else W[lo:]; tot = sum(len(z) + 2 for z in seg); T.append(st[lo] + (hi_t - st[lo]) * sum(len(z) + 2 for z in W[lo:q]) / tot)
    for q in range(1, len(T)): T[q] = max(T[q], T[q - 1] + 0.05)
    ok = sum(m.size for m in sm.get_matching_blocks()) / max(1, len(W))
    if c.get("gaps"):  # {"word number": seconds of silence before it}: cut at the quietest point just before the word
        parts, last, T0, f = [], 0, list(T), int(.006 * sr)
        for q, g in sorted((int(a), b) for a, b in c["gaps"].items()):
            lo, hi = int(max(0, T0[q] - .16) * sr), int((T0[q] + .05) * sr); cut = lo + int(np.argmin(np.convolve(np.abs(y[lo:hi]), np.ones(int(.02 * sr)), "same")[f:-f])) + f
            seg = y[last:cut].copy(); seg[-f:] *= np.linspace(1, 0, f); parts += [seg, np.zeros(int(g * sr))]; last = cut
            for z in range(q, len(T)): T[z] += g
        seg = y[last:].copy(); seg[:f] *= np.linspace(0, 1, f); y = np.concatenate(parts + [seg]); sf.write(p, y, sr); dur = len(y) / sr
    res.append({"who": who, "dur": round(dur, 3), "words": [[round(T[q], 3), round(T[q + 1] if q + 1 < len(T) else dur, 3), words[q]] for q in range(len(words))]})
    print(f"{i:3} {who} {dur:5.2f}s understood {ok:4.0%}  {cap}" + ("" if ok > 0.99 else "   HEARD: " + " ".join(w for _, w in h)), flush=True)
json.dump(res, open(out_p, "w"))
print("total speech", round(sum(r["dur"] for r in res), 1), "s, words", sum(len(r["words"]) for r in res))
