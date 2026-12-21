# 07 · Compass MV (light, precision) — constructed, not drawn
File: `static/svg/logo-protos/07-compassmv.svg` · prefix `p07`

## Mark
Compass-and-straightedge monogram, all geometry hand-constructed: a circle r 150 centered (256,264), stroke #1789e0 8px; inside it, an M formed by a polyline `156 356 → 156 214 → 256 300 → 356 214 → 356 356` (stroke #0b2746 16, round joins) whose two apexes TOUCH the circle's rim; the middle vertex sits on a horizontal construction chord. Construction layer (drawn first, then faded to 10%): dashed circle diameter lines, the horizontal chord, two small compass arcs at the rim contact points, tiny tick crosses — all stroke #82c3f7 2px dashed 4 6.

## Motion
- Entrance (0–2.2s): construction layer draws on (dash reveal, 0.8s), bold circle traces (1s), then the M traces over the guides (1s) — precision instrument feel.
- Loop: guides fade to opacity .12; then an endless slow oscillation: the whole badge group rotates ±2° (6s ease-in-out alternate, transform-box view-box origin center) + a specular sweep: a 40%-opacity white diagonal band (skewed rect, blur 8) travels across the mark every 5s (CSS translate keyframes, clipped to the circle).

## Reduced motion
Guides at .12, full monogram, static.
