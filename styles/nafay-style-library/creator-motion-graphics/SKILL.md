---
name: creator-motion-graphics
description: Creator Motion Graphics — Nafay Style Library style. High-energy business/creator explainers; punchy claims, numbers, proof mockups. Huge condensed caps slam in word by word, a yellow serif accent marks the one wo
---

# Creator Motion Graphics (Nafay Style Library)

- **Style:** Creator Motion Graphics (`creator-motion-graphics`)
- **Parent skill:** `nafay-style-library`
- **Family:** Kinetic Type
- **Canvas:** 1280x720 (landscape)
- **Demo voice:** Kokoro af_heart
- **Showcase:** https://hackers-alt.github.io/skills-showcase/ (open this style's card)
- **Folder on GitHub:** https://github.com/HackerS-ALT/skills-showcase/tree/main/styles/nafay-style-library/creator-motion-graphics

> High-energy business/creator explainers; punchy claims, numbers, proof mockups. Huge condensed caps slam in word by word, a yellow serif accent marks the one word that matters, highlighter swipes, hand-drawn circles and arrows, tilted browser and phone mockups, rolling green counters, film grain and light leaks on near-black.

## Best use cases

- Business and creator explainers
- Punchy claims with numbers
- Proof mockups and first-client stories

## Files in this folder

- `SKILL.md` — this file: how to use this style standalone.
- `base.js`
- `prompt.txt`
- `reference.html`
- `reference.html.bak`
- `style.json`
- `style.md`
- `vendor/`

## How to use this style

Read the style definition below — it is the authority for the look, motion, sound and keep-in-style rules. Build with the ground truth in this folder, `reference.html` (the complete working reference file), following the workflow below. Keep the medium the same and change only the story, the words and the props for your topic.
## Style definition

## Style card
Name: Creator Motion Graphics
Family: Kinetic Type
Look: The high-energy business-creator edit: huge condensed caps slamming in word by word, a yellow serif accent on the one word that matters, highlighter swipes, hand-drawn circles and arrows, tilted browser and phone mockups, rolling green counters, film grain and light leaks on near-black.
How it explains: Every idea gets its own beat: words land on the beat with punch zooms and shake, the wrong idea gets a red strike and a stamp, proof appears as code-drawn mockups, the key number rolls up and locks with a boom, and whip pans, RGB glitches and flash cuts carry you between scenes.

## The look
- Surface: a near-black editing-room background with slow warm and cool glows, a faint drifting grid, a vignette and film grain stepped at 24 fps. Run background() and finishing() on every frame at the reference’s strength.
- Type: Anton in caps for statements, set big (80 to 220 px). Instrument Serif italic in yellow for the one soft or emotional phrase. Inter for labels and small supporting lines. At most one yellow word per line; green only for money and growth numbers; red only for the wrong idea.
- How things appear: words slam in one at a time (large and blurred, settling with an expo ease). Cards, chips and pills pop with overshoot. Mockups swing in with a 3D tilt (drawYaw) or slide up from below.
- Emphasis: punch zoom plus shake on the hardest words; a yellow highlighter swipe that turns the word dark; a hand-drawn circle and arrow onto the thing that matters; a red strike-through for the wrong idea; a stamp for a flat rejection.
- Numbers: a rolling counter in green with a glow. When it locks: a boom, a white flash, a light leak and spark streaks.
- Proof shots: stylized mockups drawn in code (browser pages, phone chats, dashboards, cards) with invented, generic names. No real logos, brand names or real people, and nothing that would pass as a real receipt or a real message. Label figures as examples when they are illustrative.
- Scene changes: every new idea gets a cut, rotating between whip pans with motion blur, RGB glitches and flash cuts. Inside a scene keep things continuous: lines stack, shift up, get struck out, and new lines arrive.
- Chrome: a small topic label at the top left, plus a STEP pill only when the content is a real sequence.
- Pace: the hook lands in under 2 seconds, something new happens every 0.5 to 1.5 seconds, and the takeaway holds about 1.5 seconds at the end.

## Rules that keep it in style
- Change the story, the words and the props; do not change the medium. Draw every subject accurately for my topic and double-check any facts and numbers you show.
- Every frame is a pure function of t. Use CM.rng(seed) and CM.noise1(seed) for all randomness, never Math.random. Caching static layers is fine.
- It will be watched on phones: at 1280x720 keep statement text at 80 px or more, any label the story depends on at 28 px or more, and key numbers at 120 px or more. Fill the frame.
- Keep each frame fast, well under 50 ms.
- Give my topic its own demo content; do not reuse the reference's story ("How to land your first client") unless my content asks for it.

## Sound
- Music: a low drone and a riser into the first big word, the half-time beat (k.music) under the body, a tape stop on the wrong idea, and the beat back for the takeaway. Booms duck the music on their own.
- Map events to the kit: word slams get "slam" (bigger word, more gain); pills, chips and cards get "pop"; cuts get "whoosh", "glitch" or a "slam" on the flash; highlighter and hand-drawn marks get "marker"; strike-throughs get "strike"; typing gets "keys"; a sent message "send", an incoming one "ping"; clicks "click"; counters "tick" only when the shown number changes and never more than 12 per second; the big number lands on "boom" + "slam" + "shimmer"; a rejection gets "stamp".
- Full mix (no voiceover): keep the music, have at most about 3 sounds at once, and leave a moment of near-silence before the biggest hit.
- Sync is everything: the sound score reads the same TL times as the picture.

## Helpers to reuse (from the original prompt)
One self-contained HTML file (an artifact if you can), built on the reference file below:
- Keep the page, the player (play/pause, scrub, time, sound toggle, loop, Load voiceover) and the CM and SFX blocks unchanged.
- Replace the demo's story: TL, CUTS, PUNCH, SHAKE, FLASH, LEAK, PUSH, the value curves, the scene functions, SCENES, the chrome() label text and scoreSound(). Keep and reuse the style's helpers (slam, row, swipe, slamMarked, strike, scribble, handArrow, drawYaw, bubble, background, finishing and the compositor).
- Aim for 15 to 40 seconds unless my content needs more, and set the duration in TL.D.
- Keep window.seek(t), window.DURATION, window.scoreSound and window.SFX exposed, so the video can be rendered frame by frame.
- Load the style's fonts before the first draw, as the reference does: Anton, Instrument Serif (italic), Inter.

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
