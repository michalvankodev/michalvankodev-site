# 10 · Liquid (wildcard, gradient goo) — the identity stays solid while everything around it flows
File: `static/svg/logo-protos/10-liquid.svg` · prefix `p10`

## Composition
Plate: rounded square (rx 110) radial gradient #281244 → #12081f. Behind the m: TWO organic blob shapes (hand-drawn closed smooth paths, ~8 curve segments each, same structure across variants), fill: blob A url(#p10-gradA) (#5F2AA2→#f342ca) opacity .55; blob B (#f342ca→#42a6f0) opacity .45, blur 2 on both. The m: the fill letterform, solid #ffffff, centered on top with a soft dark drop shadow (blur 10, #000000aa, offset 0,6).

## Motion choreography
- Blobs morph forever via SMIL animate d: each blob has 3 variants (A1→A2→A3→A1); blob A cycles 9s, blob B cycles 13s (different periods → they never quite repeat together; organic drift). calcMode spline ease-in-out.
- Blobs also slowly orbit the m: each blob wrapped in a group with CSS rotate animation (30s / 41s linear infinite, transform-origin center, transform-box: fill-box — verify it rotates around the badge center, not its own bbox, by placing blob paths roughly centered).
- The m bobs gently: translateY 0→-6→0, 5.5s ease-in-out infinite.
- Droplet: every 6.5s a small circle (r7, #f342ca, blur 1) detaches from the blob area top and falls ~60px while fading out (CSS keyframes on translate+opacity), then reappears at start — a slow drip.

## Reduced motion
Static composition: both blobs in variant 1, m centered, no motion.
