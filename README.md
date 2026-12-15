# Talking Shorts

Two versions of the same skill live in this repo:

| Folder | Use it in | What's inside |
| --- | --- | --- |
| [`talking-shorts/`](talking-shorts/) · [zip](talking-shorts-claude.zip) | Claude, Claude Code, Codex | Full skill with fonts, sound effects and the face-detection model. Renders finished video. |
| [`talking-shorts-gemini/`](talking-shorts-gemini/) · [zip](talking-shorts-gemini.zip) | Gemini (Spark tasks, Gemini app Skills, Gemini CLI, Antigravity) | Same scripts and creator styles, with only the file types Gemini accepts. Sound effects are generated in code, and the face model falls back to OpenCV Haar. See its [README](talking-shorts-gemini/README.md). |

Both include exact layouts for **Nate Herk, Nick Automates, Varun Mayya and Vaibhav Sisinty** (panel, face window, caption and title positions measured from their Shorts), plus style notes for all 14 studied creators in `references/creators/`.

## Samples: raw footage → converted

The same 12-second raw clip, edited by the skill in each of the four exact creator layouts. The words and screenshots are placeholders for testing the layouts.

| Raw footage | Nate Herk style | Nick Automates style | Varun Mayya style | Vaibhav Sisinty style |
| :---: | :---: | :---: | :---: | :---: |
| [![raw](docs/samples/raw-footage.jpg)](samples/raw-footage.mp4) | [![nate](docs/samples/nate-herk-converted.jpg)](samples/converted/nate-herk-style.mp4) | [![nick](docs/samples/nick-automates-converted.jpg)](samples/converted/nick-automates-style.mp4) | [![varun](docs/samples/varun-mayya-converted.jpg)](samples/converted/varun-mayya-style.mp4) | [![vaibhav](docs/samples/vaibhav-sisinty-converted.jpg)](samples/converted/vaibhav-sisinty-style.mp4) |
| [raw-footage.mp4](samples/raw-footage.mp4) | [nate-herk-style.mp4](samples/converted/nate-herk-style.mp4) | [nick-automates-style.mp4](samples/converted/nick-automates-style.mp4) | [varun-mayya-style.mp4](samples/converted/varun-mayya-style.mp4) | [vaibhav-sisinty-style.mp4](samples/converted/vaibhav-sisinty-style.mp4) |

All four side by side: [all-4-creators-grid.mp4](samples/converted/all-4-creators-grid.mp4)

The samples sit outside the skill folders on purpose: Gemini rejects skill uploads that contain video files.


The skill can study a new MP4 or ZIP, index every decoded frame, and save timestamped editing observations. It recalls user feedback across projects and turns techniques with repeatable results into reusable recipes. See the [editing memory workflow](talking-shorts/references/editor-learning.md).

The [Shorts editing guide](talking-shorts/references/shorts-shot-evidence.md) and [timestamped shot index](talking-shorts/references/shorts-shot-evidence.csv) cover 280 frame observations across 14 creators, selected from 280 YouTube Shorts.

An editing skill for English and Telugu vertical videos. Bring a topic, script, or raw footage. Choose a production style or remix two, then work from a recordable script to an edited preview.

[Style gallery](#style-gallery) · [Install](#install) · [Sample project](#sample-project) · [Repository contents](#repository-contents)

## How it works

1. Choose **Style** or **Remix**. A style defines the explanation and edit. A remix gives one style the lead and uses the other at specific moments.
2. Review the recordable script and shot plan. Each beat specifies what the viewer sees, what to capture, and when captions or motion appear.
3. Supply the missing footage or evidence. The skill adapts the cut to the strongest recorded takes, then adds the graphics.
4. Review the preview at phone size and render after revisions.

## Style gallery

Each image is a still extracted from the linked source video at the indicated time. Source stills retain the original footage and graphics. The creator names identify the reference examples.

| Nate Herk | Nick Automates | Cleo Abram |
| :---: | :---: | :---: |
| [![Gameplay above the presenter during the setup.](docs/style-previews/nate-herk-style.jpg)](https://www.youtube.com/watch?v=QTJIj5Zb-Cc&t=9s) | [![Repository evidence above the presenter, with a shared blue accent.](docs/style-previews/nick-automates-style.jpg)](https://www.youtube.com/watch?v=ACIHa7A2j9Q&t=9s) | [![A distance marker and threshold above an illustrated Earth.](docs/style-previews/cleo-abram-style.jpg)](https://www.youtube.com/watch?v=OJEI3qtV7RA&t=9s) |
| Gameplay above the presenter during the setup. [9s](https://www.youtube.com/watch?v=QTJIj5Zb-Cc&t=9s) | Repository evidence above the presenter, with a shared blue accent. [9s](https://www.youtube.com/watch?v=ACIHa7A2j9Q&t=9s) | A distance marker and threshold above an illustrated Earth. [9s](https://www.youtube.com/watch?v=OJEI3qtV7RA&t=9s) |

| Varun Mayya | Vaibhav Sisinty | Finance With Sharan |
| :---: | :---: | :---: |
| [![A full-frame source insert with the relevant passage emphasized.](docs/style-previews/varun-mayya-style.jpg)](https://www.youtube.com/watch?v=T9v_qiZySBQ&t=9s) | [![An application view stacked above the presenter.](docs/style-previews/vaibhav-sisinty-style.jpg)](https://www.youtube.com/watch?v=N5epywT6BIw&t=25s) | [![A growth chart used during a worked example.](docs/style-previews/finance-with-sharan-style.jpg)](https://www.youtube.com/watch?v=C4vQZU3ScMo&t=25s) |
| A full-frame source insert with the relevant passage emphasized. [9s](https://www.youtube.com/watch?v=T9v_qiZySBQ&t=9s) | An application view stacked above the presenter. [25s](https://www.youtube.com/watch?v=N5epywT6BIw&t=25s) | A growth chart used during a worked example. [25s](https://www.youtube.com/watch?v=C4vQZU3ScMo&t=25s) |

| Kowshik Maridi | Gohar Khan | Vinh Giang |
| :---: | :---: | :---: |
| [![A phone-style credit graphic above the Telugu presenter.](docs/style-previews/kowshik-maridi-style.jpg)](https://www.youtube.com/watch?v=t3-vWEIGrsI&t=9s) | [![An overhead card and paper gauge demonstrate the idea.](docs/style-previews/gohar-khan-style.jpg)](https://www.youtube.com/watch?v=TUPoH3BjrT0&t=16s) | [![Matched performances with color directing attention to the active side.](docs/style-previews/vinh-giang-style.jpg)](https://www.youtube.com/watch?v=tHSxU_cUILo&t=9s) |
| A phone-style credit graphic above the Telugu presenter. [9s](https://www.youtube.com/watch?v=t3-vWEIGrsI&t=9s) | An overhead card and paper gauge demonstrate the idea. [16s](https://www.youtube.com/watch?v=TUPoH3BjrT0&t=16s) | Matched performances with color directing attention to the active side. [9s](https://www.youtube.com/watch?v=tHSxU_cUILo&t=9s) |

| ByteByteGo | Product in use | Repair macro |
| :---: | :---: | :---: |
| [![A service-flow diagram with an independent caption lane.](docs/style-previews/bytebytego-style.jpg)](https://www.youtube.com/watch?v=hQUjpbb75eY&t=3s) | [![The Tech Chap shows the interaction in a tight product shot.](docs/style-previews/product-in-use-style.jpg)](https://www.youtube.com/watch?v=6e_1wvJEHqc&t=9s) | [![iFixit frames the exact point where the shell opens.](docs/style-previews/repair-macro-style.jpg)](https://www.youtube.com/watch?v=FTQgGxG6T_w&t=16s) |
| A service-flow diagram with an independent caption lane. [3s](https://www.youtube.com/watch?v=hQUjpbb75eY&t=3s) | The Tech Chap shows the interaction in a tight product shot. [9s](https://www.youtube.com/watch?v=6e_1wvJEHqc&t=9s) | iFixit frames the exact point where the shell opens. [16s](https://www.youtube.com/watch?v=FTQgGxG6T_w&t=16s) |

| Founder interview | Engineering reveal |
| :---: | :---: |
| [![Y Combinator frames the speaker wide enough for gestures.](docs/style-previews/founder-interview-style.jpg)](https://www.youtube.com/watch?v=7t-cUDouVkw&t=3s) | [![Veritasium pairs the interview with a graphic explaining the result.](docs/style-previews/engineering-misconception-style.jpg)](https://www.youtube.com/watch?v=EAuscabJPAk&t=48s) |
| Y Combinator frames the speaker wide enough for gestures. [3s](https://www.youtube.com/watch?v=7t-cUDouVkw&t=3s) | Veritasium pairs the interview with a graphic explaining the result. [48s](https://www.youtube.com/watch?v=EAuscabJPAk&t=48s) |

### Example remix

These two linked source frames show the component techniques for the sample remix. The first demonstrates a real result above the presenter. The second illustrates a change of scale.

| Demo evidence | Animated explanation |
| :---: | :---: |
| [![Nate Herk source frame](docs/style-previews/nate-herk-style.jpg)](https://www.youtube.com/watch?v=QTJIj5Zb-Cc&t=9s) | [![Cleo Abram source frame](docs/style-previews/cleo-abram-style.jpg)](https://www.youtube.com/watch?v=OJEI3qtV7RA&t=9s) |

## Install

**Gemini:** use [`talking-shorts-gemini.zip`](talking-shorts-gemini.zip). In the Gemini app open Settings → Skills → Create → Upload and choose the zip. For Gemini CLI, copy the `talking-shorts-gemini/` folder to `~/.gemini/skills/`; for Antigravity, copy it to `~/.gemini/config/skills/`.

**Claude / Claude Code:** upload [`talking-shorts-claude.zip`](talking-shorts-claude.zip) as a skill, or copy `talking-shorts/` to `~/.claude/skills/talking-shorts/`.

**Codex:** put the entire [`talking-shorts/`](talking-shorts/) directory in your Codex skills folder.

```powershell
$skillHome = if ($env:CODEX_HOME) { $env:CODEX_HOME } else { Join-Path $HOME '.codex' }
$skills = Join-Path $skillHome 'skills'
$destination = Join-Path $skills 'talking-shorts'
if (Test-Path $destination) { throw "A talking-shorts installation already exists at $destination" }
New-Item -ItemType Directory -Force $skills | Out-Null
Copy-Item -LiteralPath './talking-shorts' -Destination $destination -Recurse
```

Script and shot planning work from the written references. Video rendering uses Python 3, OpenCV, FFmpeg, Node.js and HyperFrames. Follow the render instructions in [SKILL.md](talking-shorts/SKILL.md).

## Sample project

**Brief** · Explain how an automation sorts receipts into the right folder.  
**Remix** · Nate Herk leads with a real run. Cleo Abram informs the short mechanism visual.

| Time | Spoken line | Shot and edit |
| --- | --- | --- |
| 0–3 s | “I drop this receipt in. It lands in the right folder.” | Open on the actual completed result, then cut to the input. |
| 3–8 s | “First it reads the receipt, then checks the date and store.” | Reveal one node per action. Keep the caption below the diagram. |
| 8–15 s | “Watch this one go straight into the travel folder.” | Cut to the real run. Hold the folder and filename long enough to read. |
| 15–19 s | “If it can’t read the store, it goes to review.” | Show the fallback state and let the result hold. |

**Capture list** · One presenter take, one input-to-output screen recording, and one fallback recording with sample data. See the source frames under [Example remix](#example-remix).

## Repository contents

- [Skill entry point](talking-shorts/SKILL.md) · [Gemini version](talking-shorts-gemini/SKILL.md)
- [Creator style files (14)](talking-shorts/references/creators/)
- [Samples](samples/)
- [Style and Remix](talking-shorts/references/style-and-remix.md)
- [Premium editor workflow](talking-shorts/references/premium-editor.md)
- [Multi-take story cut](talking-shorts/references/story-cut.md) for precise source-range selection, mixed footage, and a reusable edit time map.
- [Nine-domain playbook](talking-shorts/references/domain-editing-playbook.md) and [90-shot coverage index](talking-shorts/references/domain-shot-coverage.md)
- [Renderer helpers](talking-shorts/scripts/) and [asset notices](talking-shorts/assets/)

The 90-shot index records sampled shots or distinct graphic compositions. The broader 100-creator study has its own [review log](talking-shorts/references/shorts-review-log.md).

## Assets and credits

Check the bundled font and model notices under `talking-shorts/assets/`. The incoming skill credits Pixabay for its sound effects. Use the applicable asset terms when redistributing raw sound files. Source videos and stills are credited and linked in the gallery.
