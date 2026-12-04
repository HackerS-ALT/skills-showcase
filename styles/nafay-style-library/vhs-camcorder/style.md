# VHS Camcorder (Edit Overlay)

## Style card
Name: VHS Camcorder
Family: Edit Overlay
Look: A home-video camcorder overlay on your footage: a blocky white PLAY or REC readout, a blinking red dot, a battery icon, a date and time stamp, a tracking-noise band that rolls through, chroma bleed, a warm faded grade and scanlines.
How it explains: Your clip plays as if recorded on tape: the on-screen display ticks the clock, a tracking band rolls through every few seconds with a little horizontal tear, the colour bleeds red and cyan at the edges, and a rewind moment (REW ◀◀ with streaks) jumps between scenes.

## The look
- Built for your footage: footage() under everything, then a warm faded grade (multiply warm, lift blacks), red and cyan offset copies for chroma bleed, and scanlines.
- The on-screen display uses VT323 in white with a soft dark shadow: PLAY ▶ or REC ● top left, SP below, a battery icon top right, the date and a running clock bottom left.
- A tracking band (white noise lines and a horizontal tear) rolls from top to bottom every few seconds; keep it out of faces for long.
- Rewind: REW ◀◀ replaces PLAY, horizontal streaks and a stronger tear, the clock runs backwards, then PLAY returns.
- Use a believable but clearly nostalgic date; never fake a real event's footage.

RULES THAT KEEP IT IN STYLE
- Change the story, the words and the props; do not change the medium. Draw every subject accurately for my topic and double-check any facts and numbers you show.
- Every frame is a pure function of t. Use CM.rng(seed) and CM.noise1(seed) for all randomness, never Math.random. Caching static layers is fine.
- It will be watched on phones: at 720x1280 keep the display text at 36 px or more and inside a 40 px margin. Fill the frame.
- Keep each frame fast, well under 50 ms.
- Give my topic its own demo content; do not reuse the reference's story ("A summer nostalgia edit") unless my content asks for it.

SOUND
- Bed: constant tape hiss (high-passed noise) and a quiet motor hum.
- Map events to the kit: REC, PLAY and REW get a mechanical "click"; the rewind gets a fast warbling, pitch-rising noise; the tracking band gets a short crackle burst.
- Voiceover mix: the player calls SFX.live with { voiceover: true } once narration is loaded. Keep the hiss very low.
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
- Bed: constant tape hiss (high-passed noise) and a quiet motor hum.
- Voiceover mix: the player calls SFX.live with { voiceover: true } once narration is loaded. Keep the hiss very low.
- Sync is everything: the sound score reads the same TL times as the picture.
Render an MP4: open the file in headless Chrome, call window.seek(i / 30) for every frame, capture the canvas and pipe the frames into ffmpeg. Render the effects with SFX.render(window.scoreSound, window.DURATION, 48000, { voiceover: false }), which returns interleaved stereo floats, and mux them in. With a voiceover, render the effects with { voiceover: true } and mix them under my audio file.
- Bed and event sounds come from the reference's SFX kit and scoreSound(); the sound score reads the same TL times as the picture. Keep the voiceover clear over the music and effects soft.

## Helpers to reuse (from the original prompt)
One self-contained HTML file (an artifact if you can), built on the reference file below:
- Keep the page, the player (play/pause, scrub, time, sound toggle, loop, Load voiceover, Load footage) and the CM and SFX blocks unchanged. Also keep the shared library helpers block (track, txt, chip, slam, rise, wordLine, hd, footage, composite, cam, punch, makeGL and the sound helpers) unchanged.
- Keep the canvas at 720x1280 (9:16, for Shorts, Reels and TikTok).
- Keep window.loadFootage(url) and the Load footage button working so I can drop in my own clip and see the overlay on it; until then the stand-in presenter shows where I sit in the frame.
- Replace the demo's story: TL, the date, the start time, the rewind moments, and scoreSound(); load your clip with Load footage. Keep and reuse the style's helpers (footage() under a warm, faded grade, red and cyan chroma offsets, the rolling tracking band with tear, scanlines, the VT323 on-screen display (PLAY / REC / REW, battery, date, running time), and the rewind transition).
- Aim for 15 to 40 seconds unless my content needs more, and set the duration in TL.D.
- Keep window.seek(t), window.DURATION, window.scoreSound and window.SFX exposed, so the video can be rendered frame by frame.
- Load the style's fonts before the first draw, as the reference does: VT323.
