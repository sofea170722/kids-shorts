# Daily Short — runbook

**Read STYLE.md first (owner's choice, 2026-12-24). It sets the style of every daily video and the 10-minute weekend video, and wins where it differs from this file.**

Channel: KidsStories4u (YouTube channel id UCzF6q8PcKRiz9KDM4EiaNlg), Made for Kids, ages 6–9, English.

**Schedule (owner's choice, 2026-12-23): each Short is made the afternoon BEFORE its release day and goes public at 9:00 am Malaysia time.** The run starts about 4:10 pm, just after YouTube's daily upload limit resets (midnight Pacific = 4 pm Malaysia, 3 pm from mid-March to early November). "Release day" below means tomorrow; use it for the theme, the folder date and the log.

1. `sh tools/setup.sh`
1b. Read PLAYBOOK.md and follow it: it defines the host (Ollie the Octopus), the structure and the quality bar.
2. Pick the release day's theme from `topics.md` (tomorrow's weekday, Malaysia time) and the first unused topic. Check the facts against reliable sources; skip any topic that can't be confirmed.
2b. **Storybook 3D is the default look (owner's choice, 2026-12-23).** Thin ink outlines, flat two-tone shading, bright simple colours, one main object on a pale surface, softly blurred outdoor background. The older soft 3D look (`episodes/2026-12-22-snail-nap/`, kit3d.js only) is the fallback if this one breaks (then tell the owner).
   - Pattern: `samples/toon-socks/` (the first 10 s of the socks story; for the "Count by 2s with socks" episode you may continue from it). The folder needs `scene3d.js` (`export default (canvas,w,h) => update(t)`, may be async), `render.py`, `lines.json`, `sfx.json`, `meta.json`.
   - `tools/toon3d.js`: `toonStage` (outlines, blurred `S.bg` scene), `paint(color, {shine, vc, map, side})` for every surface, `seaside(S)` background and `deck(S)`, `ToonOllie` (cute version chosen by the owner 2026-12-23: his classic eyes = white with a big black pupil and sparkles, no eyelids; round head, blush, chubby arms; keep the eyes the default size; `squeeze` above 0.75 gives happy closed eyes; about 2.5 tall; look, open, squeeze, blink, brow, worry, mouth mw/mo/ms, sq, rise, turn, tilt, armL/armR, wave), `Eye`, `Mouth`, `sign` (numbers and words), `arrow`, `sock`, `Cat`. Model each day's objects fresh with `paint` and add generally useful ones to the kit. Vary the place too: build other backgrounds in `S.bg` (garden, kitchen window, playground, snowy hill). Never copy another channel's objects or scenery.
   - Objects on layer 1 get no outline (blush, painted-on spots); layer 2 is drawn on top of everything (signs). Cut objects open to show the inside; use `arrow` for pushes and pulls.
   - Acting: a small wind-up before each move, overshoot and settle after it, Ollie's eyes always on what matters. Time every action to the word it belongs to (`python3 tools/narrate.py` writes the word times next to the wav as .json).
   - `update(t)` must depend only on t (seeded `rng`, no Math.random). Keep the top (y 230-430 of 1920) clear for captions, the main object in the middle, and nothing important at the left or right edge or hidden behind a sign.
   - Watermark: `main3d` draws a small "KidsStories4u" at the bottom left of every frame (owner's request, 2026-12-24). Keep that corner (x 0-370, y 1665-1725 of 1920) free of signs and important action, and check it in the stills.
   - Captions: `story_captions(c, t)` in render.py follows the voice word by word; add `pill`/`countdown` only for the quiz.
   - Stills: `W3D=540 node tools/render3d.js <episode dir> still <prefix> t1 t2 ...`; check at least one still per line of narration.
   - Build: `W3D=900 sh tools/build.sh <episode dir>` in the background with nohup and check on it; it takes about 1 s per frame (25-30 minutes for 55 s), longer than one command may run. If time is short use W3D=720.
3. Create `episodes/YYYY-MM-DD-slug/` with `render.py`, `lines.json`, `sfx.json`, `meta.json` (pattern: see 2b).
   - Write a NEW scene plan and NEW drawing code each day: own characters/backgrounds, different layouts and jokes. Do not reuse an earlier episode's scenes with words swapped — YouTube does not pay for templated, mass-produced videos.
   - No copyrighted or known characters, no real people. Keep captions between y=230 and y=1450 and away from the right edge (Shorts buttons).
   - 45–60 seconds, told in the "But... So you..." way described under Storytelling in PLAYBOOK.md.
   - Narration: short sentences a 6-year-old understands.
   - Narration: calm, clear and playful, spoken to "you" (see Storytelling in PLAYBOOK.md; it replaces the old "Hey friends!" style). Use "..." for a small suspense pause.
     **Emotion (owner's request, 2026-12-24):** give EVERY line in lines.json a "mood" that fits its story moment: curious, excited, surprised, proud, playful, worried, sad, secret, sleepy, neutral. Put *stars* around the one word to stress (0-2 per line). Change mood as the story turns (worried at "But...", curious at questions, excited at the fix, proud at "Congratulations", secret or sleepy for soft jokes); avoid the same mood more than 3 lines in a row. Example: {"text": "But the sky goes *dark*.", "mood": "worried", "at": 5.9}. Same Voice A always. The strong version is the default (EXPRESSION 1.6 in narrate.py, chosen by the owner 2026-12-24 after comparing samples); leave it unless the owner asks. If one line comes out unnatural, lower only that line with "strength": 0.6. Run narrate.py first, then time the pictures to the words, since moods change the pace. Match Ollie's face to the mood.
     Leave breathing room: at least 0.4 s between lines. Channel narrator: ALWAYS voice af_heart ("Voice A", chosen by the owner), speed 0.95 — set both in meta.json.
4. Draw stills (see 2b) and look at them before the full render.
5. `W3D=900 sh tools/build.sh episodes/YYYY-MM-DD-slug` → `videos/YYYY-MM-DD-slug.mp4`
6. Commit and push to `main`. The file is then at
   `https://raw.githubusercontent.com/sofea170722/kids-shorts/main/videos/YYYY-MM-DD-slug.mp4`
6b. Write the title, description, hashtags and tags (put them in meta.json):
   - Title: under 70 characters, the hook plus one emoji, ending "| Fun Facts for Kids" (or "| Kids Quiz", "| Maths for Kids" etc.). At most ONE hashtag in the title.
   - Description: 2 short lines on what kids learn, then "A new fun fact every morning on KidsStories4u!", then a blank line, then 8–12 hashtags on one line, in this order:
     a) 3 hashtags that matter most (YouTube shows up to 3 above the title): #Shorts plus the theme tag plus the topic tag, e.g. #Shorts #AnimalFacts #Octopus
     b) channel set: #KidsLearning #FunFactsForKids #EducationalVideos #KidsStories4u
     c) theme set — Science: #ScienceForKids #STEMforKids | Animals: #AnimalFactsForKids #NatureForKids | Maths: #MathForKids #CountingForKids | Words: #SpellingForKids #EnglishForKids | Quiz: #KidsQuiz #BrainTeasersForKids
     d) 1–3 topic tags naming the real subject (#OceanAnimals, #Rainbow, #Fractions ...)
   - Every hashtag must describe this video. Never add trending or unrelated hashtags, never more than 15 (YouTube ignores ALL hashtags past 60 and can remove videos with misleading ones), no spaces or symbols inside a hashtag.
   - Tags field (not hashtags): 8–12 search phrases parents type, e.g. "octopus facts for kids", "animal facts for kids", "science for kids", "educational shorts for kids", "fun facts for kids".
6c. Write the TikTok and Instagram captions described in STYLE.md (owner's request, 2026-12-24). The owner posts there by hand; do not post for them.
7. Send the video FILE and its title/description/hashtags/tags to the owner and ASK for approval. Upload only after a clear yes.
8. As soon as the owner says yes, upload as **private with Composio** (owner's choice, 2026-12-23; its YouTube connection is KidsStories4u, channel id UCzF6q8PcKRiz9KDM4EiaNlg). One try, at most one retry, and look at the channel's uploads list for a duplicate before the retry. Never make test uploads or open empty upload sessions: they leave a blank private video on the channel and use up limits.
   - **TWO YouTube accounts are connected in Composio since 2026-12-25: EngineeringGeeks4U (the default!) and KidsStories4u (`youtube_news-wese`).** Every Composio YouTube tool call must name the account: `account: "youtube_news-wese"` (in the workbench: `run_composio_tool(slug, args, account='youtube_news-wese')`). The answer must show channelId UCzF6q8PcKRiz9KDM4EiaNlg. `proxy_execute` / COMPOSIO_PROXY_EXECUTE cannot name an account and used EngineeringGeeks4U, so do not use them for YouTube: send the videos.update calls (steps d and 8b) and the duplicate check with Zapier "Make API Mutating Request" / "Make API GET Request" (Zapier is linked to KidsStories4u; tested 2026-12-25). If a private KidsStories4u video is missing from a list, you are on the wrong account.
   a. COMPOSIO_SEARCH_TOOLS ("upload a video to a YouTube channel") gives the session id; check the YouTube connection is active and is KidsStories4u.
   b. COMPOSIO_REMOTE_WORKBENCH: download the raw GitHub URL of the video to /home/user/, then `upload_local_file(path)`; its result holds the `s3key`. (Tested 2026-12-23, works.)
   c. YOUTUBE_MULTIPART_UPLOAD_VIDEO through COMPOSIO_MULTI_EXECUTE_TOOL: title, description, tags, categoryId "27", privacyStatus "private", videoFile {name, mimetype "video/mp4", s3key}. Note the video id. (Worked first time on 2026-12-24 at 4:05 pm, together with steps d, e and 8b through COMPOSIO_PROXY_EXECUTE, endpoint https://www.googleapis.com/youtube/v3/videos with `part` as a query parameter. Processing took about a minute.)
   d. The upload tool has no Made for Kids or language field, so set them with a videos.update call: PUT https://www.googleapis.com/youtube/v3/videos?part=snippet,status, body id + snippet {title, description, tags, categoryId "27", defaultLanguage "en", defaultAudioLanguage "en"} + status {privacyStatus "private", selfDeclaredMadeForKids true, embeddable true, license "youtube", publicStatsViewable true} (COMPOSIO_PROXY_EXECUTE, or Zapier "Make API Mutating Request").
   e. Read the video back: right channel, private, madeForKids true, tags are separate tags. **Never make a video public unless madeForKids reads true.**
   - If Composio is missing from the run, not connected, or fails: do not fall back to the Zapier upload by yourself. Send the owner the video and a caption text file, with a push notification, and ask them to upload in YouTube Studio with Visibility > Schedule, 9:00 am on the release day. Then only steps 9 and 10 remain.
   - Composio's YouTube app has a shared limit too: 8,000 uploads a day for all its users. It was used up at 10:33 am Malaysia time on 2026-12-24 (429, quota_limit defaultVideoInsertPerDayPerProject) and resets at 4 pm (3 pm in US summer time). So upload in the evening right after approval, never in the morning. On this 429 do not retry before the next reset.
   - Zapier's upload is the old way: 5 uploads per 24 hours on a Free or Trial plan, plus a daily limit shared by all its users (429). Zapier is still fine for reading the channel and for playlists.
8b. At 9:00 am Malaysia time on the release day, make it public with a videos.update call: PUT https://www.googleapis.com/youtube/v3/videos?part=status, body id + status {privacyStatus "public", selfDeclaredMadeForKids true, embeddable true, license "youtube", publicStatsViewable true}. This is not an upload, so upload limits do not apply. Set it up with send_later in the same session. If Composio answers 403 quotaExceeded (its shared YouTube quota was used up on the morning of 2026-12-25), read the video and add the playlist with Zapier. **Better (worked 2026-12-24 for three videos): put `publishAt` (RFC3339 UTC, 01:00:00Z = 9:00 am MYT) next to privacyStatus "private" in the step 8d call; YouTube then publishes it by itself, and the 9:06 message only checks it and adds the playlist.** Read the video back and check it says public and made for kids. If approval comes after 9 am, do step 8 and then this step straight away.
9. Once it is public, add the new video to its theme playlist with Zapier YouTube "Add Video to Playlist":
   - Animals & nature → Animal Fun Facts for Kids (PLfZNTAcRk1BU)
   - Fun science → Fun Science for Kids (PLVvUZWatj4BQ)
   - Maths & counting, Words & spelling → Maths & Words for Kids (PLQ0Lq_TVlAVc)
   - Friday quiz → the playlist of the quiz's subject
10. Add the row to `log.md`, strike the topic in `topics.md`, put the youtube_id in `meta.json`, commit and push.

10b. On Sundays, also do the weekly check described in PLAYBOOK.md.

## Sundays: weekly compilation (long-form, for watch hours and TV viewing)
**Before starting, look under "Compilations" in log.md: if the coming Sunday is already there, do not make it again. (Sunday 2026-12-27 is done, approved and scheduled.)**
GitHub refuses files over 100 MB: if the result is bigger, re-encode with `-c:v libx264 -preset medium -tune animation -crf 27 -c:a copy` (185 MB became 91 MB, still sharp).
Besides the daily Short, on Sundays also build "Ollie's Week of Fun Facts #N" (N = number of compilations in log.md + 1):
1. Take the Shorts uploaded in the last 7 days (from log.md; at least 4, else skip this week and say so).
2. Write plan.json (format: top of tools/compile.py; example: episodes/2026-12-27-week-1/plan.json) in episodes/YYYY-MM-DD-week-N/: an intro that opens on the week's best questions (no greeting), link lines and at least one "Who remembers?" quiz per Short, and a friendly outro. The result must be at least 10:00 long; the tool stops if it is not.
3. `python3 tools/compile.py episodes/YYYY-MM-DD-week-N/plan.json videos/YYYY-MM-DD-week-N.mp4`, look at a few frames, commit and push.
4. Title: "Ollie's Week of Fun Facts #N 🐙 | <2-3 topics> | Learning Videos for Kids". Description: "Your child will learn: ..." with one line per fact, timestamps (00:00 Intro, then each card's start), "A new fun fact every day on KidsStories4u!", then hashtags per the rules (no #Shorts; use #KidsLearning #EducationalVideosForKids #FunFactsForKids + theme/topic tags).
5. Send it to the owner together with the day's Short and ask for approval of each separately. After a yes, upload it like a Short (same settings, category 27, made_for_kids true, public), add it to every playlist whose theme it contains, and log it in log.md under "Compilations".
