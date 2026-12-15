# Design fingerprint: myturnstone.ai

Role in the set: mandatory site. Light, playful, illustration-led product landing page for an AI-teammates app.

Conventions used in this file:
- Values with no tag come from computed styles or from stylesheets loaded by the page.
- "observed visually" = judged by eye from the full-page screenshots.
- "غير مؤكد" = could not be verified.

## Colors
| Role | Value | Source |
|---|---|---|
| Page background | `#ffffff` (body) | computed |
| Sky-blue hero band behind the headline | light blue gradient | observed visually |
| Body text | `#1a1a1a` | computed |
| Headings | `#14171c`; hero wordmark `#0d0d0d` | computed |
| Secondary text | `#14171c` at 82% opacity | computed |
| Primary button | bg `#14171c`, label `#f7f3ec` (warm off-white) | computed |
| Card surface (testimonials) | `#f7f3ec`, border `#14171c` at 12% | computed |
| Cloud-plan card | bg `#eef4ff`, border `#1e6ee6` at 18% | computed |
| Handwritten note accent | `#052e69` | computed |
| Dark app tokens (defined on :root, used by the product UI, not the marketing page) | `--ts-paper:#121212`, `--ts-card:#1f1f1f`, `--ts-ink:#f5f5f5`, `--ts-line: hsla(0,0%,96%,.1)`; `--accent: 210 90% 62%` | stylesheet |

## Typography
- Families: body declares `TurnstoneInter`, but the fonts that actually rendered headings and body on the Linux box were the system font (Noto Sans). The custom font that did render was Caveat, used for the handwritten notes (platform-font check via CDP). Whether TurnstoneInter is a renamed Inter: غير مؤكد.
- Hero wordmark: 176px, weight 400, line-height 176px. Mobile: 68.25px.
- Section headings (h2): 44px, weight 600, line-height 47.52px, letter-spacing -1.1px. Secondary section headings: 36px / 600 / -0.9px.
- Small section labels (also marked up as h2): 14px, weight 400–500, color at 82%.
- Hero subtitle: 22px, weight 600. Section body copy: 22px, weight 400, line-height 34.1px, secondary color.
- Body default: 16px / 24px, letter-spacing -0.176px (token `--ls-base:-0.011em`).
- Card titles (h3): 18px, weight 700.

## Grid and spacing
- Container: most common max-width 1180px; narrower blocks at 1120, 960 and 768px.
- Section padding: 80px top and bottom on desktop (FAQ 72px), 56px on mobile.
- Inner card padding: 48px on the large plan cards, 16–20px on testimonial cards.
- Page height: 8131px desktop, 9958px mobile. No horizontal overflow on mobile.

## Buttons, inputs, links, hover
- Primary button: dark pill, radius 9999px, height about 42–48px, label 14–16px weight 600. The download control is a split pill (main action + platform menu).
- Navigation: floating pill bar, white at 66% with `backdrop-filter: blur(24px)`, border white at 55%, radius 9999px.
- FAQ "ask" input: borderless, 18px, weight 500.
- Hover: stylesheet rules exist for `.hover\:bg-primary\/90` and `hover:bg-primary-hover` (dark-theme tokens). The actual hover look on the light marketing buttons: غير مؤكد.

## Borders, shadows, radius
- Radius is generous: 16px is the most common (79 elements), then pills (9999px, 45), 12px, 10px. Large cards use 22–32px.
- Borders are thin and low-contrast (12% dark on light cards, near-white 95% borders on glass cards).
- Shadows: 67 elements carry a shadow; tokens define soft elevation (`--shadow-elevate: 0 1px 2px rgba(0,0,0,.05), 0 8px 24px rgba(0,0,0,.07)`).
- Glass: 18 elements use backdrop blur (cards with `blur(14px) saturate(1.7)`), a mild glassmorphism look.

## Imagery and previews
- Hand-drawn style characters and props, clouds, a sky background, handwritten notes with arrows (observed visually).
- A real product UI mockup (chat with agents) sits directly under the hero (observed visually).
- Testimonials are embedded social posts in cards, with handles and dates.
- 94 img elements, 217 inline SVGs, 1 canvas.

## Section order
1. Announcement bar, floating nav
2. Hero: big wordmark, one-line value proposition, download button, reassurance line ("free", "no card")
3. Product UI preview
4. Backed-by / investor logos
5. Social proof: user posts
6. Feature: every job gets its own agent
7. Feature: use the AI subscriptions you already pay for
8. "How your team works" (three short cards)
9. "Choose how you run it": local device vs cloud (two large plan cards)
10. Comparisons with other platforms
11. Migration help
12. FAQ (with an ask box)
13. Closing call to action
14. Illustrated footer

## Motion
- Many keyframes (25 listed), mostly character animation: blinking eyes, bobbing, sway, breathing, pen writing, plus a logo marquee.
- Entrance animations: rise-in, fadeIn, blurFadeIn, scaleReveal.
- Intensity: medium and playful. Motion is tied to the illustration style, not to decoration for its own sake.

## Copy tone
- Headline is the product name itself, set very large; the value proposition is one sentence under it.
- Specific, practical claims (which subscriptions it runs on, where data lives).
- Buttons name the action and platform ("Download for …").
- Section headings are short statements or questions aimed at the visitor's situation (for example, a question about moving from another app).

## Why it reads as a professional company
1. One clear hero message with a single primary action and a short reassurance line under it.
2. The real product interface appears immediately, so the visitor sees what they get.
3. Consistent pill language across nav, buttons and chips.
4. Social proof uses real, attributable posts rather than invented quotes.
5. Clear type hierarchy: giant wordmark, then 44px section heads, then 22px copy, then 14px labels.

## What to borrow, and what not to borrow
Borrow:
- Showing the product UI right under the hero.
- A short reassurance line under the primary button.
- Section headings that speak to the visitor's situation.
- Keeping one button shape throughout.

Do not borrow:
- The character illustration style unless the brand is playful; it is a signature of this site.
- Glass cards with backdrop blur as a default surface.
- The 176px wordmark hero; it only works because the brand name is the headline.

## Access log
- Loaded with headless Chromium: desktop 1440x900 (HTTP 200), mobile 390x844 (HTTP 200), inner page https://myturnstone.ai/plan (pricing: free, cloud standard, cloud pro; observed visually).
- Full-page screenshots taken after scrolling the whole page, desktop and mobile.
- CSS read: yes. 8 readable stylesheets, custom properties, computed styles, hover rules and keyframes extracted.
- Unverified: whether the declared TurnstoneInter font is Inter; hover appearance of the light marketing buttons; exact hero gradient colors.
