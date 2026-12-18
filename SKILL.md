---
name: web-design-artisan
description: Use when the user asks to build, design or redesign a marketing website, landing page, company/startup site, SaaS, developer-tool or AI-product page, or an Arabic / bilingual RTL site. Arabic triggers - موقع، موقع شركة، موقع تعريفي، صفحة هبوط، تصميم موقع، إعادة تصميم موقع، موقع عربي، موقع ثنائي اللغة. English triggers - website, landing page, homepage, hero section, marketing site, redesign this site. Produces a single-file HTML/CSS/JS site from tested templates, with a fixed motion tier and numeric quality gates (contrast, palette, type, motion budget) checked by scripts/audit.py. Do not use for dashboards or app UIs, slide decks, logos or brand identity, or backend work.
---

# Web Design Artisan

Five steps, in order. Each step lists the files to read and when. Do not read a file the step does not call for.

## 1. Brief and archetype

Read now: `references/design-philosophy.md`.

| Situation | Also read | When |
|---|---|---|
| Arabic or bilingual page | `references/arabic-rtl.md` | before writing any markup |
| Any visible copy | `references/copywriting-ar-en.md` | before writing headlines and CTAs |
| No archetype below fits | `references/shared-analysis.md` | only then |

Pick the closest archetype and read only that one fingerprint in `references/site-fingerprints/`. Take principles, never logos, copy or characters.

| Product | Fingerprint | Template (step 2) |
|---|---|---|
| Light SaaS / support / editorial | `chatwoot.com`, `myturnstone.ai` | `light-interactive-mosaic` or `light-editorial` |
| Dark developer tool / open source | `t3.codes`, `raycast.com`, `linear.app`, `resend.com` | `dark-product` |
| Dark AI-agent product (Arabic or bilingual) | `openbot.run`, `myclaw.ai` | `dark-aurora-rtl` |
| Arabic services or commerce company | `salla.com`, `rewaa.com`, `maqsam.com` | `arabic-services-rtl` |

## 2. Template and tokens

Copy the template from `assets/templates/`, then read the matching section of `references/tokens.md` (colors, type ladder, spacing). Read `references/section-library.md` when choosing section order. A template is a starting point: change the hero visual, section order and copy so the result is not a near copy.

## 3. Motion tier

Read `references/motion-playbook.md` §1–3. Walk the decision list in §1, pick exactly one tier (1, 2, 3A or 3B) and write `Motion: Tier N (reason)` as one line before coding. Use only the modules and budgets that tier allows. Parallax exists only in Tier 3A; scroll-linked parallax is banned.

Read only when the tier requires it:
- `references/kinetic-animations.md`: Tier 3A/3B layers 2–4, or layer 3 in Tier 2.
- `references/interactive-grid-ripple.md`: when using the grid ripple canvas (Tier 2 or 3A).

## 4. Build

Read `references/anti-patterns.md` before writing code. Then:
- Text gradient only on one phrase inside `<h1>`; glow only from one focal `<canvas>`.
- `body { overflow-x: clip }`, never `hidden`. Logical CSS properties (`margin-inline`, `padding-inline`).
- Arabic: `<html dir="rtl" lang="ar">`, Latin names in `<bdi dir="ltr">`, one digit system, `←` for forward arrows.
- Never invent metrics, customer logos, ratings or testimonials. Use clearly marked placeholders.

## 5. Verify and deliver

Read `references/quality-gates.md`, then run:

```bash
python scripts/audit.py index.html          # gates G1-G20, exit 1 on any FAIL
python scripts/screenshot.py index.html --out shots --slices   # 1440px and 390px
```

Fix every FAIL; do not raise thresholds. Check manual items M1–M8 against the screenshots. Deliver the page with the tier line and the audit summary (pass/fail counts).
