# Design fingerprint: maqsam.com (English) and maqsam.com/ar/ (Arabic RTL)

Role in the set: extra site, Arabic company with English and Arabic versions. Marketing site of a cloud contact-center and Arabic AI voice agent company. Built with Framer.

Conventions: untagged values come from computed styles or loaded stylesheets; "observed visually" = judged from screenshots; "غير مؤكد" = unverified.

## Colors
| Role | Value | Source |
|---|---|---|
| Page background | `#ffffff` | computed |
| Body text | `#000000`; dark headings `#1b1919`, `#0c1523` | computed |
| Secondary text | `#3b4147`, `#7f8995` | computed |
| Primary button | blue `#587ff8` (pixel sampled from the rendered button, because the fill is not on the `<a>`), white label | sampled pixel / computed label |
| Link blue | `#0099ff` (login link), `#587ff8` (text links) | computed |
| Hero headline | first words light gray `#cfcfcf`, key words black, last line red | computed / observed visually |
| Accent red | brand red in logo and headline accent | observed visually |

## Typography
- Family: Almarai (400 and 700 loaded) on both the English and Arabic versions (platform-font check).
- h1: 64px, weight 700, line-height 83.2px (1.3), letter-spacing -2.33px. Mobile h1: 48px, letter-spacing -1.75px.
- Section h2: 48px / 700 / line-height 62.4px / -0.96px; some h2 40px / 700 / -1.79px.
- Pricing h1: 64px.
- Body: 18px / 27px (1.5). Nav links 18px.
- Note: negative letter-spacing is applied to Arabic headings too (same values as English). Observed visually, Arabic letters still connect correctly, but tightening Arabic is generally discouraged.

## Grid and spacing
- Container: 1200px (14 occurrences), also 1320px.
- Section spacing: large white gaps (observed visually); exact padding غير مؤكد (Framer layout).
- Page height: English 9240px, Arabic 9617px desktop; mobile about 14700–14900px. No horizontal overflow on mobile.

## Buttons, inputs, links, hover
- Primary: blue fill, radius 8px, height 48–62px, label 16px weight 700, with a small arrow icon.
- Secondary: text link with arrow.
- Nav links: 18px, color transition 0.2s with a spring-like cubic-bezier curve.
- Hover colors: غير مؤكد (Framer hover rules captured were generic text-link rules).

## Borders, shadows, radius
- Borders: 0 elements counted with visible borders; separation by light gray card backgrounds and thin lines (observed visually).
- Radius: 8px most common (86 elements), then 16px, 10px, 12px; pills 100px / 500px.
- Shadows: 14 elements. Gradients: 51 elements (including gradient circular percentage charts).

## Imagery and previews
- Light grid-paper background in the hero (observed visually).
- Product screenshots and illustrations of call flows, dashboards, dialer (observed visually).
- Award badges (review-site badges).
- Customer logos in grayscale.
- Percentage rings with gradient strokes for stats (observed visually).
- Small pill eyebrow labels above section headings (observed visually).

## Section order (Arabic version)
1. Nav
2. Hero: logo mark, multi-color headline, paragraph, CTA, customer logos, video panel
3. Two product cards (AI agent, customer service software)
4. Awards and reviews
5. "First Arabic AI agent": six capability tiles in a grid
6. Contact-center software features (bento-style grid of product visuals)
7. More sections: industries, integrations, resources
8. Closing call to action
9. Footer

## Motion
- No page keyframes besides the Framer editor spinner; Framer animates with scripts: غير مؤكد.
- Chat widget present on the page.

## Copy tone
- Headline split into colored parts to emphasize key words.
- Claims about Arabic dialect understanding and automation share.
- Capability tiles are short verb phrases.
- Buttons: "try free now", "book a demo", "request a quote".
- Pricing page has no public prices; it asks to request a quote (observed visually).

## Why it reads as a professional company
1. Clean white layout with one blue action color and a red brand accent.
2. One Arabic-capable font family across both languages.
3. Real product visuals for each capability.
4. Third-party award badges and customer logos as proof.
5. Consistent button style with an arrow.

## What to borrow, and what not to borrow
Borrow:
- Using one font family that supports both Arabic and Latin for bilingual sites.
- Capability grids where each tile has a distinct, specific claim.
- Quote-based pricing layout for enterprise services.

Do not borrow:
- Multi-colored headline words as a default device.
- Gradient percentage rings for stats.
- Pill eyebrow labels above every section heading.
- Negative letter-spacing on Arabic text.
- Bento grids of many unequal tiles when content is similar.

## Access log
- Loaded: https://maqsam.com/ (English, `lang="en"`), https://maqsam.com/ar/ (Arabic, `lang="ar" dir="rtl"`), desktop 1440x900 and mobile 390x844, all HTTP 200. Inner pages https://maqsam.com/pricing and https://maqsam.com/ar/pricing.
- CSS read: partial. Computed styles extracted; Framer styles are mostly generated, and 10 stylesheets were readable. Button fill confirmed by pixel sampling.
- Unverified: section padding, hover states, motion.
