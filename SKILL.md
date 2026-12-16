---
name: web-design-artisan
description: Build distinctive, high-craft SaaS, developer tool, and Arabic RTL marketing websites with calibrated motion, optical depth, and zero AI-slop templates.
---

# Web Design & Motion Artisan Skill

## Workflow (5 Mandatory Steps)

1. **Identify Brand Archetype & Read Targeted References**
   - Read `references/design-philosophy.md` and `references/anti-patterns.md`.
   - For Arabic or bilingual pages, read `references/arabic-rtl.md` and `references/copywriting-ar-en.md`.
   - Select the closest visual archetype from `references/site-fingerprints/` (`chatwoot.com`, `t3.codes`, `openbot.run`, `myclaw.ai`, `myturnstone.ai`, `linear.app`, `resend.com`, `salla.com`, `maqsam.com`, `rewaa.com`).

2. **Select Starting Template (`assets/templates/`)**
   - `light-interactive-mosaic.html`: Light SaaS with interactive blue pixel mosaic, tilted proof stickers, and tabbed product preview.
   - `dark-aurora-rtl.html`: Dark Arabic/Bilingual AI product with calibrated `<canvas>` vertical laser glow, single-phrase gradient keyword, and capsule navigation.
   - `light-editorial.html` / `dark-product.html` / `arabic-services-rtl.html`: Editorial, developer, or corporate service layouts.

3. **Choose Motion & Atmosphere Tier (`references/motion-playbook.md`)**
   - Explicitly commit to `Tier 1 (Crisp Telemetry)`, `Tier 2 (Tactile Light)`, or `Tier 3 (Kinetic Dev / Cosmic Aurora)` before writing code.
   - Implement staggered scroll reveal, 3D card tilt + cursor spotlight (fine pointers only), floating parallax elements where appropriate, and smooth tab crossfades.

4. **Enforce Arabic RTL & Technical Hygiene**
   - Wrap all Latin brand/product names inside Arabic copy with `<bdi dir="ltr">...</bdi>`.
   - Use logical CSS properties (`margin-inline`, `padding-inline`) and `overflow-x: clip` on `body` (never `overflow-x: hidden`).
   - Never fabricate metrics, customer logos, star ratings, or testimonials.

5. **Visual & Console Verification**
   - Run `scripts/screenshot.py` at `1440px` and `390px` viewports and verify zero console errors, zero horizontal overflow, and crisp contrast.
