# Agent Execution Checklist

Before delivering any website generated with this Skill, verify every item below:

1. **Motion & Performance (`references/motion-playbook.md`):**
   - Animations animate only `transform` and `opacity` (plus `dpr <= 2` `<canvas>` layers).
   - `@media (prefers-reduced-motion: reduce)` disables continuous loops and transforms.
   - Pointer-tracking effects (`tilt`, cursor spotlight, mouse parallax) are gated behind `window.matchMedia('(hover: hover) and (pointer: fine)').matches`.
2. **Controlled Craft (`references/anti-patterns.md`):**
   - If using dark aurora/glow, keep it to one focal `<canvas>` light source.
   - If using text gradients, restrict them to a single focal word/phrase in `<h1>`.
   - Keep `overflow-x: clip` on `body` so `position: sticky` never breaks.
3. **Arabic & Bilingual RTL (`references/arabic-rtl.md`):**
   - Set `dir="rtl" lang="ar"` on `<html>`.
   - Isolate embedded English product names in `<bdi dir="ltr">`.
   - Mirror directional arrows (`←` for forward actions in RTL).
4. **Honesty & Originality:**
   - Do not copy reference brand logos, copy, or characters.
   - Do not invent user counts, star ratings, or testimonials.
