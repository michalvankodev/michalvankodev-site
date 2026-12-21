# Logo lab — shared constraints for every prototype SVG

Output: exactly ONE file `static/svg/logo-protos/NN-<slug>.svg` inside the worktree you run in.

## Hard rules
- `viewBox="0 0 512 512"`, square. Design a BADGE: the artwork should include its own plate/silhouette so it works as a favicon on any background.
- Single self-contained SVG. NO `<script>`, NO external references (no external images/fonts/css), NO `<text>` elements — draw any letterforms/chevrons/ticks as `<path>`/`<polyline>`.
- Animation: CSS keyframes inside `<style type="text/css">` in the SVG (scoped selectors under the badge root id, e.g. `#p03 .trace { ... }`), plus SMIL `<animate>` / `<animateMotion>` ONLY where CSS cannot do the job (e.g. morphing a path's `d` attribute).
- Prefer transform / opacity / stroke-dashoffset / filter animations (cheap to composite). Avoid animating geometry attributes per-frame.
- Every concept is a SHOWPIECE: design a ~1.5s entrance, then a seamless endless loop (or a deliberate restrike cycle). The motion must look intentional at 512px AND still read at 16px.
- `prefers-reduced-motion: reduce` → badge must look COMPLETE with animations off. Default attribute values must equal the final/complete state (never start hidden and rely on animation to reveal).
- The mark must read as an "m". Base it on the letterform path in `reference-paths.txt` (you may restroke, thicken, pixelate, or redraw it, but keep the m legible at 16px).
- Unique prefix: EVERY id/class/clipPath/filter id in the file starts with `p<NN>` (e.g. `p01-border`, `p05-grad`). These files will be embedded together on one page.
- Keep the file < 60KB and under ~50 animated elements.
- Validate: `xmllint --noout <file>` must pass. Run it yourself and fix until clean.

## Palettes
- In-brand concepts (01–04): blues only + sparing accents.
  blue-25 #f8fbff · blue-50 #f1f7fe · blue-100 #e1effd · blue-200 #bddefa · blue-300 #82c3f7 · blue-400 #42a6f0 · blue-500 #1789e0 · blue-950 #0b2746; accents (sparingly): pink #f342ca, purple #5F2AA2. Light plates only.
- Wildcard concepts (05–10): free palette encouraged — dark plates, gradients, glows. Stay coherent, keep the m legible.

Deliver in your final message: a 3-sentence rationale for the concept (composition + motion story).
