# Learn a reference style and remember edit outcomes

## Start each editing session with memory

Use the existing scope from the edit plan or brief. For a new brand, derive a stable key from its name. For a workspace with no brand, use the durable workspace or repo name and write that key into the edit plan. Reuse the same scope across its projects and record a separate project key for each Short. Call `python scripts/editor_memory.py --scope my-brand recall --style my-style`. For a revision, add `--project my-short`. Apply relevant approved choices and recipes. A self-review or a newly observed technique can inform a preview. Treat it as provisional until the user responds. If memory is empty, start with the current brief.

Memory lives in `$TALKING_SHORTS_HOME/memory.sqlite3` or `~/.talking-shorts/memory.sqlite3` (works the same in Gemini, Claude and Codex). Pass `--db` to keep it on a project-owned drive or make its location explicit. Use separate scopes for separate brands. Store practical notes and hashed render identities. Keep source video, private paths, transcripts, and account data in the project. When moving machines, carry the database to the new location and reuse the scope key.

## Learn from a new reference video

1. For a supplied MP4, folder, or ZIP, run `python scripts/analyze_frames.py INPUT OUTPUT`. The command reads MP4 entries from a ZIP by basename into temporary directories. It writes an archive of metrics for each video and a JSONL index with the source, file hash, geometry, audio presence, and candidate transitions. Each decoded frame has a timestamp, scene score, mean luma, luma change, and saturation sampled on a resized canvas. High scores can come from flashes, occlusion, or camera movement. Soft transitions can escape the threshold.
2. Check high and low scene scores against the pictures. Review the opening, each evidence reveal, at least one stable shot between candidates, and the payoff. For each reusable motion technique, step through the frames from before the cue to the settled state. Use the full-size source for captions, spacing, crops, and overlays. Watch with audio to identify the actual word or sound that triggers motion. If the source lacks an audio track, leave cue-to-narration alignment unknown until an audio copy is available.
3. Record the source and timestamp, shot purpose, visual hierarchy, caption position and emphasis, and the cut or animation. For animations, capture the entering layer, direction, first visible frame, settled frame, and hold or next cut. Measure easing only where the motion can be tracked from frames. Check whether the technique recurs across source videos before describing it as a style signature. Where the reference is a single video, call it a clip-specific observation.
4. Save concise timestamped lessons with `record-reference`. Turn the strongest observations into a style option that gives the user a hook, proof beat, caption treatment, and motion rules. If they choose a remix, give each style a job and use the same typography and visual hierarchy through the edit.

Example reference payload for `record-reference note.json`:

```json
{"style":"screen-proof","source":"reference A","cue":4.25,"technique":"At 4.25 s the product result fills the upper panel. The presenter stays below and the two-line caption clears both panels."}
```

## Learn from the video's finished render

1. Watch the finished video with sound. Review at phone size for faces and gestures, captions under interface chrome, evidence readability, cut continuity, animation cues, and the last frame. Use the frame tool to flag suspicious changes for visual review when helpful. Compare the output to its brief and note a specific edit decision to keep or change.
2. Compute SHA-256 from the actual reviewed render. Save the outcome with `record-edit result.json`. A self-review is enough to capture a lesson. Update the same project and revision when the user accepts the result or asks for a revision. Record feedback accurately. If feedback differs by technique, use `mixed`, name which changes earned approval in the lesson, and avoid promoting the mixed result.
3. After a technique succeeds across two different projects with explicit feedback, turn it into a repeatable recipe using `promote recipe.json`. The tool checks distinct project IDs and flags recipes during recall if later outcomes contradict their support. Use the recipe's check on each new render and record the next outcome. Keep the editing rules in memory while they evolve.

Example result payload for `record-edit result.json`:

```json
{
  "project":"onboarding-short",
  "revision":"v2",
  "style":"screen-proof",
  "render_sha256":"0000000000000000000000000000000000000000000000000000000000000000",
  "techniques":["upper-panel-proof"],
  "outcome":"accepted",
  "feedback":"Keep the upper panel visible until the result finishes.",
  "lesson":"Keep the result visible through the last syllable of the proof line."
}
```

Example recipe payload for `promote recipe.json`:

```json
{
  "recipe":"upper-panel-product-proof",
  "technique":"upper-panel-proof",
  "when":"The viewer needs to see a UI result while the presenter is speaking.",
  "steps":"Place the crop of the result above the presenter. Animate only the relevant state change. Hold through the end of the proof line.",
  "check":"At phone size verify the result and captions can be read together and neither covers the other."
}
```

## Verified reference sequences

These examples describe frames checked in the supplied 280-video archive. Use the times as anchors when rechecking a technique.

- **Varun Mayya** opens with gameplay stacked above the presenter at 1.0 s. At 3.0 s the frame isolates gameplay on black. The middle uses a white article card at 9.0 s, a dark source view at 16.0 s, and a diagram with a separate key at 25.0 s. Carry the claim across each layout change and give dense proof an unobstructed frame. [Short](https://www.youtube.com/shorts/T9v_qiZySBQ)
- **Vaibhav Sisinty** has the Telegram icon below the speaker at 15.8 s, a yellow-orange wash at 16.4 s, and a #01 feature card by 16.8 s. The card is still visible at 17.4 s. At 18.9 s a source demo occupies the upper lane. Use a consistent sequence of tease, visual accent, chapter label, and proof for genuine topic changes. [Short](https://www.youtube.com/shorts/N5epywT6BIw?t=15)
- **Nate Herk** opens with a result above the presenter at 1.0 s, isolates a dark interface at 5.0 s and a metric panel at 11.0 s, then returns to gameplay at 15.9 s. The title-screen proof appears on white at 34.0 s. Use stronger text contrast on proof cards and cut to the product result whenever text alone would be ambiguous. [Short](https://www.youtube.com/shorts/QTJIj5Zb-Cc)
- **Nick Automates** moves from a stacked product and presenter composition at 1.0 s to a tight presenter at 5.0 s. A split view returns at 9.8 s. At 15.0 and 20.9 s, documentation occupies the frame with captions below it. Let the documentation dictate the crop and reserve the presenter lane for context. [Short](https://www.youtube.com/shorts/ACIHa7A2j9Q)
- **Cleo Abram** keeps the vertical yellow height line as an anchor from 1.0 s through 32.0 s. A plane supplies context at 9.8 s, a labeled threshold is visible at 15.0 s, and a rocket provides a comparison at 20.9 s. Preserve the axis across the animation and introduce one new comparison at a time. [Short](https://www.youtube.com/shorts/OJEI3qtV7RA)
