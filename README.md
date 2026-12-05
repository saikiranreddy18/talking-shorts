# Talking Shorts

An editing skill for English and Telugu vertical videos. Bring a topic, script, or raw footage. Choose a production style or remix two, then work from a recordable script to an edited preview.

[Style gallery](#style-gallery) · [Install](#install) · [Sample project](#sample-project) · [Repository contents](#repository-contents)

## How it works

1. Choose **Style** or **Remix**. A style defines the explanation and edit. A remix gives one style the lead and uses the other at specific moments.
2. Review the recordable script and shot plan. Each beat specifies what the viewer sees, what to capture, and when captions or motion appear.
3. Supply the missing footage or evidence. The skill adapts the cut to the strongest recorded takes, then adds the graphics.
4. Review the preview at phone size and render after revisions.

## Style gallery

These original preview stills illustrate framing, graphics, and caption zones. Individual creator names identify the reference techniques. The gallery uses illustrative layouts and generated art in place of creator footage. A still illustrates composition and the project plan documents timing.

| Nate Herk | Nick Automates | Cleo Abram |
| :---: | :---: | :---: |
| ![Nate Herk. Live result, input, decisive click, and proof.](docs/style-previews/nate-herk-style.png) | ![Nick Automates. Source and presenter with a synchronized detail highlight.](docs/style-previews/nick-automates-style.png) | ![Cleo Abram. Animated scale reveal with a clear visual anchor.](docs/style-previews/cleo-abram-style.png) |
| Live result, input, decisive click, and proof. | Source and presenter with a synchronized detail highlight. | Animated scale reveal with a clear visual anchor. |

| Varun Mayya | Vaibhav Sisinty | Finance With Sharan |
| :---: | :---: | :---: |
| ![Varun Mayya. Tech news with a headline, context, and a flow graphic.](docs/style-previews/varun-mayya-style.png) | ![Vaibhav Sisinty. Editorial source framing and a highlighted claim.](docs/style-previews/vaibhav-sisinty-style.png) | ![Finance With Sharan. A worked example with readable units and categories.](docs/style-previews/finance-with-sharan-style.png) |
| Tech news with a headline, context, and a flow graphic. | Editorial source framing and a highlighted claim. | A worked example with readable units and categories. |

| Kowshik Maridi | Gohar Khan | Vinh Giang |
| :---: | :---: | :---: |
| ![Kowshik Maridi. Telugu utility explainer with a phone-first treatment.](docs/style-previews/kowshik-maridi-style.png) | ![Gohar Khan. A tabletop lesson built around each physical cue.](docs/style-previews/gohar-khan-style.png) | ![Vinh Giang. Matched performances with an active side.](docs/style-previews/vinh-giang-style.png) |
| Telugu utility explainer with a phone-first treatment. | A tabletop lesson built around each physical cue. | Matched performances with an active side. |

| ByteByteGo | Product in use | Repair macro |
| :---: | :---: | :---: |
| ![ByteByteGo. A step-by-step diagram rising from one concrete input.](docs/style-previews/bytebytego-style.png) | ![Product in use. Feature reveal at the moment the product moves.](docs/style-previews/product-in-use-style.png) | ![Repair macro. Close coverage of the contact point.](docs/style-previews/repair-macro-style.png) |
| A step-by-step diagram rising from one concrete input. | Feature reveal at the moment the product moves. | Close coverage of the contact point. |

| Founder interview | Engineering reveal | Example remix |
| :---: | :---: | :---: |
| ![Founder interview. One consequential decision in the speaker’s own words.](docs/style-previews/founder-interview-style.png) | ![Engineering reveal. A prediction followed by a mechanism and a result.](docs/style-previews/engineering-misconception-style.png) | ![Example remix. A live demo that cuts to an animated mechanism.](docs/style-previews/remix-demo-mechanism-style.png) |
| One consequential decision in the speaker’s own words. | A prediction followed by a mechanism and a result. | A live demo that cuts to an animated mechanism. |

## Install

Put the entire [`talking-shorts/`](talking-shorts/) directory in your Codex skills folder. Use the folder containing `SKILL.md`.

```powershell
$skillHome = if ($env:CODEX_HOME) { $env:CODEX_HOME } else { Join-Path $HOME '.codex' }
$skills = Join-Path $skillHome 'skills'
$destination = Join-Path $skills 'talking-shorts'
if (Test-Path $destination) { throw "A talking-shorts installation already exists at $destination" }
New-Item -ItemType Directory -Force $skills | Out-Null
Copy-Item -LiteralPath './talking-shorts' -Destination $destination -Recurse
```

Start a new Codex turn and invoke `$talking-shorts`. Script and shot planning work from the written references. Video editing uses Python 3, OpenCV, FFmpeg, Node.js, and HyperFrames. Follow the render instructions in [SKILL.md](talking-shorts/SKILL.md).

## Sample project

**Brief** · Explain how an automation sorts receipts into the right folder.  
**Remix** · Nate Herk leads with a real run. Cleo Abram informs the short mechanism visual.

| Time | Spoken line | Shot and edit |
| --- | --- | --- |
| 0–3 s | “I drop this receipt in. It lands in the right folder.” | Open on the actual completed result, then cut to the input. |
| 3–8 s | “First it reads the receipt, then checks the date and store.” | Reveal one node per action. Keep the caption below the diagram. |
| 8–15 s | “Watch this one go straight into the travel folder.” | Cut to the real run. Hold the folder and filename long enough to read. |
| 15–19 s | “If it can’t read the store, it goes to review.” | Show the fallback state and let the result hold. |

**Capture list** · One presenter take, one input-to-output screen recording, and one fallback recording with sample data. See the [remix preview](docs/style-previews/remix-demo-mechanism-style.png).

## Repository contents

- [Skill entry point](talking-shorts/SKILL.md)
- [Style and Remix](talking-shorts/references/style-and-remix.md)
- [Premium editor workflow](talking-shorts/references/premium-editor.md)
- [Nine-domain playbook](talking-shorts/references/domain-editing-playbook.md) and [90-shot coverage index](talking-shorts/references/domain-shot-coverage.md)
- [Renderer helpers](talking-shorts/scripts/) and [asset notices](talking-shorts/assets/)

The 90-shot index records sampled shots or distinct graphic compositions. The broader 100-creator study has its own [review log](talking-shorts/references/shorts-review-log.md).

## Assets and credits

Check the bundled font and model notices under `talking-shorts/assets/`. The incoming skill credits Pixabay for its sound effects. Use the applicable asset terms when redistributing raw sound files. The gallery stills are illustrative samples.
