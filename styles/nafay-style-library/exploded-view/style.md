# Exploded View (3D)

## Style card
Name: Exploded View
Family: 3D
Look: A clean studio teardown in Three.js: an object turns slowly on a light grey floor and floats apart into its layers, each part tagged with a numbered mono label on a thin leader line.
How it explains: The closed object turns once, then its layers lift apart one at a time, each named as it moves, one part glows to show why it matters, and everything snaps back in reverse for the takeaway.

## The look
- Surface: light grey studio background (#e7eaee), a shadow-only floor, soft key light from the upper right. The object turns slowly the whole time (slow turntable).
- Build: every 3D object is built in code with Three.js r128 — boxes, cylinders and extrusions for each layer, small boxes for chips and parts, real materials (glass is transparent, metal is metallic). No models or textures from the web. Never copy a real brand or logo; invent nothing that pretends to be a real model.
- Type: Space Grotesk 700 headline top left in near-black (#14171f) with the second line in blue (#2f6bff). Part names in JetBrains Mono.
- Labels: a right-hand column of numbered labels (blue number, dark name in JetBrains Mono) joined to each part by a 2 px leader line that draws itself.
- Highlight: one part glows (emissive pulse) with a big chip explaining why it matters.
- Pace: closed object for 1.5 to 2 seconds, one part every 0.4 to 0.6 seconds, hold the highlight 2 to 3 seconds.

## Motion
- Parts lift straight up (or along their assembly axis) one at a time with an ease-out, leaving even gaps, then later snap back in reverse order.
- Each part lifts away as it is named, its label draws on the same word, the highlight glows on the stressed word, and the snap-back lands on the first word of the takeaway.
- Cuts only at idea boundaries, never mid-word.

## Rules that keep it in style
- Change the story, the words and the props; do not change the medium. Draw every subject accurately for my topic and double-check any facts and numbers you show.
- Every frame is a pure function of t. Use CM.rng(seed) and CM.noise1(seed) for all randomness, never Math.random. Caching static layers is fine.
- It will be watched on phones: at 720x1280 keep headlines at 60 px or more, part names at 24 px or more and part numbers at 20 px or more. Fill the frame.
- Keep each frame fast, well under 50 ms.
- Give my topic its own demo content; do not reuse the reference's story ("What's inside a phone") unless my content asks for it.

## Sound
- Bed: a clean, light pad (padBed) with soft hats.
- Map events to the kit: each part lifting gets a short servo whir (a filtered sawtooth sweep) and a "click" when it stops; labels get a soft tick; the highlight gets a hum swell and a chime; the snap-back gets a reversed whir and a thud; the takeaway gets an open chord.
- Voiceover mix: the player calls SFX.live with { voiceover: true } once narration is loaded. Mark servo whirs and ticks soft: true and keep the thud for the snap-back only.
- Sync is everything: the sound score reads the same TL times as the picture.

## Helpers to reuse (from the original prompt)
One self-contained HTML file (an artifact if you can), built on the reference file below:
- Keep the page, the player (play/pause, scrub, time, sound toggle, loop, Load voiceover) and the CM and SFX blocks unchanged. Also keep the shared library helpers block (track, txt, chip, slam, rise, wordLine, hd, footage, composite, cam, punch, makeGL and the sound helpers) unchanged.
- Keep the canvas at 720x1280 (9:16, for Shorts, Reels and TikTok).
- Keep the local vendored Three.js r128 script (`vendor/three-r128.min.js`) and build every 3D object in code: no models or textures from the web.
- Replace the demo's story: TL, PARTS (names, sizes, colours, details), the build in init3(), the highlight beat, the labels in overlay() and scoreSound(). Keep and reuse the style's helpers (makeGL(), lights3(), the shadow-only floor, the slow turntable rotation, the lift-apart and snap-back motion in pose(), the right-hand label column with leader lines, chip() and wordLine()).
- Aim for 15 to 40 seconds unless my content needs more, and set the duration in TL.D.
- Keep window.seek(t), window.DURATION, window.scoreSound and window.SFX exposed, so the video can be rendered frame by frame.
- Load the style's fonts before the first draw, as the reference does: Space Grotesk (500 and 700), JetBrains Mono (500 and 700).

## Reference
- `reference.html` — the complete working reference file from the Nafay 3D Style Library prompt (recovered verbatim from the user's pasted message, 26 Nov 2026). Ground truth for this style.
- `prompt.txt` — the full original prompt text for this style.
- Demo: "What's inside a phone", 14.0 s, 720x1280.
