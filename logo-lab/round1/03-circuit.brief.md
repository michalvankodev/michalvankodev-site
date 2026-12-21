# 03 · Circuit (in-brand, light, blueprint)
File: `static/svg/logo-protos/03-circuit.svg` · prefix `p03`

## Composition
Plate: blue-25 #f8fbff. Blueprint grid: `<pattern>` of 32px squares, lines #e1effd 2px; every 4th line #bddefa. Squircle outline on top, stroke blue-300 #82c3f7 8px, fill none. The m as PCB trace: stroke skeleton path, stroke #1789e0 11px, round joins/caps. Via dots (circles r7 fill #0b2746 + inner r3 #82c3f7) at: path start, the two valley bottoms, and the three leg ends (5 vias). Leg ends also get small pads (rounded rects 26x16 rx5 fill #1789e0).

## Motion choreography
- Entrance (0–1.4s): grid fades in, squircle draws on (dashoffset), trace draws on (~1s), vias pop in staggered (scale 0→1, 60ms apart).
- Endless loop: a glowing pulse (circle r6 fill #42a6f0 + blurred halo circle r14 opacity .5) rides the m trace forever — `<animateMotion>` along the skeleton, 5.5s linear infinite.
- Pads pulse in sequence: opacity .25→1→.25, 3s cycle, delays 0 / .3s / .6s — like signals leaving the chip.
- Accent (static): one thin diagonal bypass trace, pink #f342ca at 28% opacity, routed orthogonally from the bottom-left leg pad area toward the top-right border — pure decoration, 4px.

## Reduced motion
Full trace + vias + pads visible, pulse parked mid-trace.
