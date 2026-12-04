---
name: math
description: Math — CTH Animate style. A manim-style math explainer look: coloured math on a near-black stage, with serif type written on, axes and graphs swept-drawn, equations transforming into eac
---

# Math (CTH Animate)

- **Style:** Math (`math`)
- **Parent skill:** `cth-animate`
- **Family:** cth-animate
- **Canvas:** 1080x1920 (portrait)
- **Demo voice:** Kokoro af_heart
- **Showcase:** https://hackers-alt.github.io/skills-showcase/ (open this style's card)
- **Folder on GitHub:** https://github.com/HackerS-ALT/skills-showcase/tree/main/styles/cth-animate/math

> A manim-style math explainer look: coloured math on a near-black stage, with serif type written on, axes and graphs swept-drawn, equations transforming into each other and a tracking dot with a live decimal readout. Clean vector strokes where the colour coding does the work.

## Best use cases

- Math explainers: formulas, proofs, functions and rates
- Ideas with a picture, like a geometric fact
- Rigorous explainers where the math on screen must be true

## Files in this folder

- `SKILL.md` — this file: how to use this style standalone.
- `STYLE.md`
- `demo/`
- `kit.js`
- `sample.png`

## How to use this style

Read the style definition below — it is the authority for the look, motion, sound and keep-in-style rules. Build with the ground truth in this folder, `demo/index.html` (the style's working demo) and `kit.js`, following the workflow below. Keep the medium the same and change only the story, the words and the props for your topic.
## Style definition

![sample](sample.png)

A manim-style math explainer look. Coloured math on a near-black stage:
- serif type that is **Written** on
- axes, number planes and graphs that **ShowCreation** sweeps draw
- equations and shapes that **Transform** into each other
- a tracking dot with a live decimal readout
- a small pi-shaped hero with eyes that watches the math happen

The motion is smooth, on 1s, and eased with manim's sigmoid `smooth`. Nothing boils and there's no texture or grain. It's clean vector strokes, so the colour coding does the work.

Use it when the subject is an idea with a picture: a formula, a proof, a function, a rate, a geometric fact. The look promises rigour, so it only works when the math on screen is true.

## Palette

These are manim's colour constants (`MC.*` in the kit). Most colours carry meaning: **give each quantity one colour and keep it everywhere**: in the formula, on the figure, in the labels, in the readouts and in the captions.

| key | value | use |
|---|---|---|
| `bg` | `#0E0E10` | the stage (and `STYLE.paper`). Near-black, flat |
| `white` | `#FFFFFF` | operators (`+ = ( )`), neutral text |
| `grey` / `greyC` / `greyD` | `#BBBBBB` / `#888888` / `#444444` | axes and ticks / secondary labels, tags / underlines, guides |
| `blueD` | `#29ABCA` | number-plane lines only (at 14–42% alpha) |
| `red` | `#FC6255` | quantity 1 (demo: `a`, `cos θ`) |
| `green` | `#83C167` | quantity 2 (demo: `b`, `sin θ`) |
| `yellow` | `#F7D96F` | quantity 3, often the result or the "whole" (demo: `c`, `1`, the circle, the tracking dot) |
| `blue` | `#58C4DD` | quantity 4, often the angle or the parameter (demo: `θ`) |
| `teal` / `gold` / `purple` / `maroon` / `pink` / `orange` | `#5CD0B3` / `#F0AC5F` / `#9A72AC` / `#C55F73` / `#D147BD` / `#FF862F` | more quantities, when a piece needs them |
| `yellowP` | `#FFFF00` | pure yellow, for Flash only |
| `pi` / `piD` | `#2E86AB` / `#1C5A75` | the hero's body and edge (never a quantity's colour) |

Fills are the stroke colour at 14–35% alpha (manim's `fill_opacity`). Captions sit on a black BackgroundRectangle at 75% alpha.

## Type

- **Serif for all math and prose:** `Cambria, "Cambria Math", "Latin Modern Roman", "CMU Serif", "STIX Two Text", "Times New Roman", Georgia, serif` (`MATH_SERIF`). Cambria comes first because it has a real italic; Cambria Math has none, so the browser would fake it.
- **Mono for code:** `Consolas, Menlo, "DejaVu Sans Mono", "Courier New", monospace` (`MATH_MONO`).
- **TeX conventions:**
  - variables are italic (`mv`)
  - digits, function names (`cos`, `sin`, `log`) and units are upright (`mn`)
  - binary operators and relations get TeX's spacing (automatic in `texLayout`)
  - superscripts are at 0.6 size
  - use a true minus `−` (`fmtNum` does this)
- **Sizes at 1080×1920:**
  - the main formula: 90–110px
  - a second line: 60–70px
  - labels on a figure: 40–52px
  - tick labels: 28–32px
  - captions: 50px
  - nothing under 28px

## Motion habits

- **On 1s** (`STYLE.ones = true`): TT advances every frame. Easing is manim's `smooth` (`smoothM`, a sigmoid with inflection 10) or `thereBack` for Indicate / hop moves. Never linear, except a value that a tracker drives.
- **Run times about 1s:** Write 0.7–1.0s, ShowCreation 0.5–1.0s, Transform 0.8–1.0s, FadeIn 0.3–0.5s, Flash 0.4–0.5s. `runS(t0, d)` is a `play(..., run_time=d)` starting at `t0`.
- **Lag ratios (LaggedStart):** about 1.2–1.4 across the glyphs of a Write, and 0.5 across sibling objects. Use `lagged(p, i, n, 0.5)` for the three squares or three sides.
- **Write:** the outline draws on over each glyph's first half, the fill fades in over its second half, lagged left to right. Formulas are Written, not typed, and they never pop.
- **ShowCreation:**
  - a line, an arc or an axis sweeps from its start
  - a closed shape draws its border, then the fill fades up (DrawBorderThenFill)
  - axes come before ticks, and ticks before labels
- **Transform:** an equation turns into the next one by matching terms (`transformTex`, ids). Terms that stay glide to their new place. Terms that change cross-fade while they move. A shape turns into a shape (`STYLE.blob`, the morph bridge).
- **Trackers:**
  - a value moves smoothly (`keysM`)
  - the dot, the drop lines and the readouts are recomputed from it every frame
  - the readout shows the honest value at its precision
- **The camera stays still.** If you need a zoom, make it one slow, eased push.
- **Formats:**
  - **9:16** (1080×1920, 24fps, 120 BPM): the 8th grid is 6 frames.
  - **Native b-roll** is 16:9 at 60fps (1920×1080). At 120 BPM an 8th is exactly 15 frames, so cuts land on whole frames. A 16th would be 7.5 frames, so stay on 8ths.

## Frame checklist

Check every key frame against this before you call it done:

1. **One idea per frame.** A frame shows one step of the argument: one formula being Written, one figure being built, or one Transform. If two things are animating, they're the same step in two forms, like the equation and its picture.
2. **Colour-coded variables are consistent.** Every quantity has exactly one colour, and it's the same in the formula, on the figure, in labels, in readouts and in captions. The hero's blue and the grey guides are never a quantity's colour. A term that changes identity (`a` → `cos θ`) keeps its colour through the Transform.
3. **The equation and the picture agree.**
   - The numbers on screen are the numbers the figure shows: 16 cells in the square on 4, and a readout computed from the same tracker as the dot.
   - Rounded values must still add up as displayed.
   - If a claim isn't exactly true at the shown precision, change what you show.
4. **The text is real math, typeset cleanly.**
   - italic variables, upright functions and digits
   - TeX spacing round operators, a true minus sign
   - superscripts raised and smaller
   - no label crossing a stroke, and no label crossing another label
   - labels sit on the side of a segment away from the figure, and fade when their segment gets too short
5. **Motion explains.** Every move maps to a step of the argument: drawing a side defines it, a square appearing is "squaring", a Transform is a substitution, a sweep is "for every θ". Decorative motion is limited to the hero (blink, hop) and the Flash on the result.
6. **Safe area and breathing room.** Everything sits inside x 60–940, y 250–1500 on 9:16. The formula stays at the top, the figure in the middle, readouts low left, the hero low right, and the caption at y 1440.
7. **Background life is quiet.** Use a faint number plane, tick marks, unit cells, a right-angle mark, a section tag or a coordinate label. Use three or more, all low-contrast and all true.

## Kit API (`styles/math/kit.js`, on top of `kit/core.js`)

- **Easing / time:**
  - `smoothM(u)`, `thereBack(u)`
  - `runS(t0, d)`: smooth progress of a play at t0
  - `lagged(p, i, n, lag)`
  - `keysM([[t, v], ...])`: a smooth keyframed value
  - `fmtNum(v, d)`
- **Text:**
  - `writeText(segs, x, y, size, p, { align, color, it, lag, alpha })`: segs = string or `[{ s, c, it }]`
  - `mText(...)`: already written
  - `writeGlyph`, `textW`
- **Formulas:**
  - tokens `mv(s, c, { sup, sub, id })` (italic) and `mn(...)` (upright), operator strings `'+'`, `'='`, `'−'`, fractions `{ frac: [num, den], c }`, spaces `{ sp: em }`
  - `writeTex(tokens, x, y, size, p, o)` returns the screen layout
  - `texBox(layout, id)`: the box of a term (for a Flash, brace or arrow)
  - `transformTex(A, B, x, y, size, u)`: TransformMatchingTex by token id
- **Strokes:**
  - `segLine(x1, y1, x2, y2, c, w, p, al)`
  - `showCreation(P, p, { c, w, closed, fill })`
  - `mArrow(x1, y1, x2, y2, c, w, p)`
  - `mBrace(x1, y1, x2, y2, { side, label, p })`
  - `rightAngle(x, y, d1, d2, s)`
  - `angleArc(x, y, r, a0, a1, c, p)`
  - `squareOn(x1, y1, x2, y2, side)`, `cellGrid(Q, n, c, al)`
  - `polyPath(P)`
  - `flashAt(x, y, u, c, r)`
  - `indicateS(u)`
- **Plots:**
  - `axes2({ at, u, x, y, ext, step, tick, labels, p })` returns `{ to(x, y), ... }`
  - `numberPlane(A, { step, sub, p })`
  - `graphM(A, f, x0, x1, p, { c, w, area })`
  - `dropLines(A, x, y)`
- **Trackers:**
  - `trackDot(x, y, c)`
  - `readout(label, v, d, x, y, size, { c, align, p })`: writes `label = value`
- **Hero:** `piHero(x, y, s, { look: [x, y], mood: 'calm' | 'wow' | 'happy', hop, key })`. Feet at (x, y). Sets `SPARK_AT`. It blinks on its own, deterministically.
- **Overlays (DEFER):**
  - `mathCaption(segs)`: a written caption on a BackgroundRectangle at (CX, 1440)
  - `mathTag(str)`: a grey italic section tag, top left
- **STYLE:**
  - `paper` is the stage colour, and `backdrop(c)` is a flat fill
  - `window` shows the world through the bridge outline, rimmed in the bridge shape's own colour
  - `blob` is a coloured stroke over a 32% fill (the Transform look)
  - `hero` and `heroPts` give the pi hero for hero-to-hero bridges
  - `ones: true`, and there's no post pass
- **Needs from the head:** `CX` (caption centre x). `HAND` is only used by the storyboard title, so set it to the serif stack.

## Do / don't

- **Do** write the colour code down first (quantity → colour), then use it everywhere, captions included.
- **Do** build the figure in the order of the argument: sides, then squares, then cells, then the count, then the sum.
- **Do** compute every readout from the same tracker that moves the picture. Round so the displayed arithmetic is exact. The demo shows `sin²` as `1 − round(cos²)`.
- **Do** bridge eras with a shape that *is* the next idea: the square on c becomes the circle of radius c.
- **Don't** use grain, wobble, boil, drop shadows, gradients behind math, or textures. This is the one clean style.
- **Don't** use pure `#FFFF00` for anything but a Flash. Don't use pure black for the stage.
- **Don't** let a label sit on a stroke. Don't let tick labels sit where a curve crosses the axis.
- **Don't** pop formulas in, and don't type them like a terminal. Write them.
- **Don't** state anything the math doesn't support, even in a caption.

## Proven on

Two short math explainers (20s and 30s, 16:9 at 60fps), and this demo (6s 9:16):
- `a² + b² = c²` drawn as a 4-3-5 triangle with 16 + 9 = 25 unit cells
- the square on c morphs into the unit circle
- the formula Transforms to `cos²θ + sin²θ = 1` while a live readout keeps summing to 1

## Parent skill workflow

You make short animated videos in code: one `<canvas>`, drawn and scored procedurally, deterministic frame by frame, rendered with a headless browser and ffmpeg. The story follows a grammar studied from strong short-form animation; the look is a **style** — a plug-in kit chosen from [styles/](styles/README.md) or made from the user's references with [new-style.md](new-style.md).

**Requirements:** Node 18+, Playwright with Chromium (`npm i -g playwright && npx playwright install chromium`), ffmpeg on PATH. Check them first; if one is missing, tell the user the install command and stop. For a voice-over, Python with `faster-whisper` (`pip install faster-whisper`) times every word; without it the word times are estimated.

All paths below are relative to this skill's base directory. Pieces live in the user's project at `pieces/<name>/` (create `pieces/` if needed); styles the user makes live in `<project>/styles/<name>/`.

## Non-negotiables

1. **No animating before the storyboard is approved.** The check-ins exist because a wrong story or look costs a full build.
2. **Look at references before drawing anything** — the user's, or the style's `sample.png` and demo. Then check every key frame against [grammar/FRAME.md](grammar/FRAME.md) and the style's own checklist in its `STYLE.md`.
3. **Every factual claim on screen is checked with a web search** and listed with its source in the brief. Never claim "first" without a source.
4. **Single file, all code:** one `index.html`; everything is drawn and synthesized in code — no image/audio/video files, no `data:` URIs, no URLs, no web fonts in the code. `tools/build.mjs` enforces it. Two opt-in exceptions, both the user's own: **assets** (screenshots and logos in `<piece>/assets/`, embedded by the build) and **a music track** (joined at export). See Assets and Music below.
5. **Deterministic:** seeded randomness only (`RNG(...)`), the boil index `B` for per-step variation. Never `Math.random()` or wall-clock time.
6. **Reference media stays local.** Never commit it, copy its code, or name its artist in published output unless the user asks to credit them.
7. **"Done" is measured:** `tools/review.mjs` passes and you have looked at the contact sheets. Report the numbers, not "looks good".
8. **Ask with options.** Use AskUserQuestion with a recommended default first, so the user can answer in one click.

## The flow

### 0. Intake
Ask the questions in [intake.md](intake.md) — only the ones you can't infer. For the look, build the gallery (`node tools/gallery.mjs <out.png> [<project>/styles]`, ~3s), show it and ask: **which of these, or show me a reference?** Then study the references yourself against FRAME.md and the style's checklist.

### 1. Story check (text, fast)
Pick the **format** from [grammar/FORMATS.md](grammar/FORMATS.md) — the plot engine decides it (a history is a chronology joined by morphs; a mission cuts on the beat; a list is a catalogue). Read [grammar/STORY.md](grammar/STORY.md). Web-check the facts. Then show the user:
- the one-line idea and the sayable device ("the spark gains a ray each era and ends as the answer")
- the format and why, the style, length, BPM
- a numbered beat table: time, what happens, the bridge into the next beat, the sound's role (where the silence is, where the loudest hit is)

Ask: **approve / change beats / different angle.** Revise until approved. This is where "I meant X, not Y" gets caught cheaply.

### 2. Look check (2–4 style frames)
Start the piece at `pieces/<name>/`: copy `piece.json` and `src/` from the style's demo (`styles/<name>/demo/`) — it already speaks the style's kit and joins eras with a morph — or from [templates/beat-cut/](templates/beat-cut/) for a piece that cuts hard on the beat (8ths, a 16th-note rush on odd frames, one era per shot, framings from cameras), or [templates/piece/](templates/piece/) for the plainest cut-paper morph. Set `"style"` in `piece.json`, then write `brief.md` and `LOG.md` fresh (the template's are placeholders).
- **A shipped style:** read its `STYLE.md` and demo and draw with its kit.
- **The user's references:** follow [new-style.md](new-style.md). Measure the references first (`tools/measure/refs.mjs`); the piece's own style frames *are* the matched frames, so this is **one** check-in: the compare sheets and the frames together. Save the style folder after the piece is approved (the piece becomes its "proven on").

Draw 2–4 of the most different beats as full-size frames. Each must pass FRAME.md and the style's checklist. Render them side by side with `node tools/still.mjs pieces/<name> 2.25,9.75,16.5 look.png --scale 0.5` (or `tools/storyboard.mjs` with `TIMELINE.board` set to those beats), and show the image. Ask: **thumbs up per frame / change the look / try another style.**

### 3. Storyboard check (every beat)
Draw every beat in the approved look. Fill `TIMELINE.board` with one key time per beat (`{ t, title, sound, next }`) and render the board. Ask for **thumbs up/down by panel number** and notes; redraw what's down; repeat. The panels are the video's own scene functions, so nothing is redrawn later.

### 4. Build
1. Write `pieces/<name>/brief.md` (spec, style, beats, bridges, sound plan, claims + sources). Keep a `LOG.md`.
2. Animate the scenes: timed actions with `TT`, `ev(t, d)`, `popS(t)`, write-ons (see [craft.md](craft.md) → Motion). Wire eras, cameras and bridges in `src/bridges.js` (morph-joined formats) or leave `BRIDGES = []` for hard cuts.
3. `node tools/build.mjs pieces/<name>` → `index.html` (the style's kit is pulled in from `piece.json` `"style"`).
4. Test tiles while building: `node tools/tile.mjs pieces/<name> tile.png <frames...>` — look at them; tile across every morph and cut.
5. Score in `src/score.js` (see craft.md → Sound).
6. `node tools/export.mjs pieces/<name> --share` → frames, `audio.wav`, stems, `renders/final.mp4`, `renders/share.mp4` (`--formats 9:16,1:1,16:9` for every format; `--blur 4` for motion blur on 1s styles). Iterate the mix with `--only-audio` (re-renders the score and remuxes it, ~4× faster).
7. `node tools/review.mjs pieces/<name>` → contact sheets per shot, cut grid, morph grid, story arc, anchor, **text** (cut off / overlapping / under the phone UI) and **sound** (the loudest moment, the silence before it, LUFS). Fix until it passes, view the sheets, write a per-shot PASS table in `LOG.md`. Trust the text check over your eye: a cropped label looks fine on a contact sheet.

### 5. Deliver
Send `renders/share.mp4`. Say in a few lines: what it is, the checks' numbers, what the review caught and fixed, the weakest shot, and what you haven't verified (e.g. you can't listen to the score). Ask what should change: story, look, transitions, pacing, sound.

### 6. Learn
After each run append to the piece's `LOG.md`. If something new went wrong or worked, propose a one-line rule for [craft.md](craft.md), the style's `STYLE.md` or a kit change, and add it when the user agrees.

## Voice-over (optional)

Ask at intake (question 3). With a voice, **the voice is the clock**: each beat starts ~0.3s after the previous sentence ends, and the big moments land on spoken words. The script is the storyboard: one line per beat.
1. Write the script to `pieces/<name>/voice/script.json`: `{ "lead": 1.2, "tail": 1.8, "lines": [{ "id": "open", "text": "As it is spoken.", "after": 0.45 }, ...] }`. Write numbers and names the way they should be said. Keep it ≤ 3.5 words/s; give a line a longer `after` where the picture needs time to land (a count, a caption, the silence before the payoff).
2. **Build before the voice exists:** `node tools/voice.mjs pieces/<name> --scratch` makes a timing voice with the OS's own speech (never ship it), so the whole piece can be animated and reviewed.
3. **The takes:** one file per line, saved as `voice/<id>.mp3` with `"file"` set on the line.
   - **Kokoro (local, free):** generate each line with the local Kokoro voice (`af_heart`) via the faceless voice tools, one file per line, saved into `voice/`.
   - **The user's own recording,** one file per line (or cut from one take).
   - Never fetch a voice from a site the user didn't point to, and never clone a voice without its owner's consent.
4. `node tools/voice.mjs pieces/<name>` → `voice/voice.wav` (the lines with their pauses) and `voice.json` (every line's and word's start and end, heard in the audio by faster-whisper, locally). The build injects it as `VOICE`.
5. In the head: `VL(id)` is a line, `VW(id, word, n)` when its n-th `word` starts; beats start at the previous line's `t1 + 0.3`; `TIMELINE.narration` comes from `VOICE.lines` and `DURATION` from `VOICE.duration`. Cue Writes and flashes on the words that name them. **Put the payoff hit in a pause before the line that names it**: a hit under speech is ducked away.
6. `piece.json`: `"voice": { "file": "voice/voice.wav", "music": -12 }`. Export mixes the voice over the score (the score at `music` dB, ducked further while the voice speaks) to −14 LUFS. Review judges the story arc and the payoff window on the score alone (`renders/audio-score.wav`; a voice is louder than any hit) and the voice with its NARRATION check.
7. **Re-takes and script edits:** replace a line's file (or edit its text), rerun `voice.mjs`, rebuild: scenes cued from `VOICE` move with it. A changed word can orphan a cue that points at it; check those beats.

## Music: the user's own track (optional)

Ask at intake (question 6). Without a track the score is composed in code on a 120 BPM grid. With one:
1. Put it in the piece: `pieces/<name>/audio/track.wav` (WAV, MP3 or M4A), and in `piece.json`: `"music": { "file": "audio/track.wav", "start": 12.0, "gain": 0, "fade": 0.5 }` (`start` = where in the song the piece begins).
2. `node tools/beats.mjs pieces/<name>/audio/track.wav pieces/<name> --start 12 --dur <piece length>` → `beats.json`: the tempo, the first beat, every beat and bar, the strongest hits, the loudest moment and the drops. Pass `--bpm 128` if the user knows the tempo; check its "other tempos" line otherwise (double / half / two-thirds time is the usual miss).
3. The build injects it as `BEATS`; the starter head reads `BPM` and `GRID0` from it, and `onBeat(t)` snaps a time to the song's 8th grid. Put cuts, morphs and cues on `onBeat(...)`. **The song decides the arc:** put the turn on a drop (`BEATS.quiet`) and the payoff on its loudest hit (`BEATS.loudest`, `BEATS.hits`), not where a composed score would have put them.
4. The score (`src/score.js`) keeps only sound effects (`to = 's'`): export replaces the music bus with the track, mixes the sfx stem on top and normalises to −14 LUFS. Review's grid uses `TIMELINE.gridOffset`; its SOUND section says whether the loudest moment lands in the payoff act.
5. The browser preview still plays the composed score (no audio files in the page); the export has the track.

## Assets: real screenshots and logos (optional)

Ask at intake (question 7) when the subject is a product. Then:
- `node tools/capture.mjs <url> pieces/<name>/assets/home.png [--selector "css"] [--full] [--dark] [--hide "css"]` screenshots the user's own site (a page, a section, the logo). Ask before capturing anything they don't own. Logo files they give you go in `assets/` too (PNG, SVG, JPG, WEBP).
- `tools/build.mjs` embeds everything in `assets/` into `index.html` (the piece stays one file, and the canvas stays readable by the checks); `window.renderFrame` appears once the images are decoded, and every tool waits for it.
- Draw them with `drawAsset('home.png', x, y, w, h, { fit: 'cover' | 'contain', r })` inside the style's own framing (a torn-paper photo, an inked frame, a printed card) so they belong to the look. `asset(name)` returns the image.
- **Real product UI only:** animate the real screens (crop, push in, reveal, point at them with the hero); never draw a fake screen as if it were the product. Sample brand colours from the screenshots.

## Formats: one piece, several shapes (optional)

Ask at intake (question 2, multi-select). List them in `piece.json` `"formats": ["9:16", "1:1", "16:9"]` (the first is the main one). The starter's head reads `?format=` and sets `W`, `H`, `SAFE` and `CX`; scenes place things with `LX(fraction)`, `LY(fraction)` and size them with `UNIT`, and choose a different arrangement with `PORTRAIT` / `WIDE` where a shape needs it (a column of three on 9:16, a row of three on 16:9). Never crop a 9:16 render to 16:9.
- `node tools/export.mjs pieces/<name> --formats 9:16,1:1,16:9 --share` → `renders/final.mp4` (main) and `final-<w>x<h>.mp4` for the others.
- Review each: `node tools/review.mjs pieces/<name> --format 16:9` (and `tile` / `still` / `textcheck` / `storyboard` take `--format` too). The text check matters most here: a wide caption that fits 16:9 can run off 9:16.

## Motion: springs and blur

- **Springs** (`kit/core.js`): `springMove(t0, a, b, SPRING.snappy)` moves a value with a little overshoot and a settle; `springTrack([[t, v], ...])` follows a value through many targets without a jump. Presets: `snappy` (UI), `smooth` (cards, camera), `heavy` (big type, logos), `playful` (mascots). Closed-form, so frames stay deterministic. On-2s styles step them every 2 frames, as they should.
- **Motion blur:** `export.mjs --blur 4` averages 4 sub-frames per frame — only for styles on 1s (`STYLE.ones`: math, isometric); hand-drawn looks on 2s are crisp on purpose (export warns).

## Parallel agents (long pieces)

A 45–60s piece has 10–15 scenes; split the drawing across agents once the storyboard is approved:
- **One `src/` file per section or era, owned by one agent** (`src/era-01.js`, `src/era-02.js`, …). List them in `piece.json` `"scenes": [...]`; they take the place of `src/scenes.js` in the build order.
- **The shared parts stay with you:** `src/head.html` (TIMELINE, eras, shots, cues), `src/bridges.js`, the score, and the kit. Agents read them but never edit them; if a scene needs a kit helper, they write it in their own file under a prefixed name.
- **Brief each agent** with the approved board panel(s), the style's `STYLE.md`, the era's time range and cue names, its bridge objects (what must be in frame at the boundary), and the rules: deterministic, no new globals without the era prefix, tile its frames and look at them.
- **`build.mjs` joins them**; you build, tile across every boundary, and run the review.

## Files

| path | what | read when |
|---|---|---|
| [intake.md](intake.md) | the questions and defaults | step 0 |
| [craft.md](craft.md) | the distilled rules: story, frame, motion, timing, sound, code, review | before step 1, and when building |
| [grammar/FORMATS.md](grammar/FORMATS.md) | 8 story formats (engine × stage × clock), invariants, which are proven | step 1 |
| [grammar/STORY.md](grammar/STORY.md) | beat-level story rules with evidence | step 1 |
| [grammar/FRAME.md](grammar/FRAME.md) | what a single key frame must hold, in any style | steps 2–3 |
| [styles/](styles/README.md) | the styles: `STYLE.md` (rules + frame checklist), `kit.js`, `sample.png`, `demo/`; the STYLE hooks contract | steps 0, 2, building |
| [new-style.md](new-style.md) | making a new style from the user's references | step 2 |
| `kit/core.js` | RNG, easing, geometry, the hand-drawn line (wobble, ink, paint, hatch, pencil, stipple, grain), cameras, time helpers | building |
| `kit/morph.js` | the renderer: eras, push-ins, zoom bumps, shape-morph bridges, overlays — draws through the style's STYLE hooks | building |
| `kit/board.js` | the storyboard renderer | steps 2–3 |
| `kit/score-*.js` | synth (pluck, pad, drone, bass, sub, noiseHit, sweep, riser, chime, blip), loudness stage | scoring |
| [templates/](templates/) | `piece/` (an 8s cut-paper morph), `beat-cut/` (a 6s hard-cut piece with a 16th rush), `style/` (a blank style kit for new looks) | step 2 |
| `tools/` | build, tile, still, storyboard, export, review, textcheck, compare (reference vs frame), gallery, framehash (pixel-identity check), beats (a supplied track's beat map), capture (screenshots of the user's site), voice (a voice-over's lines and word times); `measure/` for references (`refs.mjs` for stills, `shotlog.py` for video) | throughout |
| [examples/history-of-ai/](examples/history-of-ai/) | a full 60s worked example (cut paper) | when unsure how something fits |

## Honesty about what's proven
Formats F2 (chronology / morph chain) and F4 (mission) have each produced a piece that passed every check from the card alone; F5 (fixed-hero journey) has several. The others are documented from study but unproven — say so when you pick one. Cut paper and crosshatch have carried full pieces; riso, sketchbook, math and pixel each come from one or two finished pieces plus a demo; isometric was made from references with new-style.md and so far has only its demo; a style made from new references is new ground until it has carried a piece. WebGL motion design (ray-marched 3D, motion blur, bloom) is not a shipped style yet.
