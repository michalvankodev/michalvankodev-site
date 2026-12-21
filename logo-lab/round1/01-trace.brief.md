# 01 · Trace (in-brand, light)
File: `static/svg/logo-protos/01-trace.svg` · prefix `p01`

## Composition
Light squircle plate (use the border path from reference-paths.txt): fill blue-50 #f1f7fe, stroke blue-300 #82c3f7 at 8px. The "m" (stroke skeleton path) rendered stroke-only: blue-500 #1789e0, stroke-width 13, round caps/joins.

## Motion choreography
- Entrance (0–1.8s): the squircle border draws itself on (stroke-dashoffset full→0, ease-out ~1.1s), the m draws on starting ~0.35s (~1.2s, ease-in-out). After the m finishes drawing, a solid fill of the same #1789e0 fades in over the m path (fill-opacity 0→1, 0.5s) so the final mark is solid like today's logo.
- Endless loop: a 5px signal dot (pink #f342ca, tiny white core) travels the squircle border forever — SMIL `<animateMotion>` along the border path, 7s linear infinite. Add a faint comet tail: second dot opacity 0.35 following with begin="-0.18s".
- Idle breath: the whole badge group scales 1→1.012→1, 6s ease-in-out infinite. Set `transform-origin: 256px 256px` (or transform-box: fill-box; transform-origin: center) so it breathes in place.

## Reduced motion
Everything drawn and filled, dot parked at top-right of the border, no motion.
