# Construction videos: what works, and how we do it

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
`skyscraper/` is the pattern: `lines.json` (script and caption phrases), `scene3d.js` (3D scene, cameras, labels), `audio.py` (music and effects), `build.sh`. Narration comes first and all pictures are timed to its words.

## Topic ideas
1. Suspension bridge: a plank sags, add cables, towers, anchors, stiff deck against the wind
2. Tunnel under a river: mud caves in, add a shield, lining rings, pressure, pumps
3. Earthquake-safe house: it slides and cracks, add bolts, cross-bracing, base isolators
4. Dam: water pushes it over, add weight, an arch, a drain, a spillway
5. Road that lasts: ruts and potholes, add layers, drainage, a curved top, steel bars
6. Lighthouse in the sea: waves knock it down, add interlocking stones, a curved base, a rotating lens
