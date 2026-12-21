# 09 · Pixel Scan (wildcard, CRT)
File: `static/svg/logo-protos/09-pixel.svg` · prefix `p09`

## Composition
Plate: #0c0f12. Inner screen: rounded rect (rx 40) inset 26px, fill #101418, stroke #1d2530 3px (CRT bezel). The m as a pixel bitmap on a 10x12 grid of 30px cells (cell content = 24px rounded rect rx6): design a bold blocky m using ~26-30 lit cells (two vertical bars 2 cells wide + middle V dip); lit cell fill #42a6f0 with a glow underlay (duplicate of all lit cells, blur 8, opacity .3). Also add ~6 dim "off" cells scattered around the m inside the screen (fill #1d2530, static) so the grid reads.

## Motion choreography
- Entrance (0–1.4s): lit cells pop in with hand-assigned pseudo-random delays (scale 0→1 with steps(2) for a chunky digital feel), 0-500ms spread, each with a brief overshoot to #82c3f7 then settle to #42a6f0 (fill transition via keyframes).
- Endless loop: a CRT scanline — rect height 3 fill #f342ca opacity .85 + below it a 54px vertical gradient wash (linearGradient #f342ca→transparent) — sweeps top→bottom across the screen, 4.2s linear infinite, clipped to the screen rect.
- Cells flash as the scanline passes: every lit cell gets a brightness pulse animation (4.2s cycle, opacity 1→1.45→1 quick peak) with animation-delay = (cell row / 12) * 4.2s, synchronized to the sweep. First cycle will overlap the entrance — acceptable, CRT charm.
- Dead pixel: one lit cell near the bottom-right flickers pink (#f342ca) briefly every ~5s (steps keyframes).

## Reduced motion
Full m visible, scanline hidden (opacity 0 via media query), no flicker.
