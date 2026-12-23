"""Run the finished sound mix through a speech recogniser and compare with the script."""
import sys, json, re, difflib, wave, numpy as np, sherpa_onnx
A="/home/user/tts-models/asr/"; R=sherpa_onnx.OfflineRecognizer.from_transducer(encoder=A+"encoder-epoch-30-avg-1.int8.onnx",decoder=A+"decoder-epoch-30-avg-1.onnx",joiner=A+"joiner-epoch-30-avg-1.int8.onnx",tokens=A+"tokens.txt",num_threads=1)
S=sys.argv[1]; P=json.load(open(S+"/plan.json")); w=wave.open(S+"/build/mix.wav"); x=np.frombuffer(w.readframes(w.getnframes()),np.int16).reshape(-1,w.getnchannels()).mean(1)/32768; sr=w.getframerate()
n=lambda q: re.sub(r"[^a-z0-9]","",q.lower()); tot=ok=0
for i,at in enumerate(P["line"]):
    y=x[int(max(0,at-.1)*sr):int((at+P["len"][i]+.15)*sr)]; m=int(len(y)*16000/sr); y=(np.fft.irfft(np.fft.rfft(y)[:m//2+1],m)*m/len(y)).astype(np.float32)
    st=R.create_stream(); st.accept_waveform(16000,y); R.decode_stream(st); a=[n(q[2]) for q in P["words"][i]]; b=[n(q) for q in st.result.text.split()]
    g=sum(k.size for k in difflib.SequenceMatcher(None,a,b).get_matching_blocks()); tot+=len(a); ok+=g
    if g<len(a): print(i,f"{g}/{len(a)}","script:"," ".join(a),"| heard:"," ".join(b))
print("understood",ok,"of",tot,"words")
