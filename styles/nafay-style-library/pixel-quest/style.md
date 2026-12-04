# Pixel Quest (Retro)

## Style card
Name: Pixel Quest
Family: Retro
Look: Chunky pixel art drawn on a 180 by 320 grid and scaled up 4×: a side-scrolling level with a little hero, sky bands, pixel clouds, brick platforms and gems, under a retro HUD (hearts, XP bar, level number) with a dialog box for every tip.
How it explains: The hero walks through the level while the camera scrolls with them. Each tip is a quest that pops up in a dialog box with typewriter text; the hero jumps gaps, grabs gems (the score climbs), and the level-up flash fills the XP bar for the payoff.

## The look
- All world art is drawn at 180×320 on its own canvas with whole-pixel rectangles, then scaled 4× with image smoothing off. No anti-aliased shapes in the world layer.
- Original sprites only: a small hero with a cap and two walking frames, gems (not coins), brick platforms and flags. Never copy a real game character, item or level.
- Palette: limited and bright: sky bands (#5fcde4 to #a6e6f0), greens (#3f9b4f, #5ac85a), brown dirt (#8b5a2b), brick orange (#c86b2b), gem yellow (#ffd23f), hero red cap (#e63946) and blue overalls (#1d4ed8).
- HUD on top in screen pixels: pixel hearts, an XP bar, a LVL number and a score, all in Press Start 2P with a black outline.
- Dialog box: black with a white 3 px border at the bottom, text typed at about 30 characters a second with a blinking ▼.
- Pace: the hero never stops walking; one quest every 2.5 seconds; the level-up near the end.

RULES THAT KEEP IT IN STYLE
- Change the story, the words and the props; do not change the medium. Draw every subject accurately for my topic and double-check any facts and numbers you show.
- Every frame is a pure function of t. Use CM.rng(seed) and CM.noise1(seed) for all randomness, never Math.random. Caching static layers is fine.
- It will be watched on phones: at 720x1280 keep dialog text at 20 px or more, HUD text at 24 px or more and titles at 44 px or more (all in Press Start 2P). Fill the frame.
- Keep each frame fast, well under 50 ms.
- Give my topic its own demo content; do not reuse the reference's story ("Level up your sleep") unless my content asks for it.

SOUND
- Music: a chiptune loop: a square-wave lead melody, a triangle bass on the beat, and short noise hats.
- Map events to the kit: jumps get a rising square sweep; gems get a two-note bleep (SND.beep); dialog text gets tiny blips per few characters; level-up gets a fast rising arpeggio; the title blinks with a soft blip.
- Voiceover mix: the player calls SFX.live with { voiceover: true } once narration is loaded, which keeps the loop low. Mark gem pings and text blips soft: true.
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
- HUD on top in screen pixels: pixel hearts, an XP bar, a LVL number and a score, all in Press Start 2P with a black outline.
SOUND
- Music: a chiptune loop: a square-wave lead melody, a triangle bass on the beat, and short noise hats.
- Voiceover mix: the player calls SFX.live with { voiceover: true } once narration is loaded, which keeps the loop low. Mark gem pings and text blips soft: true.
- Sync is everything: the sound score reads the same TL times as the picture.
Render an MP4: open the file in headless Chrome, call window.seek(i / 30) for every frame, capture the canvas and pipe the frames into ffmpeg. Render the effects with SFX.render(window.scoreSound, window.DURATION, 48000, { voiceover: false }), which returns interleaved stereo floats, and mux them in. With a voiceover, render the effects with { voiceover: true } and mix them under my audio file.
- Bed and event sounds come from the reference's SFX kit and scoreSound(); the sound score reads the same TL times as the picture. Keep the voiceover clear over the music and effects soft.

## Helpers to reuse (from the original prompt)
One self-contained HTML file (an artifact if you can), built on the reference file below:
- Keep the page, the player (play/pause, scrub, time, sound toggle, loop, Load voiceover) and the CM and SFX blocks unchanged. Also keep the shared library helpers block (track, txt, chip, slam, rise, wordLine, hd, footage, composite, cam, punch, makeGL and the sound helpers) unchanged.
- Keep the canvas at 720x1280 (9:16, for Shorts, Reels and TikTok).
- Replace the demo's story: TL, the LEVEL layout (gaps, platforms, gems), the hero sprite colours, QUESTS (dialog text and when they appear), the level-up text and scoreSound(). Keep and reuse the style's helpers (the low-res world canvas (180×320) scaled 4× with smoothing off, the walking/jumping hero sprite, the scrolling camera, pixel hearts, the XP bar and LVL counter, the typewriter dialog box, the level-up flash and the Press Start 2P lettering).
- Aim for 15 to 40 seconds unless my content needs more, and set the duration in TL.D.
- Keep window.seek(t), window.DURATION, window.scoreSound and window.SFX exposed, so the video can be rendered frame by frame.
- Load the style's fonts before the first draw, as the reference does: Press Start 2P.
