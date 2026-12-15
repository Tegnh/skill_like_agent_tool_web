# NOTES: سند / Sanad (bilingual Arabic/English Saudi startup, fictional)

Direction: light product style, Arabic-first, with a language toggle. Written from scratch rather than copied from a template.
Screenshots: Arabic `startup-bilingual-desktop.jpg`, `startup-bilingual-mobile.jpg`; English `startup-bilingual-en-desktop.jpg`, `startup-bilingual-en-mobile.jpg`.

## How SKILL.md was followed
1. Business: invoices and payment reminders for small stores in Saudi Arabia. Audience: small store owners. Language: both. Goal: join early access.
2. Direction: light, one blue accent, IBM Plex Sans Arabic + IBM Plex Sans.
3. Structure: header with toggle → hero with invoice table → problem list → two feature rows (invoice list, reminder messages) → integrations → steps → planned pricing → CTA → footer.
4. Copy written in Arabic and English separately, not word for word. Early-access status is stated honestly; prices are labeled as planned.
5. Both languages are in the DOM; `data-lang` spans are shown by `html[lang]`. JS switches `lang` and `dir` together, supports `?lang=en|ar`, and remembers the choice in localStorage.
6. Screenshots of both languages on desktop and mobile, plus a bidi probe.
7. Delivered with these notes.

## Before (first draft)
- **English view showed Arabic currency.** Prices and table amounts used "ر.س" in both languages. In English it rendered as "ر.س 99", with the abbreviation before the number, because the `bdi` took RTL direction from the Arabic letters.
- **Mobile header cramped at 390px.** The header CTA wrapped onto two lines ("سجّل / اهتمامك", "Join early / access"), and in English the toggle squeezed "English" to "Eng".
- **Status column hidden on mobile in the feature table.** A global mobile rule `td:nth-child(2) { display: none }` was meant for the hero table's source column, but it also removed the status column from the invoice-list feature table.

## After (changes)
- Currency now switches with the language: `<bdi><span data-lang="ar">99 ر.س</span><span data-lang="en">SAR 99</span></bdi>`. Checked in both languages on desktop and mobile.
- Hid the header CTA on mobile (the hero has the same action), and set the toggle to `flex-shrink: 0` with `white-space: nowrap`. The toggle now shows both labels fully.
- Scoped the column-hiding rule to `.invoices`. The feature table now keeps status; added `td bdi { white-space: nowrap }` so "INV-1042" does not break.

## Bidi test: "Copilot Studio & Microsoft Copilot"
- Markup: `<bdi>Copilot Studio &amp; Microsoft Copilot</bdi>` inside the Arabic integrations grid.
- Bidi probe (per-character positions): visual order equals logical order, "Copilot Studio & Microsoft Copilot". The "&" stays between the two names.
- Looked at full-size crops: desktop shows it on one line, correctly ordered; mobile wraps it as "Copilot Studio &" / "Microsoft Copilot", still in the right order.
- Other mixed strings checked with the probe: "INV-1040", "INV-1042" inside Arabic reminder text, and prices "1,250 ر.س". All in the expected order.

## Toggle test
- Start: `ar` / `rtl`. Click English: `en` / `ltr`, English heading and title. Reload: stays `en`. Click العربية: back to `ar` / `rtl`.

## Honest evaluation and remaining weaknesses
- Both languages look complete and consistent; RTL mirroring is correct.
- Integrations grid is a ruled grid, which is fine, but it lists planned integrations; the label says "planned", which is honest.
- The problem section and feature rows are text-heavy on mobile; acceptable but long.
- Early-access page has no real signup form (links point to the CTA section). Fine for a demo.
- Toggle buttons are about 32px high on desktop; a bit small for touch, though usable.
- Only tested in headless Chromium on Linux. Safari/iPhone: غير مؤكد.
