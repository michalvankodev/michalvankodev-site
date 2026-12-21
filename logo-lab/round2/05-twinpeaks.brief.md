# 05 · Twin Peaks (in-brand light, dusk accent) — the summit line
File: `static/svg/logo-protos/05-twinpeaks.svg` · prefix `p05`

## Mark
A summit line as ONE polyline: `M96 372 L196 176 L256 286 L352 120 L416 372` — two peaks (right one taller), stroke #0b2746 width 22, round joins, fill none. Horizon baseline: line y=372 from 80 to 432, stroke #82c3f7 width 8, round cap. A sun: circle r 26, fill #f342ca→#f0a020 gradient (warm), on a large invisible arc above the peaks. 3-4 tiny stars (circles r2 #1789e0 opacity .5) near the tall peak.

## Motion
- Entrance (0–1.4s): horizon draws on, then the peak line draws on (pathLength 100), stars fade in.
- Loop (~12s day cycle): the sun travels the arc (SMIL animateMotion along an arc path or CSS offset-path, 12s linear infinite): rising left of the tall peak → zenith above → setting right. As the sun descends (second half), the sky-plate background shifts subtly from #f8fbff toward dusk #e8ecf7 and the stars twinkle in (opacity .15→.6 staggered); in the first half stars fade out. Plate = full-badge rounded rect rx 120 fill that transitions via CSS keyframes timed to the sun's 12s cycle.
- Everything loops seamlessly: sun exits the arc's end exactly as a new sun enters the start (or park: sun fades at arc end and re-enters at start with a 0.3s cross-fade).

## Reduced motion
Peaks + horizon + sun parked at zenith, plate light, stars faint.
