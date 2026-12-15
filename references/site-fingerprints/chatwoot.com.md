# Design fingerprint: chatwoot.com

Role in the set: mandatory site. Light marketing site for an open-source customer-support platform.

Conventions: untagged values come from computed styles or loaded stylesheets; "observed visually" = judged from screenshots; "غير مؤكد" = unverified.

## Colors
| Role | Value | Source |
|---|---|---|
| Page background | `#ffffff` (main); body itself is transparent | computed |
| Headings and main text | `#1c2024` | computed |
| Secondary text | `#60646c` | computed |
| Primary button | `#1875ee`, white label | computed |
| Links / accent blue | `#086de0` | computed |
| Borders / dividers | `#ededf0`, `#e0e2e6` | computed |
| Secondary button | white with a light ring (inset) | computed; ring color `#d9dbe0` observed from earlier extraction |
| Purple-tinted heading in one AI block | `#2c1d52` | computed |
| Tokens | `--b-100: #f2f3f7`, `--s-700: #37546d` | stylesheet |

## Typography
- Headings: Haskoy Bold (platform-font check). Body, nav and buttons: Inter (Regular, Medium, SemiBold).
- h1: 64px, weight 700, line-height 65.28px, letter-spacing -2.88px (-0.045em). Mobile h1: 34px.
- Section h2: 38px, weight 700, line-height 41.04px, letter-spacing -1.33px. Mobile h2: 26px.
- h3: 22–32px, weight 700.
- Hero paragraph: 20px / 30px. Section copy: 15–15.5px / 24–24.8px, secondary color.
- Small labels inside product frames: 12.5px, weight 600, letter-spacing +1.25px, uppercase (observed visually).

## Grid and spacing
- Container: 1200px (31 occurrences); narrower text blocks 820px, 600px, 540px.
- Sections are separated by horizontal rules and pixel-art bands rather than by cards (observed visually). Section padding values were not captured as section padding (sections report 0): غير مؤكد.
- Page height: 9614px desktop, 15634px mobile. No horizontal overflow on mobile.

## Buttons, inputs, links, hover
- Primary: blue, radius 6px (nav, 36px high) or 8px (hero, 48px high), weight 600.
- Secondary: white with a subtle ring, same sizes.
- Hover (stylesheet): primary `filter: brightness(1.1)`; secondary background `#f9f9fb`.
- Nav links: 13.5px, weight 500, secondary color, radius 7px.
- Announcement link above the hero: small outlined pill with an arrow.

## Borders, shadows, radius
- Radius is small: 6px is the most common (83 elements), then 2px, 8px, 4px. Pills only for small announcement links.
- Structure comes from 1px lines (`#ededf0`) and bordered frames around product screenshots.
- Shadows: 152 elements carry some shadow, mostly inside product UI mockups and small rating badges (observed visually).
- Decorative pixel/dither bands between sections (observed visually).

## Imagery and previews
- Large, detailed product screenshots with tabs that switch the view (observed visually).
- Customer logos in grayscale in a bordered strip.
- Pixel-art illustration bands as a brand texture.
- Rating badges from review sites near the hero screenshot.
- 30 img, 158 SVG, 6 canvas elements.

## Section order
1. Nav
2. Hero: announcement pill, headline, paragraph, two buttons, tabbed product screenshot, rating badges
3. Trusted-by logos
4. AI agent section with a numbered feature list
5. Omnichannel conversations
6. Voice calls for support
7. Customer quote band
8. Help center
9. Industry tabs
10. Customer stories
11. Open source / self-hosting panel
12. Footer

## Motion
- Keyframes: hero blink and float, logo marquee, progress animations, voice wave, live dots, typing.
- Intensity: low to medium; motion lives inside product illustrations.

## Copy tone
- Descriptive headline that states the category and audience.
- Section headings are plain benefit statements, sometimes with a twist ("fewer tickets, not just faster replies").
- Buttons: "Start your free trial", "Request a demo", "Sign up".
- One section label reads as an "AI powered" tag (computed text), which is close to the empty-phrase pattern the bans list targets.

## Why it reads as a professional company
1. Small radii and thin rules give a crisp, software-like look.
2. Real product screenshots with working-looking tabs dominate the page.
3. Two-font system: a bold display face for headings, Inter for everything else.
4. Consistent button pair (primary blue + secondary white) across hero, nav and sections.
5. Trust elements are specific: customer logos, review ratings, customer stories.

## What to borrow, and what not to borrow
Borrow:
- Small radii (6–8px) and hairline dividers.
- Tabbed product screenshots.
- A clear primary/secondary button pair.
- Grayscale logo strip between hairlines.

Do not borrow:
- The pixel-art bands; they are a signature of this brand.
- "AI powered" style labels.
- Heavy shadows inside mockups if they make the page look busy.

## Access log
- Loaded: desktop 1440x900 (HTTP 200), mobile 390x844 (HTTP 200), inner page https://www.chatwoot.com/pricing (four plans with monthly prices, comparison rows, FAQ; observed visually).
- CSS read: yes. 48 readable stylesheets, computed styles, hover rules, keyframes.
- Unverified: section padding values; exact secondary-button ring color was taken from an earlier extraction pass.
