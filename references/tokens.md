# Tokens: colors, type, spacing for each visual direction

These tokens are starting points for the directions in `assets/templates/` (sections 1–3 cover `light-editorial`, `dark-product`, `arabic-services-rtl`; `light-interactive-mosaic` reuses the light tokens with a blue accent and `dark-aurora-rtl` the dark tokens with a violet focal canvas). They are grounded in the values measured on the reference sites (see `site-fingerprints/` and `shared-analysis.md`). You can adapt them to a brand, but keep the relationships: neutral base, one accent, a short type ladder, consistent radii.

Rules for all directions:
- One accent color. Use it for the primary action, links, and at most a few small details.
- Text colors: one strong color for headings, one muted color for body and secondary text. Check contrast (WCAG AA: 4.5:1 for normal text, 3:1 for large text).
- Radii: pick one family. Either small (6–10px) or pills, not a mix of many values.
- Shadows: none by default. Use 1px borders or a small background step.
- Spacing uses an 8px base: 4, 8, 12, 16, 24, 32, 48, 64, 80, 96.

## 1. Light editorial / minimal
Template: `assets/templates/light-editorial.html`
Best for: consulting firms, agencies, professional services, portfolios, premium brands.

| Token | Value | Grounding |
|---|---|---|
| `--bg` | `#fbfaf7` (warm off-white) | Light references use plain white: myturnstone, chatwoot, salla, rewaa, maqsam all `#ffffff` (computed). A warm off-white is a design choice for this direction, not a measured value. |
| `--surface` | `#f3f1eb` | design choice |
| `--ink` | `#17191c` | close to measured heading colors #14171c (myturnstone), #1c2024 (chatwoot) |
| `--muted` | `#565b61` | measured secondary #60646c (chatwoot) |
| `--line` | `#e2dfd6` | measured dividers #ededf0, #e0e2e6 (chatwoot) |
| `--accent` | `#1f4d3a` (deep green) | design choice; any single dark brand color works |
| Headings | "Source Serif 4", Georgia, serif, weight 400 | serif display idea from resend (Domaine Display Narrow, weight 400) |
| Body | "IBM Plex Sans", system-ui, sans-serif | neutral sans like Inter used by most references |

Type scale (desktop):
| Level | Size / line-height | Notes |
|---|---|---|
| h1 | clamp(40px, 5.2vw, 68px) / 1.06 | between linear 44px and t3 76px |
| h2 | clamp(30px, 3.4vw, 42px) / 1.15 | chatwoot h2 38px, linear h2 32px |
| h3 | 20px / 1.35, weight 500 | |
| Lead | 20px / 1.55, muted | |
| Body | 17px / 1.6 | |
| Label | 13px, uppercase, letter-spacing 0.06em, muted | linear uses a 12px uppercase caption |

Layout: container 1180px (myturnstone measured 1180px); hero padding about 104px top; sections 88px (references 80px); mobile sections 56px (myturnstone mobile measured 56px).
Buttons: radius 6px, min-height 46px (chatwoot uses 6–8px radius).
Structure: ruled lists and hairlines instead of cards.

## 2. Dark product / developer tool
Template: `assets/templates/dark-product.html`
Best for: SaaS, developer tools, APIs, AI products with a technical audience.

| Token | Value | Grounding |
|---|---|---|
| `--bg` | `#0a0b0d` | measured #000000 (t3, resend), #07080a (raycast), #08090a (linear pricing), #0a0a0a (myclaw) |
| `--surface` | `#111316` | measured #0a0a0a / #0d0d0d (t3 cards), #0f1011 (linear frames) |
| `--surface-2` | `#171a1e` | measured #171717 (myclaw card) |
| `--text` | `#f2f3f5` | measured #f5f5f5 (t3), #f7f8f8 (linear), #f0f0f0 (resend) |
| `--muted` | `#9a9fa6` | measured #a3a3a3 (t3), #8a8f98 (linear), #a1a4a5 (resend) |
| `--dim` | `#6b7078` | measured #737373 (t3), #6a6b6c (raycast), #62666d (linear) |
| `--line` | white at 8% | measured #ffffff14 (t3), white 8% (linear frames) |
| `--line-strong` | white at 14% | measured #ffffff24 (t3) |
| Primary button | light fill `#f2f3f5`, dark label | linear #e5e5e6, raycast #e6e6e6, openbot #f0f0f0 |
| Optional accent | `#346bf1` | t3 primary button (computed) |
| Fonts | "Inter" + "JetBrains Mono" for code | Inter rendered on openbot, t3, linear, raycast |

Type scale (desktop):
| Level | Size / line-height / tracking |
|---|---|
| h1 | clamp(38px, 4.6vw, 60px) / 1.05 / -0.03em |
| h2 | clamp(28px, 3vw, 40px) / 1.15 / -0.025em |
| h3 | 24px / 1.25 / -0.02em |
| Lead | 19px / 1.55, muted (t3 hero paragraph 19px) |
| Body | 16px / 1.6 |
| Code | 13px / 1.7 mono |

Layout: container 1200px (chatwoot 1200px, raycast 1204px); sections 80px desktop, 56px mobile.
Buttons: radius 8px, height 42px (t3 radius 10px, raycast 8px).
Panels: radius 12px, 1px border, no shadow.

## 3. Arabic-first RTL business / services
Template: `assets/templates/arabic-services-rtl.html`
Best for: Arabic service companies (accounting, legal, clinics, consulting), local businesses, Saudi startups that speak to Arabic customers first.

| Token | Value | Grounding |
|---|---|---|
| `--bg` | `#ffffff` | salla, rewaa, maqsam (computed) |
| `--surface` | `#f5f6f4` | design choice |
| `--sand` | `#f4efe6` (hero band) | design choice; salla uses a light tint of its brand color for the hero |
| `--ink` | `#14201c` | measured headings #004956 (salla, brand color), #474f57 (rewaa), #1b1919 (maqsam) |
| `--muted` | `#4f5b56` | measured #6a7b87 (rewaa); avoid #919191 for body text (low contrast) |
| `--line` | `#e3e6e3` | design choice, similar to light dividers |
| `--accent` | `#0e5a45` | design choice; Arabic references use teal/green families (salla #004956, rewaa #00a4a6) |
| Font | "IBM Plex Sans Arabic", "Noto Kufi Arabic", "Noto Sans Arabic", Tahoma, sans-serif | salla: Ping AR + LT; rewaa: Noto Kufi Arabic; maqsam: Almarai |

Type scale (desktop), Arabic:
| Level | Size / line-height | Notes |
|---|---|---|
| h1 | clamp(34px, 4.4vw, 56px) / 1.3 | salla h1 60px / 72px (1.2), maqsam 64px / 83.2px (1.3) |
| h2 | clamp(26px, 3vw, 38px) / 1.35 | salla h2 48px |
| h3 | 20px / 1.5, weight 600 | |
| Lead | 20px / 1.8, muted | |
| Body | 17px / 1.8 | rewaa body line-height about 2.2; keep at least 1.7 |

Rules: `letter-spacing: normal` for all Arabic text. Buttons radius 8px, min-height 48px (salla and rewaa buttons: radius 8px).
Layout: container 1200px (salla and rewaa measured 1400px; 1200px keeps line length comfortable for services copy).

## Spacing and layout tokens (all directions)
| Token | Desktop | Mobile |
|---|---|---|
| Container | 1180–1240px | 100% with 20px inline padding |
| Page inline padding | 32px | 20px |
| Section padding block | 80–96px | 56px |
| Gap between columns | 48–64px | 32px |
| Gap inside groups | 12–24px | 12–16px |
| Header height | 60–76px | 60–68px |

## Radius tokens
| Use | Small family | Pill family |
|---|---|---|
| Buttons, inputs | 6–8px | 999px |
| Panels, product frames | 10–12px | 12–16px |
| Small labels | 4–6px | 999px |

Measured: chatwoot 6px most common; t3 radius tokens 8/12/16px; raycast 8px buttons; linear, openbot, myturnstone pills.
