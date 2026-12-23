"""Are the pauses that voices.py puts into a line really between two words?  Splits every line at its silences and lets the recogniser read the pieces.
gapcheck.py stories/<story> [line numbers]"""
import sys, json, re, os, numpy as np, soundfile as sf, sherpa_onnx
A = os.environ.get("TTS_MODELS", "/home/user/tts-models") + "/asr/"
R = sherpa_onnx.OfflineRecognizer.from_transducer(encoder=A + "encoder-epoch-30-avg-1.int8.onnx", decoder=A + "decoder-epoch-30-avg-1.onnx", joiner=A + "joiner-epoch-30-avg-1.int8.onnx", tokens=A + "tokens.txt", num_threads=2)
S = sys.argv[1]; J = json.load(open(S + "/script.json"))["lines"]; only = {int(a) for a in sys.argv[2:]}; n = lambda w: re.sub(r"[^a-z0-9]", "", w.lower())


def hear(y, sr):
    m = int(len(y) * 16000 / sr); y = np.fft.irfft(np.fft.rfft(y)[:m // 2 + 1], m) * m / len(y); y = np.concatenate([np.zeros(4800), y, np.zeros(4800)]).astype(np.float32)
    st = R.create_stream(); st.accept_waveform(16000, y); R.decode_stream(st); return [n(w) for w in st.result.text.split()]


for i, ln in enumerate(J):
    if len(ln) < 4 or not ln[3].get("gaps") or (only and i not in only): continue
    y, sr = sf.read(f"{S}/audio/v{i}.wav"); z = np.abs(y) < 1e-6; cuts, a = [], 0
    while a < len(y):  # runs of exact zeros longer than 0.1 s are our own pauses
        if z[a]:
            b = a
            while b < len(y) and z[b]: b += 1
            if b - a > 0.1 * sr and a > 0 and b < len(y): cuts.append((a, b))
            a = b
        else: a += 1
    W = [n(w) for w in ln[1].split()]; q = sorted(int(k) for k in ln[3]["gaps"]); want = [W[a:b] for a, b in zip([0] + q, q + [len(W)])]
    ed = [0] + [x for c in cuts for x in c] + [len(y)]; got = [hear(y[ed[2 * k]:ed[2 * k + 1]], sr) for k in range(len(ed) // 2)]
    bad = len(got) != len(want) or any(g != w for g, w in zip(got, want))
    print(f"{i:3} {'CHECK' if bad else 'ok   '}", " | ".join(" ".join(w) for w in want), "" if not bad else "   HEARD: " + " | ".join(" ".join(g) for g in got))
