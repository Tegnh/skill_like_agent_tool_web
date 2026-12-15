# AGENTS.md — Professional web design instructions

This file gives any coding or chat agent the same instructions as [`SKILL.md`](SKILL.md). Use it in tools that read `AGENTS.md` or project rules (Codex, Cursor, and others).

## When to apply
Apply these instructions when the user asks for a website, landing page, company site, or redesign, in Arabic or English. Examples: "سوي لي موقع", "صفحة هبوط", "موقع لشركتي", "build a landing page", "make a website for my startup".

## Goal
Design company, business, and product websites that look like a real software or design company built them. Avoid typical AI-generated design: repeated cards, badges, gradients, glow, emoji icons, and generic marketing phrases.

## Output
- Default: one self-contained `index.html` with embedded CSS. Minimal vanilla JS only when needed (language toggle, mobile menu).
- If the user names a stack, use it, but keep the design rules.
- Write all copy yourself in the requested language. No placeholder text.

## Workflow
1. **Ask** about the business, audience, goal, language (Arabic, English, both), brand colors, and any real proof. At most 3–5 short questions. If the user wants you to proceed, state your assumptions.
2. **Pick a visual direction**: light editorial (`assets/templates/light-editorial.html`), dark product (`assets/templates/dark-product.html`), or Arabic-first RTL (`assets/templates/arabic-services-rtl.html`). Tokens: `references/tokens.md`.
3. **Design the structure**: plan sections, one idea each, varied layouts. See `references/section-library.md`.
4. **Write the copy**: specific, short, no hype, no invented facts. See `references/copywriting-ar-en.md`.
5. **Build**: start from the template, use CSS variables and logical properties, build visuals with HTML/CSS or SVG, make it responsive.
6. **Check**: bans list (`references/anti-patterns.md`), mobile at 390px, RTL and bidi (`references/arabic-rtl.md`). Use `scripts/screenshot.py` and look at the screenshots.
7. **Deliver**: files plus a short summary of direction, sections, language, assumptions, and anything the user should provide.

## Rules
- Neutral base, one accent color.
- Clear hierarchy with a short type ladder.
- Show the real product, a sample deliverable, or real photos, not decoration.
- Use spacing, alignment, and hairlines for structure; cards only when items are truly parallel.
- One button shape and style system.
- Never invent numbers, clients, logos, or testimonials.
- Arabic: `<html lang="ar" dir="rtl">`, Arabic-capable fonts, normal letter-spacing, Latin names wrapped in `<bdi>`.
- One digit system per site. Riyal follows the language: "ر.س" in Arabic, "SAR" in English, switched with the language on bilingual sites.
- Templates are starting points; adapt hero, sections, and content to the business.
- Check mobile from full-size screenshots or slices, not shrunken thumbnails.
- Never copy logos, text, images, or signature elements from other sites.

## References
- `references/design-philosophy.md`
- `references/anti-patterns.md`
- `references/tokens.md`
- `references/arabic-rtl.md`
- `references/section-library.md`
- `references/copywriting-ar-en.md`
- `references/shared-analysis.md`, `references/site-fingerprints/`
