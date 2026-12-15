# Pattern library and plan format

## plan.json
```json
{
  "creator": "kowshik-maridi",
  "video": "C:/Users/me/Videos/pf-update.mp4",
  "width": 1080, "height": 1920, "duration": 58.4,
  "face": {"face": [0.33, 0.2, 0.34, 0.19], "head": [0.29, 0.13, 0.42, 0.29]},
  "overlays": [
    {"type": "headline", "start": 0.2, "end": 58.0, "text": "PF డబ్బులు ఇప్పుడు WhatsApp లో", "highlight": "WhatsApp"},
    {"type": "logos", "start": 1.1, "end": 3.4, "srcs": ["epfo.png"], "zone": "beside"},
    {"type": "fact", "start": 6.0, "end": 8.8, "text": "₹1,500 PER YEAR"}
  ]
}
```
- `creator` picks the look (palette, fonts) and the cutaway limit from `creators.json`. `style` can override the look: `mono`, `editorial`, `print`, `print-blue`, `utility-te`, `nate`, `nick`, `cleo`, `gohar`, `vinh`, `bytebytego`, `ifixit`, `techchap`, `veritasium` or `yc` (one per creator; see `references/creators.json`).
- `face` comes straight from `scripts/face_zone.py`.
- Times are seconds in the speaker's video, taken from the transcript's word times. Start an overlay on the first word of the idea and end it after the idea's last word.
- Telugu text switches to Noto Sans Telugu automatically.
- Optional top-level keys:
  - `"captions": {"words": "transcript.json", "mode": "serif|plain|bold|chip", "group": 3, "color": "#FFD23F"}`: word-timed captions that dodge cards and the face. Varun = chip, Vaibhav = serif, Sharan = plain, Kowshik = none.
  - `"punches": {"words": "transcript.json", "zoom": 1.12}`: a hard cut-in on every other sentence.
  - `"sfx": true`: pop, whoosh and click on visual events, with takes rotated (Pixabay-licensed, `assets/sfx`).
  - `"music": {"src": "bed.mp3", "volume": 0.12}`.

## Zones (where a card may sit)
| zone | where | use |
|---|---|---|
| `above-head` | between the top safe line and the head | Varun selfie cards, Kowshik pop-ins, logos. Falls back to `chest` when there is no room |
| `beside` | left or right of the head, whichever side is wider | Kowshik, when the speaker sits off-centre |
| `chest` | just under the chin | Vaibhav cards, fact boxes |
| `lower` | bottom 30% | chips |
| full frame | covers the speaker completely (a cutaway) | every type marked "full" below |

`build.py` warns whenever a card would touch the head box, and when cutaways hide the speaker longer than the creator's `max_cutaway`.

## Types
| type | fields | full? | from |
|---|---|---|---|
| `punch` | `zoom` | no; a hard cut-in on the speaker | all four |
| `split` | `src` (image/video) or `title`; `label` (● SOURCE header), `frame` (orange corner brackets), `media_start`, `push` | no; the speaker slides to the bottom half; back-to-back splits push in from the right | Varun hook, Vaibhav body |
| `quote` | `label`, `text` | no; held two-level line (above the seam in a split, at the chest otherwise) | Vaibhav |
| `checklist` | `kicker`, `title`, `label`, `items[]`, `done`, `tag` | yes; dips to black at the end | Vaibhav |
| `card` | `src`, or `title` + `body`; `zone`, `w`, `h` | no | all four |
| `article` | `lines[]`, `highlight` (index), `source`; `zone` | no | Varun, Sharan, Kowshik |
| `logos` | `srcs[]`; `zone` | no | Kowshik, Sharan |
| `chip` | `text`; `zone` | no; italic serif for `editorial` | Varun chips, Vaibhav serif words |
| `fact` | `text`; `zone` | no; yellow box | Kowshik |
| `badge` | `n`, `text` | no; bottom-left `#NN` | Vaibhav lists |
| `headline` | `text`, `highlight` (word), `look`: `pill` (Varun selfie title) or `impact` (Kowshik condensed caps, words pop in) | no; top bar | Varun, Sharan, Kowshik |
| `pip` | `src` (card/doc image), `title`, `bg`, `scale` | yes; the speaker shrinks into the bottom-right corner | Kowshik |
| `counter` | `from`, `to`, `prefix`, `suffix`, `decimals`, `label`; `full` (default true); `circle` + `title` (Sharan's growing circle) | yes, unless `full: false` | Varun, Sharan |
| `gauge` / `donut` | `value` (0–100), `display`, `label` | yes | Varun, Sharan |
| `waffle` | `value` (%), `label` | yes | Sharan |
| `bars` | `title`, `items[{label,value,display}]`, `highlight` | yes | Sharan |
| `chapter` | `n`, `text` | yes; giant numeral | Varun, Vaibhav |
| `title-word` | `text` | yes; one giant word | Varun |
| `diagram` | `nodes[]` (2–5 short labels) | yes; line boxes with arrows | Varun |
| `broll` | `src`, `label`, `push` | yes; slow push-in | all |
| `phone` | `src`, `title` | yes; phone frame | Kowshik, Varun |
| `before-after` | `a`, `b`, `tagA`, `tagB` | yes; stacked | Vaibhav |
| `endcard` | `title`, `sub`, `src`, `label`; `look: "follow"` + `handle` (Sharan's follow card) | yes | Vaibhav, Sharan, Kowshik |

## Matching what is said to a type
| the line says… | use |
|---|---|
| a number, money, a percentage | `counter`; `gauge`/`donut` for a share; `waffle` for "X out of 100"; `fact` in Kowshik style |
| a comparison of 2–4 things | `bars`; `before-after` when there are two visuals |
| a company, app, bank, government body | `logos` (the real logo, from its own site or press kit) |
| a news event, report or law | `article` with the key sentence highlighted (a real screenshot as `card` if the user has one) |
| a tweet or post | `card` with the screenshot |
| "first / second / number 3" | `badge` (Vaibhav), `chapter` (Varun) |
| a process or how something works | `diagram`; `phone` for app steps |
| one strong word or punchline | `title-word` (Varun), `chip` |
| the opening claim | `split` (Varun/Vaibhav) or `headline` (Sharan/Kowshik) |
| the CTA at the end | `endcard` (not Varun) |

Real things come from their source: screenshots, logos and footage the user supplies or that you download from the official page. Draw only abstract ideas (numbers, diagrams). No cartoon or mascot art.


## `panel` — creator-exact layouts (Nate Herk, Nick Automates, Varun Mayya, Vaibhav Sisinty)
Uses the measured positions in `LAYOUTS` (scripts/build.py) for the plan's `creator`. The speaker is moved into that creator's face window (clipped, scaled to fill, face kept whole) and comes back full-frame when the panel ends.
```json
{"type":"panel","start":0.1,"end":3.0,"src":"shot.png","title":"Claude Code","title_box":"Video studio"}
{"type":"panel","start":5.0,"end":7.6,"card":{"kicker":"Cost per video","number":"₹0","body":"one skill, five prompts"}}
{"type":"panel","start":7.8,"end":10.4,"variant":"full","dark":true,"card":{"title":"You built 12 videos"}}
{"type":"panel","start":7.8,"end":10.4,"src":"prompt.png","label":"Prompt 01","quote":"It costs zero rupees."}
```
Fields: `src` image/video or `card` {kicker,title,number,body}; `variant` split (default) or full; `dark`; `title` + `title_box` (hook); `label`, `quote`, `frame` (Vaibhav); `title` = big serif name super (Varun).
Caption modes to pair: Nate `nate` (group 1), Nick `nick` (group 2), Varun `chip` (group 3), Vaibhav `serif` (group 3). `*word*` marks the accent word.
