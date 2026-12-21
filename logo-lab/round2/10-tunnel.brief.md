# 10 · Tunnel (dusk) — everything comes home
File: `static/svg/logo-protos/10-tunnel.svg` · prefix `p10`

## Mark
A tunnel portal arch: outer arch path — vertical legs x=136/x=376 from y=396 up to y=240, joined by a semicircular top (r=120): `M136 396 L136 240 A120 120 0 0 1 376 240 L376 396`, stroke #e1effd width 16, on a dusk plate (#1a1030 → #0b2746 radial). Inside: a second, smaller concentric arch (same shape scaled .62 about the arch center, stroke #82c3f7 width 10, opacity .5) — recursive doorways. A glowing traveler: circle r 9, #f342ca with blur halo r 18.

## Motion
- Entrance: arches draw on (dashoffset), dusk plate fades in.
- Loop (~8s): the traveler starts outside-right (460, 380), slides into the tunnel mouth, follows the inner arch path up-over-and-out the right leg... no — simpler and dreamier: the traveler enters from the right, arcs through the inner arch (offset-path along the inner arch outline), exits left, then travels BELOW the badge in a gentle arc back to the start (a commute loop), pulse shrinking/brightening as it passes each arch depth (scale 1→.7 inside, →1 outside). Repeat forever, seamless.
- The inner arch's stroke opacity pulses softly in sync as the traveler passes (opacity .35→.7, staggered).

## Reduced motion
Both arches + traveler parked mid-tunnel, static.
