# 08 · Blink (wildcard, dark, terminal) — always mid-thought
File: `static/svg/logo-protos/08-blink.svg` · prefix `p08`

## Mark
A single huge rounded-rect block cursor: 300×360 rx 36, fill gradient #42a6f0→#1789e0 vertical, soft outer glow (blur 18 duplicate, opacity .5). Below it, a thin baseline underscore line (rect 320×10 rx5, #82c3f7, centered near y 420). Plate: #0a0e1a rx 120 with faint vignette.

## Motion
- Entrance: block pops in (scale .8→1 overshoot) at full width.
- Loop (~7.2s theatrical cycle): steady glow-breathe (opacity of glow layer .4↔.6, 2.4s); at t=3s the block DELETES itself left-to-right — its width collapses 300→0 over 0.5s with 6 discrete steps (steps(6)) anchored RIGHT edge (transform-origin right), revealing an empty underscore; underscore then types the block back right-to-left in steps(6) 0.7s; block settles with a 1.06 scaleY bounce; every 2nd cycle at t≈5.5s a flicker: block dips to opacity .25 for 90ms twice.
- Implement width collapse via scaleX with transform-origin right + transform-box fill-box (NOT clipPath content — headless-hostile).

## Reduced motion
Full block + underscore, static glow.
