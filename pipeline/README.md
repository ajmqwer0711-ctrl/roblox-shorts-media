# Story Shorts pipeline

Original blocky "noob-style" 3D story Shorts (9:16, ~30 s, English), rendered in Blender (Cycles, CPU),
narrated with free Microsoft Edge TTS, with synthesized music and burned-in word-by-word captions.

Everything on screen and in the audio is generated here: no game assets, no logos, no characters,
footage or music from other channels.

## Layout

```
pipeline/
  lib3d.py        scene toolkit: materials, primitives, Char (blocky character with expressions/poses),
                  props (cake, gift, balloon, paper, umbrella), sets (interior, rainy exterior), camera, run()
  tts.py          narration + word timings      python3 tts.py <story_dir>
  render.sh       render every shot              pipeline/render.sh <story_dir> [res=540] [samples=6]
  compose.py      frames + audio + captions      python3 compose.py <story_dir>   -> <story_dir>/final.mp4
  comedy.py       faces, props and effects for fast comedy;  joseon.py  old-Korea sets, hanbok, tiger, cat, lanterns
  mama.py         newest kit, import this one: Gus' tiny mother and her mothers (four sizes, a finger to count with), giant numbers, the messy room, vacuum cleaner, wardrobe, basket,
                  news desk, pyjama neighbours with brooms;
                  before it in the chain: goose (goose, pigeon, alley cat, a knitted sock in all its jobs, lost things, snowman, train station), snack (Gus, his dog Biscuit, chips, donut, fridge, ice-cream truck), rice, seollal, whisker, walt (the puppy's world), dokkaebi,
                  korea_home, joseon, comedy, lib3d (each one re-exports the older ones)
  folk.py         folk instruments and sound effects (synthesised)
  voices.py       free offline voices + word timings;  compose_plan.py  frames + voices + score + captions for narrated stories
  render_plan.sh  render a story that has a plan.json;  stills2.sh  contact sheet of chosen moments (RES=432 COLS=4 for larger pictures);  motion.sh  movement sheet
  ideachk.py      does this idea already exist as a Short?
  DAILY.md        runbook for the daily scheduled session
  topics.md       log of every story made (do not repeat a premise)
  stories/NNN-slug/
    lines.json    narration, one line per shot
    config.json   voice, rate, pitch, dur (seconds per shot), lead (narration offset per shot),
                  hook_text, end_text, mood_switch_shot (sad->happy music), rain_shots
    meta.json     YouTube title, description, tags, category_id, made_for_kids
    shots.py      the shots: build(shot) builds one shot and returns {"up": f(t)} that poses it at time t
    make_tex.py   optional: textures the story needs (drawings, signs, notes)
videos/           finished mp4s, served by raw.githubusercontent.com for upload
```

Generated per story (git-ignored): `audio/ words.json renders/ stills/ build/ tex/ final.mp4`.

## Setup

```bash
python3 -m venv .venv && .venv/bin/pip install bpy==5.3.1 edge-tts numpy pillow
apt-get install -y fonts-nanum fonts-nanum-extra fonts-inter ffmpeg
export BPY_PYTHON=$PWD/.venv/bin/python
```

Voices for narrated stories (free, offline, Apache-2.0 models; used by `voices.py`):

```bash
python3 -m venv /home/user/ttsenv && /home/user/ttsenv/bin/pip install kokoro-onnx soundfile sherpa-onnx numpy
mkdir -p /home/user/tts-models/asr && cd /home/user/tts-models
K=https://github.com/thewh1teagle/kokoro-onnx/releases/download/model-files-v1.0; curl -LO $K/kokoro-v1.0.onnx; curl -LO $K/voices-v1.0.bin
curl -L https://github.com/k2-fsa/sherpa-onnx/releases/download/asr-models/sherpa-onnx-zipformer-gigaspeech-2023-12-12.tar.bz2 | tar xj -C asr --strip-components=1
```

Old way, not for new videos: Edge TTS needs `speech.platform.bing.com` reachable; behind a proxy `tts.py` passes `$HTTPS_PROXY`.

## Making a story

```bash
S=pipeline/stories/002-my-story
$BPY_PYTHON pipeline/tts.py $S                        # prints the length each shot needs
$BPY_PYTHON $S/make_tex.py                            # if the story has textures
STORY_DIR=$S $BPY_PYTHON $S/shots.py -- 2 --still 1.5 --res 270 --samples 4   # check a still
pipeline/render.sh $S                                 # ~6-7 s/frame on 4 cores (~85 min for 30 s)
$BPY_PYTHON pipeline/compose.py $S                    # -> $S/final.mp4 (1080x1920, -14 LUFS)
```

Rendering is resumable: frames that already exist are skipped.

## Look

- Cycles 540x960, 6 samples, adaptive 0.05, OIDN denoise; upscaled to 1080x1920 (lanczos + unsharp).
- View transform Standard, exposure -1.1. Keep lamp energy low; Standard clips bright lights.
- Characters face -Y. `face_to(c, target)` turns one toward a point. Camera with `cam(loc, target, lens, fstop)`.
- Rain is only spawned at y >= `rain_ymin`, so it never fills the lens.
