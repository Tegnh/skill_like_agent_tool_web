# Design fingerprint: salla.com (redirected from salla.sa)

Role in the set: extra site, Arabic RTL. Marketing site of a Saudi e-commerce platform, aimed at merchants.

Conventions: untagged values come from computed styles or loaded stylesheets; "observed visually" = judged from screenshots; "غير مؤكد" = unverified.

## Colors
| Role | Value | Source |
|---|---|---|
| Page background | `#ffffff` | computed |
| Headings and main text | brand dark teal `#004956`, also `#004d5a` | computed |
| Hero / nav background | mint `#cff7ee` | computed (nav), observed visually (hero) |
| Primary button | bg `#004956`, label mint `#cff7ee` / `#c1fdf6` | computed (label color read from inner text element) |
| Secondary button | transparent with 1px outline `#004d5a` drawn by an `::after` pseudo-element | computed |
| Language switch | border `#004d5a` at 20% | computed |

The palette is essentially one brand color (dark teal) plus its light tint (mint) on white.

## Typography
- Family: "Ping AR + LT" (platform-font check for h1, h2, h3, p and buttons). Weights loaded include Regular, Medium, Light, Bold, Heavy.
- h1: 60px, weight 700, line-height 72px (1.2).
- Section h2: 48px, weight 700, line-height 72px (1.5) or 57.6px. Smaller h2: 36px / 700.
- Hero paragraph: 22px, weight 300, line-height 30.8px (1.4).
- Letter-spacing: normal on all Arabic text.
- Button labels: 16–18px, weight 700.

## Grid and spacing
- Container: 1400px (16 occurrences), also 1320px.
- Section spacing: generous white space between feature rows (observed visually); exact padding غير مؤكد (Framer layout, sections report 0 padding).
- Page height: 11969px desktop, 16501px mobile. No horizontal overflow on mobile.

## Buttons, inputs, links, hover
- Primary: dark teal fill, radius 8px, height 42–48px.
- Secondary: outlined, radius 8–12px.
- Nav: mint background, links in dark text; the computed color on some `<a>` elements is the browser default `#0000ee` because the visible color sits on inner text elements.
- Hover: no hover rules were captured for Salla buttons (14 hover rules, none matched buttons): غير مؤكد.

## Borders, shadows, radius
- Very few borders (2 elements) and shadows (4 elements); gradients: 1 element.
- Radius: large rounded shapes on images and panels (40px on 19 elements, 60px on 13), buttons 8px.
- Flat design: separation by background color blocks (mint hero, white sections) rather than borders.

## Imagery and previews
- Product UI mockups of the merchant dashboard and store builder, composed with floating cards (observed visually).
- Merchant logos in a carousel; payment and shipping partner logos.
- Merchant store photos.
- A cookie banner overlaps the bottom of the hero (observed visually).
- 229 img elements, 1 video.

## Section order
1. Nav (mint)
2. Hero: headline, paragraph, primary + secondary buttons, dashboard mockup, merchant logos strip
3. Scale statement with two big numbers (stores, sales)
4. Success partners (logos)
5. Alternating feature rows: store design, payments, shipping, marketing tools, each with a small mint label, heading, checklist and mockup
6. Sectors
7. More feature rows, news / stories
8. Closing call to action ("be the next success story")
9. Footer

## Motion
- No CSS keyframes beyond the Framer editor spinner; motion is likely driven by Framer scripts (scroll/entrance): غير مؤكد.
- Intensity: appears low to medium (observed visually).

## Copy tone
- Short, friendly headline.
- Claims backed by large numbers (store count, sales volume).
- Feature rows use short checklist lines, each starting with a small icon.
- Buttons: action verbs ("create your store for free", "try the platform").
- Repeated CTA button under most feature rows.

## Why it reads as a professional company
1. One brand color family used consistently (teal + mint).
2. Real product mockups for every feature.
3. Arabic type set with normal letter-spacing and comfortable line-height (1.2–1.5).
4. Clear alternating rhythm of text and visual in feature rows.
5. Local proof: merchant logos, payment and shipping partners known in Saudi Arabia.

## What to borrow, and what not to borrow
Borrow:
- A single brand hue plus a light tint for section backgrounds.
- Alternating feature rows with checklist lines.
- Local, recognizable partner logos as proof.
- Arabic-capable font with bold headings and light body.

Do not borrow:
- Big-number stats as decoration when numbers are not the point.
- Repeating the same CTA button after every feature row.
- Letting a cookie banner cover hero content.
- The mint/teal palette itself as a default for unrelated brands.

## Access log
- Loaded: https://salla.sa/ redirected to https://salla.com/. Desktop 1440x900 (HTTP 200), mobile 390x844 (HTTP 200), inner page https://salla.com/plans (plans stacked vertically with toggles; observed visually). `lang="ar-SA" dir="rtl"`.
- CSS read: partial. Computed styles were extracted and 7 stylesheets were readable in the page, but stylesheet files were not saved from the network and hover rules were not found.
- Unverified: section padding, hover states, motion behavior, Framer stylesheet text.
