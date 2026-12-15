# Editing from YouTube Shorts references

The [shot evidence](shorts-shot-evidence.csv) records 20 visually selected frame compositions per creator for 14 creators. The source pool contained 20 YouTube Shorts per creator. Each Short was sampled at the opening and at roughly 22%, 47%, and 72% of runtime. Times in the CSV identify the sampled frames. The links open around the relevant second. The notes describe what is visible. For an exact match in timing, inspect the relevant source sequence with audio before specifying an entrance, cut point, hold, easing curve, or sound cue.

## Choose one editing approach or remix two

| Reference | Build the explanation around | Frame and caption choices |
| --- | --- | --- |
| Nate Herk | Show a finished result, explain the action, prove the change. | Put the demo above the presenter on the hook. Give a compact dashboard, one metric, or test card full-frame space. Keep longer narration captions on the presenter shot. |
| Nick Automates | Promise a useful result, show the relevant controls, then show the result. | Keep the evidence and presenter in defined panels over a subtle grid. Expand the interface when the viewer needs to read it. Highlight one caption term at a time. |
| Cleo Abram | Ask a physical question, establish scale, then show the mechanism. | Use familiar scale references, one arrow to direct attention, and selective cutaways. Give labels their own space and use a separate lane for subtitles. |
| Varun Mayya | Open with a claim and visual proof, then show what a source or system actually reveals. | Alternate split-screen evidence and presenter with an isolated source, diagram, or UI on black. Preserve source attribution when cropping. |
| Vaibhav Sisinty | Introduce a novelty, sort it into named features, then demonstrate them. | Keep an upper proof lane and lower presenter lane. Swap source type at each new feature. Use numbered overlays at chapter changes where the list supports them. |
| Finance With Sharan | Set up the money question, show the number and its basis, then give its implication. | Use interview coverage, archive material, and cream or blue evidence cards. When animating a chart, keep the currency, unit, dates, and comparable scale visible. |
| Kowshik Maridi | Start with a practical consequence, calculate a worked example, then show the official source. | Crop to the relevant price, rule, or document line. Assign a stable color to each comparison state and keep the rupee value or rate legible. |
| Gohar Khan | Turn a common question into a physical task the viewer can follow. | Establish the setting, cut to a hand action, then illustrate the invisible concept over a tabletop. Keep subtitles clear of hands, props, and printed labels. |
| Vinh Giang | Demonstrate the less effective delivery and the improved delivery using the same message. | Match framing for comparisons, show the gestures or listener reaction, and use a brief text cue for the skill being demonstrated. |
| ByteByteGo | Define the actors, trace a single request, and add branches only as needed. | Build the diagram in spoken order. Keep layer names and arrow direction stable. Place the presenter and captions outside active diagram space. |
| The Tech Chap | Start with the product in hand, then show the interaction or comparison that supports the claim. | Cut from wide context to an oblique view or overhead detail. Match framing and exposure for before-and-after and camera-mode comparisons. |
| iFixit | Identify the object, expose the relevant part, and show the action in close-up. | Record fixed overhead orientation and a macro angle. Use an outline or thermal view when a detail is hard to see. Keep hands and tool contact visible. |
| Y Combinator | Lead with a concrete observation or question and let the speaker explain why it matters. | Identify a new speaker once with a lower third. Hold the shot through an argument. Cut to machinery, a launch, or another attributable visual when it provides evidence. |
| Veritasium | Set up a prediction, show the experiment, then explain why the result differs from intuition. | Keep answers and reactions visible. Cut to a full-frame diagram when the mechanism needs explanation. Hold a measured result long enough to read. |

## Remix options

- **Nick Automates × Cleo Abram** works for technical demos with a hidden mechanism. Use the panel layout to show real inputs and results. Use a full-frame cutaway when explaining what's happening between them. Keep the diagram accent consistent with the caption highlight.
- **Varun Mayya × Vaibhav Sisinty** works for news and product roundups. Pair an opening claim with an attributable source. Use clearly numbered feature changes and keep a consistent proof lane. Isolate a dense source full-frame when it needs more reading time.
- **Gohar Khan × Vinh Giang** works for study, career, and communication lessons. Show a physical or spoken before-and-after. Keep matching angles so the viewer can see the change. Use brief callouts at the action.
- **Y Combinator × Finance With Sharan** works for business cases. Open with the operator's observation, use one labeled chart or source card to prove the point, and come back to the speaker for the implication.
- **The Tech Chap × iFixit** works for product tests. Establish the product in context. Preserve orientation while moving to the internals and return to a matched view for the result.
- **Veritasium × ByteByteGo** works for software or engineering explainers. Ask for a prediction, prove what happened with a real demo, then trace the cause on one progressively built diagram.

## Turn a reference into an edit

1. Choose the reference approach or a two-style remix before writing. Give the second style a specific job, such as showing the mechanism or presenting proof. If the user has given a preferred reference Short, use that Short for cues.
2. Write original spoken beats in the order the audience needs them. Use a reference image only to choose a visual role for each beat, such as hook, evidence, explanation, comparison, or payoff. Assign camera angle and crop, caption position and emphasis, animation trigger, and expected hold.
3. When the user asks to match timing, look up at least one source sequence for each technique and watch across the cue at native speed. Record the first visible change, settled state, and next cut. Use FFmpeg to separate closely spaced cuts as needed. Mark any unresolved timing or easing as a proposed setting. Build graphics with the user's assets and keep one distinct visual hierarchy per beat.
4. Check the footage against the plan. Request missing screen recordings, product details, or alternate angles together. Use word-level timing from the user's recording to align on-screen actions. Render a representative beat in the existing HyperFrames workflow and inspect it at phone size before applying those rules to the full edit.
