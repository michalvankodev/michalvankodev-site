# 06 · The Signature (light, warm) — signed, personally
File: `static/svg/logo-protos/06-signature.svg` · prefix `p06`

## Mark
A hand-crafted CONTINUOUS cursive "mv" as ONE smooth path with a lead-in flourish and an exit stroke that sweeps back under the letters as an underline. Construct it with cubics (stroke #0b2746 width 13, round caps, fill none). Suggested skeleton (tune freely for legibility — THE priority):
start lead-in dot area (120,180) → cursive m: three arches spanning x≈130–320 with stems reaching y≈330 → connect into v: down to (360,330) up to (392,250) down to (416,330) → exit sweep: curve back left along y≈356 to x≈150 with a small upward hook at the end.
Keep stroke spacing generous; avoid self-overlaps except the intentional underline crossing. Add a small ink-dot (circle r 5 #f342ca) at the very end of the exit hook, appearing last.

## Motion
- Entrance (0–2s): the signature draws on in one continuous dashoffset run (pathLength 100), speed slightly uneven (keyframes with two eases = handwritten feel); underline completes last.
- Loop: ink-dot pops (scale 0→1 overshoot) at 2.05s; then a soft "re-ink" every 8s: whole path opacity dips to .75 and a pink shimmer sweep travels the stroke (second dashoffset pass on an overlay stroke #f342ca width 13, dasharray "60 100", offset animated) — subtle, 1.2s; rest; repeat from the dip.

## Reduced motion
Full signature + dot, static.
