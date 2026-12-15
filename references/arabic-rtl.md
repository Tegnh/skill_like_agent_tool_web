# Arabic and RTL guide

For any page that is Arabic, or mixes Arabic and English. Companion to the bidi rules in `anti-patterns.md` (A8).

## 1. Set direction and language
```html
<html lang="ar" dir="rtl">   <!-- Arabic page -->
<html lang="en" dir="ltr">   <!-- English page -->
```
- The Arabic reference sites do this: salla (`lang="ar-SA"`), rewaa, myclaw, and maqsam Arabic (`lang="ar"`), all with `dir="rtl"`.
- For bilingual sites, switch `lang` and `dir` on `<html>` when the language changes, so the whole layout mirrors.
- A Latin block inside an Arabic page (code, an English quote) gets `dir="ltr"` on its container.

## 2. Layout in RTL
- Use CSS logical properties so the layout mirrors automatically:
  - `margin-inline-start/end`, `padding-inline`, `inset-inline-start/end`
  - `border-inline-start/end`, `text-align: start/end`
- Flexbox and Grid follow `dir`, so the first item appears on the right in RTL. Don't reverse them manually.
- Mirror directional icons (arrows, chevrons, back buttons): `[dir="rtl"] .icon-arrow { transform: scaleX(-1); }`. Do not mirror logos, check marks, clocks, or media play buttons.
- Keep Latin product screenshots as they are unless the product itself has an Arabic UI.
- Test mobile at 390px: no horizontal overflow, and long Arabic words or Latin names must wrap.

## 3. Arabic fonts and fallbacks
Use a font that contains Arabic glyphs. A Latin-only font silently falls back to a system font, which can look inconsistent (seen on myclaw, where the Latin heading font fell back to a system font for Arabic on the test machine).

| Font (Google Fonts) | Style | Notes |
|---|---|---|
| IBM Plex Sans Arabic | Clean, modern sans | Good default for business and tech sites; matches IBM Plex Sans for Latin. |
| Noto Kufi Arabic | Geometric Kufi | Used by rewaa (measured). Works well for headings; check readability at small sizes. |
| Noto Naskh Arabic | Traditional Naskh | Good for long reading text. Includes the new riyal sign U+20C1 (checked in the font file, see section 7). |
| Noto Sans Arabic | Neutral sans | Reliable fallback. |
| Readex Pro | Modern sans, slightly wide | Good for headings and UI. |
| Tajawal | Friendly geometric sans | Common on Arabic marketing sites; lighter weights can look thin. |
| Almarai | Rounded sans | Used by maqsam for both Arabic and English (measured). |
| Ping AR + LT | Commercial | Used by salla (measured). Not on Google Fonts. |

Fallback stack example:
```css
font-family: "IBM Plex Sans Arabic", "Noto Sans Arabic", "Noto Kufi Arabic", Tahoma, Arial, sans-serif;
```
- For bilingual sites, prefer one family that covers both scripts (IBM Plex Sans Arabic + IBM Plex Sans, or Almarai), so Arabic and Latin look related.
- Load only the weights you use (usually 400, 500, 600, 700).

## 4. Line-height and letter-spacing
- `letter-spacing: normal` for Arabic. Negative tracking can distort connected letters. Maqsam applies -2.33px to its 64px Arabic h1 (computed); do not copy that.
- Line-height for Arabic headings: about 1.2–1.4 (salla h1 1.2, maqsam h1 1.3, both computed). Avoid line-height smaller than the font size (rewaa h1: 120px size, 80px line-height, computed).
- Line-height for Arabic body: at least 1.7 (rewaa body about 2.2).
- Arabic has ascenders, descenders and optional diacritics; leave room so lines don't collide.
- Don't use `text-transform: uppercase` or letter-spacing tricks on Arabic; they do nothing useful or harm shaping.
- Avoid justified text (`text-align: justify`) unless you handle kashida well; start alignment is safer.

## 5. Digits: Arabic-Indic vs Western
- Western digits (0–9) are common on Saudi business and tech sites: salla and rewaa show Latin digits in their stats (observed visually).
- Arabic-Indic digits (٠١٢٣٤٥٦٧٨٩) appear on some Arabic pages: maqsam Arabic shows ٩٩.١٪ (computed text).
- Pick one system per site and use it everywhere: prices, dates, phone numbers, step numbers.
- Default recommendation for Saudi business and tech sites: Western digits, unless the brand asks otherwise.
- Keep digits inside `<bdi>` when they are next to symbols or Latin text.

## 6. Bidi: mixing Arabic and English
The Unicode bidi algorithm decides the order of neutral characters (`&`, `+`, `/`, brackets, punctuation) from context. Inside Arabic text, a Latin phrase containing such characters can be displayed in the wrong order.

Example from the brief: "Copilot Studio & Microsoft Copilot" inside an Arabic sentence.

```html
<!-- Risky -->
<p>ندعم التكامل مع Copilot Studio & Microsoft Copilot في لوحة واحدة.</p>

<!-- Safe: isolate the Latin phrase -->
<p>ندعم التكامل مع <bdi>Copilot Studio &amp; Microsoft Copilot</bdi> في لوحة واحدة.</p>
```

Rules:
1. Wrap Latin product names, brands, acronyms, URLs, emails, file names and code in `<bdi>`.
2. For a Latin sentence or a long Latin phrase, use `<span dir="ltr">…</span>`.
3. If markup can't change, isolate with CSS: `.latin { unicode-bidi: isolate; }`. Don't use `bidi-override`.
4. Isolate numbers with symbols: phone numbers (`<bdi dir="ltr">+966 11 000 0000</bdi>`), percentages, prices with currency codes.
5. Put punctuation that belongs to the Arabic sentence outside the `<bdi>`.
6. Check mixed strings visually on desktop and mobile, including headings, buttons, tables, and footers.

## 7. The Saudi riyal
- The Saudi Central Bank introduced a new riyal symbol. It was added to Unicode as **U+20C1 SAUDI RIYAL SIGN** (Unicode 17, per the task brief; the Unicode version detail is not independently verified here).
- Font support is uneven. Checked with `fc-query` on font files downloaded from Google Fonts and installed on the build machine:
  - Contains U+20C1: **Noto Naskh Arabic**.
  - Does not contain U+20C1: IBM Plex Sans Arabic, Noto Kufi Arabic, Noto Sans Arabic, Readex Pro, Tajawal, IBM Plex Sans, Inter, JetBrains Mono, Source Serif 4.
  - How it renders on iPhone Safari or other devices: غير مؤكد.
- If the font lacks the glyph, the browser falls back to another font, which may show a missing-glyph box on some systems.
- Safe options:
  1. Use "ر.س" (Arabic) or "SAR" (English), which every font supports.
  2. Use U+20C1 with a font stack that includes a font known to contain it, for example `"Noto Naskh Arabic"`, and check the rendering in a screenshot.
  3. Use an inline SVG of the symbol supplied by the brand (only if the user provides an approved asset).
- Format: put the symbol or abbreviation next to the number, and isolate the whole price: `<bdi>1,500 ر.س</bdi>`. Keep the same order across the site.
- Don't mix "ر.س", "SAR" and the symbol on the same page.
- **Bilingual sites:** the currency follows the active language. Found in self-testing: an English view kept "ر.س", and because the bdi took RTL direction from the Arabic letters, it showed as "ر.س 99" with the abbreviation before the number. Fix: give each language its own text.

```html
<bdi><span data-lang="ar">99 ر.س</span><span data-lang="en">SAR 99</span></bdi>
```

## 7a. Bilingual header on mobile
- The language toggle must stay on one line: flex-shrink: 0 on the toggle and white-space: nowrap on its buttons.
- At 390px, a brand, a toggle, and a CTA can squeeze the toggle (in self-testing "English" was cut to "Eng") or wrap the CTA onto two lines. Hide the header CTA on mobile if the hero already has one.

## 8. Arabic copy notes
- Write natural Arabic, not word-for-word translations.
- Saudi audiences accept light, polite colloquial phrasing in some brands (rewaa uses colloquial phrases, observed visually), but formal Modern Standard Arabic is safer for professional services.
- Button labels are short verb phrases: "اطلب استشارة", "ابدأ مجانًا", "تواصل معنا".
- Avoid hype such as "ثورة في عالم…" or "مدعوم بالذكاء الاصطناعي".

## 9. RTL checklist
- [ ] `<html lang="ar" dir="rtl">`
- [ ] Logical properties used for spacing, borders and alignment
- [ ] Arabic-capable font with fallbacks
- [ ] `letter-spacing: normal`; heading line-height 1.2–1.4; body ≥ 1.7
- [ ] One digit system throughout
- [ ] Latin names and phrases isolated with `<bdi>` or `dir="ltr"`
- [ ] Directional icons mirrored, logos not mirrored
- [ ] Riyal formatted consistently, with a fallback if the symbol may not render
- [ ] Bilingual: currency, title, and toggle correct in both languages; mobile header not cramped
- [ ] Mobile 390px: no horizontal overflow
