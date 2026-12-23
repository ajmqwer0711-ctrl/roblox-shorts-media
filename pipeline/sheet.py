"""Contact sheets of a finished narrated video: one frame from the middle of every shot, with captions. sheet.py <story folder> <out prefix>"""
import json, subprocess, sys, os
from concurrent.futures import ThreadPoolExecutor
st, out = sys.argv[1], sys.argv[2]; p = json.load(open(st + "/plan.json")); T = [s + d * 0.55 for s, d in zip(p["starts"], p["dur"])]; tmp = out + "_f"; os.makedirs(tmp, exist_ok=True)
def f(i): subprocess.run(["ffmpeg", "-loglevel", "error", "-y", "-ss", f"{T[i]:.3f}", "-i", st + "/final.mp4", "-frames:v", "1", "-vf", "scale=240:-1", f"{tmp}/{i:03d}.png"])
with ThreadPoolExecutor(3) as ex: list(ex.map(f, range(len(T))))
n = 24
for k in range(0, len(T), n):
    fr = [f"{tmp}/{i:03d}.png" for i in range(k, min(len(T), k + n))]; open(tmp + "/l.txt", "w").write("".join(f"file '{os.path.abspath(q)}'\n" for q in fr)); subprocess.run(["ffmpeg", "-loglevel", "error", "-y", "-f", "concat", "-safe", "0", "-i", tmp + "/l.txt", "-vf", f"tile=8x{(len(fr) + 7) // 8}", "-frames:v", "1", f"{out}{k // n}.jpg"]); print(f"{out}{k // n}.jpg")
