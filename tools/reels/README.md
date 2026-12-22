# Mettle explainer reels

The house style for every reel: real stock footage for the hook, hand-drawn diagrams for the explanation, the seal transition, a seal end card.

## Look
- 1080x1920, 30 fps.
- Stock: black and white, contrast up, grain, vignette. Fire clips get an oxblood tint. Caption in Marcellus, white, lower third.
- Diagrams: ink on paper (#FAFAF7), 10px hand-wobbled strokes that draw themselves on, oxblood (#7A2420) for the key word or cross-out, Marcellus SC chapter header, Pinyon Script for the accent word, Hanken caption at the bottom.
- Transition: oxblood bar drops, doors close, the seal stamps in with "THE METTLE METHOD", doors part. 1 s, centred on the cut, with a low thud. Use it once after the hook and once before the end card.
- End card: seal over dark footage, "JOIN · The Mettle Method · One lesson a day. Link in bio."

## Rules (22 Dec update)
- Everything black and white. The only colours are the brand tokens: ink #111, paper #FAFAF7, black #0D0D0C, and oxblood #7A2420, used only for accents inside the drawn explanations. No tinted footage.
- The transition is black (bar, doors) with the silver seal and paper-white wordmark.
- Explanations are never just line drawings. Mix in torn-paper cutouts (newspaper halftone or inked engravings, `mkcut.py`), ransom-note word labels, and small looping B&W video windows in a torn frame (`P.vid`). Drawings get detail: hatching (`P.hatch`), steps, entablatures, fluting.

## Voice
Fish Audio when the `FISH_API_KEY` secret and `FISH_VOICE_ID` variable are set (free model s2.1-pro-free); otherwise edge-tts en-US-ChristopherNeural, rate -12%, pitch -6Hz, then `vfx.sh` (pitch down ~1.4 semitones, warm EQ, soft room) and silence trim. Lines are rendered on GitHub Actions (`assets-src/reel/voice.py`).

## Music
`music.py` makes a faint D-minor ambient pad, mixed at 13% under the voice.

## Stock
Mixkit (free licence) via `assets-src/reel/mixkit.py`, credits in `stock-credits.json`.

## Making one
1. Write the voice lines, render them, trim.
2. Write one scene module per diagram in `scenes/` (see `fpG.js`), render with `capd.py full <scene>`.
3. Cut stock segments in `stockseg.py`.
4. List the segments, voice offsets and `tr` cuts in a JSON (see `fp.json`), run `assemble.py spec.json out.mp4`.

## Every reel ships with three files
1. The video (`<slug>.mp4`).
2. A cover, `<slug>-cover.jpg`, at 1080x1920 on black, with all text and the seal inside the middle 1080x1440 so the 3:4 grid crop works. The kicker is Marcellus SC, the title Marcellus, the motto Pinyon.
3. A caption, `<slug>-caption.txt`: calm and classical, one idea, ending "Obey the process. Link in bio.", then 6–8 hashtags. No emoji, no hype.

## The intro (`intro/`)
Struggle montage → a hand reaches back → black title → seal reveal with a light sweep → camera pans over the parts (key, flame, pillars, laurel, four marks) → the four pillars collage → "It is open to all. / But can you keep it?" → seal transition → outro.
