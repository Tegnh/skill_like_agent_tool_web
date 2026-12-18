# Changelog

All notable changes to the Skill. Newest first.
## [Unreleased]
### Fixed (skill consistency and measurability)
- README, SKILL.md and AGENTS.md now agree: skill name `web-design-artisan`, 5 steps, 5 templates, 11 fingerprints (`raycast.com` was missing from SKILL.md), install paths. `scripts/check_consistency.py` fails when they drift again.
- `SKILL.md` description rewritten as "Use when..." with Arabic and English trigger keywords and explicit non-uses.
- Each step in `SKILL.md` now names the files to read and when; `kinetic-animations.md`, `interactive-grid-ripple.md`, `tokens.md`, `section-library.md` and `shared-analysis.md` were previously orphaned.
- Subjective criteria ("high-craft", "optical depth", "AI-slop") replaced by `references/quality-gates.md`: 20 automated gates (`scripts/audit.py`) and 8 manual checks, with definitions.
- Motion tiers made deterministic in `references/motion-playbook.md`: a decision list, per-tier budget tables, parallax defined (Tier 3A only; scroll-linked banned), kinetic layers mapped to tiers. The playbook's unclosed code fence and the non-animating `display: none` tab swap were fixed.
- `design-philosophy.md`, `section-library.md`, `tokens.md` reconciled with the controlled-craft rules in `anti-patterns.md`.
- Templates fixed after the audit: nav-button contrast (1.41:1) in `light-editorial`, `--dim` contrast in `dark-product`, font-size ladders, touch targets, `overflow-x: clip`, fine-pointer gating in `light-interactive-mosaic`.
### Added
- `scripts/audit.py`, `scripts/check_consistency.py`, `evals/` (trigger prompts, A/B protocol), `docs/evidence.md`.
### Added (earlier, unreleased)
- Added 4-layer interactive kinetic animation suite (`references/kinetic-animations.md`): interactive grid ripple canvas, cosmic purple laser aurora with halftone dot matrix, physics-interpolated sticky scroll-stacking cards, and harmonic stepped wave footer.
## InSitu redesign showcase (2026-12-15)

- Added `examples/insitu-redesign/`: a static redesign showcase of the public InSitu site, published on GitHub Pages at <https://tegnh.github.io/skill_like_agent_tool_web/>.
- Internal links use relative paths (`notes.html`, `./`, and relative asset URLs) so the pages work on GitHub Pages without clean URLs.

## Phase 4 — self-test fixes (2026-12-15)

Changes made after building the three demo sites in `examples/` and reviewing their screenshots.

### SKILL.md
- Step 5 (Build): templates are starting points for tokens and base styles. The agent must adapt the hero visual, section order, and content so the result is not a near-identical copy of the template. Reason: the first drafts of the accounting and SaaS demos were the templates with little change.
- Step 5 (Arabic): "one digit system" now lists where digits appear: prices, dates, step numbers, durations, and the footer year. Reason: the accounting draft mixed Arabic-Indic digits in steps and the CTA with Western digits in prices and the year.
- Step 5 (Arabic): riyal format follows the page language ("ر.س" in Arabic, "SAR" in English) and switches with the language on bilingual sites. Reason: the English view of the bilingual demo showed "ر.س 99".
- Step 5 (Arabic): new bilingual rules: keep both languages complete (currency, title, meta description); keep the language toggle from shrinking or wrapping; hide or shorten the header CTA on mobile. Reason: at 390px the bilingual header CTA wrapped and "English" was cut to "Eng".
- Step 5 (Arabic): scope mobile table rules to their table with a class. Reason: a global rule hiding the second column removed the status column from another table.
- Step 6 (Check): judge mobile from full-size crops or slices, not shrunken full-page images. Reason: a shrunken mobile screenshot looked like a desktop layout, and scaled slices made right-aligned Arabic headings look centered.
- Step 6 checklist: added checks for currency language on bilingual sites, and for the toggle, complete languages, and the mobile header.

### AGENTS.md
- Added the same three rules in short form: one digit system and language-based riyal; templates are starting points; check mobile from full-size screenshots.

### references/arabic-rtl.md
- Section 7: bilingual currency rule with the markup fix using `data-lang` spans.
- New section 7a: bilingual header on mobile.
- RTL checklist: added a bilingual check.

## Phase 3 — initial Skill (2026-12-15)
- Added SKILL.md, AGENTS.md, README.md, LICENSE, references (design-philosophy, tokens, arabic-rtl, section-library, copywriting-ar-en), three templates, and scripts/screenshot.py.

## Phase 2 — bans list (2026-12-15)
- Added references/anti-patterns.md.

## Phase 1 — research (2026-12-15)
- Added site fingerprints and shared analysis.
