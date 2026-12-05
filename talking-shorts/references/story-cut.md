# Multi-take story cut

Keep original footage untouched and work in numbered revisions. Use this path when the editor must combine takes, keep exact ranges, or incorporate a silent insert directly into the cut. When an insert only replaces the picture while narration continues, keep the spoken take in the story cut and add the insert in the HyperFrames overlay plan.

## From footage to cut

1. Inspect the footage, transcribe dialogue, and identify the best complete thought for each script beat. Use sound, framing, and delivery to break ties. Write the exact source range for each usable take. Flag a pickup only when the recorded material cannot establish the intended meaning or proof.
2. Make a story-cut manifest in editorial order. Label beats in the separate edit plan and match them to the generated timeline. Use `contain` for screen recordings or shots with important edge detail. Set `cover` only when a centered crop preserves the subject and text.

```json
{
  "width": 1080,
  "height": 1920,
  "fps": 30,
  "clips": [
    {"src": "media/hook.mp4", "in": 2.1, "out": 5.5, "fit": "cover"},
    {"src": "media/explanation.mp4", "in": 1.2, "out": 9.6},
    {"src": "media/result.mp4", "in": 0.4, "out": 4.0}
  ]
}
```

Run `python scripts/assemble.py selects.json story-v01.mp4` from the skill directory, or pass absolute paths. Source paths resolve relative to the manifest. The helper normalizes each selection to the output canvas and frame rate, retains dialogue, fills silent clips with silence, and writes a time map beside the MP4. Output ranges use an exclusive end frame. Existing revisions are preserved.

## Overlay and revision passes

Transcribe the assembled MP4 before timing captions, callouts, and animation. Keep a per-beat record of the source range, edit range, actual line, selected style, overlay trigger, asset, and status. Use the chosen Style or Remix to decide which shots and effects earn space. Preserve readable evidence and meaningful reaction beats through review.

For a text, color, or animation revision, reuse the story cut and adjust the overlay plan. If a change moves a cut, create a new assembly, regenerate or align the transcript, and retime the affected graphics. Watch each revised transition, then play the exported MP4 end to end. Check orientation, picture and audio continuity, caption sync, readability with platform UI, and the last frame. Deliver the video with its editable plan and time map when the user wants to continue the edit.
