# Comic Panels (Illustrated)

## Style card
Name: Comic Panels
Family: Illustrated
Look: A comic-book page drawn in code: thick black panel borders, halftone dot fills in bright flat colours, round speech balloons, yellow caption boxes, and a big spiky sound-effect burst, with Bangers lettering throughout.
How it explains: The camera reads the page like a reader: it zooms into the first panel, moves to the next as each beat lands, shakes on the big sound effect, then pulls out to show the whole page with the title panel. Balloons and effects pop in with a bounce.

## The look
- One comic page: a white page with 4 to 6 panels, 10 px gutters and 6 px black borders. Each panel has a flat colour fill with a halftone dot pattern on top.
- Characters are simple and expressive: round heads, big white eyes with dots, eyebrows and an open mouth, a sweat drop for stress. Original characters only, never a known comic hero.
- Speech balloons are white ellipses with a black outline and a pointed tail; captions are yellow boxes; sound effects are spiky bursts with Bangers lettering in yellow with a thick black stroke.
- Camera: zoom into one panel at a time in reading order (CAMK), eased; shake on the big sound effect; pull out to the full page at the end.
- Type: Bangers everywhere, all caps, slightly letter-spaced.
- Pace: about 2 to 3 seconds per panel, and hold the full page about 2 seconds.

RULES THAT KEEP IT IN STYLE
- Change the story, the words and the props; do not change the medium. Draw every subject accurately for my topic and double-check any facts and numbers you show.
- Every frame is a pure function of t. Use CM.rng(seed) and CM.noise1(seed) for all randomness, never Math.random. Caching static layers is fine.
- It will be watched on phones: at 720x1280 keep balloon text at 36 px or more, captions at 30 px or more and the title panel at 80 px or more. Fill the frame.
- Keep each frame fast, well under 50 ms.
- Give my topic its own demo content; do not reuse the reference's story ("The day the internet broke") unless my content asks for it.

SOUND
- Bed: a light, bouncy pad with hats.
- Map events to the kit: camera moves get a quick "whoosh"; balloons get a boing (a sine that bends up and down); captions get a soft "pop"; the burst gets "glitch", "boom" and "slam"; the full-page reveal gets "shimmer".
- Voiceover mix: the player calls SFX.live with { voiceover: true } once narration is loaded. Mark boings soft: true and keep the crash for the burst only.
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
- Speech balloons are white ellipses with a black outline and a pointed tail; captions are yellow boxes; sound effects are spiky bursts with Bangers lettering in yellow with a thick black stroke.
- Camera: zoom into one panel at a time in reading order (CAMK), eased; shake on the big sound effect; pull out to the full page at the end.
SOUND
- Bed: a light, bouncy pad with hats.
- Map events to the kit: camera moves get a quick "whoosh"; balloons get a boing (a sine that bends up and down); captions get a soft "pop"; the burst gets "glitch", "boom" and "slam"; the full-page reveal gets "shimmer".
- Voiceover mix: the player calls SFX.live with { voiceover: true } once narration is loaded. Mark boings soft: true and keep the crash for the burst only.
- Sync is everything: the sound score reads the same TL times as the picture.
Render an MP4: open the file in headless Chrome, call window.seek(i / 30) for every frame, capture the canvas and pipe the frames into ffmpeg. Render the effects with SFX.render(window.scoreSound, window.DURATION, 48000, { voiceover: false }), which returns interleaved stereo floats, and mux them in. With a voiceover, render the effects with { voiceover: true } and mix them under my audio file.
- Bed and event sounds come from the reference's SFX kit and scoreSound(); the sound score reads the same TL times as the picture. Keep the voiceover clear over the music and effects soft.

## Helpers to reuse (from the original prompt)
One self-contained HTML file (an artifact if you can), built on the reference file below:
- Keep the page, the player (play/pause, scrub, time, sound toggle, loop, Load voiceover) and the CM and SFX blocks unchanged. Also keep the shared library helpers block (track, txt, chip, slam, rise, wordLine, hd, footage, composite, cam, punch, makeGL and the sound helpers) unchanged.
- Keep the canvas at 720x1280 (9:16, for Shorts, Reels and TikTok).
- Replace the demo's story: TL, the PANELS layout, what is drawn in each panel (props, the character face and expression), the balloon and caption text, the burst word, the camera keys in CAMK and scoreSound(). Keep and reuse the style's helpers (the page grid with gutters, panel() halftone fills and 6 px borders, face() with expressive eyes and mouth, balloon() with tail, caption(), burst() spiky polygons, the reading-order camera (CAMK track) and the shake on the big hit).
- Aim for 15 to 40 seconds unless my content needs more, and set the duration in TL.D.
- Keep window.seek(t), window.DURATION, window.scoreSound and window.SFX exposed, so the video can be rendered frame by frame.
- Load the style's fonts before the first draw, as the reference does: Bangers.
