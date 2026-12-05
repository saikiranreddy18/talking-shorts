# Resource list: decide it, ask once, then edit fast

After the script is approved, build one table, one row per beat, and send it to the user in a single message.

| Beat (time) | What appears on screen | Resource needed | Who gets it |
|---|---|---|---|
| 0–4 s hook | the product's official demo, playing in brackets | official demo video (link or file) | Claude downloads it from the official page; asks the user only if it can't |
| 4–11 s | launch post paragraph, key line highlighted | page URL | Claude captures it |
| … | | | |
| all | the user talking | A-roll recorded per the shoot sheet | **user** |
| end | end card | the user's long-video thumbnail + link | **user** |

## What Claude gets itself
- Pages and articles: captured live with the key phrase highlighted in the creator's style.
- Logos: from the brand's official source (`npx hyperframes media-use resolve --type logo`).
- Official demo videos on the company's own page: downloaded from that page.
- Numbers: researched, with the source link added to `sources.md`.

## What only the user can give
- The A-roll, shot to the creator's playbook ("Shoot" section).
- Screen recordings of their own screen, app or account.
- Their thumbnail, links and any personal or brand assets.
- Anything behind a login.

## Rules
- Ask once, everything together, with exact names and lengths ("a 10–15 s screen recording of the v0 credits page").
- Never use a placeholder in the final cut. If something can't be had, change that beat to a type that doesn't need it, and say so.
- Real things come from real sources. No AI-made fakes of real products, people or pages.
