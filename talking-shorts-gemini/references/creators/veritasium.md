# Veritasium — style file

Measured from 20 of their Shorts (frames at 10 fps, audio loudness, silence, face position). Use it to clone the **technique** — never their face, logo, voice, catchphrases or show name.

## Numbers to hit
- Length: about 76.3 s (their range 57.5–112.3 s)
- Pace: about 16.9 visual changes per minute — a new shot every ~3.38 s; first change at ~2.5 s
- Dead air: 1.0% of the runtime (cut every pause)
- Loudness: about -18.0 LUFS
- Presenter on screen: ~55% of the time, face centre at 28% down the frame
- Max time without the presenter (plan `max_cutaway`): 8 s

## Layout
Street interviews with a mic (public asked a question), presenter explainer to camera, cut to simple animations on black (dots, molecules, Earth).

## Hook (first 3 s)
A stranger answers a tricky question wrong/right on camera in the first seconds.

## Captions
Words in blue/white rounded boxes, one phrase at a time.

## Graphics and evidence
Minimal clean animations on black, real experiments with props.

## Sound
Natural sound, light music.

## The feel
Question → wrong intuition → reveal.

## Render preset
`"creator": "veritasium"` in the plan uses the `veritasium` preset in `scripts/build.py`. Dominant colours measured: #101010, #303030, #b0b0b0, #505050, #301010.

## Observed compositions (from the shot index)
- Earth illustration replaces respondent lane
- aerial establishes location
- arrow calls out faint thread
- blue question overlay in street interview
- colored quantity grid above participant
- colored spherical model fills frame
- concentric orbit guide and boxed inset onscreen
- cutaway diagram contrasts light and soil
- dark field with isolated colored sample
- grouped dots visualize quantity
- hand pours material in physical demonstration
- handheld object fills foreground
