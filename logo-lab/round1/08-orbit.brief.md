# 08 · Orbit (wildcard, deep space) — the m as a personal constellation
File: `static/svg/logo-protos/08-orbit.svg` · prefix `p08`

## Composition
Plate: radial gradient #0d1530 → #060a18. ~14 stars (circles r1.5-2.5, #cfe6ff) scattered with taste (denser near edges, avoid the center), each twinkling (opacity .25↔.75, 3-5.5s cycles, staggered delays). The m: fill letterform, fill #e1effd, centered, with a soft blue under-glow (duplicate blurred 14, #42a6f0, opacity .35). Constellation lines: 3 thin dashed strokes (stroke #82c3f7 opacity .25, dasharray 2 6) connecting the m's apexes to three chosen stars.
Two orbit ellipses around the m: rx 200 ry 76, one rotated -16°, one +16°, stroke #82c3f7 opacity .16, dasharray 3 7.

## Motion choreography
- Electron A: circle r5 #42a6f0 + halo (blur 8 circle r11 opacity .6), `<animateMotion>` along ellipse A's path (as a path d, e.g. two arcs or a closed cubic loop), 8s linear infinite.
- Electron B: circle r4 #f342ca + halo, ellipse B, 12.5s, REVERSED direction (animateMotion keyPoints="1;0" keyTimes="0;1" calcMode linear).
- Trail: a copy of ellipse A's path, stroke #42a6f0 opacity .4 stroke-width 3, dasharray "40 1300" whose stroke-dashoffset animates in sync with electron A (same duration/easing) so a short bright arc chases the electron.
- Entrance (0–1.2s): plate+stars fade in, m pops (scale .9→1 fade), orbit ellipses draw on (dashoffset).

## Reduced motion
All elements visible; electrons parked on their ellipses; stars steady.
