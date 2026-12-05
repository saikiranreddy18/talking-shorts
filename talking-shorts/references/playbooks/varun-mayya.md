# Varun Mayya playbook: "the news desk"

From 60 Shorts seen as frames, plus 3 full downloads with sound, measured in December 2026: "OpenAI agents shared secrets through CPU cache timing" (56 s), "AI has made the internet a lot less safe" (23 s, selfie) and "Jensen Huang just resigned" (77 s). Items marked **measured** come from those three.

## Three formats (pick by topic)
- **News cutaway (Jensen):** almost no face. 53 hard cuts in 77 s (**about 1.4 s per shot, measured**): press footage of the people named, article screenshots, other outlets' headlines. Face only in the last 3–4 s.
- **Motion-graphics explainer (CPU cache):** the source article first, then **minimal white line graphics on pure black** that explain the mechanism step by step: tiny monospace uppercase labels ("OPENAI SECURITY TEST", "TWO ISOLATED VIRTUAL MACHINES"), outline boxes, a chip with a cache grid, load bars with "SLOW LOAD 1 / FAST 0", binary bar charts, a dial timer. Each scene builds for 3–10 s (long holds, not fast cuts). Face once mid-video for an opinion line, and at the end. Real footage of the people quoted is cut in.
- **Selfie (internet less safe):** handheld phone selfie at a window, face in the lower 60%. A **white rounded title pill** ("AI Is Breaking Security") holds at the top for the first seconds. Then **screenshot and logo cards drop in above his head**, one every 1–2 s (official posts, settings screens, app logos on white tiles). Never on the face.

## Captions (measured)
- **Every phrase is captioned**, in 1–3 words: a small bold sans on a dark pill at about 72% height (chest). Yellow text on the news and explainer formats, white on selfies. Plan: `captions: {mode: "chip", group: 2, color: "#FFD23F"}` (or `"#FFFFFF"` for selfies).

## Highlights (measured)
- Article screenshots get an **inverted highlight**: the key line becomes **white text on a black box**. It isn't a marker. Capture pages with that style on the key phrase.

## Sound (measured)
- **News and explainer formats:** a quiet music bed under the voice. The gaps sit at about −28 dB with tonal, bass-heavy content, roughly 10 dB under the voice. No whooshes on cuts.
- **Selfie format:** voice only (gaps about −50 dB).
- Music must come from the user (a licensed or royalty-free track); put it on the resource list. `sfx: false`.

## Edit
- **Jump cuts:** tight (`cuts.py --gap 0.25`).
- **Cuts:** hard cuts only, no slides or dissolves.
- **Ending:** face to camera with the takeaway line. No end card.

## Look
- `style: mono` (black, white, yellow #FFD23F). Monospace for diagram labels.

## Script structure (written in the user's own style)
- **Hook:** the news in one line, with no greeting.
- **What happened:** with the source shown.
- **How it works:** 3–6 beats, one graphic each.
- **So what:** his opinion, said to camera.

## Resources to ask for
- The A-roll, in the format chosen (desk or selfie).
- Article and post links (captured with inverted highlights).
- Official footage or photos of the people and products named.
- A music track for the news and explainer formats.
