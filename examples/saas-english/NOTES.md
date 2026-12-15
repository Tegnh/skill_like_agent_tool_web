# NOTES: Relay (English SaaS, fictional background-jobs product)

Direction: dark product / developer tool (from `assets/templates/dark-product.html`).
Screenshots: `saas-english-desktop.jpg` (1440), `saas-english-mobile.jpg` (390, scale 2).

## How SKILL.md was followed
1. Business: a background job queue and retry dashboard for developers. Goal: start free or read the docs.
2. Direction: dark product.
3. Structure: header → hero with job dashboard → feature rows with code panels → integrations grid → pricing → FAQ → closing CTA → footer.
4. Copy in English, specific and short. No invented customer logos or metrics.
5. Built from the dark template.
6. Screenshots reviewed at full size.

## Before (first draft)
- **Almost the template unchanged.** The draft was the dark template with the title changed.
- **No FAQ**, although the Skill's own SaaS structure lists one.
- Pricing buttons were checked: in the first draft the Team button looked vertically offset in a scaled view; at full size the buttons are aligned at the bottom of each plan.

## After (changes)
- Added a FAQ section with four real product questions (how jobs are written, where history is stored, what happens after the last retry, local runs), using native `details/summary`.

## Checked
- Bans list: no emoji, no glow or gradients, no badges; the status dots in the dashboard are functional, not decoration. No fake logos or numbers.
- Mobile 390: stacked layout, no horizontal overflow, dashboard drops less important columns, plans stack.
- Contrast: muted gray text on near-black is readable in the screenshots; not measured with a contrast tool.

## Honest evaluation and remaining weaknesses
- Clean and credible developer-tool look, close to the dark reference sites in restraint.
- **Main weakness: it is still essentially the template plus a FAQ.** It shows the template works, but it is not a distinct design. A real project should change more (layout variations, brand color, a second product view).
- No social proof section, which is correct because there is no real proof, but the page has no docs excerpt or other trust element either.
- Only tested in headless Chromium on Linux.
