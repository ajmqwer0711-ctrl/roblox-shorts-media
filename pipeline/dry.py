"""Build one shot of a story and move it through its time without drawing anything (finds code errors fast).  dry.py <story folder> <shot>"""
import os, sys, time, traceback
D, s = os.path.abspath(sys.argv[1]), sys.argv[2]; os.environ["STORY_DIR"] = D; os.chdir(D); sys.path.insert(0, D); sys.argv = ["shots.py", "--", s]; t0 = time.time()
try:
    import shots as S
    r = S.build(int(s)); d = S.D; n = max(6, int(d * 6))
    for i in range(n + 1): r["up"](min(d - 1 / 24, d * i / n))
    print(f"S{s} ok {time.time() - t0:.1f}s objects {len(S.bpy.data.objects)}", flush=True)
except Exception:
    tb = traceback.format_exc().strip().split("\n"); print(f"S{s} FAIL", " | ".join(x.strip() for x in tb if "shots.py" in x or "whisker.py" in x or x is tb[-1])[-500:], flush=True)
