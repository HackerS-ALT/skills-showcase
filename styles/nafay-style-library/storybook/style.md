# Storybook (Illustrated)

## Style card
Name: Storybook
Family: Illustrated
Look: A picture book on cream watercolour paper: soft washes that bloom in layer by layer, thin brown ink lines that draw the character, gold ink stars, and an italic serif storyline that appears word by word, with page-turn transitions.
How it explains: Each page paints itself: the sky and ground washes bloom outward, the ink outline of the character draws on, small details pop, and the sentence reads in word by word under the picture. A page turn moves to the next moment of the story.

## The look
- Paper: warm cream watercolour paper (#fbf7ee) with fine grain and a thin brown frame around the picture area. The text area sits below the picture.
- Washes: each area is several overlapping irregular blobs at low alpha (wash()), blooming outward from a centre over about a second, with a slightly darker edge.
- Ink: one thin brown line (#3a2a20, 2 to 3 px) that draws the character and key objects along their path. Small gold details (#e8c35a) for stars and sparkles.
- Palette: night blue washes (#2d4a8a), warm moon (#f6e1a0), green hills (#6a9a5b), the character in one warm colour (#e0793a).
- Type: Playfair Display italic for the storyline, word by word, centred; Inter small caps for the chapter line.
- Pace: a page takes about 6 seconds: washes, ink, details, then the sentence. Page turns take 0.8 seconds.

## Motion
- Each wash blooms while its part of the scene is described, the ink line draws while the character is introduced, and each storyline word fades in as it is spoken.
- Page-turn cuts (0.8 s) between pages; cuts only at idea boundaries, never mid-word.

## Rules that keep it in style
- Change the story, the words and the props; do not change the medium. Draw every subject accurately for my topic and double-check any facts and numbers you show.
- Every frame is a pure function of t. Use CM.rng(seed) and CM.noise1(seed) for all randomness, never Math.random. Caching static layers is fine.
- It will be watched on phones: at 720x1280 keep the storyline at 48 px or more and the chapter line at 20 px or more. Fill the frame.
- Keep each frame fast, well under 50 ms.
- Give my topic its own demo content; do not reuse the reference's story ("The fox who counted stars (a bedtime fable)") unless my content asks for it.

## Sound
- Music: a slow music-box melody (high sine notes with a little reverb) over a very soft pad.
- Map events to the kit: each wash gets a soft brush swish (SND.paper, soft); ink lines get a very quiet scratch; stars get small high chimes; page turns get a longer paper sweep; the ending gets a gentle chord.
- Voiceover mix: the player calls SFX.live with { voiceover: true } once narration is loaded. Keep the music box very low and mark swishes soft: true.
- Sync is everything: the sound score reads the same TL times as the picture.

## Helpers to reuse (from the original prompt)
One self-contained HTML file (an artifact if you can), built on the reference file below:
- Keep the page, the player (play/pause, scrub, time, sound toggle, loop, Load voiceover) and the CM and SFX blocks unchanged. Also keep the shared library helpers block (track, txt, chip, slam, rise, wordLine, hd, footage, composite, cam, punch, makeGL and the sound helpers) unchanged.
- Keep the canvas at 720x1280 (9:16, for Shorts, Reels and TikTok).
- Replace the demo's story: TL, the PAGES (washes, the character outline paths, details, the sentence on each page), the counter or ending, and scoreSound(). Keep and reuse the style's helpers (the paper grain, wash() bloom (layered irregular blobs with soft edges), inkPath() line reveal, the gold ink stars, the word-by-word storyline, the page frame and the page-turn cut).
- Aim for 15 to 40 seconds unless my content needs more, and set the duration in TL.D.
- Keep window.seek(t), window.DURATION, window.scoreSound and window.SFX exposed, so the video can be rendered frame by frame.
- Load the style's fonts before the first draw, as the reference does: Playfair Display (700, italic), Inter (600).

## Reference
- `reference.html` — the complete working reference file from the Nafay 3D Style Library prompt (recovered verbatim from the user's pasted message, 26 Nov 2026). Ground truth for this style.
- `prompt.txt` — the full original prompt text for this style.
- Demo: "The fox who counted stars", 15.0 s, 720x1280.
