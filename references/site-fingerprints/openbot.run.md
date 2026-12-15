# Design fingerprint: openbot.run

Role in the set: mandatory site. Dark landing page for an open-source app that runs several AI agents together.

Conventions: untagged values come from computed styles or loaded stylesheets; "observed visually" = judged from screenshots; "غير مؤكد" = unverified.

## Colors
| Role | Value | Source |
|---|---|---|
| Page background | `#1a1a1a` (body and html) | computed |
| Primary text | `#ffffff` | computed |
| Secondary text | `#dcdcdc` | computed |
| Muted nav links | `#979797` | computed |
| Primary button | bg `#f0f0f0`, label `#141414` | computed |
| Secondary button | bg white at 7%, border white at 18%, backdrop blur 16px | computed |
| Feature card | bg `#212121`, border white at 8% | computed |
| Inner UI card | bg `#1a1a1a`, border white at 8% | computed |
| Team cards | solid pastel fills, e.g. `#d6adf2` (lilac); other pastels (green, yellow, blue, coral) | computed / observed visually |
| Borders | white at 4–18% depending on element | computed |

## Typography
- Family: Inter Variable, confirmed by the platform-font check for headings, body, nav and buttons.
- h1: 104px, weight 500, line-height 99.84px, letter-spacing -6.76px (about -0.065em). Mobile h1: 47.97px.
- Section h2: 64px, weight 500, line-height 64px, letter-spacing -3.52px. Closing h2: 56px / 500 / -3.08px.
- h3: 24px, weight 600, letter-spacing -0.84px.
- Hero paragraph: 20px / 31px, secondary color. Card copy: 15px / 24px.
- Small eyebrow pill: 11px, weight 500, letter-spacing +0.11px.

## Grid and spacing
- Hero section padding: 112px top, 72px bottom.
- Container widths: mostly text columns of 620–720px; one 1000px container. Overall page container: غير مؤكد.
- Page height: 11719px desktop, 15380px mobile. No horizontal overflow on mobile.

## Buttons, inputs, links, hover
- All buttons are pills (radius 999px), height 38–48px, label 13–15px weight 500.
- Primary: light fill on dark. Secondary: translucent white with a hairline border.
- Nav links are small pills, 13px, muted color.
- Hover: the stylesheet has hover rules for interactive controls, but the landing button hover values were not isolated: غير مؤكد.

## Borders, shadows, radius
- Radius: 999px dominates (122 elements); cards 28px; inner cards 14–18px.
- Borders: thin, white at low opacity, used to separate dark surfaces.
- Shadows: 56 elements; team cards use a soft upward shadow.
- Glass: secondary buttons and the eyebrow pill use backdrop blur (16–20px).

## Imagery and previews
- Large interactive app preview under the hero (observed visually).
- Feature sections use illustrated UI scenes with small animated icons (152 SVGs in one section).
- A vertical light beam on the right of the hero and a glow around nav buttons (observed visually).
- Footer call to action sits on a colorful pattern of the mascot (observed visually).
- Almost no photos: 2 img elements, 1641 SVGs, 3 canvases.

## Section order
1. Nav with GitHub star count
2. Hero: headline, paragraph, download + contact, platform availability pill
3. Interactive app preview
4. "Meet the agent machine" product demo
5. "What OpenBot does": feature grid (team of agents, bring your own AI plan, stored locally)
6. "Free for personal use"
7. "OpenBot for Teams": stacked pastel cards
8. Questions (FAQ)
9. Download for each platform
10. Closing call to action on the mascot pattern
11. Footer

## Motion
- Keyframes mostly animate the logo and icons (blink, wink, look around, icon glints).
- Entrance animations for header and hero, typing animation, marquee.
- Intensity: medium. The hero beam and glows are decorative (observed visually).

## Copy tone
- Short headline (two words plus the product name).
- The paragraph lists concrete supported tools and ends with the pricing fact (free for personal use).
- Feature titles are plain statements ("Agents work as a team", "Stored on your computer").
- Buttons: "Download", "Contact".

## Why it reads as a professional company
1. Strong, tight display type with consistent negative tracking.
2. The product itself is shown large and interactive right after the hero.
3. Neutral dark palette; color is saved for a few pastel team cards.
4. Plain, factual feature titles and copy.
5. One button shape and one primary style across the page.

## What to borrow, and what not to borrow
Borrow:
- Tight display typography with a clear size ladder (104 / 64 / 24).
- Showing an interactive product preview.
- Using solid color blocks sparingly to group a section.

Do not borrow:
- Decorative light beams and button glows.
- Glass secondary buttons as the default.
- Very large pastel cards if the content inside is thin.

## Access log
- Loaded: desktop 1440x900 (HTTP 200), mobile 390x844 (HTTP 200), inner page https://openbot.run/pricing (configurator for hosted server plus license, currency switch; observed visually).
- CSS read: yes. 4 readable stylesheets (about 2.16 MB captured), computed styles, custom properties, keyframes.
- Unverified: overall container max-width; landing button hover values; exact pastel colors other than `#d6adf2`.
