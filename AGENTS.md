# Agent Execution Checklist

Before delivering any website generated with this Skill, verify every item below:

1. **Motion & Performance (`references/motion-playbook.md`):**
   - Loops, scroll and pointer effects animate only `transform` and `opacity` (plus `dpr <= 2` `<canvas>` layers). One-shot hover/focus state changes may also use `color`, `background-color`, `border-color`, `box-shadow` (≤ 200ms); never `transition: all`.
   - Exactly one Motion Tier (1, 2, 3A or 3B) is chosen by the decision list in `references/motion-playbook.md` §1, stated in one line before coding, and its budget table (§2) is respected. Parallax only in Tier 3A; scroll-linked parallax is banned.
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
5. **Numeric Gates (`references/quality-gates.md`):**
   - `python scripts/audit.py index.html` exits 0 (gates G1–G20: contrast ≥ 4.5:1, ≤ 2 hue families, ≤ 8 font sizes, ≤ 4 radii, zero emoji, zero console errors, no overflow at 1440/390).
   - Manual checks M1–M8 have zero hits.
   - Never raise a threshold to pass; report the failing gate instead.
6. **Reading map:** read only the files `SKILL.md` lists for the current step, when it lists them.
