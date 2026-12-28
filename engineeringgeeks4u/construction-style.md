# Construction videos: what works, and how we do it

## Which style for which video (owner's rule, 2026-12-28)
- **Construction and civil engineering** (buildings, bridges, tunnels, dams, roads, foundations): the style on this page, with jokes.
- **Everything else** (jet engines, drones, cars, aerospace, robots): keep the earlier channel style, as in `robot-vacuum.mp4` and `drone.mp4`. Do not use this page for those.

## Jokes (construction videos only)
- 2 or 3 per video: one in the first 5 seconds, one on the biggest failure, one near the end.
- Short, dry and said in the same calm voice, 3 to 8 words, right after the failure. Leave half a second for the laugh.
- Let the picture do it too: a character's reaction, a silly label, a sound that lands on the beat.
- The joke comes from the engineering problem and never makes a fact wrong or hides the explanation.
- Nobody gets hurt. No jokes about real disasters, real people, nationalities or workers.
- Write new jokes, never ones taken from other videos.
- Examples: "The tower sinks. Congratulations, you built a basement." / "The walls get so thick, the sofa is the living room." / "Nobody climbs forty floors. Especially not for a forgotten phone."
- Repeat the first joke as a callback in the last line ("You got a skyscraper. Not a basement.").
- Give each joke its own picture gag, drop the music under the line, then a small drum sting.
- `skyscraper-jokes.mp4` is the example. `skyscraper.mp4` is the first version, without jokes.

Notes from a reference Reel about building a backyard pool (about 55 s, watched 2026-12-28).
Learn from its method. Never copy its script, topic, pictures, sound or characters.

## What the reference does
- **Hook, first 3 s:** the naive version works for a moment, then fails on screen.
- **Chain of problems:** every fix creates or reveals the next problem. Order: soil collapses, dirt, germs, then groundwater pushes the shell up.
- **Biggest surprise in the middle:** an empty pool can float. It gets the longest explanation (about 15 of 55 s), with its own cross-section.
- **Real terms, plain reason:** each part is named, then explained by what it does.
- **Ending loops:** it returns to the opening picture, so a replay feels natural.
- **Narration:** one calm voice, about 3 words a second, almost no pauses, spoken to "you".
- **Picture:** soft, clean 3D. One home view of the whole site with the ground cut open, and close-ups of single parts in between. The home view changes a little each time, so progress is easy to see.
- **Captions:** one word at a time in the middle of the screen.

## Our version
- Channel pattern: "[Simple start], but [failure]. So add [part]. [How it works]. Now it's [better], but [next problem]." End: "Congratulations. You got a ..."
- Five problems in 45-55 s. Put the least known one after the middle.
- Always cut the ground open: foundations are half the story.
- Phrase captions with the key word in gold, labels on parts, big red or gold words for failures and numbers.
- One home view that repeats, close-ups between, a new shot every 2-3 s.
- Sound: every impact, creak and gust matches the picture.
- Check every claim before the script is final.

## How to build one
`skyscraper/` (on branch `claude/optimistic-lovelace-czojva`) is the pattern: `lines.json` (script and caption phrases), `scene3d.js` (3D scene, cameras, labels), `audio.py` (music and effects), `build.sh`. Lines with a `joke` name in `lines.json` do not count in the scene's line numbers. Narration comes first and all pictures are timed to its words.

## Topic ideas
1. Suspension bridge: a plank sags, add cables, towers, anchors, stiff deck against the wind
2. Tunnel under a river: mud caves in, add a shield, lining rings, pressure, pumps
3. Earthquake-safe house: it slides and cracks, add bolts, cross-bracing, base isolators
4. Dam: water pushes it over, add weight, an arch, a drain, a spillway
5. Road that lasts: ruts and potholes, add layers, drainage, a curved top, steel bars
6. Lighthouse in the sea: waves knock it down, add interlocking stones, a curved base, a rotating lens
