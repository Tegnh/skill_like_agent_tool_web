# Shared analysis: what the reference sites have in common

Based on 11 sites analyzed in phase 1: the 5 mandatory sites (myturnstone.ai, openbot.run, t3.codes, chatwoot.com, myclaw.ai/ar/openclaw) and 6 extras (linear.app, resend.com, raycast.com, salla.com, rewaa.com, maqsam.com with its Arabic version).

Two other candidates, cursor.com and stripe.com, were loaded and screenshotted but not analyzed or included, to keep the set at 5–6 extras.

Each site's fingerprint is in `site-fingerprints/`. Values below are computed or from loaded stylesheets unless marked "observed visually".

How much to trust each site as a "professional" reference:
- Strong references: linear.app, t3.codes, chatwoot.com, raycast.com.
- Good references with some decorative habits: resend.com (gradient headline text, glow on icons), openbot.run (hero light beam, glass buttons), myturnstone.ai (glass cards, playful illustration).
- Arabic references: salla.com, rewaa.com, maqsam.com. They are strong on Arabic typography and local proof, but salla and rewaa lean on big stat numbers.
- Mixed reference: myclaw.ai. It shows several patterns the bans list targets (gradient headline, emoji icons, repeated icon cards, red stat numbers).

## 1. What they have in common

### 1.1 A restrained palette: neutrals plus one accent
- Backgrounds are plain white (#ffffff: myturnstone, chatwoot, salla, rewaa, maqsam) or near-black (#000000 t3 and resend, #07080a raycast, #08090a linear pricing, #0a0a0a myclaw, #1a1a1a openbot).
- Text is near-black or near-white, never pure saturated color: #14171c, #1c2024, #f5f5f5, #f7f8f8, #f0f0f0, #fafafa.
- Secondary text is a gray step: #60646c, #a3a3a3, #8a8f98, #a1a4a5, #6a6b6c, #dcdcdc, #d4d4d8.
- One accent at most carries the primary action: blue #346bf1 (t3), blue #1875ee (chatwoot), blue #587ff8 (maqsam), teal #00a4a6 (rewaa), dark teal #004956 (salla), red #ff4d4d (myclaw). On the dark developer sites the primary button is simply light on dark: #e5e5e6 (linear), #e6e6e6 (raycast), #f0f0f0 (openbot), or dark on light (#14171c on myturnstone).

### 1.2 Clear type hierarchy with a limited ladder
- Typical ladder on desktop: hero 44–104px, section heading 32–64px, card title 18–24px, body 15–20px, labels 11–14px.
- Linear is the calmest: hero only 44px. OpenBot is the loudest: hero 104px.
- Headings are usually semibold to bold on light sites (600–700) and medium on dark sites (500–600).
- Latin headings use negative letter-spacing, roughly -0.01em to -0.065em (linear -0.44px at 44px, t3 -2.28px at 76px, chatwoot -2.88px at 64px, openbot -6.76px at 104px).
- Arabic sites keep letter-spacing normal (salla, rewaa, myclaw). Maqsam is the exception: -2.33px on its 64px Arabic h1.
- Arabic line-height is more generous: salla h1 72px on 60px (1.2), maqsam h1 83.2px on 64px (1.3), rewaa body 35px on 16px.

### 1.3 The product is the main visual
- myturnstone, openbot, t3, chatwoot, linear, raycast and salla all put a real product interface directly under or beside the hero (observed visually).
- Photos appear where the customer is physical: rewaa uses photos of merchants and shops.
- Illustrations are used as a brand texture (myturnstone characters, chatwoot pixel bands), not as generic clip art.

### 1.4 Structure from spacing and hairlines, not from boxes
- t3 separates sections with a 1px top border (white 8%) and 80px padding.
- Chatwoot uses 1px #ededf0 rules and small radii (6px most common).
- Linear uses hairline borders (0.5px token) and subtle surface steps; only 4 gradient elements and 29 shadow elements.
- Containers are wide and consistent: 1180–1280px on most sites, 1400px on salla and rewaa, about 1344px on the linear homepage.
- Section padding is generous: 80px on t3 and myturnstone desktop, 56px on myturnstone mobile.

### 1.5 One button system per site
- Each site picks one shape and repeats it: pills on linear, openbot, myturnstone, myclaw; 6–10px rounded rectangles on chatwoot, t3, raycast, salla, rewaa, maqsam.
- Usually two levels: one filled primary and one quieter secondary (outline, translucent, or text link).
- Button labels name the action: download, get started, request a demo, start free trial, create your store.

### 1.6 Predictable page structure
A common order (observed visually across the set):
1. Nav (sometimes with an announcement bar)
2. Hero: short headline, one or two lines of explanation, primary action, optional reassurance line
3. Product visual
4. Customer logos or proof
5. Feature sections, each with one idea, alternating text and visual
6. Testimonials or case stories
7. Pricing teaser or plans (sometimes)
8. FAQ (myturnstone, openbot, myclaw)
9. Closing call to action
10. Footer

### 1.7 Specific, concrete copy
- Headlines are short: two to eight words on most sites.
- Explanations name what the product does, which tools it works with, or who it is for.
- Proof is attributable: customer logos, review ratings, named testimonials, real user posts.

### 1.8 Low to medium motion
- Motion is mostly entrance fades and slides, small UI animations inside product mockups, and logo marquees.
- Linear and t3 are the quietest. Turnstone and OpenBot animate characters and icons. None of the strong references uses an animated gradient background behind content (observed visually).

## 2. What makes each site distinct

| Site | Distinctive trait |
|---|---|
| myturnstone.ai | Playful illustration world, giant wordmark hero (176px), handwritten notes, floating glass pill nav |
| openbot.run | Very large tight headline (104px, -6.76px), interactive product preview, pastel team cards on dark |
| t3.codes | Minimal black page, hairline section rules, one blue accent, dry developer humor, shortest page |
| chatwoot.com | Light SaaS layout, bold display headings (Haskoy), small radii, tabbed product screenshots, pixel-art bands |
| myclaw.ai/ar | Arabic RTL dark page, red accent, gradient headline line, many card grids |
| linear.app | Quiet monochrome precision, moderate 44px hero, left-aligned layout, two-tone headings |
| resend.com | Serif display headlines (Domaine Display Narrow), editorial black canvas, code panels |
| raycast.com | One dramatic hero artwork, realistic macOS windows, named gray scale, compact buttons |
| salla.com | Arabic, teal and mint brand family, alternating feature rows with checklists, local partner logos |
| rewaa.com | Arabic, light-weight large headings (300), merchant photography, sector search |
| maqsam.com | Arabic and English with one font (Almarai), multi-color headline words, capability grids, quote-based pricing |

## 3. What none of the strong references do
Observed across linear, t3, chatwoot, raycast, and mostly the others:
- No emoji used as icons in headings or navigation. Only myclaw uses emoji as icons (10 emoji characters counted); raycast has 3 emoji inside product mockup content.
- No grid of identical cards with icons, titles and soft shadows as the default way to present features. Features are shown with product visuals, rows, or splits.
- No purple-to-blue gradient backgrounds. Gradients that exist are subtle surface shading or, on resend and myclaw, gradient text.
- No rainbow of colored pill badges. Pills appear at most once or twice (announcement pill, availability pill).
- No walls of centered text. Text blocks are short; heroes are centered on some sites and left-aligned on linear and resend.
- No stock illustrations of abstract people or 3D blobs standing in for the product.
- No more than one or two competing primary buttons in the hero.
- No auto-playing decorative motion behind text.

## 4. Arabic-specific findings
- Direction: salla (`lang="ar-SA"`), rewaa (`lang="ar"`), myclaw (`lang="ar"`) and maqsam Arabic (`lang="ar"`) all set `dir="rtl"`. No horizontal overflow on mobile for any of them.
- Fonts: Ping AR + LT (salla), Noto Kufi Arabic (rewaa), Almarai (maqsam, both languages). MyClaw's Latin heading font lacks Arabic glyphs, so Arabic fell back to a system font on the Linux box.
- Letter-spacing: normal on salla, rewaa and myclaw. Maqsam applies negative tracking to Arabic headings.
- Mixing Latin product names inside Arabic sentences is common (myclaw, salla). Whether those names are isolated with `bdi` or `dir` attributes: غير مؤكد (not inspected at markup level).
- Numbers: salla and rewaa show Latin digits in stats; maqsam Arabic shows Arabic-Indic digits in its percentage (٩٩.١٪) (computed text). Pricing on rewaa shows the riyal symbol next to prices (observed visually).

## 5. Principles carried into the Skill
1. Neutral base, one accent, accent reserved for the primary action.
2. Hierarchy through a short type ladder plus contrast and weight, not through size alone.
3. Show the real product (or real photos of the customer's world) instead of decoration.
4. Build structure with spacing, alignment and hairlines; use cards only when items are truly parallel and self-contained.
5. Keep one button system, one idea per section, specific copy, and quiet motion.
