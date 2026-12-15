---
name: pro-web-design
description: >
  Design and build company, business, and product websites (landing pages and marketing sites)
  that look like a real software or design company built them, not like typical AI-generated pages.
  Use when the user asks for a website, landing page, company site, or redesign, in Arabic or English,
  for example: "سوي لي موقع", "صفحة هبوط", "موقع لشركتي", "صمم لي موقع", "موقع لمشروعي", "landing page",
  "build a landing page", "make a website for my startup", "design a company website", "redesign my site".
  Covers visual direction, page structure, copywriting, Arabic RTL and bidi, mobile, and a bans list
  of AI-looking design patterns. Focuses on design only.
---

# Professional web design for company and product sites

Goal: a landing page or marketing site that looks deliberate, calm, and specific, like a real company made it. Not a template full of cards, badges, gradients, and emoji.

Read these when needed:
- Principles and what "professional" means: [`references/design-philosophy.md`](references/design-philosophy.md)
- The bans list (the core rules): [`references/anti-patterns.md`](references/anti-patterns.md)
- Colors, type scales, spacing per direction: [`references/tokens.md`](references/tokens.md)
- Arabic and RTL, fonts, digits, bidi, riyal: [`references/arabic-rtl.md`](references/arabic-rtl.md)
- How to build each section: [`references/section-library.md`](references/section-library.md)
- Copywriting in Arabic and English: [`references/copywriting-ar-en.md`](references/copywriting-ar-en.md)
- Measured values from real sites: [`references/shared-analysis.md`](references/shared-analysis.md) and [`references/site-fingerprints/`](references/site-fingerprints/)
- Starting templates: [`assets/templates/`](assets/templates/)

## Output
- Default: one self-contained `index.html` with embedded CSS (and minimal vanilla JS only if needed, for example a language toggle or mobile menu).
- If the user names a stack (Next.js, etc.), follow it, but keep the same design rules.
- Write all copy yourself, in the language the user asks for. Never leave placeholder text.

## Workflow

### 1. Ask about the business, audience, and language
If the request is missing key facts, ask at most 3–5 short questions, in the user's language:
- What does the business or product do, and what should the visitor do (contact, sign up, buy)?
- Who is the audience (companies, consumers, developers, a country or city)?
- Language: Arabic, English, or both?
- Any brand colors, logo, or existing site?
- Any real proof (clients, numbers, testimonials) the user can provide?

If the user says "just do it" or gives enough detail, proceed with sensible assumptions and state them briefly.
Never invent facts, numbers, client names, logos, or testimonials.

### 2. Pick a visual direction
Choose one direction and say why in one sentence. Starting points:
| Direction | Use for | Template |
|---|---|---|
| Light editorial / minimal | consulting, agencies, professional services, premium brands | `assets/templates/light-editorial.html` |
| Dark product / developer tool | SaaS, dev tools, APIs, technical AI products | `assets/templates/dark-product.html` |
| Arabic-first RTL business | Arabic service companies, local businesses, Saudi startups speaking to Arabic customers | `assets/templates/arabic-services-rtl.html` |

Adapt colors to the brand if provided. Keep tokens consistent: see [`references/tokens.md`](references/tokens.md).

### 3. Design the structure
Plan the sections before writing code. Typical orders are in [`references/section-library.md`](references/section-library.md).
- SaaS: header → hero with product UI → proof (only if real) → feature rows → integrations → pricing → FAQ → closing CTA → footer.
- Services: header → hero with facts panel → services list → sectors → process → packages → FAQ → contact CTA → footer.
Give each section one idea. Vary layouts between sections.

### 4. Write the actual copy
- Write in the requested language, natural and specific.
- Headline: what it is, for whom, or the outcome. 4–10 words.
- No hype phrases ("ثورة في عالم…", "مدعوم بالذكاء الاصطناعي", "revolutionize", "seamless").
- Buttons name the action.
- Examples: [`references/copywriting-ar-en.md`](references/copywriting-ar-en.md).

### 5. Build
- Start from the closest template for tokens and base styles, then make it fit this business: change the hero visual, section order, and content so the result is not a near-identical copy of the template.
- Use CSS custom properties for colors, fonts, spacing, and radii.
- Use logical properties (`margin-inline`, `padding-inline`, `inset-inline`) so RTL works.
- Build product visuals with HTML/CSS (a dashboard, a form, a report excerpt) or inline SVG. Don't use emoji or stock decoration.
- Keep CSS organized: tokens, base, layout, components, sections, responsive.
- Responsive: mobile layout at ≤ 860px, 20px inline padding, stacked columns.
- Set link and button colors explicitly; don't rely on browser defaults.

Arabic or bilingual pages:
- `<html lang="ar" dir="rtl">` for Arabic. For bilingual sites, switch `lang` and `dir` together.
- Arabic-capable font with fallbacks; `letter-spacing: normal`.
- Wrap Latin product names and phrases in `<bdi>`. Example: `<bdi>Copilot Studio &amp; Microsoft Copilot</bdi>`.
- One digit system everywhere: prices, dates, step numbers ("الخطوة 1"), durations, and the footer year.
- Riyal format follows the page language: "1,500 ر.س" on Arabic pages, "SAR 1,500" on English pages. On bilingual sites, switch the currency text with the language; don't leave "ر.س" inside English text. Use the new symbol (U+20C1) only if it is verified to render.
- Bilingual sites: keep both languages complete, including currency, title, and meta description. Give the header language toggle flex-shrink: 0 and white-space: nowrap, and on mobile hide or shorten the header CTA so the toggle label is not cut off or wrapped.
- Scope mobile table rules to the table they belong to (use a class). A global rule that hides the second column can hide a useful column, such as status, in another table.
- Details: [`references/arabic-rtl.md`](references/arabic-rtl.md).

### 6. Check: bans list, mobile, RTL
Take screenshots if you can:
```bash
python scripts/screenshot.py path/to/index.html --out shots --slices
```
Look at the desktop and mobile screenshots yourself and fix what you see. Judge mobile from full-size crops or slices, not from a shrunken full-page image: in a thumbnail, stacked mobile layouts and alignment can look different from the real page, and real problems (wrapped buttons, cut-off labels) can be missed.

Check against [`references/anti-patterns.md`](references/anti-patterns.md):
- [ ] No emoji used as icons.
- [ ] No repeated identical cards with soft shadows as the default layout.
- [ ] At most one pill or badge, with a purpose.
- [ ] No decorative or unsourced big numbers.
- [ ] No boxed filter panels.
- [ ] No purple-blue gradients, glow, glass cards, or animated backgrounds.
- [ ] Clear hierarchy between headline, section headings, body, and labels.
- [ ] No empty marketing phrases.
- [ ] No placeholder text, fake logos, or fake quotes.
- [ ] Consistent buttons, radii, and spacing.
- [ ] Body text contrast is sufficient.

Mobile (390px):
- [ ] No horizontal overflow.
- [ ] Navigation works (links hidden behind a menu or reduced to the primary action).
- [ ] Text sizes readable; buttons easy to tap (about 44px high).
- [ ] No overlay covering the hero.

RTL and bilingual:
- [ ] `dir` and `lang` correct.
- [ ] Layout mirrored correctly; directional arrows mirrored, logos not.
- [ ] Mixed Arabic/English renders in the right order, including "&" and brackets.
- [ ] Digits and riyal consistent, including the currency language on bilingual sites.
- [ ] Bilingual: toggle works, both languages complete, mobile header not cramped.

### 7. Deliver
- Provide the file(s) and a short summary: direction chosen, sections, language, and assumptions.
- Mention anything the user should supply (real logo, photos, client proof, contact details).
- Mention any check you could not run (for example screenshots or a specific browser) instead of claiming it passed.

## Design rules in short
1. Neutral base, one accent.
2. Short type ladder; hierarchy from size, weight, and color.
3. Show the real product, deliverable, or customer world.
4. Structure with spacing, alignment, and hairlines; cards only when justified.
5. One button system.
6. Specific copy, no invented facts.
7. Quiet motion.
8. Arabic done properly: RTL, fonts, bidi, digits, riyal.
## Interactive Background Motion (Optional)
- When building modern interactive landing pages, dashboards, or technical showcases that benefit from tactile cursor feedback, read `references/interactive-grid-ripple.md` and embed the zero-dependency `<canvas>` grid ripple engine.
## Interactive Kinetic Animations (Optional)
- When building modern interactive landing pages, product showcases, or dashboards that call for tactile motion, scroll choreography, or hero laser effects, read `references/kinetic-animations.md` and embed the zero-dependency 4-layer kinetic system (Interactive Grid Ripple `<canvas>`, Cosmic Purple Laser Aurora, Physics-Interpolated Sticky Scroll-Stacking Cards, and Harmonic Stepped Wave Footer).
