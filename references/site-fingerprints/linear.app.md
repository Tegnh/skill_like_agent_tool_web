# Design fingerprint: linear.app

Role in the set: extra site. Dark, very restrained marketing site for a product-development tool. One of the strongest references for "quiet, precise, professional".

Conventions: untagged values come from computed styles or loaded stylesheets; "observed visually" = judged from screenshots; "غير مؤكد" = unverified.

## Colors
| Role | Value | Source |
|---|---|---|
| Page background | near-black; pricing page body `#08090a`. The homepage body computes to `#ffffff`, but the visible page is dark (the dark background is painted by a wrapper) | computed / observed visually |
| Primary text | `#f7f8f8` | computed |
| Secondary text | `#d0d6e0` | computed |
| Muted text | `#8a8f98` | computed |
| Dim text (logo caption) | `#62666d` | computed |
| Primary button | bg `#e5e5e6`, label `#08090a` | computed |
| Secondary button | white at 5%, backdrop blur 4px | computed |
| Product frames | `#0f1011`, `#101112`, border white at 8% | computed |
| Brand purple | `#5e6ad2` (only on the skip link in the captured elements) | computed |
| Phase colors | `--color-linear-plan: #68cc58`, `--color-linear-build: #d4b144`, `--color-linear-security: #7a7fad` | stylesheet |

## Typography
- Family: Inter Variable everywhere (platform-font check). Berkeley Mono is loaded.
- h1: 44px, weight 590, line-height 44px, letter-spacing -0.44px. Mobile h1: 24px. The hero headline is moderate in size, not huge.
- Section h2: 32px, weight 590, line-height 40px.
- Closing h2: 72px, weight 510, letter-spacing -1.44px.
- Pricing h1: 48px.
- Body text tokens: regular 15px (.9375rem) / line-height 1.6 / letter-spacing -.011em; small 14px; mini 13px.
- Weights are variable and in-between (510, 590), which gives headings presence without heaviness.

## Grid and spacing
- Tokens: `--page-max-width: 1024px`, homepage max width about 1344px plus padding, `--header-height: 64px`, `--page-padding-inline: 24px`, `--page-padding-block: 64px`, hairline `--border-hairline: .5px`.
- Computed container readings on the homepage include 1436px and 1250px.
- The hero is left-aligned, not centered (observed visually).
- Page height: 8819px desktop, 9474px mobile. No horizontal overflow on mobile.

## Buttons, inputs, links, hover
- Buttons are pills (radius 9999px), small: nav 32px high, hero 40px high, label 13–15px weight 510.
- Primary: light fill with dark label. Secondary: translucent white.
- Hover (stylesheet): primary variant `filter: brightness(115%)`; tertiary variant changes to the tertiary background and border; dimmed links brighten to the primary text color.
- Text links often end with an arrow ("Learn more →").

## Borders, shadows, radius
- Radius tokens: 4, 6, 8, 12, 16, 24, 32px and full. Product frames use 12–20px.
- Borders: hairline white at 8% around product frames; 0.5px hairline token.
- Very few gradients (4 elements) and few shadows (29 elements).
- Separation comes from spacing and subtle surface changes, not boxes.

## Imagery and previews
- Large, high-fidelity product UI screenshots in dark frames, fading toward the bottom (observed visually).
- Customer logos in monochrome.
- Testimonial cards, mostly dark with one light/yellow card as contrast (observed visually).
- 335 inline SVGs, 34 img.

## Section order
1. Announcement bar, nav
2. Left-aligned hero: moderate headline, two buttons, product announcement link
3. Large product UI
4. Customer logos with a small uppercase caption
5. Product areas, each introduced by a two-tone heading (white first line, gray second line; observed visually)
6. Feature rows and product frames
7. Testimonials
8. Platform / developer links
9. Closing call to action with a large heading
10. Footer

## Motion
- Keyframes mostly for UI components (tooltips, menus, dialogs) plus content/frame settle and a blink.
- Intensity: low.

## Copy tone
- Calm, precise, short sentences.
- Headings state what the product does for teams; second lines add context in gray.
- Buttons: "Get started", "Request a demo", "Sign up".
- Uppercase micro-caption above logos, 12px, dim color.

## Why it reads as a professional company
1. Restraint: near-monochrome palette, almost no gradients, few shadows.
2. Moderate headline size with confident spacing; hierarchy comes from contrast and weight, not size alone.
3. The product UI is the hero visual, shown in detail.
4. Consistent small pill buttons and hairline borders.
5. Low motion; nothing distracts from the content.

## What to borrow, and what not to borrow
Borrow:
- Monochrome base with one accent used rarely.
- Two-tone headings (strong line + muted line) to create hierarchy inside one heading.
- Left-aligned hero for product sites.
- Hairline borders and subtle surface steps instead of cards.
- Moderate hero headline size.

Do not borrow:
- Copying the exact dark palette or the two-tone heading device as a template signature.
- Very low contrast gray text for important information.

## Access log
- Loaded: desktop 1440x900 (HTTP 200), mobile 390x844 (HTTP 200), inner page https://linear.app/pricing.
- CSS read: yes. 109 readable stylesheets, tokens, computed styles, hover rules, keyframes.
- Unverified: exact homepage background hex of the dark wrapper (pricing body `#08090a` is confirmed).
