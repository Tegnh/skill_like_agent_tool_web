# Design fingerprint: rewaa.com

Role in the set: extra site, Arabic RTL. Marketing site of a Saudi retail point-of-sale and business management company. WordPress / Elementor.

Conventions: untagged values come from computed styles or loaded stylesheets; "observed visually" = judged from screenshots; "غير مؤكد" = unverified.

## Colors
| Role | Value | Source |
|---|---|---|
| Page background | `#ffffff` | computed |
| Body text | `#333333` | computed |
| Headings | `#474f57` | computed |
| Secondary text | `#6a7b87`, `#919191` | computed |
| Primary buttons | teal `#00a4a6`, `#17a9a7` | computed |
| Outline button | border `#0aa6a8`, label `#00a4a6` | computed |
| Search input | bg `#fbfbfb`, border `#a6b7c3` | computed |
| Hero text | `#ffffff` over a photo | computed |
| Stats band | light gray `#f7f7f7` at 50% | computed |

## Typography
- Family: Noto Kufi Arabic (platform-font check for body, headings, nav). Weights 100–700 loaded.
- Hero eyebrow: 48px, weight 300. h1: 120px, weight 300, line-height 80px (the headline wraps; the line-height is smaller than the font size, observed visually as tight but readable). Mobile h1: 70px.
- Section h2: 55px, weight 300, line-height 80px. Mobile h2: 28px.
- h3: 36px, weight 300.
- Body: 16px, weight 300, line-height 35px (about 2.2). Body default line-height 40px.
- Letter-spacing: normal.

## Grid and spacing
- Container: 1400px reading.
- Large vertical gaps between sections (observed visually); exact padding غير مؤكد.
- Page height: 6224px desktop, 9956px mobile. No horizontal overflow on mobile.

## Buttons, inputs, links, hover
- Buttons: radius 8px, height 42–48px, label 16px weight 400, teal fill with white text.
- Secondary: white button with teal text, or outline teal.
- Login link: underlined with a bottom border.
- Search input for business types: pill radius 50px, height 65px.
- Hover: a generic Elementor rule turns buttons pink (`rgb(204, 51, 102)`) on hover/focus, which looks like a theme default; whether the visible teal buttons actually turn pink: غير مؤكد.

## Borders, shadows, radius
- Shadows: only 3 elements. Gradients: 0.
- Radius: 40px on large panels (18 elements), 8px on buttons, 15–20px on cards.
- Flat, photo-led design.

## Imagery and previews
- Hero: large rounded photo panel of a merchant in a shop, with a video (observed visually).
- Hardware product photos (POS terminal, printer).
- Sector photos in tall rounded cards with labels.
- Client logos in grayscale.
- Testimonial cards with quotes and merchant names.
- 110 img, 2 videos.

## Section order
1. Header inside the hero panel
2. Hero photo with headline, approved-by badge, two buttons
3. Client logos with a "more than 23,000 customers" heading
4. Why merchants choose it: photo cards
5. Stats (growth in numbers)
6. Hardware / products
7. Sectors with a search field
8. Testimonials
9. Call to action (free trial)
10. Blog
11. Trial banner
12. Black footer

## Motion
- fadeInUp on 33 elements, fadeIn on 4, fadeInDown on 1.
- Intensity: low to medium; simple entrance fades.

## Copy tone
- Saudi colloquial phrasing in places, friendly and direct.
- Headlines are short.
- Stats are large thin numerals with short labels.
- Buttons: "try it now", "contact us", "explore more".

## Why it reads as a professional company
1. Real photography of the target customers (merchants) instead of stock illustrations.
2. Consistent teal accent and button style.
3. Light Arabic headings (weight 300) at large sizes look calm and premium.
4. Clear proof: customer count, logos, testimonials from named merchants.
5. Simple pricing page with three columns and prices shown with the riyal symbol (observed visually).

## What to borrow, and what not to borrow
Borrow:
- Photography that shows the customer's real environment for service and retail businesses.
- Light-weight large Arabic headings.
- Generous line-height for Arabic body text.
- Sector navigation with search for businesses serving many industries.

Do not borrow:
- Line-height smaller than the font size on very large headings (risk of clipping marks).
- Very light gray secondary text (`#919191`) on white for important copy.
- Stretched letterforms in some body text (observed visually, likely a text effect): treat as a defect, not a style.

## Access log
- Loaded: desktop 1440x900 (HTTP 200), mobile 390x844 (HTTP 200), inner page https://rewaa.com/pricing/ (three plans, prices with riyal symbol; observed visually). `lang="ar" dir="rtl"`.
- CSS read: yes. 51 readable stylesheets, computed styles, hover rules, keyframes.
- Unverified: section padding; actual hover color of teal buttons; displayed stat values (DOM read "0" during the count-up animation).
