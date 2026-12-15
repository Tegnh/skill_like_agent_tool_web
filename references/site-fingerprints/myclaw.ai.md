# Design fingerprint: myclaw.ai/ar/openclaw

Role in the set: mandatory site, Arabic RTL. Dark landing page for a hosted AI-agent service. It is included because the brief requires it, but several of its choices are exactly the patterns this Skill should avoid (see "What not to borrow"). Treat it as a mixed reference.

Conventions: untagged values come from computed styles or loaded stylesheets; "observed visually" = judged from screenshots; "غير مؤكد" = unverified.

## Colors
From tokens and computed styles:
| Role | Value |
|---|---|
| Background | `--bg-primary: #0a0a0a` |
| Card | `--bg-card: #171717`, `--bg-card-alt: #141414` |
| Elevated | `--bg-elevated: #1f1f1f` |
| Text | `--text-primary: #fafafa`, `--text-secondary: #d4d4d8`, `--text-tertiary: #a1a1aa`, `--text-muted: #71717a` |
| Borders | `--border: #303030`, `#2a2a2a` on cards, `--border-subtle: #383838` |
| Accent | `--accent: #ff4d4d`, `--accent-dark: #ef4444` (red), used on eyebrows, icons and stats |
| Primary button | white `#fafafa` fill, `#0a0a0a` label |
| Secondary button | transparent with `#404040` border |

## Typography
- Families: headings use Aeonik Medium for Latin; most Arabic glyphs fell back to the system font (DejaVu Sans) in the platform-font check, so the Arabic heading face on a machine with Arabic system fonts may differ: غير مؤكد. Satoshi is used for some Latin text.
- Hero headline: rendered in spans at 64px, weight 500, line-height 67.84px (the h1 element itself computes to 16px because the visible text is in child spans). The second line uses gradient text: `linear-gradient(125deg, rgb(102,153,196), rgb(229,151,180), rgb(225,95,96) …)`.
- Section h2: 42px, weight 500, line-height 46px. Pricing page h1: 72px / 500.
- h3: 17–19px, weight 500. Feature card copy: 15px / 25.5px.
- Letter-spacing: normal everywhere (good for Arabic).
- Stats: 36px, weight 800, red.

## Grid and spacing
- Containers: 1280px and 1440px appear, text columns 1100px and 720px.
- Section padding: not captured as section padding (the page is built from divs): غير مؤكد.
- Page height: 13901px desktop, 23038px mobile. No horizontal overflow on mobile.

## Buttons, inputs, links, hover
- Primary: white pill, radius 999px, height 40–54px, label 14–18px weight 600–700.
- Secondary: pill with `#404040` border.
- Nav: pill-shaped container with `#262626` border.
- Hover: group-hover utility classes exist; specific button hover values: غير مؤكد.

## Borders, shadows, radius
- Pill radius is the most common (84 elements use the "full" pill value). Cards: 18–20px.
- Cards: dark fill with 1px `#2a2a2a` border. Shadows: 26 elements.
- Gradients: 23 elements, including the gradient headline and keyframes named gradient-shift and shimmer.

## Imagery and previews
- Product chat mockups inside dark cards.
- Integration "orbit" graphic, comparison tables with check and cross icons (observed visually).
- Emoji used as icons in skill cards (✉ 📄 📝 📈 ⚡ 🧠); emoji count 10.
- Rows of identical icon cards (observed visually).
- A large faint background wordmark overlaps the nav area in the hero (observed visually).

## Section order
1. Nav
2. Hero: headline with gradient line, product mockup, CTA, "ready in 30 seconds" line
3. Three feature cards
4. Use cases
5. Product comparison / growth of the open-source project
6. Integrations
7. Comparison with a chat assistant
8. Growth stats (red numbers)
9. Setup comparison
10. Capability grid
11. Skills
12. How it works (steps)
13. Pricing plans
14. Social proof
15. FAQ
16. Closing CTA
17. Footer

## Motion
- Keyframes: gradient-shift, shimmer, marquee left/right, gentle bounce, hero fade-in, sheen.
- Intensity: medium; decorative gradients and shimmer are present.

## Copy tone
- Arabic marketing copy with product names in Latin script mixed in.
- Headline promises readiness; section headings are short imperatives or statements.
- Stats are shown as big red numbers.
- Buttons: imperative verbs ("start now", "run … now").

## Why parts of it read as professional
1. Consistent dark neutral surfaces with a single red accent.
2. Normal letter-spacing on Arabic text.
3. Clear pricing section with plan cards.
4. Product mockups show the chat experience.

## What to borrow, and what not to borrow
Borrow:
- Keeping Arabic letter-spacing at normal.
- Neutral dark surface scale (background, card, elevated) with hairline borders.
- Plan comparison layout on the pricing page.

Do not borrow:
- Gradient text on the headline.
- Emoji as icons.
- Rows of identical icon cards.
- Big colored stat numbers.
- The overlapping background wordmark behind the navigation (observed visually).
- Claims like "first hosting platform" style eyebrow pills without proof.

## Access log
- Loaded: desktop 1440x900 (HTTP 200), mobile 390x844 (HTTP 200), inner page https://myclaw.ai/ar/pricing. `lang="ar" dir="rtl"`.
- CSS read: yes. 6 readable stylesheets (about 1.2 MB), tokens, computed styles, keyframes.
- Unverified: the Arabic heading font as rendered on devices with Arabic fonts; section padding; button hover values.
