# NOTES: مكتب سِجل (Arabic RTL accounting office, fictional)

Direction: Arabic-first RTL business (from `assets/templates/arabic-services-rtl.html`).
Screenshots: `accounting-arabic-rtl-desktop.jpg` (1440), `accounting-arabic-rtl-mobile.jpg` (390, scale 2).

## How SKILL.md was followed
1. Business: a small accounting office in Riyadh serving small companies (bookkeeping, VAT returns, payroll, reports). Audience: owners of small businesses. Language: Arabic. Goal: request a consultation.
2. Direction: Arabic-first RTL business, green accent.
3. Structure: header → hero with a sample deliverable → services → sectors → process → monthly packages → FAQ → contact CTA → footer.
4. Copy written in Arabic, formal but simple. Prices are labeled as estimates. No invented clients, numbers, or testimonials.
5. Built from the Arabic template.
6. Screenshots taken and reviewed at full size on desktop and mobile.
7. Delivered with these notes.

## Before (first draft)
- **Too close to the template.** The first draft was the Arabic template with the office renamed. The hero card was the same generic list of facts.
- **Mixed digit systems.** Step labels ("الخطوة ١" … "الخطوة ٤") and the CTA ("٣٠ دقيقة") used Arabic-Indic digits, while prices and the footer year used Western digits.
- **Sparse sectors section.** "قطاعات نخدمها" was a thin inline row of sector names with no information.
- **CTA was bare.** Only a heading and a button.

## After (changes)
- Replaced the hero card with a "نموذج التقرير الشهري" sample report, labeled "مثال توضيحي", showing revenue, expenses, VAT due, and notes. This shows the deliverable instead of decoration.
- Switched step numbers and the CTA to Western digits, so the page uses one digit system.
- Turned the sectors into ruled rows, each with one line explaining what that sector needs.
- Added a CTA note: what to send and what happens next.

## Checked
- Bans list: no emoji icons, no repeated shadowed cards, no badges, no big decorative numbers, no gradients or glow, no hype phrases, no fake proof.
- Mobile 390: no horizontal overflow; stacked layout; table hides the "مناسبة لـ" column on purpose; buttons about 48px high.
- RTL: `lang="ar" dir="rtl"`; prices in `<bdi>`. Bidi probe: logical "1,500 ر.س" renders with the number on the right and "ر.س" on the left, which reads correctly in RTL. Footer "© 2026 مكتب سِجل للأعمال" also reads correctly.

## Honest evaluation and remaining weaknesses
- Solid, calm, and specific. It looks like a professional services firm, not an AI template.
- Still visually close to the Arabic template (same colors, header, and section rhythm). Acceptable for a services firm, but not a distinct brand.
- No real contact details, license number, or address, because the company is fictional. A real client site would need them.
- No photos of the team or office; the page relies on text and the sample report.
- Only tested in headless Chromium on Linux. Safari/iPhone rendering: غير مؤكد.
