# The new style (owner's choice, 2026-12-24)

Every daily video uses this, one new video a day for YouTube and the Facebook page. Reference episode: `episodes/2026-12-25-kilo-feathers/`. Where this differs from RUNBOOK.md or PLAYBOOK.md, this file wins. Facts, safety, approval and upload rules there still apply.

1. **First frame = the question.** Two title lines at the top from frame 0 (they are also the cover), while the voice asks it. No "Hey friends", no logo, no introduction.
2. **A question a child would ask, that a grown-up may get wrong.** Child and parent watch together, so line 3 can tease the grown-ups ("Even grown-ups get this wrong"). Do not use the same tease two days running.
3. **Pick an answer.** A 3-2-1 countdown before the reveal, with both choices on screen.
4. **Show it, don't tell it.** One big object does the explaining (a scale, a clock, a jar). Ollie tries the obvious answer, it fails, then the real one works.
5. **The answer in one short sentence**, with a sign or number on screen.
6. **End line for sharing:** "So... who will you ask next?" or a fresh version of it, then one small visual joke. No "like and subscribe".
7. 40-55 seconds, storybook 3D look, Voice A, a mood on every line, all captions from the voice.
8. New topic, new scene, new joke each day. Never the same scene with other words. No re-cuts of old videos.

meta.json also holds `facebook_caption` (spoken to parents, 2 short lines, 3 hashtags) and `facebook_first_comment` (one easy question).

It also holds `tiktok_caption` and `instagram_caption` (owner's request, 2026-12-24). The owner posts on both by hand: write the captions and send them with the video, but never post there. Speak to parents.
- TikTok: the question plus one line that makes people pick, 1-2 emoji, 5 hashtags.
- Instagram: the question first, a blank line, "ask your kids" in fresh words, a reason to send it to someone, 5 hashtags.
- Do not give away the answer. Remind the owner to switch on the AI label (the narrator is an AI voice).

## Weekend: one 10-minute video, public on Sunday

"Ollie's Week of Fun Facts #N", made on Saturday together with Sunday's Short. It must run **at least 10:00**.
- All of the week's Shorts, each followed by a "Who remembers?" quiz round (`quiz` in plan.json, see tools/compile.py): question, thinking time, answer, one new sentence of explanation.
- If it is under 10:00, add more quiz rounds or a new fact. Never slow the video down, repeat a clip or add empty waiting time.
- Every extra fact is checked against a source, like the Shorts.
