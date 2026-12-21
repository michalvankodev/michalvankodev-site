# 04 · Waveform (in-brand, light, calm)
File: `static/svg/logo-protos/04-waveform.svg` · prefix `p04`

## Composition
Squircle plate: fill #f1f7fe, stroke #82c3f7 8px. The m as ONE continuous stroke line (blue-950 #0b2746, stroke-width 13, round caps, fill none) — draw a single smooth path that starts at the left leg bottom, goes up, dips into the first valley, up, second valley, down to the right leg bottom (a cursive-ish m). Craft TWO d strings for it with IDENTICAL command structure: `rest` (the calm m) and `wave` (same m with the valley/apex control points nudged ±12px perpendicular). Use SMIL `<animate attributeName="d" values="rest;wave;rest" dur="4.5s" repeatCount="indefinite" calcMode="spline" keySplines="0.42 0 0.58 1; 0.42 0 0.58 1"/>`.

## Motion choreography
- Entrance (0–1.2s): the m draws on once (dashoffset), plate border draws with it.
- Endless loop: the d-morph above runs forever. Two echo copies of the SAME animating path, stroke #1789e0, opacity .16 and .09, stroke-width 13, with begin="-0.4s" / "-0.8s" (phase-offset copies → interference/echo feel). SMIL supports negative begin for infinite animations.
- Underneath: a soft horizontal ground line (stroke #bddefa 6px, ~300px wide, centered under the m) that ripples with the same rhythm (its own small d morph, same 4.5s, delayed -0.2s).

## Reduced motion
Rest-state m + ground line + faint echoes visible, no morph.
