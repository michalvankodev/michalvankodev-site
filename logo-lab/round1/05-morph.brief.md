# 05 · MV Morph (wildcard, dark) — the story: M and V are the same stroke
File: `static/svg/logo-protos/05-morph.svg` · prefix `p05`

## Composition
Rounded-square plate (rx 110) filled with a 135° linearGradient: #0b2746 → #281244 → #500238. Inner hairline ring: stroke rgba(255,255,255,0.10) 2px at inset 12px.
The letter: ONE thick stroke path that morphs between M and V. Use these two d strings (identical 5-point structure — required for clean SMIL d morph):
- M: `M150 360 L150 160 L256 300 L362 160 L362 360`
- V: `M150 160 L206 260 L256 360 L306 260 L362 160`
Stroke-width 26, round caps/joins, fill none, stroke = linearGradient #42a6f0→#f342ca. Underneath: glow duplicate of the same path, stroke-width 36, blur 10, opacity .30, same gradient.

## Motion choreography
- SMIL animate d: values="M;V;M" over 7.2s, keyTimes="0;0.5;1", calcMode spline, keySplines "0.6 0 0.4 1;0.6 0 0.4 1" — so the letter holds M, morphs to V, holds V, morphs back (holds emerge naturally from spline easing; optionally 5 values with explicit holds).
- The glow duplicate must morph identically (same values, same timing).
- Plate gradient slowly drifts: animate gradientTransform translate ±30px over 12s alternate infinite (CSS on a wrapping group won't move a gradient; use SMIL animateTransform on the gradient, or animate x1/y1 — pick any working approach).
- Entrance (0–1s): plate fades in + letter draws on once (dashoffset) before the morph cycle starts (start the morph after ~1.2s via begin="1.2s" with repeatCount indefinite).

## Reduced motion
Show the letter as M (static), gradient static.
