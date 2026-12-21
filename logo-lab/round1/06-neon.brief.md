# 06 · Neon (wildcard, dark) — late-night shopfront
File: `static/svg/logo-protos/06-neon.svg` · prefix `p06`

## Composition
Plate: #0a0e1a with a subtle radial vignette (#101728 center → #070a12 edge). The m (stroke skeleton) as a neon tube, three layers:
1. core: stroke #7fd0ff 8px round caps
2. glow: same path stroke #42a6f0 16px, feGaussianBlur stdDeviation 10, opacity .8
3. outer bloom: same path stroke #f342ca 24px, blur 22, opacity .25 (pink halo behind the blue tube)
Two faint mounting brackets (short strokes rgba(255,255,255,.14)) crossing the tube top-left and bottom-right, like real neon mounts. Below, a mirrored reflection of the m: transform scale(1,-1) translateY, opacity .07, blur 4.

## Motion choreography
- Entrance (0–1.6s): tube "ignites" — core draws on (dashoffset 0.9s), glow+bloom fade in with two quick buzz flickers (opacity keyframes with steps: 0, 1, .2, 1 over .3s) as they arrive.
- Endless flicker loop (7.2s CSS cycle on a flicker group wrapping glow+bloom): steady with 2-3 tiny dips (60ms, opacity →.55) at ~1.8s and ~3.9s; one dramatic blackout at ~5.4s (140ms, all layers including core drop to .06) followed by restrike buzz (steps: .1, 1, .3, 1 over 260ms). Keep core's own animation separate so tube reads even during glow dips.
- Reflection mirrors the flicker (same animation applied to its group).

## Reduced motion
Steady fully-lit neon, no flicker.
