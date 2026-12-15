# Design fingerprint: raycast.com

Role in the set: extra site. Dark, polished product site for a keyboard launcher, with rich product mockups and a single dramatic hero artwork.

Conventions: untagged values come from computed styles or loaded stylesheets; "observed visually" = judged from screenshots; "غير مؤكد" = unverified.

## Colors
From tokens and computed styles:
| Role | Value |
|---|---|
| Background | `--grey-900: #07080a` (body) |
| Gray scale | `--grey-50: #e6e6e6`, `--grey-100: #cdcece`, `--grey-200: #9c9c9d`, `--grey-300: #6a6b6c`, `--grey-400: #434345`, `--grey-500: #2f3031`, `--grey-600: #1b1c1e`, `--grey-700: #111214`, `--grey-800: #0c0d0f` |
| Text | `#ffffff`; secondary `#6a6b6c` |
| Primary button | bg `#e6e6e6`, label `#2f3031` |
| Accent red | `#ff6363` (links such as beta feedback; hero artwork) |
| Announcement pill | bg `#130d0e` |

## Typography
- Family: Inter (platform-font check). Mono: Geist Mono and JetBrains Mono loaded; Geist Mono renders in some buttons and paragraphs.
- h1: 64px, weight 600, line-height 64px, letter-spacing -1.28px. Mobile h1: 36px.
- Section headings vary: 20px / 500 for small intros, 32px / 500 for feature headings, 56px / 400 for a large statement.
- Body: 16px; hero paragraph 18px. Many text elements use letter-spacing +0.2px.

## Grid and spacing
- Container tokens: `--container-width: 1204px`, `--container-sm-width: 1064px`, `--container-lg-width: 1280px`, `--container-xs-width: 746px`, `--grid-gap: 24px`.
- Spacing scale tokens from 4px to 224px (8px base steps).
- Page height: 16129px desktop, 16127px mobile. No horizontal overflow on mobile.

## Buttons, inputs, links, hover
- Primary: light gray fill, radius 8px, compact (padding 8px 12px, 14px label), layered shadow (dark outer ring + soft white glow).
- Hover (stylesheet): light button hover goes to white with adjusted inset shadows; ghost hover background white at 10%.
- Newsletter input: white at 5% fill, border white at 5%, radius 8px, height 42px.
- Announcement pill: radius 1000px.

## Borders, shadows, radius
- Rounding tokens: 4, 6, 8, 12, 16, 20, 24px and full.
- Shadows: 363 elements carry shadows; many are inset top highlights (1px white at 10–30%) that simulate lit edges on dark surfaces.
- Backdrop blur: 39 elements (nav bar blur 5px, panels).
- Gradients: 251 elements, mostly subtle dark gradients on surfaces and colored extension cards.

## Imagery and previews
- Hero: diagonal red striped artwork with a grainy texture behind the headline (observed visually).
- Realistic macOS window mockups of the product, with keyboard shortcut hints.
- Extension cards with their own colors (blue, green, purple) in a horizontal carousel with category tabs (observed visually).
- A large keyboard illustration as a section background (observed visually).
- 124 img, 195 SVG, 1 canvas.

## Section order
1. Nav with download button
2. Hero: artwork, headline, paragraph, download button, install alternatives, announcement pill
3. Product demo (clipboard history) with caption
4. Brand statement lines
5. Keyboard illustration with value words (fast, ergonomic, keyboard first, personal, reliable)
6. Extensions carousel with category tabs
7. AI assistant section with product window
8. More AI features grid
9. Further product sections (cross-platform, etc.)
10. Footer with newsletter

## Motion
- Keyframes: fadeInUp, slide and fade in four directions, blink, loading sweep, shake, icon success.
- Animations in use: slideIn (17 elements), blink (7), fade-in-up.
- Intensity: medium.

## Copy tone
- Short, punchy headline ending with a period.
- Confident brand statements in short lines.
- Feature captions: bold lead phrase followed by gray explanation.
- Buttons: "Download", "Download for Mac".

## Why it reads as a professional company
1. A disciplined gray scale with named tokens.
2. Detailed, realistic product windows show the actual interface.
3. One dramatic visual (hero artwork); the rest of the page is quiet black.
4. Consistent compact buttons and small radii.
5. Clear type scale with bold lead-ins for feature captions.

## What to borrow, and what not to borrow
Borrow:
- A named gray scale for dark themes.
- Realistic product windows with real UI details.
- Bold lead-in + muted explanation in feature captions.
- Concentrating visual drama in one place.

Do not borrow:
- The striped hero artwork (signature element).
- Heavy layered shadows and glows on buttons as a default.
- Colorful cards in many hues unless the content is a catalog.

## Access log
- Loaded: desktop 1440x900 (HTTP 200), mobile 390x844 (HTTP 200), inner page https://www.raycast.com/pricing.
- CSS read: yes. 12 readable stylesheets, tokens, computed styles, hover rules, keyframes.
- Unverified: section padding values; mobile tiles were generated but not reviewed in detail.
