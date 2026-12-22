# Mettle explainer reels

The house style for every reel: real stock footage for the hook, hand-drawn diagrams for the explanation, the seal transition, a seal end card.

## Look
- 1080x1920, 30 fps.
- Stock: black and white, contrast up, grain, vignette. Fire clips get an oxblood tint. Caption in Marcellus, white, lower third.
- Diagrams: ink on paper (#FAFAF7), 10px hand-wobbled strokes that draw themselves on, oxblood (#7A2420) for the key word or cross-out, Marcellus SC chapter header, Pinyon Script for the accent word, Hanken caption at the bottom.
- Transition: oxblood bar drops, doors close, the seal stamps in with "THE METTLE METHOD", doors part. 1 s, centred on the cut, with a low thud. Use it once after the hook and once before the end card.
- End card: seal over dark footage, "JOIN · The Mettle Method · One lesson a day. Link in bio."

## Voice
edge-tts en-US-ChristopherNeural, rate -12%, pitch -6Hz, then `vfx.sh` (pitch down ~1.4 semitones, warm EQ, soft room) and silence trim. Lines are rendered on GitHub Actions (`assets-src/reel/voice.py`).

## Music
`music.py` makes a faint D-minor ambient pad, mixed at 13% under the voice.

## Stock
Mixkit (free licence) via `assets-src/reel/mixkit.py`, credits in `stock-credits.json`.

## Making one
1. Write the voice lines, render them, trim.
2. Write one scene module per diagram in `scenes/` (see `fpG.js`), render with `capd.py full <scene>`.
3. Cut stock segments in `stockseg.py`.
4. List the segments, voice offsets and `tr` cuts in a JSON (see `fp.json`), run `assemble.py spec.json out.mp4`.
