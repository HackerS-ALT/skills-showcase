---
name: shadow-puppets
description: Shadow Puppets — Nafay Style Library style. A shadow-puppet theatre: jointed black silhouette puppets on visible rods, pressed against a warm backlit paper screen that glows and flickers like a flame, wit
---

# Shadow Puppets (Nafay Style Library)

- **Style:** Shadow Puppets (`shadow-puppets`)
- **Parent skill:** `nafay-style-library`
- **Family:** Character Story
- **Canvas:** 720x1280 (portrait)
- **Demo voice:** Kokoro af_heart
- **Showcase:** https://hackers-alt.github.io/skills-showcase/ (open this style's card)
- **Folder on GitHub:** https://github.com/HackerS-ALT/skills-showcase/tree/main/styles/nafay-style-library/shadow-puppets

> A shadow-puppet theatre: jointed black silhouette puppets on visible rods, pressed against a warm backlit paper screen that glows and flickers like a flame, with cut-out scenery, a wooden stage frame and fable lines in an elegant serif. Puppets slide in on their rods and act with simple jointed moves (a beak that opens, a jaw that talks, a head that tilts, legs that step). Scenery pieces slide behind them, the light flickers and breathes, and each beat of the story is narrated in a serif line at the bottom before the moral closes the curtain.

## Best use cases

- Telling a fable with shadow puppets
- Silhouette theatre storytelling
- Warm, storybook-style moral tales

## Files in this folder

- `SKILL.md` — this file: how to use this style standalone.
- `prompt.txt`
- `reference.html`
- `style.json`
- `style.md`
- `vendor/`

## How to use this style

Read the style definition below — it is the authority for the look, motion, sound and keep-in-style rules. Build with the ground truth in this folder, `reference.html` (the complete working reference file), following the workflow below. Keep the medium the same and change only the story, the words and the props for your topic.
## Style definition

## Style card
Name: Shadow Puppets
Family: Character Story
Look: A shadow-puppet theatre: jointed black silhouette puppets on visible rods, pressed against a warm backlit paper screen that glows and flickers like a flame, with cut-out scenery, a wooden stage frame and fable lines in an elegant serif.
How it explains: Puppets slide in on their rods and act with simple jointed moves (a beak that opens, a jaw that talks, a head that tilts, legs that step). Scenery pieces slide behind them, the light flickers and breathes, and each beat of the story is narrated in a serif line at the bottom before the moral closes the curtain.

## The look
- Every character and prop is a solid black silhouette (#120c08) drawn in code with clean, readable outlines and a few cut-out holes (an eye, a pattern), held by thin rods running to the bottom of the screen.
- Puppets are jointed: each moving part rotates around a pivot (jaw, beak, head, wing, legs). Animate with simple, slightly stiff motion, like hands working the rods.
- The screen is warm backlit paper (radial glow #ffcf8a to #c4743a) that flickers gently (a noise-driven brightness change) with a faint paper grain; a dark wooden frame and red curtains surround it.
- Scenery (trees, hills, houses) is also silhouette, sliding in from the sides behind the puppets.
- Type: Cormorant Garamond 600 for narration in a dark band at the bottom, italic for the moral.
- Use public-domain fables and folk tales, or original stories.

RULES THAT KEEP IT IN STYLE
- Change the story, the words and the props; do not change the medium. Draw every subject accurately for my topic and double-check any facts and numbers you show.
- Every frame is a pure function of t. Use CM.rng(seed) and CM.noise1(seed) for all randomness, never Math.random. Caching static layers is fine.
- It will be watched on phones: at 720x1280 keep narration at 44 px or more, the moral at 56 px or more, and puppets at least a third of the frame height. Fill the frame.
- Keep each frame fast, well under 50 ms.
- Give my topic its own demo content; do not reuse the reference's story ("The Fox and the Crow (an Aesop fable)") unless my content asks for it.

SOUND
- Music: a gentle folk melody on plucked strings (triangle plucks) with a soft drone.
- Map events to the kit: puppets entering get a wooden creak (a low filtered noise sweep) and SND.tap; talking gets soft clicks; the key action gets a small drum hit (SND.thud); the curtain gets a long soft "whoosh"; the moral gets an open chord. A low flame crackle runs under everything.
- Voiceover mix: the player calls SFX.live with { voiceover: true } once narration is loaded. Keep the melody very low and mark creaks soft: true.
- Sync is everything: the sound score reads the same TL times as the picture.

IF YOU CAN RUN CODE
Render an MP4: open the file in headless Chrome, call window.seek(i / 30) for every frame, capture the canvas and pipe the frames into ffmpeg. Render the effects with SFX.render(window.scoreSound, window.DURATION, 48000, { voiceover: false }), which returns interleaved stereo floats, and mux them in. With a voiceover, render the effects with { voiceover: true } and mix them under my audio file.

## Rules that keep it in style
- Change the story, the words and the props; do not change the medium. Draw every subject accurately for my topic and double-check any facts and numbers you show.
- Every frame is a pure function of t. Use CM.rng(seed) and CM.noise1(seed) for all randomness, never Math.random. Caching static layers is fine.
- It will be watched on phones: keep text large and phone-legible and fill the frame.
- Keep each frame fast, well under 50 ms.
- Give my topic its own demo content; do not reuse the reference's demo story unless my content asks for it.

## Sound
SOUND
- Music: a gentle folk melody on plucked strings (triangle plucks) with a soft drone.
- Map events to the kit: puppets entering get a wooden creak (a low filtered noise sweep) and SND.tap; talking gets soft clicks; the key action gets a small drum hit (SND.thud); the curtain gets a long soft "whoosh"; the moral gets an open chord. A low flame crackle runs under everything.
- Voiceover mix: the player calls SFX.live with { voiceover: true } once narration is loaded. Keep the melody very low and mark creaks soft: true.
- Sync is everything: the sound score reads the same TL times as the picture.
Render an MP4: open the file in headless Chrome, call window.seek(i / 30) for every frame, capture the canvas and pipe the frames into ffmpeg. Render the effects with SFX.render(window.scoreSound, window.DURATION, 48000, { voiceover: false }), which returns interleaved stereo floats, and mux them in. With a voiceover, render the effects with { voiceover: true } and mix them under my audio file.
- Bed and event sounds come from the reference's SFX kit and scoreSound(); the sound score reads the same TL times as the picture. Keep the voiceover clear over the music and effects soft.

## Helpers to reuse (from the original prompt)
One self-contained HTML file (an artifact if you can), built on the reference file below:
- Keep the page, the player (play/pause, scrub, time, sound toggle, loop, Load voiceover) and the CM and SFX blocks unchanged. Also keep the shared library helpers block (track, txt, chip, slam, rise, wordLine, hd, footage, composite, cam, punch, makeGL and the sound helpers) unchanged.
- Keep the canvas at 720x1280 (9:16, for Shorts, Reels and TikTok).
- Replace the demo's story: TL, the puppets (crowPuppet and foxPuppet: their shapes, joints and rod points), the scenery pieces, the story LINES and the moral, and scoreSound(). Keep and reuse the style's helpers (the backlit screen with flame flicker and paper grain, the wooden frame and curtains, solid black silhouettes with thin rods to the bottom edge, jointed parts that rotate around pivots, the slide-in of puppets and scenery, the serif narration lines and the curtain close).
- Aim for 15 to 40 seconds unless my content needs more, and set the duration in TL.D.
- Keep window.seek(t), window.DURATION, window.scoreSound and window.SFX exposed, so the video can be rendered frame by frame.
- Load the style's fonts before the first draw, as the reference does: Cormorant Garamond (600, italic), Inter (600).

## Parent skill workflow

You make a finished narrated animated video from a topic/script + word-level voiceover timing, in one of 59 styles. **Everything is code**: canvas/Three.js drawing, a synthesized sound kit, headless Chrome capture, ffmpeg. No AI images or video, no API keys.

`SKILL` below means this skill's folder. Each style lives in `styles/<slug>/` with:
- `reference.html` — the complete working reference file for that style (page + player + CM helpers + SFX kit + demo scenes + sound score). **Ground truth. Read it before building in that style.**
- `style.md` — the style's look, motion, sound and keep-in-style rules.
- `style.json` — id, title, family, fonts, demo duration/still.
- `prompt.txt` — the full original Nafay prompt for that style.
- `base.js` — for the four styles that also exist in the ai-video-editor skill (creator-motion-graphics, chalk-talk, data-story, pop-info): the same story code as a standalone JS module. The reference HTML is the fuller ground truth (it also has the page and player); the base.js scene code matches it.

## 1. Intake — ask for topic AND word timings first

Ask in one go, only what's unknown:
1. **Topic or script** — if no topic yet, ask for it before building anything.
2. **Word-level SRT or word timestamps of the voiceover** — if the user only has the audio file, offer to transcribe it into word timings (local Whisper word timing; see the ai-video-editor / faceless-shorts skills for the transcription path). If there is no voiceover yet, use estimated timings and say so.
3. Length (default 15–40 s), voice (if an AI voice is wanted), music (built-in bed / none / their own royalty-free file).

## 2. Timing — the shared contract (every style)

- Turn the timing into a list of words with start and end times in seconds. If the timing is per line only, spread each line's words across its span in proportion to their length.
- **Duration = the last word's end + ~1.2 s.** Set it in `TL.D` (and `window.DURATION`).
- Build the timeline (TL) from these times. On-screen elements land on their spoken words (within 0.03 s where the style specifies it). A counter lands at the exact moment its number is spoken. Emphasis moves go on stressed words.
- **Cuts only at idea boundaries** (a new step, a new claim, a reveal) — never mid-word. Finish each cut just before the next idea's first spoken word.
- Keep the player's **Load voiceover** button working so the user can drop in their audio and hear it in sync.

## 3. Storyboard first — then WAIT for OK

Before building, show a storyboard and wait for the user's OK:
- One HTML page (an artifact if you can) with a grid of **6–10 panels, one per beat**. Draw each panel on a canvas with the reference's own helpers, scene drawing and finishing pass, so the stills already look like the finished piece. No animation or sound yet.
- Under each panel: the beat number, its start and end time, the exact on-screen words, the camera move or emphasis, how it gets there from the previous beat (the same scene continuing, or a cut and which kind), and its key sounds.
- Below the grid, list any facts or numbers you had to assume.
- When the user approves it (or after their changes), build the full animation and reuse the storyboard's drawing code.

### Channel flow exception (standing rule)
For the **Documents History weekly channel flow**, the storyboard-OK step is replaced by the plan job's decision: the channel flow (weekly plan / daily build / long-form build jobs) decides topic and style itself and builds without waiting for user OK. One-off style-library videos (outside the channel flow) keep the ask-topic + storyboard-OK flow above. Channel builders: do not block waiting for user approval; the plan is the approval.

## 4. Build — one self-contained HTML file

- Start from the style's `reference.html`. Keep the page, the player (play/pause, scrub, time, sound toggle, loop, Load voiceover), and the CM and SFX blocks **unchanged**. Also keep the shared library helpers block unchanged (track, txt, chip, slam, rise, wordLine, hd, footage, composite, cam, punch, makeGL and the sound helpers, where present).
- Replace only the story parts: TL, the scenes / story data, the demo's content and `scoreSound()`. Keep and reuse the style's helpers (named per style in its `style.md`).
- Keep the style's canvas size (see table above). For Exploded View keep the local vendored Three.js r128 script (`styles/exploded-view/vendor/three-r128.min.js`) and build every 3D object in code: no models or textures from the web. The same applies to the 13 new 3D styles (clay-diorama, bio-glow, cosmic-scale, low-poly-atlas, size-lineup, data-city, glass-icons, iso-cutaway, globe-arcs, physics-toybox, deep-layers, synth-grid, product-turntable), each with its own `vendor/three-r128.min.js`.
- Aim for **15–40 s** unless the content needs more.
- Keep `window.seek(t)`, `window.DURATION`, `window.scoreSound` and `window.SFX` exposed, so the video can be rendered frame by frame.
- Load the style's fonts before the first draw, as the reference does.
- **Offline rule (26 Nov 2026):** every style is fully self-contained — fonts and Three.js are vendored under `styles/<slug>/vendor/` and referenced by relative path. Never re-add a CDN link (Google Fonts, cdnjs, unpkg, jsdelivr) or any other network fetch to a built video file; copy the style's `vendor/` dir with the HTML.
- **Every frame is a pure function of t.** Randomness only via `CM.rng(seed)` / `CM.noise1(seed)` — never `Math.random`. Caching static layers is fine. Keep each frame fast, well under 50 ms.

## 6. Facts, taste and safety (all styles)
- Draw every subject accurately for the topic and **double-check any facts and numbers you show**. No real logos, brands or real people; mockups/receipts/messages use invented generic names, and illustrative figures are labelled as examples. Data Story: never invent a number — ask if you can't verify one.
- Give the topic its own demo content; do not reuse the reference's demo story unless the content asks for it.

## 7. QA — never show a frame you haven't looked at
Render a contact sheet (a frame every 0.5 s, time-stamped) and read the whole sheet, then key frames full size. For every frame ask: does it make sense (one visual mode per shot, props move with what holds them, nothing appears before its cause)? Does it match the narration at that moment (picture changes just before its line; reveals land on their word)? Is anything colliding (moving things never cross labels, pills, the caption zone or each other by accident)? Is the text spelled right and phone-legible (see each style's minimums)? Is the sound in sync with the same TL times as the picture, voice clear over the music, effects soft? Fix, re-render the sheet, re-check.

## 8. Render an MP4 (if code can run)
Open the file in headless Chrome, call `window.seek(i / 30)` for every frame, capture the canvas and pipe the frames into ffmpeg. Render the effects with `SFX.render(window.scoreSound, window.DURATION, 48000, { voiceover: false })`, which returns interleaved stereo floats, and mux them in. With a voiceover, render the effects with `{ voiceover: true }` and mix them under the user's audio file (effects mixed under the voiceover; `SFX.live` is called with `{ voiceover: true }` once narration is loaded in the player).

## 9. Deliver
Open the MP4 for the user. Also give: a title, a caption and hashtags, the best cover frame, and (for own-recording mode) the script with each line's timing. Offer one round of precise changes and re-render only what changed.

## Sources
- The 7 Nafay 3D Style Library prompts pasted by the user on 26 Nov 2026 (main chat message e3223a33-efd1-4c07-b98c-431d7faafa30) — each with its complete working reference HTML. All 7 reference HTMLs were recovered verbatim; see README.md for per-style provenance.
- Styles creator-motion-graphics, chalk-talk, data-story and pop-info also exist in the ai-video-editor skill (zip `ai-video-editor.zip`); their `base.js` / `style.md` / `style.json` here are copies of those files. The pasted reference HTML for those four matches the ai-editor scene code — the only material difference is packaging: the pasted reference is the full HTML page including the player (`window.seek`, `window.DURATION`), while `base.js` is the story code alone.
- Exploded View, Paper Craft and Storybook exist ONLY in the pasted prompts — their ground truth is the recovered `reference.html`.
- 52 more styles from the pasted file `~/workspace/user/files/pasted-text_0_auzn.txt` (26 Nov 2026, 55 prompts; creator-motion-graphics, clean-tech and paper-craft skipped as already present). All 52 reference HTMLs recovered verbatim and vendored offline; see OFFLINE.md.
