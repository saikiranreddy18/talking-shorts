# Vaibhav Sisinty playbook: "the template machine"

From 48 Shorts seen as frames, plus three full-quality screen recordings with sound of his Fable 5.2 Shorts. Those were measured with HyperFrames and frame by frame (December 2026), and the items they confirmed are marked **measured**.

## Script (30–35 s for a news Short; 60–150 s for list videos)
- **0–4 s, hook:** the subject plays on screen while he states the surprising claim. "Claude Fable 5.2 made this whole film and it can't even watch it."
- **4–25 s, how it works:** 3–5 beats. Each beat alternates **footage** (the thing itself) and **source text** (the notes, docs or launch post that prove it).
- **About 2 held pull-quotes:** one key fact or number, and one "In X's own words:" line quoted verbatim.
- **Last 5–7 s:** he says the full-video line, then the end card. "That's one of eight things we built… the full video shows all of them plus a free way to try it, linked right below."
- Lists ("6 rules"): a numbered chip per rule, then a checklist screen saying "Three down. Three more in the full video."

## Shoot (A-roll)
- He sits at a desk with a podcast mic, a dark green jacket over a white tee, and a big window behind with soft daylight and a blurred background. Shot mid-shot at eye level.
- A second, closer angle for the ending (full frame, head and shoulders).

## Edit (measured)
- **Layout:** a persistent split for about 80% of the runtime: the top half changes, he stays in the bottom half (mid-shot). The split ends only for the final full-frame line.
- **Panel changes:** each new top panel **pushes in from the right over about 0.3 s** and covers the old one, which keeps playing underneath. Panels change every 2–6 s.
- **Panel label (measured):** small letterspaced uppercase text, top-left, with an orange dot: "● FABLE 5.2 CONTROLLED THESE ROBOTS", "ANTHROPIC · LAUNCH POST", "SUPPORT.CLAUDE.COM · LAUNCH OFFERS", "V0.APP · VERCEL'S APP BUILDER". It names the source of every panel. Use `split.label`.
- **Footage:** shown inside **orange corner brackets** on a dark warm background, not edge to edge (`split.frame: true`).
- **Source text:** real pages (light or dark). Key phrases get an **orange outlined box with a soft orange fill**, sometimes a strike-through on a wrong word. The page fades to dark at the bottom where the captions sit.
- **List chip (measured):** an italic serif orange number plus the rule name on a dark rounded chip, top-left of the panel ("02 Save never for real nevers"). Use `badge` with style `editorial`.
- **Checklist screen:** "Three down. Three more in the full video." in big serif, with a card labelled "SIX RULES · ANTHROPIC'S GUIDE", done items with orange checks and the rest greyed out under "IN THE FULL VIDEO". It **dips to black** into the final face shot. Use `checklist`.
- **Ending:** full frame on the close angle, with a two-level caption over his chest: a small sans line ("All 8 builds inside.") over a big serif line ("+ the free way"). Use `quote` while not split.
- **End card (measured):** a warm dark brown gradient, a small orange letterspaced label ("THE FULL VIDEO · 8 BUILDS"), the long video's thumbnail at about 90% width, "Full video" in white serif, and an orange ↓.
- **Pace:** a top-half change every 2–6 s. The speaker shot itself is rarely cut (almost no jump cuts in the 20 s recordings).

## Captions (measured)
- Over footage panels: a **plain sans caption** (white, medium weight), with the key name in **orange italic serif** ("Claude *Fable 5.2*").
- Over text panels: **italic serif**, lowercase feel, about 2–4 words, swapping on the spoken word. The old caption fades as the new one fades in.
- The font is close to Georgia italic. The skill uses **Newsreader** (free, OFL), the closest open match.
- Captions pause while a pull-quote holds.

## Sound (measured)
- **Voice only.** There's no music bed: silences between sentences fall to about −50 to −90 dB. There's no whoosh or pop on panel changes either: the sound is near silent at each slide. Set `sfx: false` and no `music`.

## Look
- `style: editorial`, `accent: "#E8875A"` (his orange for Claude topics; lime #C8FF2E for his general list videos).

## What to ask the user for
- The A-roll: desk with a mic, window light, mid-shot, plus a closer angle for the ending if possible.
- Footage of the thing itself: the official demo video or the user's own screen recording.
- Links to the source pages. The skill captures them with outlined highlights.
- The long video's thumbnail and link for the end card.
