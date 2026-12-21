# Daily story Short: runbook

Read by the scheduled session that makes each day's Short. The channel owner approves every
publish. Times are Korea time (Asia/Seoul, KST).

## Rules (never break)

1. **Original work only.** Use other channels' videos only to learn the format and what topics work.
   Never copy their story beat-for-beat, their characters, names, art, music, titles or thumbnails.
   Do not use game assets or logos. Characters are built in `lib3d.py` from primitives.
2. **A new story every day.** Read `topics.md` first. Do not repeat a premise, twist or set-up already
   listed. Vary the setting, the characters, the twist and the ending (not always rain, not always
   "forgive them?"). YouTube removes channels for repetitive, mass-produced content: each day must
   be clearly its own story.
3. **No publish without the owner's yes.** Upload as **private**. Show file, title, description,
   tags, privacy and the planned publish time in KST, then wait. Only after the owner replies
   with approval (e.g. "올려", "ok", "go"): if it is before 08:00 KST, schedule `publish_at` for
   08:00 KST today; otherwise make it public now. Talk to the owner in Korean.
4. Not made for kids (`made_for_kids: false`). No personal information anywhere.
5. Commit and push straight to `main`. End commit messages with the attribution lines your
   session gives you. Never put a model name in the repo.

## Steps

1. **Setup**: see README "Setup" (venv in the repo root, `BPY_PYTHON`). `apt-get install -y` the
   fonts if `fc-list | grep -i "Inter"` finds nothing.
2. **Pick a topic.** Optionally check what is working right now (TubeLab free tools:
   `get_channel_videos` for story channels such as `@NoobRobloxStory`; rank by views ÷ channel
   median). Then pick a premise from the idea bank below, or a new one, that is not in `topics.md`.
   Emotional arc in ~30 s: hook (problem in the first 2 s) → escalation → low point → twist →
   payoff → a question that invites comments.
3. **Write the story**: `stories/NNN-slug/` with `lines.json` (6–8 short lines, first person or
   narrator, ≤ 10 words each, hook line first), `config.json`, `meta.json`, `shots.py`, and
   `make_tex.py` if needed. Start from `stories/001-forgotten-birthday` as a template only. Add
   new props/sets/hair to `lib3d.py` when the story needs them (keep old ones working).
   Pick a voice that fits the narrator: `en-US-AnaNeural` (child), `en-US-AndrewNeural`,
   `en-US-AvaNeural`, `en-US-BrianNeural`, `en-US-EmmaNeural`, `en-GB-MaisieNeural` (child).
4. `tts.py` → set `dur` in config.json and `DUR` in shots.py from its output (≥ the length it
   prints for each shot). Total 25–40 s.
5. **Check stills before rendering.** For every shot render 1–2 stills at `--res 270 --samples 4`,
   look at them (Read the png) and fix: faces visible and not blocked, characters not intersecting,
   camera not inside objects, the story beat readable without sound, brightness OK.
6. **Render** `pipeline/render.sh <story>` in the background (~85 min for 30 s). While it runs,
   check a few finished frames.
7. **Compose** `compose.py <story>`. Check: duration, captions in sync, hook box visible, audio
   level (`ffmpeg -af volumedetect`). Extract 6 frames and look at them.
8. **Publish the file**: copy to `videos/YYYY-MM-DD-slug.mp4` (< 100 MB), add a line to
   `topics.md`, commit, push to `main`. URL:
   `https://raw.githubusercontent.com/ajmqwer0711-ctrl/roblox-shorts-media/main/videos/<file>`.
   Check it answers 200 with `curl -sI`.
9. **Upload private** with Windsor `youtube_upload_video` (connector youtube, the WONDERLOOPBOX
   account), using `meta.json`, `privacy_status: private`, `made_for_kids: false`.
10. **Ask the owner** (push notification, then the summary in Korean): video link, title,
    description, tags, "비공개로 올려 뒀어요. 08:00 KST에 공개할까요?". Wait for the answer and
    follow rule 3. If they ask for changes, make them first.

## Title / description / tags

- Title ≤ 70 chars before the hashtags: the hook + the twist tease + one emoji, then `#roblox #shorts`.
  e.g. `They Forgot My Birthday... Then Mom Flipped The Drawing 😢 #roblox #shorts`
- Description: 1–2 lines retelling the hook without the ending, a direct question
  ("Would YOU …? Comment below 👇"), blank line, 4–6 hashtags
  (`#roblox #robloxanimation #robloxstory #sadstory #shorts` + one topic tag).
- Tags: 8–12, broad → specific (roblox, roblox animation, roblox story, roblox sad story, + topic).
- The comment question in the description and end card is the "comment" for the video: the
  YouTube tools here can reply to comments but cannot post or pin a top-level comment.

## Idea bank (cross off by adding to topics.md)

- The new kid nobody sits with at lunch — the bully turns out to be lonely too
- Poor kid's handmade gift laughed at — it saves the day later
- Dad always too busy — the secret reason (second job to buy the gift)
- Lost puppy in the rain — the owner is the kid who has nothing
- Big brother takes the blame for his little sister
- Grandpa forgets everyone — but remembers the kid's song
- Adopted kid finds the "return" paper — it's actually the adoption anniversary card
- Kid saves lunch money for weeks — buys Mom's broken phone a new screen
- Rich kid mocks the noob's old shoes — learns why he wears them
- Babysitter ignored by the kids — the night the power goes out
- Sister breaks his toy on purpose — the note under his pillow
- Last day before moving away — best friend's goodbye surprise
- Teacher thinks he cheated — the notebook proves he studied all night
- Snow day: the kid shovels the old neighbor's path in secret
- Christmas with no presents — the box on the doorstep
