# Daily Shorts: runbook

**Goal (owner, 22 Dec 2026):** every day make 2-3 finished candidate videos, rank them by how well the evidence
says they should do, and let the owner approve. Publish only what the owner approves. The channel must be able
to join the YouTube Partner Program, so every video has to pass the monetization check below.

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
3. **No publish without the owner's yes.** Prepare a draft (or a private upload). Show file, title, description,
   tags, privacy and the planned publish time in KST, then wait. Only after the owner replies
   with approval (e.g. "올려", "ok", "go") publish: scheduled for 08:00 KST today if it is earlier
   than that, otherwise public now. Talk to the owner in Korean.
4. Not made for kids (`made_for_kids: false`). No personal information anywhere.
5. Commit and push straight to `main`. End commit messages with the attribution lines your
   session gives you. Never put a model name in the repo.

## Monetization check (run it on every candidate; one "no" = change the video)

The owner's rules, 22 Dec 2026. The channel is **not** for kids: aim the jokes at teens and adults (relatable
family, pets, waiting, work), and keep `made_for_kids: false`.

1. **Not mass-produced.** Would a reviewer who watches the last 5 videos in a row see five different videos? Story,
   setting, staging, on-screen text system, colours and music mood must differ, not just the character or
   the colour. Never ship two candidates built on the same frame on one day. YouTube names "templated storylines"
   and characters put in the same situation again and again with the same outcome as not monetizable
   (support.google.com/youtube/answer/1311392).
2. **Nothing of anyone else's.** No other animation, TikTok clip, TV or film voice, meme sound or fan art, not even
   as background. No story copied beat for beat. Learn only the pace and the kind of topic.
3. **Own music and sound only.** Everything is synthesised in `compose.py` or `folk.py`. No YouTube Audio Library song in Shorts
   (part of the ad share goes to music costs), no trending sounds.
4. **Nothing harsh.** No blood, torture, weapons, real injury, sexual or suggestive scenes, abuse, kidnapping,
   self-harm, drugs or alcohol, swearing. No jokes about someone's weight or looks (say "hungry", not
   "skinny" or "fat"). Slapstick only, and everyone is fine afterwards.
5. **Roblox:** no logo, no game assets, no other game's characters.
6. **Honest packaging.** Title and description match what happens in the video.

Thresholds (YouTube Help, read 22 Dec 2026): ad revenue needs 1,000 subscribers + 10M qualified Shorts views in 90
days; **from 1 Feb 2027 new applicants need 20M**. Fan funding: 500 subscribers + 3M Shorts views in 90 days.

## Daily candidates and ranking

0. **January mix, decided by the owner on 31 Dec 2026: of every 10 uploads 6 heart stories, 3 short gags, 1 mukbang (food).** Count by publish date from 1 January (tally at the end of `topics.md`)
   and take the next candidate from the kind that is furthest behind. It says what to make, not when: every upload still needs the owner's yes.
1. Make 2-3 candidates in **different formats** (rotation below), or 1 new one plus unused finished stock.
2. Score each 0-5 on: situation everyone knows · something changes in the first second · new event every 2 s ·
   reversal at the end · something to argue about in the comments · our own channel's results for that format.
   Say it is an estimate: nobody can promise that a video goes viral.
3. Send the owner all files with the ranking, title, description, tags, pinned-comment text, privacy and KST time,
   recommend one, and ask. Unapproved candidates stay in stock; list them in `topics.md`.
4. Suggested slot 08:00 KST. Two on a day, about 6 h apart, have worked (28 and 30 Dec): see "Channel analysis, 31 Dec 2026". Never more than three.
5. After 2-3 days compare the ranking with the real numbers and note here what was wrong.

On-screen systems used so far, so the next one can be different: LIES counter (004), premise line + name labels
+ comic sunburst (005), cross-cut chase + live distance counter (006), locked camera time-lapse + waiting
clock (007). White speech bubbles with what Dad says (008); solid 3D words and batteries inside the scene,
no overlay text (009). Music moods used: funny (004, 005, 008), chase (006), lounge (007), party (009).

## Tools for fast comedy

`comedy.py` (faces, dishes, sunburst, dust, tracked labels, `kick`, `drop`), `stills.sh <story> "<shot> <t>" ...` (contact
sheet), `render_many.sh <story> ...` (2 shots in parallel, resumable, about 1.5-2.5 s a frame: a 20 s video is ~15 min),
`shots.py -- <shot> --labels` before `compose.py` when the shots define labels.

## What the biggest Roblox story videos do (research, Dec 2026)

Measured as views ÷ the channel's median (TubeLab free tools + public search listings):

| Video | Views | Multiple / note |
|---|---|---|
| "The Rise of Purple" (sad origin story of a game monster) | 40.7M | wordless, music + creature sounds |
| "THE BACON HAIR Sad Story Part 3" | 45M | 12.9x, part 3 of a series |
| "ROBLOX BULLY STORY - Alone" | 25.7M | music video, 52K comments |
| "She Saved the Village… But Someone Else Took the Credit 💔" (made with code) | 376K in 6 days | 8.6x, 54 s, Part 2 teased |
| "DEER SAVED little NOOB's life?! 😱" | 103K | 69 s, recurring cast (noob + deer) |

What they share, and what to do:
1. **No narrator** in this group (the 23 Dec study found narrated hits that are just as big). Music, sound effects, small creature sounds and short text cards carry the story,
   so it works in every language. Default to `"voice": null` + `cards` in config.json.
2. **A cute, harmless character is mistreated → kindness → a tiny payoff moment** (Purple's
   "thank you" is the most-liked comment). Build anger first, then relief.
3. **Recurring cast.** Keep faces people recognise, but do not run only one or two series (owner's
   request, 22 Dec): see "Format rotation" below.
4. **Length:** family comedy 14–26 s; emotional stories 45–55 s only when every shot earns its place.
5. Titles: hook + "..." or "?!" + emoji (😱 💔 🥺). Description asks a "would YOU…?" question.
6. What fails: generic "poor noob became a millionaire" AI shorts get 1–30 views. Be specific,
   emotional and visual; never a template with new names.
7. Do not use other games' characters, names in thumbnails, or copyrighted songs. Our own cast and
   synthesized music only.


## What our own channel data says (22 Dec 2026, first 9 Shorts, 7,360 views)

- **The first second is the biggest leak.** Only 35% of views became engaged views (2,574 of 7,360).
  Best: 40% ("MOM CAUGHT ME...") and 38% ("EVERY JUMP..."). Something must visibly change within
  0.5 s; no slow openings, no dark first frame.
- **Short + loop wins.** 11-16 s Shorts were watched 111-152% on average. "EVERY JUMP MAKES ME POORER"
  (11 s) got 3,814 views, more than half of all views: one rule, escalating every few seconds, bright daylight.
- **Long ones leak in the middle.** The 31 s one: 56% watched; 38% gone by 11 s, half gone by 16 s, a cliff
  at 17.5 s (repeated staging, no new event). In anything over 20 s, bring a new event every 3-4 s.
- **Dead endings.** Both curves drop sharply in the last second. End on the twist and cut straight back
  to the start; no long "follow" card.
- Existing series: Leo & Max (emotional) and "EVERY ..." with Milo (one absurd rule, running counter).

## What works across Roblox Shorts now (22 Dec 2026: 574 channels, 22.5K Shorts read from public listings)

**One strong format is wordless family comedy** (but see the 23 Dec study below: it is weak on small channels). These channels do not have one lucky hit; almost every
Short passes 1M: YourNoobDude (median 8.6M, 48 of 48 over 1M), Zeeflay (6.7M, 43/48), HawksRBX (3.4M, 45/48).
A small channel can break out with it too: rod9_tv (median 25K) got 23.8M in 6 days with a 16 s
"When mom saved me". The title word is not the trick: across 311 Roblox channels "When..." titles beat
their own channel no more often than others (5x hits: 11.6% vs 13.2% overall; "saved" 21.8%, n=87).

**Shot-by-shot (24 s pet Short, 46.8M; 26 s fake-grade Short, 30.1M) versus ours:**

| | Hits | Ours (001–004) |
|---|---|---|
| Average shot length | 1.2 s and 2.1 s | 4.6–6.4 s |
| Shots in ~25 s | 20 and 12 | 5 |
| Longest time with nothing new | under 2 s | up to 8.5 s |

Rules from this, for every new video:
1. **Average shot 1.2–2.0 s, none over 3 s.** 20 s = 11–15 shots. Reuse sets and characters with new camera angles.
2. **First frame already shows the problem.** Text must explain it at once, but vary the text system (never "When ..." every day).
3. **One situation everyone knows** (parents, grandparents, siblings, school, pets, food), then each family
   member reacts more absurdly than the last. Each cut = new face, new action or new object.
4. **Big, extreme face close-ups** at every reaction, not only the neutral/shock set.
5. **Reversal in the last 3 s** (the strict one is guilty too, the victim changes), cut on the reaction. No end card.
6. **Leave one thing to argue about.** Top comments correct logic ("the tree would break", "shotguns don't fire
   that"), tag family ("videos mom sends you after an argument") or answer a pinned question.
7. Do not copy: several hits get "you copied ..." comments, and YouTube says it favours original content on Shorts.
   No anime faces, game characters, brands or known songs.

**Format rotation** (never the same format two days running): family comedy (at most half until the scoreboard supports it) · "saved me"
mini-drama 15–20 s · choices/levels ("which one are you?") · "EVERY ..." rule comedy · Leo & Max story.

**How YouTube ranks Shorts (YouTube Help, answer 11914225):** choose to watch vs ignore/"not interested", then
whether viewers stay (average view duration and percentage), likes and survey answers, matched to each viewer.
Views count from the first frame, so judge by engaged views and average percentage viewed.
Other channels' retention curves are private: drop-off points in their videos are always our inference.

## Study session, 22 Dec 2026 evening (what is rising now, and why)

Method: the same 576 public channel listings read twice, about 7.4 h apart (22.5K Shorts), plus preview frames of 32
Shorts and the top comments of 5. "Hit" = 10x the channel's own median, on 217 small Roblox-type channels (median
500-60K views, 8,156 Shorts; 6.8% are hits). These are correlations, not proof, and public counts are rounded.

1. **Hide one small thing for people to find.** HawksRBX "Spend christmas while you can" (24 s, 3.4M in 2 days): in the last
   shot the snowman's arm moves. About a third of the ~100 top comments only say "the arm moved?!", and one
   says they rewatched for it. Put one quiet detail in every video (in the last shot, or in plain sight from the first).
2. **Pinned question about the viewer's own life**, not about the plot: "What's your grandpa's first love story..?" (2.2K likes,
   219 replies), "Have you spent Christmas with family yet?" (217 likes, 52 replies). People answer with their own stories.
3. **Leave a gap in the logic.** "When mom saved me" (16 s, 23.8M): the comments argue ("the tree would break", "what about the
   second wave?"). Danger + a parent's fast, odd solution + saved.
4. **Titles that say what someone else did** (He / She / Noob / Bacon ...) hit 10.1% (118 channels), "I / My ..." 4.6% (128
   channels); the gap holds when channels are resampled (95% range 2.5 to 8.8 points). Weaker than average: "POV" 3.8%, giant/tiny/bigger 3.0%,
   titles over 60 characters 4.7%. Our own best title is first person, so test this, do not treat it as law.
5. **"In this town / everyone can see ..." is crowded:** 500 Shorts on 49 channels, 5.8% hits, which is average. It works when the number
   above the head is embarrassing and visible in frame 1 ("Everyone Can See Your POOP Meter" 6.6M). Use rarely, with a fresh idea.
6. **Christmas/snow words do not lift a video by themselves** (5.9%).
7. Short is fine: these hits run 7, 13, 16, 20 and 24 s.
8. **Do not use:** the biggest multiples (95M ice cream truck, watermelon, pool, grapes) put a real viral clip next to a Roblox
   copy of it. That is someone else's footage, so it fails our monetization check.

Fresh premises from this (own ideas, not in topics.md yet):
- **Dad's plate** (quiet, 20 s): "He Said He Wasn't Hungry". Dad keeps giving his food away; his plate is empty in the background of
  every shot from frame 1. The child notices only at the end. Hidden detail = the plate. Question: "What did your parents
  pretend not to want?"
- **Social battery** (comedy, 20 s): at a family party everyone has a battery above the head; the teen drains, Grandma charges by talking, the
  dog is the only charger. Hidden detail: one relative has been at 0% since the first shot.
- **The runaway sled** (rescue, 16 s): "She Always Annoyed Him... Until The Sled Didn't Stop". A sister uses something silly set up in shot 1.

## Study session, 23 Dec 2026 (narrated story Shorts; the owner sent one and asked for more study)

Sources: the Short the owner sent (178 s, 3.56M views in 2.3 days, about 6x that channel's median), 18 fast-growing channels, 21 hits
opened one by one, 40 Shorts searches, 521 channel listings. Correlations, not proof. **This corrects the older rules above:** "no
narrator", "14-26 s" and "family comedy first" describe one kind of hit, not the only one.

1. **What is growing now is the narrated 2-3 minute story.** Every one of the 12 current big hits checked (2M-23.6M views) is 128-178 s with a
   first-person narrator. The 9 hits from small channels (300 to 50K subscribers) run 82-180 s.
2. **Family topics are below average** in both samples: 0.5% of family Shorts on small channels passed 50K views (all topics: 2.6%), 1.8%
   against 5.6% in the other sample. Fantasy/power titles look better (4.5%), but only in the sample found by fantasy searches.
3. **Same idea, very different results.** Twelve channels made "we live on a giant clock". Ten of them landed at 0.2-2.6x their own usual
   views (1K for tiny channels, 2.27M for one with 206K subscribers). One got 13.5x (33.7K subscribers, 493K views), and its story is the most
   complete: an unfair rule, a promise to a loved one, twelve counted beats with a new discovery on each, an early clue explained at the
   end, a villain who changes. **The idea alone does not do it; the story does.**
4. **How the best ones are written:** (a) sentence one is an impossible picture plus a rule, and today's problem comes within ~8 s; (b) very short
   present-tense sentences from a kid; (c) funny, logical details about life in that world; (d) clues planted openly and explained late;
   (e) one loved person and a phrase that returns; (f) a countdown or repeated test; (g) a false win, then a twist in the last 15-20 s;
   (h) the last line opens something or lands the feeling, never "subscribe". Captions: 1-3 bold words, the spoken word in colour.
5. **The comments argue with the logic** ("just swim around it", 3.3K likes), quote the repeated phrase and answer a question about themselves.
6. **"In this town / world ..." is flooded.** For each idea tried on 23 Dec (giant clock, hook from the sky, lost and found, pop-up book, avatar
   waiting for its player) there were 5-20 near-copies, most of them days old and most around 1K views. So: **run
   `ideachk.py` on every idea before building it**, and drop it when the picture or the twist is already there.
7. **No guarantee for a small channel:** 8% of story channels with 5-20 videos have one Short over 100K views; the typical one gets 1-2K.
8. **Gap found:** old Korean tales told in this style. The English versions found are slideshows with under 100 views and one with 1.1K, so supply is low;
   whether people want them is untested. They are public domain, tested by centuries of telling, and the owner is Korean. First test: story 010.
9. **Sequels: only after a hit.** 256 pairs of Part 1 and Part 2 from 165 channels: Part 2 gets 0.76x the views of its Part 1 (median) and beats
   it in 32% of the pairs. After a Part 1 with at least twice the channel's usual views, Part 2 still lands at about 2x the usual; after an
   ordinary Part 1 it lands at 0.84x, so a new story is the better bet. Other uploads between the two made no clear difference, so a
   Part 2 may wait a few days. (Our puppy Part 1 was at about 9x our median: Part 2 is justified. Make Part 3 only if Part 2 does well too.)

### How a small channel gets its first views (read 23 Dec 06:45 KST; public listings and publish times)

**1. 1,000-1,700 views is the standard first test, not a success.** 8,880 Shorts of 436 Roblox-type channels under 2,000 subscribers (the two newest of
each left out): 16% stopped at 60 views or fewer (never tested), 38% ended between 1,000 and 1,700. Only 26% passed 2K, 15% passed 5K, 10% passed 10K,
0.5% passed 50K (channels that already grew past 2,000 subscribers are not in this count). So our birthday (1.3K) and every-lie (1.0K) were tested and did not spread; the puppy (2.1K) spread a little.

**2. The first upload of the day gets the test. Later ones often get none, and they do not recover.**
Roblox Story Vault (477 subscribers, stories of 90-170 s, 3 to 5 uploads a day on a fixed clock):

| Day (UTC) | First upload of the day | All later uploads of that day |
|---|---|---|
| 17 Dec | 8.9K | 28, 57, 72, 74 |
| 18 Dec | 59.7K | 183, 55, 44, 37, 36 |
| 19 Dec | 1.2K | 33, 27 |
| 20 Dec | 28.6K | 28, 51 |
| 21 Dec | 16.7K | 34, 31 |
| 22 Dec | 1.7K after 15 h | |

Six out of six against none out of fifteen. Other channels get a few more tests a day, then the same stop:
- @roboloxtales (first public video 17 Dec, 258 subscribers): first three uploads of 17 Dec 29.8K / 5.6K / 1.5K, the next twelve that day 12-49, still so five
  days later. One upload on 18 Dec: 21.5K. Four on 19 Dec: 10.8K / 10.5K / 25.4K / 1.2K. One on 20 Dec: 17.0K. Two on 22 Dec: 9.1K and 4.3K within hours.
- @BloxTales.officially (48 Shorts of 20-29 s in two days, one every 15 minutes): ten in a row got 700-3,500, the other 38 got 0-15.
- PenzyBlox (37 subscribers): nine uploads on 15 Dec, the first four 1.2K / 1.2K / 0.6K / 1.4K, the next five 6 / 6 / 18 / 3 / 7, still so a week later.
  Two uploads on 16 Dec: 1.1K / 1.1K. One on 17 Dec: 0.8K.
- Ours on 22 Dec: 1.3K / 2.1K / 1.0K, then 7 and 0.

(24 Dec: a wider check of 60 channels finds that TWO a day is normally fine, see the 24 Dec study, part 10. The stop after a few uploads is real but starts later on most channels.)
**So: one upload a day, never two strong ones on one day, always at least 12 h after the last one.** It is a pattern on five channels, not a rule YouTube has
published; how many uploads a day get the test differs (1, 3, 3, 4, 10; ours 3 so far). If a video of ours stays under about 60 views for two days because it was a late upload, offer the owner to set it private and
publish it again as the only upload of a day.

**3. Narrated 70-110 s stories work on tiny channels.** @roboloxtales uses our method (3D block people, free models, a synthetic narrator). Its tested stories:
"nobody may look at the moon" 29.8K, "he had no shadow" 25.4K, "every lie makes you smaller, why is Mom shrinking?" 21.5K, the old folktale of Baba Yaga in an
own version 17.0K. A mom, a sibling or an old tale is no handicap; what was weak is the short wordless family joke.
What the good ones share: the strange rule is said in the first 3.5 s; one funny logical detail ("Grandpa forgot his knock. He's lived in the garden since
March"); a sibling pair; a skill or sound shown early as a joke that later solves everything; a countdown; the monster turns out to have a reason; the
last line repeats the rule or turns to the viewer ("count the plates in your house"). Its weakest tested one (1.2K) was third person, 176 s, about one real
university: an inside joke, nobody to love. (Its numbered episodes got under 50, but they were late uploads too, so that says nothing about episodes.)

**Two stories from the 477-subscriber channel, line by line (what to learn, never to copy):**
- *59.7K, 62 comments, 123 s ("every roast about me becomes real").* An insult lands at 3 s, its literal result at 5 s, the hero's calm comeback at 11 s; the
  rule itself is only said at 19 s, after it has been SHOWN once. Then six rounds of the same shape (insult, it comes true, the harm lands on the bully, comeback),
  each in a new place with a new actor (guard, flies, lion, dad), one round that breaks the pattern ("compliments don't count"), and an ending where the bully
  reads his own line wrong. The last sentence asks for something anyone can write in ten seconds; nearly all 62 comments are such lines. **Take: a rule that
  makes rounds, one round that breaks it, a villain undone by his own weapon, a last line that is a game the viewer can play.**
- *16.7K, 109 s ("robot dad").* Rule and joke in 6.7 s ("the dad who came home was a robot, and honestly, he's way better"). Small exact details instead of
  adjectives (dinosaur pancakes, "same ugly sweater", homework in 0.4 seconds). A counting number seen every day (12, 11, 10) keeps one question open for
  40 s. The worst sentence of the story is said by the hero ("Can the robot stay instead?"). The twist re-reads everything before it (the robot learned it all
  from the real dad). Last picture: a burnt pancake. **Take: a family story does travel when it has a strange premise, a countdown and a twist that changes what
  we already saw.** Our story 011 (fan, counting nights, "one enemy") has the same bones; the wordless Dad video has none of them.

**Same channel, same slot, same narrator, all first upload of the day: only the story differs** (Roblox Story Vault, six days, so an observation, not proof):

| Views | Length | Who tells it | What stands in the first 10 s | When "I" appears |
|---|---|---|---|---|
| 59.7K | 123 s | I, the insulted one | an insult, then it comes true (3-6 s) | 1 s |
| 28.6K | 119 s | I, the forgotten best friend | "he completely forgot I existed" | 7 s |
| 16.7K | 109 s | I, the kid of a busy dad | "the dad who came home was a robot, and he's way better" | 0 s |
| 8.9K | 152 s | I, the hunted one | "everyone is hunting me. They think I'm the monster" | 1 s |
| 1.7K (15 h old) | 111 s | I, a rich boy | a tour of a world: two sides, wings, cars, a gate, guards | 17 s |
| 1.2K | 26 s | nobody ("a guy named Max") | a tour of a world: levels, chores, the mayor | never |

**Take: open with something being done TO someone we can be, by someone they love or fear. Explaining the world first loses.** The rule of the world belongs
after the first event, in one sentence. The 28.6K story also shows a clean plant: a matching key ring at 0:20, ignored, recognised at 1:40. A 26-second
version of a story with a twist got only the test exposure, so short is not a shortcut either.

**Read 23 Dec 11:00 KST: two channels that work the way we do (scripts and public view counts; what to learn, never to copy)**

*@roboloxtales, 22 Dec: four uploads in one day, all four tested* (306 subscribers now, 258 five hours before): "Never Answer Your Own Voice" 20.3K after 12.6 h (112 s),
"Don't Blink When The Snowmen Turn Around" 9.0K after 10 h (68 s), "Every Word He Says Falls Out Of His Mouth" 4.4K after 5 h (69 s), "Never Count The Stars"
1.0K after 2.5 h (97 s). So the number of uploads a day that get shown differs from channel to channel; ours is still being measured. What the four share:
- The rule has a number in it and one small person who cannot keep it (60 seconds to lock the windows; a brother who cannot go 3 seconds without blinking; 99).
- The one silly thing the hero does at the start is the thing that wins (the embarrassing knock, the stutter word, shouting wrong numbers).
- The last line takes the happy ending back in at most eight words ("Then my phone rang. It was mom." / "And then it blinked." / "One hundred.").

*@goedamrox (Korean narrator, English titles added; first video 10 Nov, 76 Shorts of 160-180 s, 30.5K subscribers).* Of the nine I looked up, Korean folklore leads:
the tiger that copies Mom's voice 231K, wrestling a goblin 160K, the ghost that tries on shoes 130K, the ghost without a face 66K. World-rule stories: tear gems 44K, dog on
the last bus 34K, Mom's text message 20K, snowman 17K, group photo 5K (two days old). Two things follow:
- **Korean folklore is wanted, and in English that shelf is still nearly empty.** But "nobody has it in block style" is no longer true: check this channel
  before writing a folktale, and keep our own story (ours: a goblin who pays back three dollars every night because he is lonely; theirs: a wrestling match).
- Every script has the same frame (village rule, three comic victims, the hero's flaw, "subscribe quick", the flaw becomes the weapon, "didn't hit like?"). The first ones
  got 130-231K, the ones of the last week 5-34K. It may be the subject, the season or the sameness; for us it is one more reason to change the frame each time.

**A 23.6M story, shot by shot** (oLwFSXEk3wM, 3 Dec, 151 s, 430K likes; two towns hang from a giant hand, two friends must play rock-paper-scissors against each
other; watched scene by scene 23 Dec 09:20 KST). What to learn, never to copy:
- *Cut speed:* 61 shots, 2.0 s per shot in the first 10 s, about 2.5 s after. **Ours are already faster (010: 1.6 s, 011: 1.45 s), so cutting faster is not the lever.**
- *One sentence, one picture, exactly what the words say:* "scissors are against the law here" is a sign with crossed-out scissors, "our ball is square" is a square
  ball. No sentence plays over a picture that shows something else.
- *The consequence is shown at 9 s,* right after the rule: a finger bends, a whole town falls. The personal problem comes at 13 s ("today I have to play my best friend").
- *The twist is made of facts everybody heard in the first 27 s, dressed up as scenery:* "it's always open", "it shakes three times to start the game", "scissors are
  against the law". At 2:15 they mean: the hand itself was playing, it always shows paper, and the one move that could beat it was forbidden. No new
  information at the end, so the viewer feels they could have solved it, and argues about it in the comments.
- *Everybody who pushes has a good reason* (300 people or 9; a grandpa who wants him to get old). The question is not "who wins" but "will she keep her promise".
- *The false win is short:* cheering and a hug for about 8 s, then two tiny sentences ("then the pinky bends. The thumb bends too.") and the music stops.
- *The last sentence was already said once* by the villain at 1:19 and means something else now.
- Weak spots named by the analysis: world jokes at 0:26-0:32 and a slow talk at 1:21-1:29.

**The Short the owner sent, shot by shot** (pq6JA01rKvM, 178 s, 3.56M views in 2.3 days; four guardians bless babies, one boy ends up "with no colour"; watched
scene by scene 23 Dec 09:25 KST):
- *Cut speed:* 109 shots, 1.25 s per shot in the first 10 s, 1.65 s after. Same speed as ours.
- *We know what he does not.* At 0:27 we SEE all four guardians give him everything. From 0:51 the whole town says nobody wanted him. He learns the truth at 2:02.
  That gap of 90 s is what holds the viewer: not "what is the secret" but "when will he find out".
- *Danger arrives at 0:12,* before anyone's daily life is explained.
- *One object carries the feeling:* the parents light a candle at the gate every night (0:54); at 2:46 the candle falls out of the mother's hand. Nobody explains it.
- *The enemy wants the same as the hero* (a home) and is won by one sentence that we already know is true ("your parents light a candle for you every night"),
  not by the sword.
- *Other voices* say one short line about every 8-10 s, so the narrator never runs on alone.
- *The last sentence is a question about the viewer's own character* ("which guardian would choose you?"): anyone can answer it in one word.
- Weak spots named by the analysis: 0:57-1:04 (chores after the big scene) and ten seconds of the same sword moves at 2:11.

**Check for our scripts:** (a) which two or three harmless facts from the first 25 s make the twist? (b) which earlier sentence is the last line? (c) does every line
have its own literal picture? (d) what does the viewer know that the hero does not, and for how long? (e) which one object carries the feeling to the end?

**4. A signature.** One sound (a knock) returns in all of their stories. Ours: the orange cat who used to be a tiger (story 010) sits somewhere in every
later video, for viewers to find.

Format to test (story 010): 90-120 s, first person, free narration, 40+ shots, planted clues, own version of an old tale.

**Say "folktale" or "legend", never "bedtime story" or "for kids"** in title, description and comments: the channel is not made for kids, and
wording like that can get a video classified as children's content (no comments, fewer ads).

Public-domain Korean tales still free to retell (check each with `ideachk.py`, find our own angle and ending, never retell one straight):
the tiger and the dried persimmon (the tiger thinks "persimmon" is a monster scarier than him) · the green frog who always did the opposite ·
the magpie bridge (two people who may meet one day a year) · the rabbit who said he left his liver at home · the gold axe and the silver axe ·
the dokkaebi goblin's club · Heungbu and Nolbu (the swallow's gourd seeds) · Shim Cheong (the daughter and her blind father).

## Study session, 24 Dec 2026 (no production that day, at the owner's request)

Sources: 68 Shorts searches (this week, this month), the public Shorts lists of 253 Roblox-type channels, 181 single videos (age, likes) and 60 transcripts read whole.
Public listings only. The channels were found through videos that already did something, so the shares below flatter reality. Correlations, not proof.

**1. Views of small channels come in two steps, with little in between.** 2,103 Shorts of 181 channels under 1,000 subscribers (two newest left out): 45% stopped at
1,000-2,000 (the first test, known since 23 Dec). A second heap sits at **20,000-36,000** (8%). Only 0.7% went higher. So "28K" and "31K" are not two different
successes, they are the same step. Ours so far: birthday 1.3K, every-lie 1.0K, puppy 2.3K = step one passed three times, step two never.

| Subscribers | under 1K | step one (1-2.3K) | 20K or more |
|---|---|---|---|
| under 50 (ours: about 40) | 27% | 59% | 1% |
| 50-150 | 18% | 59% | 3% |
| 150-400 | 17% | 45% | 9% |
| 400-1,000 | 18% | 35% | 20% |

(Hits also bring the subscribers, so the table does not say that subscribers bring hits.) Of 136 channels whose whole list was readable, 62 had a video over 20K; the first one came at
upload **no. 6** (median; middle half: 3 to 10), 74 had none yet. **Many different good tries, one a day, is the plan; one video proves nothing.**

**2. What does NOT separate step one from step two** (32 channels that have both, same maker, same look, same voice):
- *Age:* 10 days against 7. *Title style:* "in this town", numbers, emoji, "never", sad or scary words: nearly the same share in both (family words 16% against 27% here; no reliable difference in the larger check, part 7).
- *Like rate:* 1.6% at step one, 1.2% at step two; higher at step two in only 9 of 31 channels. **Likes are not the lever**, so do not judge a video by them (our puppy had 4.4% and stopped at 2.3K).
- *Length:* the passing video was the shorter one in 10 of 16 pairs: a coin toss. Passing videos ran 22 to 122 s. Big hits run 128-178 s (see 23 Dec). A 30-45 s story is therefore not better, only
  **three times cheaper to make**, which means more tries.
- What is left is what happens inside the video (who swipes away, who stays), and nobody outside the channel can see those numbers.

**3. What I saw in the scripts** (my own reading of 11 of those pairs plus two whole channels, knowing the views, so a hypothesis to test).
**TESTED THE SAME DAY AND NOT CONFIRMED, see part 7. Read this list as craft ideas, not as what makes a video pass:**
- *Passed:* the first sentence is already the story: one loved person and one impossible fact about THEM ("My mum is 9 feet tall, and it's my fault", "My dad has been holding up our house for nine years",
  "If mom gets your name right the first time, that's not mom", "I saw my sister with a gun"). One question, kept to the end.
- *Stopped:* a tour of a world with the hero arriving at 10-15 s ("everyone gets a superpower at 10. My sister got... The mailman... Grandma..."), a biography, a first line that tells the ending
  ("he died saving my life"), a list of jokes without a goal, a Part 2.
- *The best rule is a true thing everybody knows about their own family, taken literally:* moms go through every name in the house before yours; moms say "I already ate"; mom knows everyone in every town; dad thinks he does
  everything. The viewer thinks "that is MY mom" in second three. Our fan story has this; keep looking there. (Find our own true things, never theirs.)
- *A detail that is funny because it is logical:* the parking lady gives the hovering rocket a ticket every morning, and gives the school one in the last line.
- *A thing seen from the start means something else at the end:* he was not waving hello, he was waving them away.
- *Several short ones stop in the middle of the last sentence so that it runs into the first one* ("But if anyone asks," / "All because"). Seen at both steps, so no proof; free to try once. Ours loop by picture already.
- *Last lines of five to eight words that turn once more:* "She still feeds the hat." "I put down my spoon." "And I grew an inch."

**4. Why "In this town" works for them and not for us.** Commenters say they recognise the genre by its music and its first words ("'In this town' immediately locks in", "whenever I hear the same background sound I go and see what happens").
That music is a commercial song, so it is out for us (monetization rules). What we can copy is having a sign at all: **the same own two-second sound and the orange cat in every video.** The people who comment write about
themselves (their own name three times, their cat's name, a town of their own), so the pinned question should be answerable with one's own name, pet or mom.

**5. "In this town / world" is still flooded:** this week alone two lunch ladies who serve what you deserve, two reflections five seconds off, three "mom hears everything", four towns sharing one thing. Run `ideachk.py` first, as before.

**6. What changes in our work**
1. (Craft choice, not proven, see part 7.) Before building: the hero, the loved person and the impossible fact all inside the first sentence or two (under 4 s); no list of examples before the problem starts.
2. Mix lengths: every second or third story 30-45 s, one idea, one twist. It costs a third of the rendering.
3. One frame for all stories is a risk (see goedamrox); change place, narrator and mood each time.
4. Judge the views after one to two days (part 9) and the retention when it arrives, by step: under 100 = not shown; 1-2K = tested and stopped; 20K+ = make more like it.
5. Story 017 (eyebrows, not rendered yet): the boy who will not sleep, the real story, comes at 14 s, after a list of dads, cops and cats. Moving him up is a matter of taste, not of evidence (part 7).

**7. Second round: checking our own conclusions**
- *Blind test of part 3.* Nine new same-channel pairs (one stopped, one passed), scripts read without the views, guess written down first: **3 of 9 right.** "One loved person and the event in the first sentence"
  does not predict which video passes. A 169 s story with a slow opening passed (28K); "My brother ruined my life" stopped (1.3K). We cannot pick winners from a script; that includes our own candidates, so say so when ranking them.
- *Length:* the shorter one passed in 6 of these 9, 16 of 25 with the first round. A slight lean, still within chance.
- *First picture:* brightness looked promising in 32 channels (23 brighter at step two) and vanished on 598 new frames (27 of 45 small channels, 23 of 43 bigger ones). Colour, contrast, detail: nothing.
  How much the picture changes between 25%, 50% and 75% of the video: nothing (27 of 45).
- *Title words* (2,628 Shorts of small channels): family, school, Santa, "my", "this town", "never": no reliable difference within the same channel.
- *The one thing that stood out: numbered sequels on small channels.* Part 2 or later: 2 of 107 reached 20K (1.9%); unnumbered videos of the same channels 38 of 689 (5.5%); other small channels 158 of 1,790 (8.8%).
  The usual result is the same as for other videos (0.97x), only the jump is rare. On channels over 1,000 subscribers there is no such gap (60 of 96 reached 20K). Few hits, so a hint, not a law, and it cannot tell whether
  the label or the sequel itself is the cause. **Until about 1,000 subscribers: no new numbered series; every video must stand alone.**
- What follows: nothing visible from outside explains the step. The useful numbers are our own (who swipes away, where they leave), so read them for every video after three days, and keep the tries different from each other.

**8. Third round: two near-twins watched shot by shot** (@NirxvStories, one day apart, both 32 s, both "In This Town...", scene list written by a video-reading tool, so times are rough)

| | "Every Lie Makes You Taller", 30K | "You Carry Your Worries On Your Back", 2.6K |
|---|---|---|
| First 2 s | "My mum is nine feet tall and it's my fault" | "My dad's bag is bigger than our house and he won't tell me what's inside" |
| Shots, average length | 17, 1.8 s | 25, 1.2 s |
| Dead spots over 2 s | none | none |
| Ending | the last words are the twist ("and I grew an inch"), then it is over | solved at 28 s ("yes"), then about 3 s of hugging and laughing without words |
| Likes per view | 0.9% | 0.8% |

- Same maker, rule, opening, length, parent's love as the twist, 12 times the views. This agrees with part 7: a stopped video is not necessarily a worse one.
- Faster cutting did not help. Ours run at 1.4-1.6 s a shot, inside their range: no need to cut faster.
- The one visible difference worth trying is the ending: **stop on the twist.** One pair, so a trial and not a rule. After the last word our stories run on for 1.7-2.2 s, the fan story 4.4 s. Next one: under 1 s.

**First narrated story, moms-scarf:** public 24 Dec 08:00 KST, 295 views and 7 likes (2.4%) after about 70 minutes. It is being shown; judge it after three days.

**9. Fourth round: when is it decided?** All 253 channels read twice, 9 h 40 min apart (24 Dec, 04:35 and 14:17 KST); the age of the newest one or two videos of 162 small channels from the Shorts page.

| Age at the second reading (small channels) | videos | at 1,000-2,300 before | of these, up 25% or more | of these, now 3,000+ |
|---|---|---|---|---|
| 9-16 h | 72 | 21 | 17 | 9 |
| 16-25 h | 62 | 34 | 11 | 5 |
| 25-49 h | 121 | 56 | 0 | 0 |
| 2 days and more | 69 | 28 | 0 | 0 |

- **The second push usually comes in the first 24 hours.** Older videos on the channel's list (place 6 or later) at 1,000-2,300 views: 0 of 1,055 rose by 25% in those ten hours. Ten hours only, so a rare late revival is not excluded.
- Videos that were already past step one (3,000-19,000) can still climb on day two: five did.
- A video that is hardly shown stays there: 8 videos older than a day with under 200 views, none reached 1,000. Within the first hours that means nothing: two videos went from 12 and 28 views to 9,300 and 4,900.
- For us: do not wait or worry over an old video, do not rework its title for views; put the time into the next one. No verdict before 24 h.
- New uploads of these small channels in between: 109, median 1,100, 73 already at 1,000 or more. Step one is the normal start, not a sign of quality.

**10. Two uploads a day: is the second one lost?** 60 random small channels, list places 3-10, 477 videos with their publish date; days cut off at the edge of the list left out.

| Uploads that day | order | videos | median | 1,000 or more | 20K or more |
|---|---|---|---|---|---|
| 1 | first | 89 | 1,400 | 71 (80%) | 6 (7%) |
| 2 | first | 46 | 1,850 | 39 (85%) | 8 (17%) |
| 2 | second | 46 | 1,500 | 41 (89%) | 5 (11%) |
| 3 | third | 13 | 1,800 | 12 | 2 |

- The second video of a day gets its test like the first. Last against first video of the same day: better 30 times, worse 27. The five channels of the 23 Dec note were extreme cases (3 to 48 uploads a day).
- It does not show that more uploads raise the chance per video, only that a second one is not wasted. Two a day means twice the tries.
- Limits: channels were found through videos that surfaced, so blocked channels may be missing; the date is the page's date, not Korean time. Our own limit on 22 Dec looked like three.
- **Plan for the owner:** 24 Dec passed (1,300 views after 6 h). If 25 Dec also reaches 1,000, test two a day (08:00 and 20:00 KST), and go back to one if the second gets under about 100 in a day. Never more than two.

**11. After a hit** (92 small channels with 12 or more Shorts, two newest left out, order of upload)
- The video right after a 20K+ video is a 20K+ video too in 24% of cases (37 of 152); after any other video 6% (124 of 2,036). With each channel's order shuffled it would be 13% (95% range 9-18%). Channels over 1,000 subscribers,
  hit = 3x own median: 38% against 25% shuffled. Hits come in clusters, still visible five videos later. It does not say why (a push for the channel, or simply a better spell of work).
  **So keep one finished video in reserve, and when one of ours passes 20K, offer the owner to publish the next good one the next day at the latest.**
- Should the follow-up be on the same topic? 27% against 17%, but inside single channels only 8 better, 4 worse, 16 equal (chance 0.10): open.
- "In this town" as a format brings nothing by itself: channels that never, sometimes or mostly use it have 7.0%, 7.0% and 7.1% videos over 20K. We do not need that frame.
- By upload number (79 whole lists): videos 1-6 reach 20K in 3-4%, videos 7-25 in 8-9%. We are at 16 public Shorts.

**12. Idea check, 24 Dec** (`ideachk.py`; an idea must be free AND stand alone in 30-45 s)
- Taken many times over, do not make: dad "resting his eyes", grandma's cookie tin with sewing things, 47 missed calls from mom, the bag full of bags, name in red ink (several as "In this town", 1K each), teeth on the roof (25K, 5 days ago).
- Family jokes everyone knows are flooded within days. Korean beliefs told as a story about one person are not: that is our corner.
- **Free: shaking your leg shakes your luck off** (every Korean grandma says it). No animated story found, only explainers. Sketch, ours: gold crumbs fall under the table whenever the boy shakes his leg, and his day goes wrong; Grandma sweeps
  and scolds. The day he needs luck most, he looks under the table: Grandma is shaking her own leg, right next to his shoe. About 35 s, one room, two people. *Idea only, not approved, not started.*
- The mouse who ate my fingernails (idea 5 below): no Roblox-style version of the folktale found, but several small folktale explainers, and the clone at the table is crowded. The remark there still holds: it needs another door.

Tool: `chlist.py <@handle or channel id> ...` prints a channel's newest 48 Shorts with views and the median (public Shorts tab).

**13. Comments (owner asked why there are few, 24 Dec 23:45 KST).** Ten random story-type Shorts of small channels at 1.1-2.2K views: 9 comments on
16.4K views, 6 of 10 show no count at all (none, or comments off). Ours: 5 viewer comments on 6.7K views (birthday 3, every-lie 2, puppy part 1 0 with 108 likes, moms-scarf 0). So we are
normal for this size; the sample is tiny. Our two with comments leave something to judge or a rule to test ("what if you said 'I'm going to lie'"); the two without are
closed stories that people like instead. Try in new videos: the question inside the story or its last line, not only in the description; a rule with a loophole.

**14. First retention curves of the 22 Dec videos (read 25 Dec 03:20 KST).** All three hold their viewers through the first shot and start losing them when it ends:

| video | first cut | loss starts | watch ratio over the next 5-7 s | after that |
|---|---|---|---|---|
| puppy part 1 (48 s) | 5.0 s | ~4.4 s | 1.46 -> 0.96 | flat: 0.79 at 17 s, 0.65 at 39 s, 0.54 at the end |
| birthday (32 s) | 4.2 s | ~4.3 s | 1.10 -> 0.69 | 0.51 at 80 %, then 0.24 at the end (last shot + question card) |
| every-lie (24 s) | 4.6 s | ~4.3 s | 1.17 -> 0.67 | 0.52 at 80 %, 0.37 at the end |

The second shot in each is slower or repeats (family tableau; "At school, he had nothing to eat" for 5 s; the same joke again). Three videos only, and 4-5 s may be a normal
leaving point anyway. Test: moms-scarf (first cut 1.7 s, 9 cuts in 13 s), curve due about 27 Dec. Rule until then: first cut by 2 s, and the second shot must bring something new, not explain.
Relative to Shorts of the same length: birthday is below average until two thirds in, puppy average then above, all three above average near the end.
Subscribers per 1,000 views: puppy 8.4, birthday 6.0, every-lie 1.1, old clips 0.3-3.9: feeling brings subscribers, a gag brings views only.
Viewers with a known age: 71 % are 25-44, 9 % are 13-17 (parents' accounts may be used by children). 94 % of views come from the Shorts feed. USA 24 %, Philippines 10 %, Indonesia 7 %.

**15. What makes a Short collect comments (25 Dec, 03:20 KST; comments per 1,000 views).**

| video | what it is | views | comments | per 1,000 |
|---|---|---|---|---|
| "My mother only remembers my younger sister's birthday" (Blox Funny Stories, 109 s) | named child, unfair mother, her last line asks the viewer | 249K | 987 | 4.0 |
| "When grandma visits" (Boxyville, 24 s) | boy on his phone ignores grandma | 39.7K | 140 | 3.5 |
| "You lost your grandmother but your dad lost his mum" (RoStory, 31 s) | no speech, one sentence on screen | 102K | 217 | 2.1 |
| "You miss your dad but he's still here" (RoStory, 47 s) | same | 135K | 132 | 1.0 |
| Boxyville, 4 other warm ones (mom tired, dad late, mom older, grandma forgot) | | 3-21K | 3-10 | 0.5-1.8 |
| Boxyville, 3 gags (mom vs dad, dog's present, just pause it) | | 9-29K | 1-6 | 0.1-0.2 |
| other gags (mom hears everything, mom calls) | | 24-32K | 3-4 | 0.1-0.2 |

- **A question alone does nothing.** Boxyville asks one under every video; its gags still get 0.1-0.2. The subject decides: something the viewer has lived through themselves.
- What people write: under RoStory nearly everyone tells of their own grandparent, with no question asked and no channel comment among the 100 read. Under the birthday video about half write "Happy birthday Luna": **she has a name**
  and is owed something, so a comment gives it to her. The rest answer her last line ("would you forgive your mom?") or call the sister a brat.
- Boxyville's 140 is partly the channel itself: its own first comment has 24 answers and most viewer comments have exactly one reply, probably the channel's. Their warm titles also have more views than their gags (median 4,500 against 1,150); on 7 of 9 channels
  that use both kinds of emoji the warm ones lead. Small sample, and picked by us: a direction, not proof.
- **Rules for new stories:** (1) one feeling the viewer has had in their own family; (2) the main character gets a name, spoken in the first ten seconds; (3) someone is owed something at the end (an apology, a thank-you, a birthday wish);
  (4) if there is a question, the character says it as the last line of the story, never a separate card (that card cost birthday half of its last viewers); (5) first comment right after publishing, about the viewer's own family,
  answerable in a few words; (6) answer every comment.
- Not for us: crying-child favouritism dramas in series, and deaths used only for tears. Take the mechanism, not the plots.

## Channel analysis, 25 Dec 2026, 11:35 KST (17 public Shorts, about 15,200 views, 53 subscribers)

- **Shown or not shown, almost nothing between.** 7 Shorts have 1,052-3,815 views, 2 have 220-251, 8 have under 60. Shorts feed = about 96% of the
  views of the three big 22 Dec videos; the small ones were hardly offered there at all.
- **One a day does not guarantee a test.** Fan grandma (v5WaPv7eIns), the only upload in 24 h, had 4 views after 3.5 h; moms-scarf had 295 after 72 min.
  No fault found (public, 75 s, first cuts at 1.0 / 1.8 / 3.0 s). Judge it at 24 h (26 Dec 08:00 KST). The spacing rule is weaker than we thought.
- **Swiped at the start:** engaged / views: puppy 37%, birthday 44%, every-lie 45%; together 41% (first 9 Shorts: 35%).
- **The fall starts with the first shot's end.** Birthday: falls from 4.2 s, first cut 4.21 s. Every-lie: from 4.1 s, cut 4.58 s. Puppy: from 4.3 s, cut 5.0 s.
  In the next 5-8 s they lose 37%, 37% and 45% of the audience. Not a measuring quirk: the 16 s "3 AM" video has no such step.
- **After that the curve flattens:** of those left at 40% of the video, 71-82% are still there at 80%. The second shot is the weak place, not the ending.
- **Puppy spread, then stalled:** average watched 81% on day 1, 36% on day 2, when the views came from a wider audience.
- **Subscribers per 1,000 views (to 22 Dec):** puppy 12.0, birthday 5.3, every-lie 1.0. **Likes:** puppy 4.7%, moms-scarf 1.3%, gags 0.5-0.8%.
- **All scheduled Shorts (26-30 Dec) make their first cut at 1.5-2.3 s.** moms-scarf (1.7 s) is the first test; its curve should be readable about 27 Dec.
- 25 Dec 20:52 KST: fan grandma still 4 views after 13 h (moms-scarf had 1,727 at that age); moms-scarf 2,807, puppy 2,644, birthday 1,396.
- **26 Dec 08:26 KST, fan grandma at 24 h: 4 views, not shown.** Snack-dog, public 26 minutes: 53 views, being shown. Compared all our Shorts from birthday to snack-dog:
  category, language, made-for-kids, tags, file format, sound format, brightness of the first frame, length, hour, one-a-day spacing, days waiting as private: nothing separates shown from not shown
  (moms-scarf, shown, and fan, not shown, are the same in all of them; snack-dog also waited as private for days). Traffic sources: the not-shown ones have ZERO views from the Shorts feed, so no viewer rejected them.
  Weak guesses only: both grandma videos and part 2 were not shown; the fan description says "you die" and has the tag "fan death". One case each: do not build rules on it. Do not delete and upload again.
- 31 Dec 08:00 KST: eyebrows VafFjMl8zl4 (uploaded with vidIQ 25 Dec 11:45 KST). Next free day: 1 Jan.
- moms-scarf: 295 (1 h) - 1,448 (9 h) - 1,977 (15.5 h) - 2,545 (20 h) - 2,766 (27.5 h).

## Channel analysis, 31 Dec 2026, 13:00 KST (26 public Shorts, about 29,000 views, 74 subscribers)

Views and likes: counters read 12:52 KST. The rest: YouTube analytics read through vidIQ, which reached to about 30 Dec 09:00 KST. "Stayed" = engaged views / views.

| Video | kind | views | stayed | average watched | new subscribers | likes per 1,000 |
|---|---|---|---|---|---|---|
| snack-dog | gag 20 s | 4,341 | 45% | 115% | 0 | 9 |
| jump-poorer (13 Dec, older upload) | gag 11 s | 3,818 | 38% | 124% | 1 | 6 |
| social battery | gag 18 s | 2,869 | 47% | 109% | 1 | 4 |
| moms-scarf | narrated 99 s | 2,826 | **61%** | 70% | 8 | 12 |
| puppy | wordless heart story 48 s | 2,805 | 36% | 63% | **36** | **49** |
| red scarf (part 3 of the puppy) | narrated 93 s | 1,738 | **57%** | 66% | **15** | 25 |
| goblin | narrated 91 s | 1,450 | not in yet | | | 17 |
| birthday | wordless heart story 32 s | 1,401 | 45% | 69% | 8 | 9 |
| shadow | narrated 86 s | 1,111 | not in yet | | | 10 |
| every-lie | gag 24 s | 1,071 | 45% | 74% | 1 | 7 |
| tanghulu | ASMR 34 s | 1,002 | 42% (first 175 views) | 109% | 1 | 14 |
| Fortnite egg | parody 21 s | 994 | 43% | 82% | 2 | 4 |

- **Subscribers come from the puppy's world:** 51 of 82 (62%) from two videos. The record video (snack-dog) brought none. Heart stories 3-13 per 1,000 views; gags 0-2, only the old "3 AM" one 4.
- **A strange first sentence plus a quick first cut keeps people:** moms-scarf ("Kids? It's Mommy. Open the door.", cut at 1.7 s) 61% stayed, red scarf ("That's my daughter's scarf." / "That's not my daughter.", cut at 1.5 s) 57%; the other twelve 20-47%.
  **A voice alone does not do it:** "Wrong server" speaks from 0.1 s ("I thought this was going to be a normal Roblox game") over a figure that just stands there: 28%. "3 AM" speaks from 0.1 s: 40%. A quick cut alone does not either: snack-dog and social battery, wordless, 45% and 47%.
  Two videos against twelve; goblin (cut at 2.0 s) and shadow will show whether it holds.
- **Gags seen more than once go further:** average watched above 100%: 4,341 / 3,818 / 2,869 (and 1,682, 1,297 on 12-14 Dec); below 100%: 1,071 and 994. So a gag must loop.
- The two narrated videos are half of all minutes watched (3,396 of 6,717).
- **Every other day (the owner's observation), 22-30 Dec:** the 08:00 uploads went not, shown, not, shown, not, shown, (none), shown. On 22, 28 and 30 Dec three Shorts each were shown, whatever the gap between them (74 min to 10 h; 28 Dec counts the one at 00:20 that night, 30 Dec counts tanghulu, see below).
  By day: 22 Dec three, 5,277 views in all; 24 Dec one, 2,826; 26 Dec one, 4,341; 28 Dec three, 5,601; 30 Dec three, 3,563 (still young). Alone 3,600 each, sharing the day 1,600 each: more Shorts on a day add little in total.
- **Against it: tanghulu.** Published 29 Dec 13:00 (an "off" day): 5 views after 77 min, 643 after 23 h, 1,014 after 48 h. It was shown late (about 175 views when the analytics end, roughly 08:00 the next morning). So wait 24 h before calling a Short not shown.
- **Not a general YouTube rule:** in the 60 small channels of 24 Dec (480 videos with dates), 96% of the videos put up the day after a shown one were shown too (283 of 294). Ours may be a phase of a new channel, or chance. Next test: pistachio (31 Dec, "off" day), eyebrows (1 Jan, "on" day).
- **Speed:** 21,700 views from uploads since 22 Dec = 2,400 a day = about 210,000 in 90 days. Fan funding needs 3 million, ad revenue 10 million (20 million for applicants from 1 Feb 2027). More uploads of the present size do not get there; one that spreads does.
- **Decided by the owner the same day:** of 10 uploads 6 heart stories, 3 short gags, 1 mukbang.
- **How, for January (a judgement, not proof):** main line heart stories told by a voice, a strange sentence and a cut within the first two seconds, in and around the puppy's world, each one standing alone; short looping gags for reach; the one mukbang is the experiment. No more parodies of other games.
  ASMR stays an experiment until pistachio and the full tanghulu numbers are in.
- **Read at 17:13 KST (Windsor).** YouTube's analytics have not moved since 30 Dec 08:00, so goblin and shadow still have no stayed ratio: read again about 2 Jan.
  Pistachio (published 12:51): 42 views after 4 h 21 min. Shown Shorts had about 300 after 1 h and 1,000 after 5 h, not-shown ones 2-5, so this is neither: read again after 24 h.
- **Where viewers leave (retention curves, second by second, laid over the spoken lines):**
  - *red scarf*, 93 s: 1.40 at the start, 1.16 at 4.6 s, **0.89 at 7.4 s: a quarter of them gone in three seconds, exactly where the riddle stops and the calm look back starts** ("I knitted it when she was six..."). After that very flat: of those there at 10%, 66% are still there at 90%. In the **last 8 s 37% leave**, once the story is resolved.
  - *moms-scarf*, 99 s: the opening loses 23% by 10 s, the wordless videos of 22 Dec lost 37-45% within 5-8 s. The biggest later step (-12% at 37-40 s) is the line "We climbed the tallest tree we had.": the danger is over. 0.49 left at 90%.
  - *snack-dog*, 20 s: no cliff at all, 1.81 down to 0.80.
  - **Lesson: people stay while strange things pile up. They leave where explaining starts, where the danger is over, and where the story is resolved.** So: no calm look back before about second 15; set-up only inside the riddle or as a joke; no facts in the middle (they go into the description); end within a few seconds of the last surprise.
  - One strong case and one weaker one, so a working rule, not proof. First test: rice thief (016), rebuilt for it the same day (look back at second 5 and the stone in the middle taken out).
- The owner also publishes from elsewhere: before proposing a day, look at `vidiq_social_post_list` and the channel itself, not only at topics.md.

## Scoreboard: do the lessons hold on our own channel?

Update this at every daily run, before picking topics. Windsor `get_data` (connector `youtube`): `video_view_count` and
`video_like_count` are live; `views`, `engaged_views`, `average_view_percentage` and the retention fields run about 2.5 days
late (retention needs a `video eq <id>` filter).

23 Dec 2026, 04:50 KST:

| Video | Lesson it tests | Average shot / length | Public for | Views | Likes |
|---|---|---|---|---|---|
| 002 puppy, part 1 | round 1: wordless, mistreated then kindness | 6.0 s / 48 s | 17 h | 2,008 | 86 (4.3%) |
| 001 birthday | none (made before the study) | 4.6 s / 32 s | 19 h | 1,273 | 11 (0.9%) |
| 004 every-lie | own data: one absurd rule | 4.8 s / 24 s | 15 h | 972 | 8 (0.8%) |
| 005 grandma | round 2: fast family comedy | 1.45 s / 20 s | 8 h | 7 | 0 |
| 9 older uploads | none | | | first-day median 171; 3 of 9 over 900 | 0.5-0.7% on the three biggest |

23 Dec 2026, 09:13 KST (Windsor): birthday 1,288 (24 h) · puppy part 1 2,148, 93 likes (22 h) · every-lie 987 (19 h) · grandma **8 after 12 h** ·
Dad **0-1 after 4 h** · puppy part 2 **4 after 73 min** (part 1 had 215 after 69 min). Uploads 4, 5 and 6 of the same UTC day were hardly shown at all; the first
three got their 1,000-2,000. Next clean test: the video of 24 Dec 08:00 KST is the only one of its UTC day.

23 Dec 2026, 14:31 KST (TubeLab): birthday 1,307 · every-lie 994 · grandma **13 after 26 h** · Dad **1 after 18.5 h**: the late uploads of that day do not
recover. All are public and on the Shorts tab. The upload tool is not the cause: vidIQ made both puppy part 1 (tested) and grandma (not), Windsor both birthday
(tested) and Dad (not). The owner asked about 2-3 uploads a day. Plan offered: one a day first; if the 24 and 25 Dec videos both get the usual
1,000, test two a day (08:00 and 20:00 KST) and go back to one if the second one gets under about 100 views in a day. Not three.

Scheduled on 23 Dec 17:45 KST, one a day at 08:00 KST: 24 moms-scarf HGIBFw7l61I · 25 one-enemy v5WaPv7eIns · 26 snack-dog 9lVf9D3cg5Y ·
27 five-minutes VsWzftjQbIQ · 28 puppy part 3 f86wYQDZAmI · 29 goblin 7EU16Aze_zQ · 30 tiger CURgy4vWghk (uploaded 24 Dec 23:28 KST).
"(Part 3)" was taken out of the title of f86wYQDZAmI on 24 Dec (owner approved). Views 24 Dec 20:52 KST: moms-scarf 1,727 (24 likes) after 13 h · puppy part 1 2,388 · birthday 1,334 · every-lie 1,008.
Earlier note: Views then: puppy part 1 2,208 (97 likes) · birthday 1,307 ·
every-lie 997 · grandma 16 · puppy part 2 6 (19 h) · Dad 1 (22 h).

Reading, all from very few videos, so nothing here is proof:
- **Round 1 looks right:** the puppy story has the most views of the new videos and about five times the like rate of the others.
- **Round 2 is unproven.** A view counts from the first frame, so 7 views means the video was hardly shown, not that people
  rejected it. It was also the fourth upload made public that day, at 21:07 KST. The cut-speed rule comes from only two Shorts
  measured shot by shot; measure more. Next tests: 006 on 24 Dec, 007 on 25 Dec.
- **Round 3** (hidden detail, question about the viewer's own life, third-person title) is untested. First test: 008, public since 23 Dec 04:56 KST.
- **Round 4** (narrated 90-120 s story) is untested. First test: 010, once the owner approves it.
- Until then keep one emotional story among each day's candidates.
- **Spacing (all 14 public videos, read 23 Dec 06:30 KST).** Uploads already made public in the 24 h before a video, against its views:
  0-2 before: 29, 54, 220, 249, 981, 1,273, 1,296, 1,680, 2,067 (median 981). 3 or more before: 0, 5, 7, 20, 3,815 (median 7; the 0 was only
  1.6 h old). Suggestive, not proof (about 6% by chance), but waiting costs nothing: publish one a day and never put a strong video behind others.
- **From about 25-26 Dec** the retention of the 22 Dec videos is readable: note where viewers leave, compare the four, and change
  or drop the rules that did not hold. Tell the owner in plain Korean.

## Steps

1. **Setup**: see README "Setup" (venv in the repo root, `BPY_PYTHON`). `apt-get install -y` the
   fonts if `fc-list | grep -i "Inter"` finds nothing.
2. **Pick a topic.** Check every idea with `python3 pipeline/ideachk.py "<query>" ...` first (see the 23 Dec study). Optionally check what is working right now (TubeLab free tools:
   `get_channel_videos` for story channels such as `@NoobRobloxStory`; rank by views ÷ channel
   median). Then pick a premise from the idea bank below, or a new one, that is not in `topics.md`.
   Public search listings also work: `yt-dlp --proxy "$HTTPS_PROXY" --flat-playlist -J "ytsearch50:<query>"`
   gives views and durations (read only, no downloads). Emotional arc in ~50 s: hook (problem in the first 2 s) → escalation → low point → twist →
   payoff → a question that invites comments.
3. **Write the story**: `stories/NNN-slug/` with `config.json` (shot durations, music moods per shot,
   `sfx`, text `cards`), `meta.json`, `shots.py`, and `make_tex.py` if needed. Wordless: see
   `stories/002-stray-puppy`. Narrated: see `stories/010-tail` and "Narrated stories" below; the old `lines.json` + `tts.py` way (001) is retired. Add
   new props/sets/hair to `lib3d.py` when the story needs them (keep old ones working).
4. Narrated stories only: voices and timeline first (`voices.py`, then the story's `plan.py`), pictures after. Total 90-120 s; wordless ones 14-60 s.
5. **Check stills before rendering.** For every shot render 1–2 stills at `--res 270 --samples 4`,
   look at them (Read the png) and fix: faces visible and not blocked, characters not intersecting,
   camera not inside objects, the story beat readable without sound, brightness OK.
6. **Render** `pipeline/render.sh <story>` in the background (or `render_many.sh`). While it runs,
   check a few finished frames.
7. **Compose** `compose.py <story>`. Check: duration, captions in sync, hook box visible, audio
   level (`ffmpeg -af volumedetect`). Extract 6 frames and look at them.
8. **Publish the file**: copy to `videos/YYYY-MM-DD-slug.mp4` (< 100 MB), add a line to
   `topics.md`, commit, push to `main`. URL:
   `https://raw.githubusercontent.com/ajmqwer0711-ctrl/roblox-shorts-media/main/videos/<file>`.
   Check it answers 200 with `curl -sI`.
9. **Prepare the upload with vidIQ** (free, 3 YouTube uploads a day, resets 17:00 KST; Windsor's free
   plan allows only 1): `vidiq_video_upload` with the raw URL → `vidiq_social_account_list`
   (platform YOUTUBE, @wonderloopbox) → `vidiq_social_post_draft_create` from `meta.json`
   (categoryId 1, `privacyStatus: public`, `publishAt` 08:00 KST today). A draft publishes nothing.
   If vidIQ is not available, use Windsor `youtube_upload_video` as private instead.
10. **Ask the owner** (push notification, then the summary in Korean): video link, title,
    description, tags, "08:00 KST에 공개할까요?". Wait for the answer and
    follow rule 3. If they ask for changes, make them first.

## Narrated stories (`stories/010-tail` is the model)

1. `script.json`: cast + lines `[speaker, "Text.", "caption if different"]`. Short present or past sentences, one idea each, a clue early, a returning
   object, a last line that lands the feeling. Read it aloud: about 230 words for 100 s.
2. `/home/user/ttsenv/bin/python voices.py <story>`: free voices that run offline (Kokoro, Apache-2.0; setup in README). Prints how much of every line a speech
   recogniser understood; rewrite or respell lines below 100%. **Do not use Edge TTS** (`tts.py`) for new videos: its commercial terms are unclear.
3. `plan.py` of the story: pauses and cuts are tied to words, so the picture changes on the word. Writes `plan.json`. Average shot 1.6 s.
4. `shots.py`: `joseon.py` has old-Korea sets, hanbok, a tiger with faces, a cat, lanterns, paper doors; mouths follow the loudness in `plan.json`.
   `korea_home.py` has a modern Korean home: a grandma with a perm, electric and paper fans, floor bedding, a low table, a clock, sleeping eyes (`shut`/`wake`).
   `stills2.sh <story> <sheet> "<shot> <t>" ...` makes a contact sheet; `motion.sh <story> <sheet> 9 <shot> ...` shows how shots move. Look at **every** shot in both before the full render.
   **First of all, build every shot once without drawing** (`dry.py`, 45 seconds for 69 shots, finds every code error in one go):
   `seq 0 68 | xargs -P 2 -I{} ../.venv/bin/python dry.py stories/<story> {}`
5. `render_plan.sh <story> 720` in the background (about 70-90 min for 100 s). While it runs: `score.py` (music and effects from `folk.py`, placed on
   shots and words), then `compose_plan.py <story> --audio`; it lists lines where the background is too loud.
   As shots finish, look at the real frames: `bash strip.sh <out.jpg> 7 <shot> ...` (run it inside the story folder; one row per shot).
   A wordless gag can use the same way: empty `line`/`words` lists in plan.json, and `hud.json` for anything that changes every frame, like the running stopwatch of 018 (its plan.py draws the digits).
6. `compose_plan.py <story>` for the finished file. Then check: contact sheets of the finished video (`python3 sheet.py <story> <out prefix>`), speech recogniser on the mix, loudness -14 LUFS.

### Mistakes already made once (check these in every contact sheet)

- **Hidden things come back.** `show(x.root, True)`, `d.look()` and `c.face()` switch hidden parts on again. In 013 the boy suddenly wore the scarf in one close-up.
  Hide them again right after (`show(b.sc, False)`), then compare the prop in every shot of the scene.
  The other way round is as bad: `show(d.root, False)` and then `d.face()` leaves two eyes and a grin in the air (018). To keep somebody out of a shot, put them below the floor.
- **The hand hides the prop.** In 012 the goblin's hand covered the club completely, and the whole line was about the club. Side view: hold the thing with the far
  hand, leave at least half of it free, and put the camera about 30 degrees in front of the face, not beside the ear.
- **Close-ups lose their edges.** Both eyes must be whole in the picture: lens 35-38 at a distance of 1.4-2.0, not 50.
- **Things poke through** tables, doors and hands: shoe soles through the table top, a door sweeping through an arm, a dog's eyes through a closed door. Look at the first
  three frames of every door and every contact.
- **Rain and snow near the camera** become thick white bars. Keep the first drops 0.8 behind the point the camera looks at.
- **"Silence" must be silent.** Measure it: the pause has to be at least 7 dB below the voice (`python loudness.py <story>`: loudness per half second with shot and line).
- **A crossover shot needs its own check of the words:** cover the caption and ask what the picture says. If the answer is not the sentence, change the picture.
- **Waiting for a program:** `pgrep -f "<name>"` also finds the shell that is waiting. Use the number of the program and `tail --pid=<number> -f /dev/null`.
- **What the owner asked for by name is rendered first,** our own candidates after it.
- **Moving a character moves what they hold.** In 015 the stepmom was shifted so that the tiger would not hide her face; after that her scissors and the whisker were outside the
  picture, in two shots whose sentences are about them. After every shift look again at the prop the line names.
- **In a hug both faces must be seen.** Arms round the neck from behind hid the boy completely. Beside her, turned to the camera, heads touching.
- **Sounds belong to the picture, not to the word.** In 015 fourteen effects sat 0.1-0.5 s beside their movement, because they were placed on words. After the shots are final, read the contact
  time of every shot in `shots.py` (landing, snip, bite, door) and put the sound exactly there.
- **A pause may cut a word in half.** In 015 the added silences sat inside words ("poi-son", "one whisk-er"). Run `gapcheck.py <story>` after `voices.py`: it reads the pieces on both sides of every
  pause. Wrong place: set it by hand with `"cuts"` in `script.json`. After new voices run `plan.py`, `score.py` and the dry build again.
- **After a restart of the machine:** `python3 badpng.py <story> 60` finds pictures that were cut off while being written; then start `render_plan.sh` again, it goes on where it stopped.
- **A bowl at the mouth shows its underside.** If we can see the soup, he is pouring it over his shirt.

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

**First ideas are everybody's ideas (searched 23 Dec 06:50 KST with `ideachk.py`).** A machine that sells what you lost: 40+ versions, most from this month.
Mom's eyes in the back of her head: two hits (3.2M, 1.5M) and a row of copies at 1-25K. Mom packs two lunches, selling memories, grandpa forgets me: the same.
What comes to mind in the first minute has come to everyone's mind. **Search before writing, and start from Korean material: in English that shelf is nearly empty** (one Korean-language block channel, @goedamrox, does folktales: check it too).

Next stories, best first (own angle on public-domain Korean tales):

1. ~~The goblin who pays me back every night.~~ Built: story 012.
2. **The tiger and the persimmon**, told by the tiger: "I am the scariest thing on this mountain. Then I heard about Persimmon." Full draft in
   `stories/014-persimmon/SCRIPT.md`, with our own twist (the baby looked at HIM: big, round, orange, a leaf on his head). Pure comedy, good after the sad ones.
   Uses the set and the tiger of story 010, so build it only if 010 does at least as well as an ordinary upload.
3. **My stepmom is feeding a tiger. I know why.** ("The Tiger's Whisker", told by the stepson.) Draft in `stories/015-whisker/SCRIPT.md`; twist line "I'm the
   tiger". Strongest hook in the bank: danger from someone at home, a count of steps, and a twist that re-reads the first 25 seconds.
4. **A thief breaks into my house every night. He leaves rice.** (The good brothers, as a burglar comedy.) Draft in `stories/016-rice-thief/SCRIPT.md`.
5. **The mouse who ate my fingernails.** Hook: "I came down to breakfast. I was already there." Searched again 23 Dec 10:50 KST: "my clone stole my mom" is crowded
   now (16K, 13K, 2K, most of it days old), one even with the same turn ("then I found out why"). Keep only our own part, which nobody has: the family tests both
   boys, and the boy is sure that Mom loves fish heads, because she has always eaten them. The mouse under the floor knows the truth: she has always
   given him the better half. Needs another door than a clone at the table before it is worth building.

**Searched and dropped (23 Dec 11:00 KST):** the grim reaper who comes for Grandma and gets fed. The reaper is the trend of the week (203K and 108K within a day, 242K), but
"shoes off", "cookies" and "muffin" versions are all out since yesterday, and our turn (the name on the list was MINE, Grandma fed him to keep me) was used twice this week.

Older ideas (plain family moments; only with a strange premise, a countdown or a rule on top):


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
