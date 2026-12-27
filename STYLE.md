# The new style (owner's choice, 2026-12-24)

Every daily video uses this, one new video a day for YouTube (Facebook is filled by the owner's Instagram posts since 2026-12-27; see RUNBOOK 6d). Reference episode: `episodes/2026-12-25-kilo-feathers/`. Where this differs from RUNBOOK.md or PLAYBOOK.md, this file wins. Facts, safety, approval and upload rules there still apply.

1. **First frame = the question.** Two title lines at the top from frame 0 (they are also the cover), while the voice asks it. No "Hey friends", no logo, no introduction.
2. **A question a child would ask, that a grown-up may get wrong.** Child and parent watch together, so line 3 can tease the grown-ups ("Even grown-ups get this wrong"). Do not use the same tease two days running.
3. **Pick an answer.** A 3-2-1 countdown before the reveal, with both choices on screen.
4. **Show it, don't tell it.** One big object does the explaining (a scale, a clock, a jar). Ollie tries the obvious answer, it fails, then the real one works.
5. **The answer in one short sentence**, with a sign or number on screen.
6. **End line for sharing:** "So... who will you ask next?" or a fresh version of it, then one small visual joke. No "like and subscribe".
7. 40-55 seconds, storybook 3D look, Voice A, a mood on every line, all captions from the voice.
8. New topic, new scene, new joke each day. Never the same scene with other words. No re-cuts of old videos.

## What the socks video taught us (24 December 2026)

Instagram views: socks 2,098 (41 likes, account had 2-3 followers); the other four 69-167. We cannot see watch time, and one hit is not proof, so treat this as the best guess and check it again each Sunday. "Silent K" has the same drawing style and the same voice but got 167, so the look alone is not the reason. What only socks has:
- **A burst of movement at once**: 22 bright socks rain down in the first second. Measured picture change in the first 3 s: socks 12.4, snail 7.5, blue sky 6.5, octopus 3.7, silent K 3.2.
- **Something everyone has at home**, in a silly amount.
- **A troublemaker**: the cat keeps ruining the plan.
- **A running gag**: a sock stays on Ollie's head and he does not notice, then it matters at the end.
- **A mess, then the pleasure of tidying it up.**

So every video needs all five of these:
1. **The first 3 seconds are a mess of bright, moving things** that belong to the topic, on screen from frame 0 behind the question. Check: `python3 tools/motion.py videos/<name>.mp4` must say 8 or more for the first 3 seconds.
2. **An everyday object**, many of them, in at least five strong colours.
3. **A troublemaker** who spoils the plan once in the middle. The cat is a regular, not in every video: vary (a seagull, a crab, the wind, a sneeze).
4. **A running gag** from the first seconds that pays off at the end.
5. **2-3 cheeky lines**, said kindly: tease the grown-up watching ("Yes... you, with the phone"), tell off the troublemaker ("Cat... you are not a feather!"), or let Ollie be wrong with great confidence. New jokes every day. Never mean, never about bodies, families, money or toilet, and never a joke that makes the fact wrong or unclear.

Captions carry the joke too: one cheeky line on TikTok and Instagram. Reference: `episodes/2026-12-25-kilo-feathers-v2/`.

(Not needed since 2026-12-27, see RUNBOOK 6e:) meta.json also holds `facebook_caption` (spoken to parents, 2 short lines, 3 hashtags) and `facebook_first_comment` (one easy question).

It also holds `tiktok_caption` and `instagram_caption` (owner's request, 2026-12-24). The owner posts on both by hand: write the captions and send them with the video, but never post there. Speak to parents.
- TikTok: the question plus one line that makes people pick, 1-2 emoji, at most 5 hashtags. **Always include #quiz** (owner's request, 2026-12-27) and #kidsstories4u; the rest name the real subject.
- Instagram: the question first, a blank line, "ask your kids" in fresh words, a reason to send it to someone, 5 hashtags.
- Do not give away the answer. Remind the owner to switch on the AI label (the narrator is an AI voice).

## Weekend: one 10-minute video, public on Sunday

**A documentary every Sunday (owner's decision, 2026-12-25), public at 10:00 am, YouTube only: one educational topic told as a story with Ollie, at least 10:00 long, calm narrator, chapter cards, name labels, gentle jokes. No quizzes, no recap. Every fact checked. A new topic each week. Reference: episodes/2026-12-27-deepest-dive. The compilation format below is retired; use it only if the owner asks for it.**

"Ollie's Week of Fun Facts #N", made on Saturday together with Sunday's Short. It must run **at least 10:00**.
- All of the week's Shorts, each followed by a "Who remembers?" quiz round (`quiz` in plan.json, see tools/compile.py): question, thinking time, answer, one new sentence of explanation.
- If it is under 10:00, add more quiz rounds or a new fact. Never slow the video down, repeat a clip or add empty waiting time.
- Every extra fact is checked against a source, like the Shorts.
