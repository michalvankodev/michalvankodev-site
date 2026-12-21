# Logo lab 2 — shared constraints (clean-sheet round)

THIS ROUND IS FROM SCRATCH: do not reuse, reference, or imitate any previous logo.
No squircle badge shape unless the brief calls for a fresh silhouette. There are NO
reference paths — every mark is constructed from the brief's own geometry.

Output: exactly ONE file `static/svg/logo-protos/NN-<slug>.svg`.

## Hard rules
- `viewBox="0 0 512 512"`. The artwork should own its contrast so it reads as a favicon on any background (own plate or strong glyph color).
- Single self-contained SVG. NO `<script>`, NO external refs, NO `<text>` — draw all letterforms/legend marks as `<path>`/`<polyline>`.
- Animation: CSS keyframes inside `<style type="text/css">` scoped under a `p<NN>` prefix; SMIL `<animate>` only where CSS can't (path `d` morphs). Prefer `offset-path` over SMIL `animateMotion` (headless-testable).
- Showpiece: ~1.5s entrance, then a seamless endless loop or deliberate restrike cycle.
- `prefers-reduced-motion: reduce` → default attribute values MUST equal the complete final state; add `* { animation: none !important; }` inside the media query. Never start hidden relying on animation.
- Every id/class/clipPath/filter/gradient id prefixed `p<NN>` (files share one page).
- < 60KB, ≤ ~50 animated elements. Validate with `xmllint --noout`.

## Palette
- In-brand: blues #f8fbff #f1f7fe #e1effd #bddefa #82c3f7 #42a6f0 #1789e0 #0b2746; accents sparingly: pink #f342ca, purple #5F2AA2.
- Wildcards: free palettes encouraged (dark plates, gradients, glow). Keep legible at 16px.

Deliver a 3-sentence rationale in your final message.
