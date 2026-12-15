# Vaibhav Sisinty — style file

Measured from 20 of their Shorts (frames at 10 fps, audio loudness, silence, face position). Use it to clone the **technique** — never their face, logo, voice, catchphrases or show name.

## Numbers to hit
- Length: about 83.4 s (their range 29.1–154.6 s)
- Pace: about 20.1 visual changes per minute — a new shot every ~2.9 s; first change at ~2.3 s
- Dead air: 0.0% of the runtime (cut every pause)
- Loudness: about -14.2 LUFS
- Presenter on screen: ~89% of the time, face centre at 65% down the frame
- Max time without the presenter (plan `max_cutaway`): 5 s

## Layout
## Exact layout (measured at full resolution; fractions of a 1080×1920 frame)
- **Split:** top 52% is a dark editorial panel (#0B0B0C with a warm radial glow); presenter (seated, mic, blurred office) fills y 52–100%.
- **Label:** orange (#E8875A) spaced caps ~28 px with a ● dot, left at x 5%, y 5.5% ("● FABLE 5.2 CONTROLLED THESE ROBOTS").
- **Media:** x 5–95%, y 9.5–39.5%, with **orange corner brackets** (65 px arms, 5 px) just outside the frame.
- **Caption:** white sans ~50 px at y ~43.5%, the key phrase as orange italic serif; pull quotes as large white italic serif (~92 px, two lines) at the same height.
- **Hook (price/compare format):** title white bold sans (~60 px) at y 5.5% with one red word, two stacked footage tiles, lime/red price numbers.
- **Plan:** `"type":"panel"` (+ `"label"`, `"quote"`, `"frame":false` to drop brackets), captions `{"mode":"serif","group":3}`; mark the orange phrase with `*…*`.

### Summary
Presenter in a dark, warm, cinematic set (bookshelf, studio), face in the lower-middle. Visual cutaways open in the top half or full frame for 2–3 s, then back to him.

## Hook (first 3 s)
Big two-line headline in the top third with one keyword in a colour (lime / orange) — e.g. "AI video just got this cheap" + price chips — over his first line.

## Captions
White **italic serif** lines (Newsreader / Instrument Serif), sentence-case, centred low; one key phrase at a time.

## Graphics and evidence
Official demo footage, app UIs, price chips, "Still paying $20 for …?" call-out card; ends with a "Full video ↓" card.

## Sound
Cinematic bed under the voice, soft whooshes; no silences.

## The feel
Feels like a mini documentary: warm grade, slow push-ins, elegant serif type.

## Render preset
`"creator": "vaibhav-sisinty"` in the plan uses the `editorial` preset in `scripts/build.py`. Dominant colours measured: #101010, #303030, #705050, #f0f0f0, #909070.

## Observed compositions (from the shot index)
- anatomical dog visualization in upper lane
- blue-lit event over presenter
- camera footage over seated presenter
- concealed camera reveal in upper lane
- dark UI with white hook label
- expert cutaway above host
- expert portrait as evidence
- facility footage above presenter
- gallery wall in evidence lane
- hardware detail over seated presenter
- highlighted text excerpt above narration
- lab footage above talking head
