# ByteByteGo — style file

Measured from 20 of their Shorts (frames at 10 fps, audio loudness, silence, face position). Use it to clone the **technique** — never their face, logo, voice, catchphrases or show name.

## Numbers to hit
- Length: about 52.2 s (their range 25.0–124.8 s)
- Pace: about 2.1 visual changes per minute — a new shot every ~18.78 s; first change at ~6.0 s
- Dead air: 12.9% of the runtime (natural pauses are part of the style)
- Loudness: about -22.1 LUFS
- Presenter on screen: ~68% of the time, face centre at 67% down the frame
- Max time without the presenter (plan `max_cutaway`): no limit s

## Layout
**Animated system diagram on top (~60%)** on dark navy, presenter (bald, glasses) in the lower third against black; almost no hard cuts — the diagram itself animates (≈2 cuts/min).

## Hook (first 3 s)
The diagram topic title in the top-left (e.g. "OAuth 2.0") + first boxes drawing on.

## Captions
Bold green/yellow-white text in a dedicated lane under the diagram.

## Graphics and evidence
Colour-coded boxes and arrows, logos (Redis, Docker, Kubernetes), step numbers; book cover "System Design Interview" end card.

## Sound
Steady voice, light bed, keeps some pauses (13%).

## The feel
One continuous diagram that grows with the explanation.

## Render preset
`"creator": "bytebytego"` in the plan uses the `bytebytego` preset in `scripts/build.py`. Dominant colours measured: #303030, #101010, #f0f0f0, #505050, #d0d0d0.

## Observed compositions (from the shot index)
- angled sequence of colored steps above presenter
- arrows connect labeled buffers
- blue boxes separate request and service
- branches connect named tools
- colored flow arrows with fewer branches
- colorful waveform above lecturer
- compact protocol message diagram
- dark diagram separates prompt and model
- dense topology grouped into labeled containers
- dotted boundary encloses agent input
- full-frame view isolates selected architecture groups
- green server icon isolates endpoint
