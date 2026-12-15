# Adding a new inspiration creator

A creator marked `"studied": 0` in `creators.json` has no preset yet. Study them before editing in their style. Never guess a creator's style.

## Collect frames (about 5 minutes per creator, in the user's Chrome)
1. Open a tab on a light page of the same site: `https://www.youtube.com/robots.txt`. Heavy YouTube pages freeze when scripts run in them.
2. Get the Shorts IDs: fetch `/@handle/shorts` and collect the `"/shorts/<11-char id>"` matches (48 come back; scroll the real page for more).
3. For each ID, fetch `/shorts/<id>` and keep the title, `lengthSeconds` and `playerStoryboardSpecRenderer.spec`. Save to `localStorage` after every Short, so a tab reload loses nothing.
4. The spec's last level gives 101×180 frames, one per second, in 3×3 sprite sheets. Lay out about 18 evenly spaced frames per Short as CSS sprite tiles, 4 Shorts per screen, and screenshot each screen. Wait for the sprite images to load first.
5. Keep the Chrome window in front and un-minimized, because Chrome stops painting covered windows and screenshots hang.

## What to note for each creator
- The hook in the first 0–4 s: split screen, headline bar, card, or full cutaway.
- Speaker presence: always, alternating, or mostly cutaways. How long the longest cutaway lasts.
- Card zones (above the head, beside, chest, lower) and the card look (white rounded, glass, dark UI).
- Caption style: chips, editorial serif, bold one-word, yellow fact boxes, or none.
- The data graphics they use: counters, gauges, bars, maps, waffles.
- List devices (badges, numerals), the end card, the palette and fonts, and the pace (seconds per visual).

Then add the creator to `creators.json` with `studied`, `style` (reuse a preset or add one to `STYLES` in `build.py`), `look`, `hook`, `body`, `captions`, `end`, `pace_s` and `max_cutaway`, and add a section to `creator-patterns.md`.
