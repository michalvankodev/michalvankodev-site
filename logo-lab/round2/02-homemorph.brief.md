# 02 · Home Morph (wildcard, dark) — the line that spells home
File: `static/svg/logo-protos/02-homemorph.svg` · prefix `p02`

## Mark
ONE continuous stroke that morphs between a tilde and a capital-M zigzag. Both d strings MUST share command structure — use 4 cubic segments:
- tilde:  `M120 300 C 170 220, 240 220, 256 256 C 272 292, 342 292, 392 212`-ish S-curve (make it symmetrical and calm)
- M-zig:  `M120 356 C 130 356, 128 240, 136 236 C 190 300, 210 300, 256 256 C 302 212, 322 212, 376 276 C 384 272, 382 356, 392 356`-ish (same 4 C commands, corners carved via tight control points — tune until it reads as M with two stems)
Stroke width 30, round caps/joins, gradient stroke (#42a6f0→#f342ca). Glow underlay: same path, width 44, blur 12, opacity .28.
Plate: rounded square rx 120, diagonal gradient #0b2746→#281244→#500238 with a very slow gradient drift (12s alternate).

## Motion
- Entrance: line draws on as the tilde (0–1.2s), then begins morph cycle at 1.4s.
- Loop: tilde → (0.9s morph, ease-in-out) → hold M 0.8s → morph back → hold tilde 1.4s → repeat (~6.4s cycle). SMIL `animate d` with keyTimes holds + spline easing.
- The gradient on the stroke stays static relative to the badge (do not animate it).

## Reduced motion
Show the tilde (base d = tilde string), static.
