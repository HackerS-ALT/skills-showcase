# Visual Novel (Character Story)

## Style card
Name: Visual Novel
Family: Character Story
Look: A visual-novel scene: a soft, blurred painted background, a large original anime-style character bust drawn in code with big glossy eyes, swapping expressions (smile, nervous sweat, shocked, laughing with blush), and a translucent dialogue box with a name tag and typewriter text.
How it explains: The story is told as dialogue: the character slides in, each line types out in the box with a blinking arrow, and her expression, pose bounce and little effects (sweat drop, sparkles, shock lines, blush) change with what she says. It ends on a two-option choice menu where a cursor picks one.

## The look
- One original character drawn entirely in code: a big rounded head, layered hair with a shine streak, large eyes with two white highlights, simple nose and mouth shapes, a collar and shoulders. Never draw an existing anime character.
- Expressions are presets (smile, nervous, shocked, laugh, thinking) built from eyebrow angle, eye shape, mouth shape and blush; effects (sweat drop, sparkles, shock lines, a question mark) pop around the head.
- The background is a soft painted scene (an office, a classroom, a street) drawn in code and blurred, with a gentle bloom.
- Dialogue box: rounded, dark translucent (#1b1530 at 82%) with a soft pink border, a name tag pill (#ff8fb8), text typed at about 28 characters a second and a bouncing ▼ when done.
- Choices: two stacked pill buttons in the centre; a cursor moves to one and it lights up.
- Type: M PLUS Rounded 1c everywhere.

RULES THAT KEEP IT IN STYLE
- Change the story, the words and the props; do not change the medium. Draw every subject accurately for my topic and double-check any facts and numbers you show.
- Every frame is a pure function of t. Use CM.rng(seed) and CM.noise1(seed) for all randomness, never Math.random. Caching static layers is fine.
- It will be watched on phones: at 720x1280 keep dialogue at 34 px or more, the name tag at 30 px or more, choices at 32 px or more, and the character filling at least half the frame height. Fill the frame.
- Keep each frame fast, well under 50 ms.
- Give my topic its own demo content; do not reuse the reference's story ("Mika's first day at a new job (original character)") unless my content asks for it.

SOUND
- Music: a light slice-of-life loop (soft triangle piano chords and a simple melody).
- Map events to the kit: typing gets soft short blips per character pair; the character entering gets a soft "whoosh"; shock gets a boing (bending sine); happy lines get "sparkle"; sweat gets a small falling tone; the choice menu gets "pop" and the pick gets a chime.
- Voiceover mix: the player calls SFX.live with { voiceover: true } once narration is loaded. Keep the loop low and mark blips soft: true.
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
- Expressions are presets (smile, nervous, shocked, laugh, thinking) built from eyebrow angle, eye shape, mouth shape and blush; effects (sweat drop, sparkles, shock lines, a question mark) pop around the head.
SOUND
- Music: a light slice-of-life loop (soft triangle piano chords and a simple melody).
- Map events to the kit: typing gets soft short blips per character pair; the character entering gets a soft "whoosh"; shock gets a boing (bending sine); happy lines get "sparkle"; sweat gets a small falling tone; the choice menu gets "pop" and the pick gets a chime.
- Voiceover mix: the player calls SFX.live with { voiceover: true } once narration is loaded. Keep the loop low and mark blips soft: true.
- Sync is everything: the sound score reads the same TL times as the picture.
Render an MP4: open the file in headless Chrome, call window.seek(i / 30) for every frame, capture the canvas and pipe the frames into ffmpeg. Render the effects with SFX.render(window.scoreSound, window.DURATION, 48000, { voiceover: false }), which returns interleaved stereo floats, and mux them in. With a voiceover, render the effects with { voiceover: true } and mix them under my audio file.
- Bed and event sounds come from the reference's SFX kit and scoreSound(); the sound score reads the same TL times as the picture. Keep the voiceover clear over the music and effects soft.

## Helpers to reuse (from the original prompt)
One self-contained HTML file (an artifact if you can), built on the reference file below:
- Keep the page, the player (play/pause, scrub, time, sound toggle, loop, Load voiceover) and the CM and SFX blocks unchanged. Also keep the shared library helpers block (track, txt, chip, slam, rise, wordLine, hd, footage, composite, cam, punch, makeGL and the sound helpers) unchanged.
- Keep the canvas at 720x1280 (9:16, for Shorts, Reels and TikTok).
- Replace the demo's story: TL, the character design in drawMika() (hair, colours, outfit), the background painter, DIALOGUE (speaker, line, expression, effect, time), the CHOICES and scoreSound(). Keep and reuse the style's helpers (the blurred background layer, the bust rig (head, hair, eyes with highlights, brows, mouth shapes, blush) with expression presets, the slide-in and bounce, the effects (sweat, sparkle, shock lines), the dialogue box with name tag, typewriter and blinking arrow, and the choice menu with cursor).
- Aim for 15 to 40 seconds unless my content needs more, and set the duration in TL.D.
- Keep window.seek(t), window.DURATION, window.scoreSound and window.SFX exposed, so the video can be rendered frame by frame.
- Load the style's fonts before the first draw, as the reference does: M PLUS Rounded 1c (500 and 800).
