# 03 · Minus V (in-brand blue block) — one shape, two letters
File: `static/svg/logo-protos/03-minusv.svg` · prefix `p03`

## Mark
A solid rounded square 340×340 (rx 64), fill #1789e0, centered. A V-shaped wedge cut conceptually from the top: implement as a WHITE (page-colored) triangle overlaid — apex at the square's center (256, 256), opening to the square's top edge between x≈196 and x≈316, i.e. triangle points (196,86) (316,86) (256,256). The square-minus-wedge silhouette reads as a blocky M. The wedge is a separate path filled #ffffff with a thin #0b2746 stroke (2px) so it reads as a distinct piece when lifted.

## Motion
- Entrance (0–0.8s): square pops in (scale .9→1, fade).
- Loop (~5.5s): the wedge lifts straight up +70px while rotating 8° (0.9s ease-out), hovers 0.6s with a gentle bob, drops back seat-exact (0.5s ease-in with a 6% squash-and-stretch landing on the square — square scaleY 1→0.97→1 in the same beat), a 1px pink glow flashes along the wedge edges on landing (stroke briefly #f342ca), rest 1.8s, repeat. Subtle: square tilts 1.5° toward the wedge while it hovers.
- Use SMIL or CSS transforms on the wedge group; keep the resting geometry pixel-exact at loop end (loop seam must be invisible).

## Reduced motion
Square with seated wedge (the M silhouette), static.
