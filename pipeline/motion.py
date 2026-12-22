"""Cheap look at how shots MOVE before the full render: n evenly spaced small frames per shot, one row per shot.
motion.py <story> <shot> <n>  (use motion.sh for a sheet)"""
import importlib.util, os, sys
story, shot, n = os.path.abspath(sys.argv[1]), sys.argv[2], int(sys.argv[3]); os.environ["STORY_DIR"] = story
sys.argv = [story + "/shots.py", "--", shot, "--res", "200", "--samples", "2", "--still", "0"]; sp = importlib.util.spec_from_file_location("shots", story + "/shots.py"); m = importlib.util.module_from_spec(sp); sp.loader.exec_module(m)
S = m.build(m.SHOT); d = m.DUR[m.SHOT]; last = int(round(d * m.FPS)) - 1; os.makedirs(story + "/stills", exist_ok=True)
for k in range(n):
    S["up"](round(k * last / (n - 1)) / m.FPS); m.SC.render.filepath = f"{story}/stills/M{m.SHOT}_{k:02d}.png"; m.bpy.ops.render.render(write_still=True)
