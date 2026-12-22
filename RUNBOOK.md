# Daily Short — runbook

Channel: KidsStories4u (YouTube channel id UCzF6q8PcKRiz9KDM4EiaNlg), Made for Kids, ages 6–9, English.

1. `sh tools/setup.sh`
1b. Read PLAYBOOK.md and follow it: it defines the host (Ollie the Octopus), the structure and the quality bar.
2. Pick today's theme from `topics.md` (weekday, Malaysia time) and the first unused topic. Check the facts against reliable sources; skip any topic that can't be confirmed.
2b. **3D is the default look (owner's request, 2026-12-22).** Make every new Short in 3D; the 2D way below is only a fallback if 3D rendering is broken (then tell the owner).
   - Pattern: `episodes/2026-12-21-blue-sky-3d/`. The folder needs `scene3d.js` (3D world, `export default (canvas,w,h) => update(t)`), `render.py` (captions only, `main3d(captions, sys.argv)`), `lines.json`, `sfx.json`, `meta.json`.
   - `tools/kit3d.js` has the stage, sky, lights, 3D Ollie (raise a tentacle, talk, look, sunglasses, helmet), sea, lifebuoy, clouds, sun, tubes and light waves. Model the day's topic characters and places fresh in `scene3d.js`; do not reuse the sky episode's scenes. Add generally useful parts to the kit.
   - `update(t)` must depend only on t (seeded `rng`, no Math.random). Move the camera in each scene, keep Ollie in the lower middle, and leave the top (y 230-620 of 1920) clear for captions.
   - Stills: `W3D=540 node tools/render3d.js <episode dir> still <prefix> t1 t2 ...`. White objects on a pale sky disappear and lights above the kit's levels blow out to white: check for both.
   - `sh tools/build.sh <episode dir>` renders the 3D layer, captions and sound. It takes about 6 minutes for 39 s, so run it in the background or with a 10-minute timeout.
3. Create `episodes/YYYY-MM-DD-slug/` with `render.py`, `lines.json`, `sfx.json`, `meta.json` (copy the octopus folder as a pattern).
   - Write a NEW scene plan and NEW drawing code each day: own characters/backgrounds, different layouts and jokes. Do not reuse the octopus scenes with words swapped — YouTube does not pay for templated, mass-produced videos.
   - No copyrighted or known characters, no real people. Keep captions between y=230 and y=1450 and away from the right edge (Shorts buttons).
   - 25–40 seconds: hook in the first 2 seconds, 3–4 facts, end with a one-question quiz.
   - Narration: short sentences a 6-year-old understands; each line's `at` time matches its caption.
   - Make the narration warm and human, never flat: talk TO the child ("Hey friends!", "Guess what?", "Can you believe it?"),
     use exclamation and question marks, "..." for a little suspense pause, and CAPITALS on the one word to stress.
     Leave breathing room: at least 0.4 s between lines. Channel narrator: ALWAYS voice af_heart ("Voice A", chosen by the owner), speed 0.95 — set both in meta.json.
4. Draw stills (`python3 render.py still t1 t2 ...`) and look at them before the full render.
5. `sh tools/build.sh episodes/YYYY-MM-DD-slug` → `videos/YYYY-MM-DD-slug.mp4`
6. Commit and push to `main`. The file is then at
   `https://raw.githubusercontent.com/sofea170722/kids-shorts/main/videos/YYYY-MM-DD-slug.mp4`
6b. Write the title, description, hashtags and tags (put them in meta.json):
   - Title: under 70 characters, the hook plus one emoji, ending "| Fun Facts for Kids" (or "| Kids Quiz", "| Maths for Kids" etc.). At most ONE hashtag in the title.
   - Description: 2 short lines on what kids learn, then "A new fun fact every evening on KidsStories4u!", then a blank line, then 8–12 hashtags on one line, in this order:
     a) 3 hashtags that matter most (YouTube shows up to 3 above the title): #Shorts plus the theme tag plus the topic tag, e.g. #Shorts #AnimalFacts #Octopus
     b) channel set: #KidsLearning #FunFactsForKids #EducationalVideos #KidsStories4u
     c) theme set — Science: #ScienceForKids #STEMforKids | Animals: #AnimalFactsForKids #NatureForKids | Maths: #MathForKids #CountingForKids | Words: #SpellingForKids #EnglishForKids | Quiz: #KidsQuiz #BrainTeasersForKids
     d) 1–3 topic tags naming the real subject (#OceanAnimals, #Rainbow, #Fractions ...)
   - Every hashtag must describe this video. Never add trending or unrelated hashtags, never more than 15 (YouTube ignores ALL hashtags past 60 and can remove videos with misleading ones), no spaces or symbols inside a hashtag.
   - Tags field (not hashtags): 8–12 search phrases parents type, e.g. "octopus facts for kids", "animal facts for kids", "science for kids", "educational shorts for kids", "fun facts for kids".
6c. Also write an Instagram Reel caption for PARENTS (Instagram is 13+): the hook with 1–3 emoji, one line inviting the parent to ask their child the quiz question, "New 30-second fun fact for kids every evening. Full videos on YouTube: KidsStories4u (link in bio)", then 8–10 hashtags: #FunFactsForKids #KidsLearning #EducationalVideos #ParentingTips #HomeschoolMalaysia #KidsActivities #LearningIsFun plus the theme and topic tags. It is posted to @kidsstories4u automatically in step 9b, after the owner approves the YouTube upload.
7. Send the video FILE (so the owner can save and share it to Instagram) and its title/description/hashtags/tags and the Instagram caption to the owner and ASK for approval. Upload only after a clear yes.
8. Upload with Zapier YouTube "Upload Video": the raw URL as video, category 27 (Education), made_for_kids true, privacy public, language en.
9. Add the new video to its theme playlist with Zapier YouTube "Add Video to Playlist":
   - Animals & nature → Animal Fun Facts for Kids (PLfZNTAcRk1BU)
   - Fun science → Fun Science for Kids (PLVvUZWatj4BQ)
   - Maths & counting, Words & spelling → Maths & Words for Kids (PLQ0Lq_TVlAVc)
   - Friday quiz → the playlist of the quiz's subject
9b. Post the same video as an Instagram Reel to @kidsstories4u (Instagram business account id 17841478691118834, linked through the "Test" Facebook Page) with Zapier Instagram for Business "Publish Video": the raw GitHub URL as the video, the 6c caption, posted as a Reel. This is covered by the owner's yes for the YouTube upload. If the Reel fails, tell the owner and send the file + caption so they can post it by hand.
10. Add the row to `log.md` (with the Reel permalink if posted), strike the topic in `topics.md`, put the youtube_id and instagram_permalink in `meta.json`, commit and push.

10b. On Sundays, also do the weekly check described in PLAYBOOK.md.

## Sundays: weekly compilation (long-form, for watch hours and TV viewing)
Besides the daily Short, on Sundays also build "Ollie's Week of Fun Facts #N" (N = number of compilations in log.md + 1):
1. Take the Shorts uploaded in the last 7 days (from log.md; at least 4, else skip this week and say so).
2. Write plan.json (see tools/compile.py): a warm intro naming 2–3 of the week's highlights, one narrated "link" line per Short that teases it as a question ("Next... can YOU guess which bird is pink?"), and a friendly outro. Put it in episodes/YYYY-MM-DD-week-N/plan.json.
3. `python3 tools/compile.py episodes/YYYY-MM-DD-week-N/plan.json videos/YYYY-MM-DD-week-N.mp4`, look at a few frames, commit and push.
4. Title: "Ollie's Week of Fun Facts #N 🐙 | <2-3 topics> | Learning Videos for Kids". Description: "Your child will learn: ..." with one line per fact, timestamps (00:00 Intro, then each card's start), "A new fun fact every day on KidsStories4u!", then hashtags per the rules (no #Shorts; use #KidsLearning #EducationalVideosForKids #FunFactsForKids + theme/topic tags).
5. Send it to the owner together with the day's Short and ask for approval of each separately. After a yes, upload it like a Short (same settings, category 27, made_for_kids true, public), add it to every playlist whose theme it contains, and log it in log.md under "Compilations".
