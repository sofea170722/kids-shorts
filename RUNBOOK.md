# Daily Short — runbook

Channel: KidsStories4u (YouTube channel id UCzF6q8PcKRiz9KDM4EiaNlg), Made for Kids, ages 6–9, English.

1. `sh tools/setup.sh`
2. Pick today's theme from `topics.md` (weekday, Malaysia time) and the first unused topic. Check the facts against reliable sources; skip any topic that can't be confirmed.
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
7. Send the video and its title/description to the owner and ASK for approval. Upload only after a clear yes.
8. Upload with Zapier YouTube "Upload Video": the raw URL as video, category 27 (Education), made_for_kids true, privacy public, language en.
9. Add the new video to its theme playlist with Zapier YouTube "Add Video to Playlist":
   - Animals & nature → Animal Fun Facts for Kids (PLfZNTAcRk1BU)
   - Fun science → Fun Science for Kids (PLVvUZWatj4BQ)
   - Maths & counting, Words & spelling → Maths & Words for Kids (PLQ0Lq_TVlAVc)
   - Friday quiz → the playlist of the quiz's subject
10. Add the row to `log.md`, strike the topic in `topics.md`, put the youtube_id in `meta.json`, commit and push.
