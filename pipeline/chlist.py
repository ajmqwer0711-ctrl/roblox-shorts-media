"""newest Shorts of channels, public tab. ch.py <channel id or @handle> ..."""
import sys,re,json,statistics as st,urllib.request
sys.path.insert(0,'.'); from concurrent.futures import ThreadPoolExecutor
def num(s):
    m=re.search(r'([\d.,]+)\s*(thousand|million|billion)?\s*views',s); return 0 if not m else int(float(m[1].replace(',',''))*{'t':1e3,'m':1e6,'b':1e9}.get((m[2] or ' ')[0],1))
def f(c):
    u="https://www.youtube.com/"+(c if c[0]=='@' else "channel/"+c)+"/shorts?hl=en&gl=US"
    for _ in range(3):
        try: h=urllib.request.urlopen(urllib.request.Request(u,headers={"Accept-Language":"en-US","User-Agent":"Mozilla/5.0"}),timeout=20).read().decode('utf8','ignore'); d=json.loads(re.search(r"var ytInitialData = (\{.*?\});</script>",h,re.S)[1]); break
        except Exception as e: d=None
    o=[]
    def w(x):
        if isinstance(x,dict):
            if "shortsLockupViewModel" in x: s=x["shortsLockupViewModel"]; o.append((s["entityId"][-11:],s.get("accessibilityText","").replace(" - play Short","")))
            else: [w(v) for v in x.values()]
        elif isinstance(x,list): [w(v) for v in x]
    w(d); n=re.search(r'"title":"([^"]*)","description"',h); s=re.search(r'([\d.]+[KM]?) subscribers',h)
    return c,(n or [0,'?'])[1],(s or [0,'?'])[1],[(i,num(t),re.sub(r', [\d.,]+ .*views$','',t)) for i,t in o]
if __name__=="__main__":
    with ThreadPoolExecutor(4) as p:
        for c,n,s,o in p.map(f,sys.argv[1:]):
            v=[x[1] for x in o]; print(f"\n## {n} {c} {s} subs, {len(o)} shorts, median {st.median(v) if v else 0:.0f}"); [print(x[1],x[0],x[2][:95]) for x in o]
