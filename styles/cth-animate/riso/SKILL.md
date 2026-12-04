---
name: riso
description: Riso — CTH Animate style. A three-ink risograph print on cream paper: halftone screens at their own angles, overprints instead of mixed colours, plates a few pixels off register, ink dro
---

# Riso (CTH Animate)

- **Style:** Riso (`riso`)
- **Parent skill:** `cth-animate`
- **Family:** Print
- **Canvas:** 1080x1920 (portrait)
- **Demo voice:** Kokoro af_heart
- **Showcase:** https://hackers-alt.github.io/skills-showcase/ (open this style's card)
- **Folder on GitHub:** https://github.com/HackerS-ALT/skills-showcase/tree/main/styles/cth-animate/riso

> A three-ink risograph print on cream paper: halftone screens at their own angles, overprints instead of mixed colours, plates a few pixels off register, ink dropouts that sparkle in the darks. Flat, bright, a little worn, on 2s. A spark gains a ray each era and ends as the answer: a market stall where a small blueberry character picks a fresh orange under a striped awning.

## Best use cases

- Risograph-style print animation
- Retro zine and poster looks
- Warm, textured explainer stories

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

A three-ink risograph print on cream paper: halftone screens at their own angles, overprints instead of mixed colours, plates a few pixels off register, ink dropouts that sparkle in the darks. Flat, bright, a little worn, on 2s.

**The one rule: nothing is painted, everything is printed.** A frame is a sheet of paper run through three spot-ink plates. A plate only says how much ink goes where (a grey tone 0..1). The screen turns that tone into dots at the plate's angle, and the inks multiply. There is no black ink and no white ink.

The parameters below were measured from a reference print animation (1080 wide, 24fps, 120 BPM) and then rebuilt in code; the demo here is an original subject.

## Palette

| what | value | notes |
|---|---|---|
| paper | **(241.5, 235.5, 226.5)** `#f2ece3`, std ~1.2 | almost flat; faint curly fibres and specks only. Mottle over ~1 level reads as dirt on a phone |
| teal ink | (54, 137, 171) | the key plate (registered) |
| fluorescent pink ink | (220, 68, 160) | |
| yellow ink | (238, 222, 30) | |
| coral / red-orange | pink + yellow | `MIX.coral`; `MIX.orange` = pink 0.55 + yellow 1 |
| green | teal + yellow | `MIX.green` |
| ink-blue / violet | teal + pink | `MIX.blue`, the hero's colour |
| olive-black | all three | `MIX.dark`. Never (0, 0, 0) |
| white | paper | a knockout: a fill with no tones, `fill(path, {})` |

Overprint model: `paper × Π(1 − coverage × (1 − ink / paper))`, per channel. `inkRGB(tones)` gives the printed colour of any tones; `tonesOf(color)` goes the other way (nearest tones on the 20-level grid), so the renderer's hex colours (`ERA_BG`, bridge colours) still print in the three inks.

## Screens and plates

- **Angles:** teal 15°, pink 75°, yellow 45°. Overlaps moire like real print.
- **Tone** is quantized to 20 levels. Up to 50%: a round dot of radius `cell·√(tone/π)`. Above 50%: the solid with paper holes of the same law on the cell corners. Tone 1 prints solid (no dots), which is how type and lines stay crisp.
- **Pitch belongs to the illustration and scales with it** (`PITCH`): `fine` 7px (tags, small vignettes, a hero printed alone), `world` 10.8px (a full-frame world), `field` 17.5px (a coarse far field: sky, a wall). One layer = one pitch; a coarse region is its own layer.
- **A layer** = three grey plate canvases + a mask, printed into the sheet by one per-pixel pass. Layers print in order; each knocks back to paper inside its mask.
- **Fills knock out** (every plate set inside the shape, unlisted plates → paper). **Lines overprint** (`lighten` on the listed plates) unless `knock: true`.
- **Misregistration:** pink (+4, −3), yellow (−3, +4) against the teal key, ±0.3px jitter per boil variant `B % 3`. Darks get coral and yellow fringes; the ink-blue hero gets pink and teal ones.
- **Wear:** ~0.6% of pixels per variant drop one plate (1–2px specks); `specks()` knocks a few dozen tiny single-ink dots into a large dark.
- **Gradients** are grey gradients on a plate (`lin`, `rad`); the screen turns them into dot-size ramps. A glow is `fill(circ, { yellow: rad(...) }, { over: true })`: the plate rises without a hard edge.

## The line

resample → `wobble` on the boil → a tapered ribbon with pressure (`w·(1 + rough·noise)`, noise keyed `B % 3`) → filled through the plates. `rough` ~0.15 is a brush line; 0.45–0.55 is the dry-brush rim every printed circle gets (`rim`, `rimLine`: a rough ribbon plus a thinner second pass that doesn't agree with the first). Paper lines (ripples, highlights, grout, the glint on a fruit) are `line(P, {}, { knock: true })`.

## Motion habits

- On 2s: `TT` steps every 2 frames, wobble reseeds with `B`; misregistration, dropouts and line pressure cycle through 3 variants (`B % 3`), so the print shimmers without crawling.
- Cuts, worlds opening and event cues on the 8th grid (120 BPM at 24fps: 6 frames); fast onsets on 16ths (3 frames).
- Worlds open as **circles with a rough teal rim** (the renderer's `window` hook does this for morphs). In a hand-cut piece: a vignette circle grows over 4 frames (r 172, 252, 293, 308 → 310 at 1080 wide), shrinks over 3 (291, 244, 153); an iris cut shows the new world in a circle r 410, then 650, then full frame.
- The screen never swims under the picture: the camera transform is composed into every layer, so dots pan and zoom with the illustration like a filmed print.

## Frame checklist

Check every key frame (and the sample) against these, on top of `grammar/FRAME.md`:

1. **Every colour is plate tones.** No RGB in a scene: `{ teal, pink, yellow }` or a `MIX` name. The renderer's hex colours come from `inkRGB(...)`.
2. **Darks are three-ink overprints** (olive-black), with dropouts and a few specks in them. No pure black pixels anywhere.
3. **White is paper.** Highlights, eyes, type on dark, grout, the glint on fruit: knockouts, never a white ink.
4. **One screen pitch per layer**, scaled with the illustration: the far field coarse (17.5), the world at ~10.8, small printed things (tags) fine (7). Dots visibly change size across a gradient.
5. **Fringes visible:** zoom on any dark or ink-blue edge; pink and yellow should peek out on opposite sides.
6. **Fills knock, lines overprint:** a teal line over yellow reads green; a pink detail on a dark ground must be knocked (`knock: true`) or it turns ink-blue.
7. **The paper is flat:** no vignette, no mottle over ~1 level, no grain filter on top.
8. **Type is printed:** solid tone 1, misregistered with the rest; captions go through `DEFER` (`risoTag`, `risoCaption`) so they print at screen size after the camera.
9. **Full-bleed:** a field layer covers the whole frame (`full: true`) before the world layer prints over it.
10. **Content in the safe area** (x 60–940, y 250–1500 at 1080x1920); fields and backgrounds run to the edges.

## Kit API (`styles/riso/kit.js`, on top of `kit/core.js`)

- **Sheet:** `beginSheet()` (fresh paper) or `beginSheet(box)` (print over what `ctx` already shows in `box`), then layers, then `endSheet()`. A scene in a morph chain draws one sheet; the renderer swaps `ctx` to its offscreen layer, so the kit always prints into the current `ctx`.
- **Layers:** `beginLayer(pitch, { T: { s, x, y, rot }, box, full, auto, shapes })` … `printLayer()`, or `printed(pitch, o, fn)`. `full` masks the whole box (a field); `shapes` adds every fill/line/type to the mask (a world printed over a field); `auto` masks wherever any plate has ink (line-only layers).
- **Marks:** `fill(path, tones, { over, mask, rule })`, `line(P, tones, { w, taper, rough, amt, knock, closed, frac, key })`, `type(str, x, y, size, tones, { knock, align, frac, weight, key })`, `rim(cx, cy, r, key, o)`, `rimLine(P, key, o)`, `specks(x0, y0, x1, y1, n, key)`, `clipTo(path)` / `unclip()`.
- **Paths and tones:** `circ`, `ell`, `poly`, `curvy` (smoothed closed), `rect`, `rrect`, `hand(P, key, amt)` (wobbled on the boil), `boxPts`, `ringPts`; `lin`, `rad` grey gradients; `MIX`; `inkRGB`, `tonesOf`, `rgbHex`.
- **Hero:** `risoHero(x, y, r, { key, mood: 'smile' | 'happy' | 'wow', arms: [l, r], look: [dx, dy], hop, hold: fn(hx, hy), shadow })` prints an ink-blue bean with paper eyes, pink cheeks and a green sprout inside the current layer; sets `SPARK_AT`. `heroOutline(x, y, r)` for bridges.
- **Captions:** `risoTag(str)` (a yellow slip on a screened pink block, top left, pops in) and `risoCaption(str)` (a paper card with a teal rim, bottom, written on); `printTag` / `printCard` for custom placement.
- **STYLE hooks:** `backdrop` prints a flat plate tone (`tonesOf(c)`), `window` draws the era through the outline with a rough teal printed rim, `blob` prints the morphing shape as a screened fill with a dry-brush rim a step darker, `hero` prints the hero alone at the fine pitch. No `post`: the sheet already is the paper.
- **Cost:** about 70–100 ms per full-frame layer at 1080x1920 (the per-pixel print pass); a world is two layers plus small sheets for captions, ~160–250 ms a frame.

## Do / don't

**Do**
- Decide every colour as plate tones, then check the overprints: two inks make a third colour for free.
- Knock fills, overprint lines; keep white as paper.
- Keep darks as three-ink overprints and let them sparkle.
- Give each world a coarse field layer and one world layer; print tags and lone props at the fine pitch.
- Key boil variation on `B % 3` (registration, pressure, dropouts) and wobble on `B`.
- Use `over: true` grey gradients for glows and light; let the dots do the shading.

**Don't**
- Don't add a black ink, pure black pixels, or a white ink.
- Don't draw smooth RGB gradients, drop shadows, blurs or `ctx.filter` on top of a print.
- Don't move the screen independently of the picture (no screen-space dots over a panning world).
- Don't reuse the crosshatch kit's `ink()` / `paint()` here: this medium has no pen.
- Don't put many full-frame layers in one frame: each one costs a per-pixel pass. Give small things a `box`.

**Proven on:** a 6s frame-matched study of a reference print animation (1080x1080, every number above measured on both), and this demo: a 6s 9:16 morph chain (a rooftop at dawn; the sun becomes an orange in a market crate).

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
