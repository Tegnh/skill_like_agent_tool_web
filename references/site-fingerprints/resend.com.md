# Design fingerprint: resend.com

Role in the set: extra site. Dark, editorial developer site for an email API, with a serif display headline.

Conventions: untagged values come from computed styles or loaded stylesheets; "observed visually" = judged from screenshots; "غير مؤكد" = unverified.

## Colors
| Role | Value | Source |
|---|---|---|
| Background | `#000000` | computed |
| Text | `#f0f0f0` | computed |
| Muted text | `#a1a4a5` | computed |
| Borders | `#212629`; bluish hairline `#d6ebfd` at 19% | computed |
| Primary button | translucent gradient fill, 2px border white at 5%, backdrop blur 25px | computed |
| Accent in a product mockup button | `#00a3ff` | computed |
| Tokens | `--bg-base: var(--color-black)`, `--bg-brand: var(--color-white)`, `--text-on-brand: black` | stylesheet |

## Typography
- Headings: a narrow display serif, "Domaine Display Narrow" (confirmed for h1 by the platform-font check; h2 rendered in a custom font whose reported name was blank, likely the same serif: غير مؤكد).
- Body: Inter Variable. Code: Commit Mono.
- h1: 96px, weight 400, line-height 96px, letter-spacing -0.96px, with a white-to-transparent gradient text fill.
- Section h2: 56px, weight 400, line-height 67.2px, letter-spacing -2.8px (-0.05em).
- Closing h2: 76.8px / 400.
- Body copy: 18px / 27px, muted. Card text: 14px / 22.4px.

## Grid and spacing
- Container: 1280px (13 occurrences).
- Section spacing: generous vertical gaps between sections (observed visually); exact padding غير مؤكد.
- Page height: 13385px desktop, 15481px mobile. No horizontal overflow on mobile.

## Buttons, inputs, links, hover
- Buttons: radius 16px, height 40–48px, label 14–16px weight 600.
- Primary: glassy translucent fill; secondary: text-only with no visible border.
- Hover (stylesheet): interactive hover background uses a translucent gray token (`--gray-a3`).

## Borders, shadows, radius
- Cards: radius 24px, border white at 10%, black fill.
- Borders: 230 elements have borders, mostly hairlines.
- Gradients: 212 elements include decorative gradients; glow around 3D icons (observed visually).

## Imagery and previews
- Code samples and API snippets in monospace panels.
- Dashboard and editor screenshots.
- 3D rendered icons with glow (observed visually).
- Monochrome customer logos in two rows.
- 5 videos, 1 canvas.

## Section order
1. Nav
2. Left-aligned hero: serif headline, two-line paragraph, two buttons
3. Customer logos
4. Integration / code
5. Feature pairs
6. MCP / AI tooling
7. Editor
8. Contacts and analytics
9. React email code preview
10. Deliverability feature grid
11. Quote
12. Dashboard
13. Testimonials
14. Closing call to action
15. Footer

## Motion
- Keyframes: hero text slide-up fade, header slide down, plop, webgl scale-in, globe spin, scroll-x, shimmer text, shine.
- Intensity: medium; entrance animations and decorative light effects.

## Copy tone
- Very short headline (three words).
- Paragraphs are two short lines, plain and specific.
- Section headings are short and benefit-led ("Integrate this afternoon").
- Buttons: "Get started", "Setup prompt", "Explore Enterprise".

## Why it reads as a professional company
1. Distinctive but controlled typography: serif display for headings, sans for body, mono for code.
2. Black canvas with restrained gray text hierarchy.
3. Developer audience served with real code samples.
4. Consistent button radius and sizes.

## What to borrow, and what not to borrow
Borrow:
- Pairing a display face for headings with a neutral sans for body.
- Short headlines and short paragraphs.
- Code or product panels as visuals for technical products.

Do not borrow:
- Gradient text fills on headlines.
- Glow on decorative 3D icons.
- Glassy translucent primary buttons when a solid, high-contrast button reads better.

## Access log
- Loaded: desktop 1440x900 (HTTP 200), mobile 390x844 (HTTP 200), inner page https://resend.com/pricing.
- CSS read: yes. 9 readable stylesheets, tokens, computed styles, hover rules, keyframes.
- Unverified: section padding; font of h2 (reported name blank).
