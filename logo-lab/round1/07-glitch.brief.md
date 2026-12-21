# 07 · Signal Loss (wildcard, dark) — three channels that never align
File: `static/svg/logo-protos/07-glitch.svg` · prefix `p07`

## Composition
Plate: #101216. Base m: the fill letterform path, fill #82c3f7, opacity .95. Channel copies (same path, fill only, mix-blend-mode: screen where supported): #1789e0 offset (-7,0), #f342ca offset (7,0), #5F2AA2 offset (0,5), each opacity .5. Add a faint scanline texture: `<pattern>` of 4px-tall stripes (1px rgba(255,255,255,.04) line + 3px transparent) overlaid on the whole badge, plus a barely-visible horizontal replay bar (rect height 40, rgba(255,255,255,.03)) that travels down the badge every 6s (CSS translateY loop).

## Motion choreography
- Channel jitter loop (CSS, 2.4s, steps(1) keyframes): the three channel copies translate in opposite directions — blue x∈{-7,-4,-9,-6...}, pink mirrored, purple y-wobbles — new offset every ~120-160ms, never the "aligned" state for longer than one step. The BASE m stays perfectly still.
- Slice tear: a `<clipPath>` horizontal band (y≈296 h64) containing a duplicate of the m; every 3.2s cycle it jumps x+20px for 110ms then back (one stepped keyframe).
- Burst: every 7s, all channels snap to ±16px offsets for 90ms with opacity .75, then snap back (feels like a signal hit).

## Reduced motion
Base m visible with mild static channel offsets (±7px), no motion.
