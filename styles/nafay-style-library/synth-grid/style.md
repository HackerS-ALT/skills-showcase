# Synth Grid (3D)

## Style card
Name: Synth Grid
Family: 3D
Look: A retro neon world: a magenta wireframe landscape scrolling toward you in Three.js under a striped sunset sun, purple sky, chrome-gradient titles with a pink glow and a cyan marker script.
How it explains: The grid races toward the camera the whole time. A chrome title slams in, then numbered neon frames slide in one by one for each point, each with a cyan label, before a blinking "press start" style sign-off.

## The look
- The ground is one Three.js wireframe plane (magenta #ff3df0) over a solid dark plane, scrolled toward the camera by moving it modulo one grid cell so the loop is seamless. Mountains rise only at the sides; the middle stays a flat road.
- The sky is a 2D gradient (#0b0221 to #3d0b5f to #ff3d81) with a big striped sun (yellow to pink, horizontal cut bands) sitting on the horizon and a soft pink glow.
- Type: Anton skewed 10 degrees with a chrome gradient (white, pale blue, a dark horizon line, lilac) and a pink outer glow; Permanent Marker in cyan (#5ff6ff) with a cyan glow for the second line; JetBrains Mono for numbers.
- Items live in neon frames: dark translucent boxes with a 3 px glowing cyan or pink border, sliding in from the side.
- Scanlines and light grain on top of everything.
- Pace: the title lands within 1 second, one item every 2 seconds, the sign-off blinks for the last 2 seconds.

RULES THAT KEEP IT IN STYLE
- Change the story, the words and the props; do not change the medium. Draw every subject accurately for my topic and double-check any facts and numbers you show.
- Every frame is a pure function of t. Use CM.rng(seed) and CM.noise1(seed) for all randomness, never Math.random. Caching static layers is fine.
- It will be watched on phones: at 720x1280 keep the chrome title at 80 px or more, item text at 36 px or more and numbers at 26 px or more. Fill the frame.
- Keep each frame fast, well under 50 ms.
- Give my topic its own demo content; do not reuse the reference's story ("The future of gaming: 3 trends") unless my content asks for it.

SOUND
- Music: a synthwave loop (sawtooth bass arpeggio on 16ths, a big gated snare on 2 and 4, a soft kick, a wide saw pad) built with k.voice and k.hiss.
- Map events to the kit: the title gets "slam" and "riser" before it; frames get a laser "zap" (a fast falling square sweep) and a soft "whoosh"; the sign-off gets a chiptune arpeggio.
- Voiceover mix: the player calls SFX.live with { voiceover: true } once narration is loaded, which keeps the music low. Mark zaps soft: true.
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
- Music: a synthwave loop (sawtooth bass arpeggio on 16ths, a big gated snare on 2 and 4, a soft kick, a wide saw pad) built with k.voice and k.hiss.
- Map events to the kit: the title gets "slam" and "riser" before it; frames get a laser "zap" (a fast falling square sweep) and a soft "whoosh"; the sign-off gets a chiptune arpeggio.
- Voiceover mix: the player calls SFX.live with { voiceover: true } once narration is loaded, which keeps the music low. Mark zaps soft: true.
- Sync is everything: the sound score reads the same TL times as the picture.
Render an MP4: open the file in headless Chrome, call window.seek(i / 30) for every frame, capture the canvas and pipe the frames into ffmpeg. Render the effects with SFX.render(window.scoreSound, window.DURATION, 48000, { voiceover: false }), which returns interleaved stereo floats, and mux them in. With a voiceover, render the effects with { voiceover: true } and mix them under my audio file.
- Bed and event sounds come from the reference's SFX kit and scoreSound(); the sound score reads the same TL times as the picture. Keep the voiceover clear over the music and effects soft.

## Helpers to reuse (from the original prompt)
One self-contained HTML file (an artifact if you can), built on the reference file below:
- Keep the page, the player (play/pause, scrub, time, sound toggle, loop, Load voiceover) and the CM and SFX blocks unchanged. Also keep the shared library helpers block (track, txt, chip, slam, rise, wordLine, hd, footage, composite, cam, punch, makeGL and the sound helpers) unchanged.
- Keep the canvas at 720x1280 (9:16, for Shorts, Reels and TikTok).
- Keep the Three.js r128 script tag and build every 3D object in code: no models or textures from the web.
- Replace the demo's story: TL, POINTS (the numbered items), the title and sign-off text, the sun colours if needed and scoreSound(). Keep and reuse the style's helpers (makeGL(), the scrolling wireframe terrain (mountains at the sides, flat road in the middle), the striped sun, the sky gradient, chrome() titles, the neon frames, the blinking sign-off, grain() and the scanlines).
- Aim for 15 to 40 seconds unless my content needs more, and set the duration in TL.D.
- Keep window.seek(t), window.DURATION, window.scoreSound and window.SFX exposed, so the video can be rendered frame by frame.
- Load the style's fonts before the first draw, as the reference does: Anton (skewed, chrome gradient), Permanent Marker, JetBrains Mono (700).
