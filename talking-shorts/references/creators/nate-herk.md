# Nate Herk — style file

Measured from 20 of their Shorts (frames at 10 fps, audio loudness, silence, face position). Use it to clone the **technique** — never their face, logo, voice, catchphrases or show name.

## Numbers to hit
- Length: about 60.1 s (their range 32.0–118.3 s)
- Pace: about 23.8 visual changes per minute — a new shot every ~2.38 s; first change at ~2.4 s
- Dead air: 0.0% of the runtime (cut every pause)
- Loudness: about -14.4 LUFS
- Presenter on screen: ~66% of the time, face centre at 68% down the frame
- Max time without the presenter (plan `max_cutaway`): 4 s

## Layout
## Exact layout (measured at full resolution; fractions of a 1080×1920 frame)
- **Split (most of the Short):** evidence panel x 9–91%, y 11–47%; presenter window full width from y 61.5% to the bottom, top corners rounded (~97 px), straight bottom.
- **Background behind the panel:** soft blurred light room (#ECEAE6 → #E3E0DB) or near-black navy (#0B0F17) for dark UI cards.
- **Caption:** ONE word at a time, ALL CAPS, condensed italic serif, ~100 px (9.2% of width), centred at y 49–54% between panel and face; black on light, white with shadow on dark; key word orange #E8733A. Face-only shots: white caption at y ~74% over the chest.
- **Hook title:** top at y 8%: bold sans line (~69 px, black) + under it a pink #E5487C (or orange) filled box with white italic serif (~84 px).
- **Cards:** white rounded (~30 px radius) with soft shadow; dark cards #12161F with a 3 px blue #3B82F6 glowing border; highlight rings pink/orange round key UI values; big numbers black box with white ~140 px bold.
- **Full-screen graphic:** card at y 16–66%, caption at y ~72–86%.
- **Plan:** `"type":"panel"` (+ `"variant":"full"`, `"dark":true`, `"title"`, `"title_box"`, `"card"`), captions `{"mode":"nate","group":1}`.

### Summary
**Graphic panel on top (~55%)**, presenter bottom (face around 68% down) against a dark studio wall. The panel swaps every 2–3 s: white UI cards, big $ numbers, colourful headline cards (lime/purple), tweets, terminal shots.

## Hook (first 3 s)
Top panel shows the payoff (e.g. "GTA 6 clipping factory", "$294,638") while he says the first line; cut inside 2.5 s.

## Captions
ONE WORD at a time, ALL CAPS, **italic white serif with shadow**, centred between panel and face.

## Graphics and evidence
Clean white rounded cards with UI mock-ups, salary/number cards, purple-lime "Wrapped" style cards, red pixel icons for warnings.

## Sound
Fast (24 cuts/min), zero pauses, punchy pops per card.

## The feel
Agency/AI-automation energy; one idea per card; numbers huge.

## Render preset
`"creator": "nate-herk"` in the plan uses the `nate` preset in `scripts/build.py`. Dominant colours measured: #101010, #f0f0f0, #909090, #d0d0d0, #303030.

## Observed compositions (from the shot index)
- UI steps over presenter
- blue-framed dark dashboard on black
- centered app icon with radial glow
- filmed screen above centered subtitle
- finished game above face
- five rounded scheduling cards
- full-frame gameplay with serif caption
- green payment stamp above presenter
- handheld presenter closes visual argument
- interview close-up with centered keyword
- isolated app icon on cream
- large statistic placed above source card against black
