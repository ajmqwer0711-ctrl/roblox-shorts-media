"""Loudness of a finished mix in 0.5 s steps, with the shot and the line that is spoken.  loudness.py stories/<story>"""
import sys, json, wave, numpy as np
S=sys.argv[1]; P=json.load(open(S+"/plan.json")); w=wave.open(S+"/build/mix.wav"); sr=w.getframerate(); x=np.frombuffer(w.readframes(w.getnframes()),np.int16).reshape(-1,w.getnchannels()).mean(1)/32768
st=P["starts"]; h=0.5; out=[]
for i in range(int(len(x)/sr/h)):
    a=x[int(i*h*sr):int((i+1)*h*sr)]; db=20*np.log10(np.sqrt((a**2).mean())+1e-9); t=i*h; shot=max(k for k,s in enumerate(st) if s<=t+.25); ln=[k for k,(l,n) in enumerate(zip(P["line"],P["len"])) if l<=t+.25<l+n]
    out.append((t,round(float(db),1),shot,ln[0] if ln else None))
for i in range(0,len(out),8): print("  ".join(f"{t:5.1f}s {d:6.1f} S{s:<2d}{'L'+str(l) if l is not None else '-':<4s}" for t,d,s,l in out[i:i+8]))
