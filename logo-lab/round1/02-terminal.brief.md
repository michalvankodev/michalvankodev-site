# 02 · Terminal (in-brand, light, machine voice)
File: `static/svg/logo-protos/02-terminal.svg` · prefix `p02`

## Composition
Squircle plate in blue-50 #f1f7fe with a 6px blue-200 #bddefa stroke. Inside, a "terminal card": rounded rect (rx 44) fill #ffffff stroke #bddefa 3px, occupying ~340x260 centered, with a slim title bar (three window dots as circles r10: #bddefa, #82c3f7, #1789e0). Machine-voice content inside the card, NO real text glyphs except simple hand-drawn paths.

## Motion choreography
- 0–0.9s entrance: card pops in (scale .92→1, fade), window dots appear.
- 0.9–2.6s: the "m" (stroke skeleton from reference-paths, ink #0b2746 stroke-width 12, scaled to fit ~200px wide inside the card, round caps) is revealed by a left-to-right wipe — a `<clipPath>` rect whose width animates in chunky `steps(18)` (digital compile feel). While wiping, a block cursor (rect ~16x44, #1789e0) rides the wipe edge — implement: cursor x jumps via the same stepped timing (CSS keyframes with steps on transform translateX).
- Forever after: cursor blinks (opacity steps 1s infinite); a small status tick (hand-drawn polyline ✓ in #1789e0) pops in at the card's bottom-right once the wipe completes, then gently pulses opacity .55↔1, 2.4s infinite. Also the three window dots get a slow staggered shimmer (opacity .5↔1, 3s, 0.4s stagger).
- The whole piece loops a soft "boot" every 9s: everything except the card fades out over 0.4s and replays — OR keep entrance once and let blink+pulse carry the loop; pick whichever reads cleaner.

## Reduced motion
Card + fully-revealed m + tick visible, cursor solid.
