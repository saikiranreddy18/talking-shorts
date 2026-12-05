# Finance With Sharan playbook: "the print magazine"

From about 32 Shorts seen as frames, plus 3 full downloads with sound, measured in December 2026: "Your PF is no longer locked?" (77 s, cream editorial), "Why Indian IT stocks are rising" (46 s, news desk) and "The truth about Jio's IPO" (110 s, beige and blue data).

## Three looks (pick one per video)
- **Cream editorial (PF, `style: print`):**
  - Off-white paper background.
  - Tiny red letterspaced label top-left ("● EXAMPLE", "● SYSTEMATIC WITHDRAWAL PLAN").
  - Serif headline with the number in red serif ("₹50 lakh in your PF"), and a row of red squares that turn black to show a share (`waffle`).
  - A big red circle stat ("₹50 lakh" with dots below for monthly payouts).
  - Article cards (white, with a source label like "BUSINESS STANDARD · 18 NOV 2026", serif headline, pink/red highlight on the key line).
  - A hard cut to a blank page, then the elements build in.
- **Beige and blue data (Jio, `style: print-blue`):**
  - Textured beige background.
  - A bold blue sans section title ("Issue size", "Earnings per GB") with a small subtitle.
  - A blue circle that grows from a dot while the number counts up (`counter` with `circle: true`), donut with legend (`donut`), bar comparison (`bars`), year plus timeline, dot ring around a brand circle, slider for a price band, and a dot grid for lot size.
  - He alternates **full frame to camera** (red tee, studio) and a **split** (footage on top, him below).
- **News desk (IT stocks):**
  - A "1 NEWS NETWORK" style bumper.
  - A pale blue gradient world-map background with a 16:9 clip window in the middle and a "BREAKING NEWS" tag under it.
  - Logos on white cards in the window, two-person podcast shots side by side.
  - End card: "WATCH FULL VIDEO ON YOUTUBE" with the thumbnail, on black.

## Pace (measured)
- PF: 34 cuts in 77 s, but bursty: fast runs at 0.3–1 s through footage, then 3–6 s holds on each graphic.
- Jio: 33 cuts in 110 s (about 3.2 s).
- IT news desk: about 6 s, with the window content changing inside.

## Captions (measured)
- **White sans sentence fragments with a soft dark shadow**, centred on the frame (over his chest when full frame, mid-frame over footage), changing every 1–2 s. No pills. Plan: `captions: {mode: "plain", group: 4}`.

## Hook and ending
- **Hook:** split for 2–5 s, with footage or a striking shot on top and him below saying the claim.
- **Ending, editorial and data looks:** him full frame with a **white "follow" card** (avatar, handle, blue Follow button) popping over his chest (`endcard` with `look: "follow"`).
- **Ending, news look:** "WATCH FULL VIDEO ON YOUTUBE" end card.

## Sound (measured)
- A **music bed under the voice in all three** (gaps −25 to −36 dB, tonal). No whooshes on cuts. `sfx: false`, and the music track goes on the resource list.

## Script structure (written in the user's own style)
- **Hook:** a money question or a surprising number.
- **Then:** 3–5 data beats, each with one number and its source. A personal-finance takeaway, then the follow CTA.

## Resources to ask for
- The A-roll: full frame to camera, plain studio background.
- Every number with its source link (charts are built only from sourced numbers).
- Article links (captured as cards with a highlight).
- Footage or photos for the split hook and the footage runs.
- Their avatar and handle for the follow card, and a music track.
