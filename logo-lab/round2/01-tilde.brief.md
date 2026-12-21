# 01 · Tilde (in-brand, light) — the home symbol
File: `static/svg/logo-protos/01-tilde.svg` · prefix `p01`

## Mark
A single giant tilde `~` as one smooth S-curve stroke, drawn like handwriting: 
`M96 300 C 150 210, 230 210, 256 256 C 282 302, 362 302, 416 212` — stroke #0b2746 (blue-950), width 34, round caps. No plate; the glyph owns the badge. A tiny mono-style block cursor (18×44 rect rx4, #f342ca pink) sits at the stroke's end, right side.

## Motion
- Entrance (0–1.3s): tilde draws on (pathLength 100, dashoffset → 0, ease-out); cursor fades in at 1.2s.
- Loop forever: cursor blinks (1.1s discrete on/off); every 7s the tilde does a gentle "re-settle" wobble (rotate ±2° with elastic ease, 0.8s, transform-box fill-box origin center) as if retyped.
- Optional: faint echo copy of the tilde (same path, stroke #1789e0, opacity .12, width 34, offset y+16) that draws on 0.25s behind the main stroke — depth without clutter.

## Reduced motion
Tilde + cursor solid, no wobble, no blink (cursor visible).
