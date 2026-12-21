# 09 · Ligature (light, display voice) — mv as one kiss
File: `static/svg/logo-protos/09-ligature.svg` · prefix `p09`

## Mark
Two FAT rounded letterforms drawn as thick strokes (stroke width 52, round caps/joins — Baloo-like chunky display feel, hand-drawn, NOT from any font file):
- m: `M96 372 L96 208 Q96 172 148 172 Q196 172 196 214 L196 372 M232 372 L232 214 Q232 172 284 172 Q332 172 332 214 L332 300` — two-and-a-half-leg rounded m (the last stem stops mid-height to make room for the v tuck), stroke #0b2746.
- v: `M348 180 L400 348 L452 180`? — no: the v must SLIDE. Draw v as its own group starting apart at x+120: `M468 180 L520 348 L572 180` clipped by viewBox is fine — it slides LEFT into final position `M348 180 L400 348 L452 180` with its apex overlapping the m's short last stem, forming a connected mv ligature. Stroke gradient #1789e0→#5F2AA2 on the v; m solid #0b2746.
Plate: #f1f7fe full-badge rounded rect rx 120 (in-brand light).

## Motion
- Entrance: m draws on (0–0.9s), v enters sliding from the right (translateX 120→0, 0.8s ease-out-back) — on contact: impact ring (circle stroke expanding+fading at the kiss point), tiny 4px spark cross, both letters do a 1.02 scale bounce in the same beat.
- Loop: every 6s the pair does a slow synchronized breathe (scale 1↔1.015) and the v's gradient shimmers (gradientTransform translate drift 6s alternate).

## Reduced motion
Letters connected as ligature, static.
