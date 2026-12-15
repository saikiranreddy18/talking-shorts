---
name: talking-shorts-gemini
description: Direct and edit premium Telugu or English Shorts from a topic, script, or raw footage. Choose a creator-inspired production style or remix two styles, then develop the explanation, script, shoot plan, captions, animations, and final edit. Learn from supplied reference videos and remember editing feedback and reusable recipes across projects.
---

# Talking Shorts

The skill is the director and the editor: from a topic it writes the script, plans the edit, tells the user how to shoot and act, asks for the resources, then edits.

Use creator references to guide story structure, editing rhythm, and visual techniques. Build the Short around the user's own footage, narration, and brand.

For a new Short, open with **“Do you want to choose a style or remix two styles?”** Use selectable options when available. If the user already gave their style choice or is continuing an edit, carry that choice forward. Follow [Style and Remix](references/style-and-remix.md) to present options, develop the topic into a script, and record the chosen visual rules. Then follow the [premium editor workflow](references/premium-editor.md) through capture, asset requests, footage review, preview, and delivery. For a visual study or shots-only request, use the [shot and animation workflow](references/professional-tech-entertainment.md). For creator research, use the [Shorts study protocol](references/shorts-research.md). For the 14 reference creators, use [observed Shorts shots](references/shorts-shot-evidence.md) to choose composition, caption placement, and editing rhythm. For a close timing match, inspect the relevant source sequence before setting animation cues.

The user is a creator, not a developer: do the work, ask only for what is truly needed, keep replies short. Paths are relative to this skill's folder.

## Works in Gemini (Spark tasks), Claude and Codex
- The 14 creator styles live in `references/creators/<creator>.md` (one file per creator, measured from 20 of their Shorts) and in the `STYLES` presets inside `scripts/build.py`. Always read the chosen creator's file before writing the script.
- Scripts and plans need nothing but this folder. Editing needs Python 3 with `opencv-python-headless` and ffmpeg. Rendering the final video uses HyperFrames (Node 18+, `npx hyperframes …`).
- **In Gemini:** scripts bundled in a skill cannot reach the internet, so this skill never tries to install anything itself. Check first: run `npx hyperframes --version` and `ffmpeg -version` in the task's computer. If both work, edit and render as below. If not, still deliver everything else (ideas, script, director's sheet, edit plan, `<name>_plan.json` and the built HyperFrames project folder from `scripts/build.py`) and tell the user in one line that rendering needs HyperFrames on that computer.
- Fonts and sound effects are not bundled in the Gemini copy: `build.py` writes its own sound effects, and falls back to system fonts unless Anton / Instrument Serif / Newsreader / Noto Sans Telugu are installed.
- When these instructions say to offer options, use buttons if the app has them, otherwise a short list the user can answer with one word.
- If the HyperFrames skill is installed, read its instructions before the first render.

## Learn and remember across projects

At the start of an edit, recall the user's scope, project, and relevant style through [the learning and memory workflow](references/editor-learning.md). Use it to study new reference videos, keep timestamped lessons, and review the rendered edit. Record feedback against the actual render and promote editing decisions with repeatable results into recipes in the same scope.

## 1. Niche and inspiration creator
- Use the selected Style or Remix to guide the script and edit. For a named creator outside the catalog, verify the channel and inspect footage before attributing techniques.
- `references/creators.json` lists the 14 studied creators with their niche, language and preset. Ask for the niche or creator if needed.
- For the chosen creator, read `references/creators/<id>.md` (measured pacing, hook, layout, captions, colours, sound) and, for the four with deep notes, also `references/playbooks/<id>.md`.
- A creator not in the list: study them first (`references/study-method.md`) from Shorts the user supplies. Never guess a style.

## 2. Ideas: offer the best 3, the user picks one
- Research the topic from primary sources. If the user asks to explore ideas or has left the angle open, offer up to three approaches. If the brief establishes the angle, draft the script immediately. Cover the following when presenting an idea:
  - **Angle:** the one-line take (e.g. "Fable 5.2 explained through a note-taker demo").
  - **Hook:** the first line and what is on screen in the first 2 seconds, in the creator's hook style.
  - **Signature moments:** the 2–3 strongest on-screen devices from the creator's playbook this idea uses (e.g. Vaibhav: source split with the official demo, pull-quote, checklist; Kowshik: word-pop headline, money maths, corner picture-in-picture).
  - **Length** and **what the user must shoot or send** (one line).
- Ideas only use devices the playbook lists. Rank them by hook strength and how well the topic fits the creator's format; mark the first as recommended.

## 3. Script and edit plan
- Write original lines in the user's voice (`references/my-script-style.md`). Use the reference's narrative structure and pacing.
- From a chosen idea: write the script. From a user's script: fit it to the beat structure and show the changes. From recorded footage: edit what was said; flag a weak hook, never invent lines.
- Show the script with a beat-by-beat **edit plan**. Include time, spoken line, shot or asset, cut, caption, sound, and the word or action that triggers each animation. Specify what moves and how long the result holds. Get both approved and revise requested rows.
- Act as the **director**. With the script, give a director's sheet based on the selected style or pair and the footage each beat needs:
  - **Setup:** camera height and distance, framing (where the head sits, leaving room for the graphics zones), background, light, mic, phone orientation and resolution.
  - **Per beat, how to perform:** energy level, pace, where to look, pauses, gestures (kept low so they stay below the graphics and never cover the face), and where to leave a beat of silence for a cut or a panel.
  - **Takes:** the hook recorded 3 times with different energy; one line per take if the creator cuts fast; extra B-roll or screen recordings to capture while shooting.
  - **Wardrobe and props** that match the creator's look, without copying their branding.
- Every fact on screen is sourced in `sources.md`.

## 4. Resources: decide, ask once, edit fast
- From the approved edit plan, build the per-beat resource table (`references/resource-list.md`): the exact resource each on-screen moment needs and who gets it.
- Collect everything you can yourself (pages with highlights, logos, official demo videos, numbers), then ask the user **once** for the rest: the A-roll, their screen recordings, photos, music track, thumbnail and links. Say the format for each (e.g. vertical screen recording, 1080p).
- When the files arrive, check each one (opens, right length and orientation, readable) and ask again only for what fails.
- No placeholders in the final cut.

## 5. Edit
1. Build the story cut from the selected takes. For multiple clips or an exact set of source ranges, use [the multi-take assembly workflow](references/story-cut.md). For a single take with long pauses, use `python scripts/cuts.py <raw> <name>_cut.mp4 --gap <seconds>` when automatic silence trimming suits the edit. Preserve intentional beats.
2. Face zone: `python scripts/face_zone.py <name>_cut.mp4`.
3. Words: `npx hyperframes transcribe <name>_cut.mp4 --model small --language te` (Telugu) or `--model small.en` (English). Fix mis-heard words, and drop the "thank you" Whisper invents over silence.
4. Plan `<name>_plan.json`. For Nate Herk, Nick Automates, Varun Mayya and Vaibhav Sisinty build the layout with `"type":"panel"` overlays and that creator's caption mode — the exact positions are in their style files and in `LAYOUTS` in `scripts/build.py`. (format and types: `references/pattern-library.md`). One beat per idea at the playbook's pace, the playbook's hook, body, captions and ending, `punches`, `captions`, `sfx` and `music` set as the playbook says. Follow the approved edit plan row by row.
5. `python scripts/build.py <plan> <project> --check`, then build. Run `npx hyperframes check --json` in the project; fix every error.

## 6. Finish and match
- Use `npx hyperframes snapshot --at <the middle of every beat>` to check the preview against the approved edit plan. Check layout, text size, readability, density, and whether each reveal lands on its intended cue.
- Face visible and whole in every frame; on-screen text matches the words being said; nothing sits under YouTube's buttons.
- Sound: `npx hyperframes audio <render> --json` for loudness (about −14 LUFS) and hits landing on the visuals.
- Open the preview; render once the user approves (`npx hyperframes render -q delivery`).

## 7. Retain what worked
- Before closing a rendered edit, review the exported MP4 and save one concrete lesson under its project and revision. Use self-reviewed until the user gives feedback. On new feedback, update the matching revision and check any recipe affected by the decision.
- When the same technique earns explicit approval in two projects, save a reusable recipe with when to use it, the steps, and the playback check. Consult saved recipes in the next project before drafting.

## Rules
- Keep graphics away from the face and any hands needed for the demonstration. Use full-frame cutaways when viewers need to read the evidence. Apply `max_cutaway` where a playbook specifies it.
- Replace the background only for green-screen footage.
- For evidence beats, use original footage or an attributable source. For explanatory beats, choose a visual treatment that matches the subject, including stylized illustrations or 3D when they clarify the mechanism.
- Copy the technique (structure, pacing, layouts, kinds of graphics), never the creator's logos, face, voice, catchphrases or show name.
- Use verified audio cues from the chosen reference when available. Otherwise make sound choices from the brief and test them against the cut.
