# Design philosophy: what "professional" means here

A professional company or product website looks like a team made deliberate choices: what to show first, what to leave out, and how each part relates to the next. Typical AI-generated pages look like a pile of components: cards everywhere, badges, gradients, emoji, and generic claims.

This file summarizes the principles. The full bans list with reasons and alternatives is in [`anti-patterns.md`](anti-patterns.md). The evidence is in [`shared-analysis.md`](shared-analysis.md) and [`site-fingerprints/`](site-fingerprints/).

## Principles

1. **Neutral base, one accent.**
   White or near-black backgrounds, near-black or near-white text, one gray for secondary text, and one accent used mainly for the primary action. Measured examples: t3 (#000 background, #f5f5f5 text, #a3a3a3 muted, blue #346bf1 button), chatwoot (#ffffff, #1c2024, #60646c, blue #1875ee).

2. **Hierarchy from a short type ladder.**
   Four or five sizes with clear jumps, plus weight and color contrast. The hero doesn't need to be huge: linear's hero is 44px. Arabic headings need more line-height (about 1.2–1.4) and normal letter-spacing.

3. **Show the real thing.**
   Product interfaces, real screenshots, sample deliverables, or real photos of the customer's world. Decoration is not a substitute for showing what the customer gets.

4. **Structure from spacing, alignment and hairlines.**
   Sections separated by whitespace and 1px rules. Cards only for items that are truly parallel and self-contained, such as pricing plans.

5. **One system for controls.**
   One button shape, one primary style, one quieter secondary style, consistent radii and hover states.

6. **Specific copy.**
   Say what it is, for whom, and what changes. No hype phrases. No invented proof.

7. **Budgeted motion.**
   Motion is chosen as one tier with hard limits (`motion-playbook.md` §1–2). Tier 1 is entrance transitions only. Higher tiers add pointer effects or one focal canvas, never an animated background behind body text. Respect `prefers-reduced-motion`.

8. **Arabic done properly.**
   `dir="rtl"`, Arabic-capable fonts, logical CSS properties, isolated Latin runs, consistent digits and riyal formatting. See [`arabic-rtl.md`](arabic-rtl.md).

## What "banned" means
- **Ban:** never do it.
- **Avoid:** only with a reason tied to the brand, never as a default.

Summary of the bans (details and alternatives in `anti-patterns.md`):
- Emoji as icons.
- Identical rounded cards with soft shadows for everything.
- Colored pills and badges everywhere.
- Huge colored stat numbers without real meaning.
- Heavy filter panels in boxes.
- Purple-to-blue gradient fills, glow on cards and buttons, glassmorphism, animated backgrounds behind text. Allowed exception: one focal `<canvas>` light source in the hero (Tier 3B) and one gradient phrase inside `<h1>`; see `anti-patterns.md`.
- Big dense text without hierarchy.
- Bidi errors when mixing Arabic and English.
- Empty marketing phrases.
- Plus observed habits: gradient text on more than one phrase or outside `<h1>`, multi-colored headline words, negative letter-spacing on Arabic, overlays covering content, placeholder content, inconsistent radii.

## Professional checklist
- [ ] Can a visitor tell in 5 seconds what this is and who it is for?
- [ ] Is there one clear primary action in the hero?
- [ ] Is the main visual real (product, deliverable, photo) rather than decoration?
- [ ] Are sections visually different from each other but consistent in spacing?
- [ ] Is there at most one accent color?
- [ ] Does the page pass the bans list?
- [ ] Does it work at 390px wide?
- [ ] For Arabic: is RTL correct and is mixed text isolated?
