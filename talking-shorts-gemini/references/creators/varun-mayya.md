# Varun Mayya — style file

Measured from 20 of their Shorts (frames at 10 fps, audio loudness, silence, face position). Use it to clone the **technique** — never their face, logo, voice, catchphrases or show name.

## Numbers to hit
- Length: about 77.9 s (their range 47.0–123.7 s)
- Pace: about 18.0 visual changes per minute — a new shot every ~3.22 s; first change at ~1.9 s
- Dead air: 0.0% of the runtime (cut every pause)
- Loudness: about -12.2 LUFS
- Presenter on screen: ~54% of the time, face centre at 53% down the frame
- Max time without the presenter (plan `max_cutaway`): 6 s

## Layout
## Exact layout (measured at full resolution; fractions of a 1080×1920 frame)
- **Split:** evidence/footage fills the top half (y 0–50%, edge to edge, cropped to fill); presenter fills the bottom half (y 50–100%).
- **Caption:** small white sans ~37 px on a dark rounded chip (rgba(0,0,0,.82), 10 px radius), sitting on the seam at y ~47.5%; face-only shots at y ~70%.
- **Name super:** big white serif (~130 px, Newsreader/Playfair weight 600) left-aligned at y ~40%, over the bottom of the top half ("Satya Nadella").
- **Full-screen source:** tweet, article or logo on pure black, fitted (not cropped); tweets get a black text-selection highlight on the key sentence.
- **Plan:** `"type":"panel"` (+ `"title"` for the name super, `"variant":"full"`), captions `{"mode":"chip","group":3}`.

### Summary
Two modes that alternate every 2–4 s: (1) **source insert full frame** — tweet, article, product UI, launch footage — with one short white lowercase caption low-centre; (2) **evidence top / presenter bottom** split, presenter in a dark room filling the lower half.

## Hook (first 3 s)
Opens on the evidence, not the face: a bold condensed title chip (white or yellow, ALL CAPS, 2–3 words like "ONE-CLICK…", "STARSHIP", "$44M") over the first visual, then cuts to him within ~2.5 s.

## Captions
Small white lowercase words, one short phrase at a time, sitting just below the visual; no boxes. Title chips only in the hook.

## Graphics and evidence
Real screenshots and footage as proof, a single big number card on black, logos, simple line diagrams on black. Almost no illustration.

## Sound
Constant speech, zero pauses; low tense bed; whoosh on each insert.

## The feel
Prove every claim on screen; keep his face in for the "why it matters" lines.

## Render preset
`"creator": "varun-mayya"` in the plan uses the `mono` preset in `scripts/build.py`. Dominant colours measured: #101010, #f0f0f0, #303030, #505050, #b0b0b0.

## Observed compositions (from the shot index)
- archived speaker and presenter split
- bottles above presenter
- broad promise over result and face
- centered dialog over orange desktop
- clue cards arranged around center
- dark modal with dimmed background
- diagram above presenter
- finger points to map control
- floating agent character with surrounding icons
- four icons above headline and face
- gameplay card above presenter
- isolated system panel on black
