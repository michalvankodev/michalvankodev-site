# 04 · Keycap MV (keyboard heritage, light) — every brand starts with a keypress
File: `static/svg/logo-protos/04-keycap.svg` · prefix `p04`

## Mark
A 2.5D keycap centered, roughly 300×300: top face = rounded rect 260×200 (rx 36) tilted as a parallelogram-ish plane (skewY(-6) on the group or draw the quad explicitly), front face = trapezoid 24px tall below the top face (darker shade), side shading subtle. Cap color: light #e1effd top / #bddefa front, strokes #82c3f7 3px. On the top face, a custom MV legend drawn from straight strokes (stroke #1789e0, width 14, round caps): M = `M-38 34 L-38 -22 L-12 10 L14 -22 L14 34` (relative to face center), V = `M30 -22 L44 34 L58 -22` — position them as two glyphs side by side, slightly overlapping baseline. Soft drop shadow ellipse under the cap.

## Motion
- Entrance (0–0.7s): cap drops in from above (translateY -40→0) with shadow converging.
- Loop (~4s): keypress — whole cap group translates down 14px (0.12s ease-in), squash 2% on impact, a ripple: ellipse ring expanding+fading from the cap base (0.5s), legend flashes #f342ca for 0.25s on impact, spring back with overshoot (ease-out-back 0.35s), rest 2s, repeat.
- Shadow scales with height (bigger+lighter when cap up, tighter+darker on impact).

## Reduced motion
Cap seated, legend static blue, shadow static.
