# Nick Automates — style file

Measured from 20 of their Shorts (frames at 10 fps, audio loudness, silence, face position). Use it to clone the **technique** — never their face, logo, voice, catchphrases or show name.

## Numbers to hit
- Length: about 39.1 s (their range 26.3–47.6 s)
- Pace: about 16.4 visual changes per minute — a new shot every ~3.34 s; first change at ~2.9 s
- Dead air: 0.0% of the runtime (cut every pause)
- Loudness: about -16.0 LUFS
- Presenter on screen: ~68% of the time, face centre at 74% down the frame
- Max time without the presenter (plan `max_cutaway`): 4 s

## Layout
## Exact layout (measured at full resolution; fractions of a 1080×1920 frame)
- **Background:** light grey graph paper #ECECEA, 54 px grid at ~5% black, faint large arcs.
- **Screen panel:** x 8–92%, y 25.5–50.5%, 12 px radius, soft shadow, **Figma-style blue selection box** (#2F6BFF, 2 px) with 8 white square handles.
- **Presenter window:** x 10–90%, y 70% to bottom, same blue selection box + handles.
- **Caption:** bold sans ~80 px (7.4% of width), black lowercase, centred at y 54.5–59%; the key word in a blue #2F6BFF rounded box with white text. Face-only shots: white caption at y ~66%.
- **Hook title:** at y 13.5%: black bold sans line (~63 px) + blue rounded box with white bold text under it.
- **Dark variant:** blurred dark background, screen card with blue glow border, caption white at y ~86%.
- **Plan:** `"type":"panel"` (+ `"title"`, `"title_box"`, `"variant":"full"`), captions `{"mode":"nick","group":2}`; mark the blue word with `*word*` in the transcript text.

### Summary
Light-grey clean look: **browser / app screen recording on top**, presenter at the bottom (face ~74% down) in front of a light wall. Occasional full-face close-up for emphasis.

## Hook (first 3 s)
Blue rounded pill headline at the very top ("Claude can now design websites") over a real screen of the result.

## Captions
Small lowercase words with the **key word in a blue highlight box**.

## Graphics and evidence
Real product screens, numbered skill/step lists, logos; everything flat and bright.

## Sound
Calm, quick; soft clicks; no music or very light.

## The feel
Show the tool working; light theme, one blue accent.

## Render preset
`"creator": "nick-automates"` in the plan uses the `nick` preset in `scripts/build.py`. Dominant colours measured: #f0f0f0, #101010, #d0d0d0, #909090, #7030d0.

## Observed compositions (from the shot index)
- asset browser with image thumbnails
- bright design mockup on pale grid
- compact code window above centered subtitle
- dark command interface over presenter
- dollar figure in black card above presenter
- finished game above framed presenter
- hook list expanded to full canvas
- interface enlarged with single caption below
- labeled search result above presenter
- motion example above presenter
- pale interface with purple header above presenter
- phone capture centered on purple grid
