# Anti-patterns: the bans list

This is the core of the Skill. Each item says what is banned, why it makes a page look AI-generated or cheap, the concrete alternative, and which reference sites support the rule.

Evidence labels:
- "computed" or no label: from computed styles or loaded stylesheets.
- "observed visually": judged from screenshots.
- Site fingerprints: `site-fingerprints/`.

Severity:
- **Ban**: never do this.
- **Avoid**: only with a clear reason tied to the brand, and never as a default.

---

## A. The required bans

### A1. Emoji used as icons in tabs, headings, lists or cards — Ban
**Why:** Emoji render differently on every OS, carry a casual tone, and are a well-known marker of template or AI output. They also break alignment because their size and baseline vary.
**Evidence:** 10 of 11 sites have no emoji used as UI icons. Linear, t3, chatwoot, openbot, resend, salla and rewaa counted 0. MyClaw is the exception: emoji such as ✉ 📄 📝 📈 ⚡ 🧠 appear in its skill cards (emoji count 10).
**Alternative:**
- Use one consistent icon set of simple line or solid SVG icons (for example Lucide, Phosphor or Tabler), all the same stroke width and size (16–20px inline, 24px in feature rows).
- Or use no icons at all: a short bold lead-in phrase, a number, or a hairline is often clearer.
- Icons inherit `currentColor` and use the text or accent color, not multiple colors.

### A2. Everything inside identical rounded cards with soft shadows — Ban
**Why:** When every piece of content sits in the same rounded box, nothing has priority. The page becomes a wall of boxes and looks like a component-library demo.
**Evidence:** t3 separates sections with 1px rules and spacing, with only 8 shadow elements on the page. Linear has 29 shadow elements and uses hairline borders and surface steps. Chatwoot uses 1px #ededf0 dividers and small 6px radii. MyClaw and maqsam use repeated grids of similar cards (observed visually).
**Alternative:**
- Lay features out as rows or two-column splits: text on one side, product visual on the other (salla, chatwoot, linear; observed visually).
- Separate sections with whitespace and hairlines.
- Use cards only for items that are truly parallel and self-contained, such as pricing plans or testimonials, and vary the layout between sections.
- If a surface needs separation, prefer a 1px border or a small background step over a shadow.

### A3. Colored pills and badges everywhere — Ban
**Why:** Pills in many colors compete with the content and make the page look like a dashboard of tags.
**Evidence:** On the reference sites a pill appears rarely: an announcement pill above the hero (chatwoot, openbot, raycast), or a small availability pill (openbot). Maqsam puts small pill eyebrow labels above section headings (observed visually), which is a habit to avoid repeating.
**Alternative:**
- At most one small announcement pill per page, near the hero.
- Section labels, if needed, are plain small text in the muted color or uppercase with slight tracking (linear logo caption: 12px uppercase, #62666d).
- Status in product mockups can use small labels, but marketing sections should not.

### A4. Huge colored numbers in stat cards with no real meaning — Ban
**Why:** Invented or decorative numbers ("10x", "99%", "500+") without a source look like filler and reduce trust. AI-generated pages often add a row of three big numbers by default.
**Evidence:** MyClaw shows red stats at 36px weight 800 (computed). Maqsam uses gradient percentage rings (observed visually). Salla and rewaa show large numbers, but they are business figures tied to the company (store counts, sales, customers) and set in the brand or neutral color, not in random accent colors.
**Alternative:**
- Show numbers only if they are real, specific and can be sourced. Put the source or context next to them.
- Prefer customer logos, named testimonials, or a concrete product screenshot as proof.
- If numbers are used, set them in the text color or the single brand color, at a size close to section headings, in a simple row without cards.

### A5. Heavy filter panels inside boxes — Ban (for marketing pages)
**Why:** Filter sidebars and boxed filter bars belong to apps and catalogs. On a landing page they add clutter and look like a copied admin template.
**Evidence:** None of the reference marketing pages has a boxed filter panel. Raycast has category tabs above its extension carousel, shown as a simple segmented control (observed visually). Rewaa offers a single search field for business sectors (computed: pill input).
**Alternative:**
- Use simple tabs or a segmented control without a surrounding box.
- Or split content into separate sections or pages instead of filtering.

### A6. Purple-to-blue gradients, glow, glassmorphism, animated backgrounds — Ban as defaults
**Why:** These effects are the most recognizable signatures of AI-generated landing pages. They pull attention away from the product and often hurt text contrast.
**Evidence:** Linear has only 4 gradient elements. T3 has 1. Rewaa has 0 and salla has 1. Glow and gradient text do appear on some sites: myclaw (gradient headline, gradient-shift and shimmer keyframes), resend (gradient headline text, glow on 3D icons; observed visually), openbot (hero light beam and button glow; observed visually). Glass appears on secondary buttons and chips on openbot and myturnstone (backdrop blur 14–24px).
**Alternative:**
- Flat backgrounds: white, off-white, or near-black.
- Solid buttons with high contrast.
- Depth from hairline borders and small surface steps.
- If the brand has a gradient, use it once, in a controlled place, and never behind body text.
**Exception:** a translucent blurred nav bar on scroll is common and acceptable (chatwoot, linear).

### A7. Big dense text with no hierarchy — Ban
**Why:** When the headline, subheading and paragraph are all large and heavy, the reader cannot tell what matters.
**Evidence:** Reference sites use a clear ladder. Example, myturnstone: 44px section heading, 22px copy, 14px labels. Linear: 44px hero, 32px sections, 15px body, 12px captions. T3: 76px hero, 48px sections, 18–19px muted copy.
**Alternative:**
- Use a short ladder of 4–5 sizes, with clear jumps between levels (about 1.25–1.5x).
- Use weight and color contrast: headings in the strong text color, body in the muted color.
- Keep paragraphs short: 1–3 lines in hero and feature intros.
- Limit line length for body text to about 60–75 characters.

### A8. Bidi errors when mixing Arabic and English — Ban
**Why:** The Unicode bidi algorithm decides the order of neutral characters (such as `&`, `+`, `/`, brackets, punctuation) from the surrounding text. Inside an Arabic paragraph, a Latin phrase with `&` can be reordered, so the `&` or other symbols appear in the wrong place or look garbled. The brief's example is "Copilot Studio & Microsoft Copilot" inside Arabic text. Brackets and trailing punctuation around Latin text are also commonly displaced.
**Rules:**
1. Set the page direction once: `<html lang="ar" dir="rtl">` for Arabic pages, `<html lang="en" dir="ltr">` for English pages. The Arabic reference sites do this (salla `ar-SA`, rewaa `ar`, myclaw `ar`, maqsam Arabic `ar`, all with `dir="rtl"`).
2. Wrap every Latin product name, brand, acronym, URL, email, file name or code token inside Arabic text in `<bdi>`: `<bdi>Copilot Studio & Microsoft Copilot</bdi>`. `<bdi>` isolates its content, so neutral characters inside keep their own order.
3. For a longer Latin phrase or a Latin sentence inside Arabic, use `<span dir="ltr">…</span>` or `<bdi dir="ltr">`.
4. In CSS, apply isolation to mixed inline runs where markup cannot be changed: `.mixed { unicode-bidi: isolate; }`. Use `unicode-bidi: isolate` rather than `bidi-override`, which forces order and breaks text.
5. Isolate numbers with units, prices, percentages, phone numbers and dates that contain symbols: `<bdi>+966 11 000 0000</bdi>`, `<bdi>50%</bdi>` when the percent sign moves.
6. Use CSS logical properties (`margin-inline-start`, `padding-inline`, `inset-inline-end`, `text-align: start`) instead of left/right, so layouts mirror correctly.
7. Mirror directional icons (arrows, chevrons) in RTL with a transform or a separate icon; do not mirror logos, check marks or media controls.
8. Never fix bidi problems by inserting invisible characters by hand unless there is no markup option; prefer `<bdi>`.
9. Test every mixed string visually on desktop and mobile, including headings, buttons, tables and footers.

**Example:**
```html
<!-- Wrong: neutral "&" can be reordered inside RTL -->
<p>ندعم Copilot Studio & Microsoft Copilot و أدوات أخرى.</p>

<!-- Right -->
<p>ندعم <bdi>Copilot Studio &amp; Microsoft Copilot</bdi> وأدوات أخرى.</p>
```

**Checklist for bidi:**
- [ ] `dir` and `lang` set on `<html>`.
- [ ] Every Latin name or phrase inside Arabic wrapped in `<bdi>`.
- [ ] Symbols (& + / % brackets) next to Latin text display in the right order.
- [ ] Punctuation at the end of mixed sentences sits on the correct side.
- [ ] Logical properties used for spacing and alignment.

### A9. Empty marketing phrases — Ban
**Why:** Phrases like "ثورة في عالم…", "مدعوم بالذكاء الاصطناعي", "حلول مبتكرة", "نرتقي بأعمالك", "revolutionize", "next-generation", "seamless", "unlock the power of" say nothing specific. They could describe any company.
**Evidence:** Reference headlines say what the product is or does, in plain words: a category plus audience (chatwoot), a short description of the tool (t3, resend), a concrete promise (linear). Chatwoot does show an "AI powered" style label (computed text), which is the kind of label to avoid.
**Alternative:**
- Say what the product or service does, for whom, and what changes for them.
- Replace claims with specifics: numbers with sources, named integrations, time saved in a described task, a concrete feature.
- Arabic: write natural, direct Arabic. Avoid translated hype.
**Bad → better (generic examples, not taken from any site):**
- "ثورة في عالم المحاسبة" → "إقفال شهري وتقارير ضريبية لمكتبك، في مكان واحد"
- "مدعوم بالذكاء الاصطناعي" → "يصنّف الفواتير ويقترح الحساب المحاسبي لكل فاتورة"
- "Next-generation seamless platform" → "Send transactional email from your app with one API call"

---

## B. Additional anti-patterns observed during browsing

### B1. Gradient text on headlines — Avoid
Resend and myclaw fill headline text with gradients (computed background-clip). Linear, t3, chatwoot, raycast, salla and rewaa use solid text colors. **Alternative:** solid text; emphasize with weight, or with a muted second line (linear two-tone headings, observed visually).

### B2. Multi-colored words inside one headline — Avoid
Maqsam colors parts of its hero headline gray, black and red (computed and observed visually). **Alternative:** one color for the headline; if emphasis is needed, use one accent word at most.

### B3. Decorative light beams, glows and background wordmarks — Avoid
Openbot has a vertical light beam and glowing nav buttons; myclaw has a large faint wordmark overlapping the nav area (observed visually). **Alternative:** keep the hero background plain and let the product visual carry interest.

### B4. Negative letter-spacing on Arabic text — Ban
Maqsam applies -2.33px letter-spacing to its 64px Arabic h1 (computed). Arabic letters connect; tightening can distort joins. Salla, rewaa and myclaw keep Arabic letter-spacing normal. **Alternative:** `letter-spacing: normal` for Arabic; use size, weight and line-height for hierarchy.

### B5. Line-height smaller than the font size on large Arabic headings — Avoid
Rewaa's 120px Arabic h1 has line-height 80px (computed). Tight leading can clip ascenders, descenders or diacritics when text wraps. **Alternative:** Arabic headings at about 1.2–1.4 line-height (salla 1.2, maqsam 1.3).

### B6. Latin-only fonts that fall back for Arabic — Ban
MyClaw's heading font (Aeonik) lacks Arabic glyphs, so Arabic fell back to a system font on the test machine (platform-font check). **Alternative:** choose a font family with Arabic support for Arabic pages (Ping AR + LT on salla, Noto Kufi Arabic on rewaa, Almarai on maqsam), and set a sensible Arabic fallback.

### B7. Overuse of glass and backdrop blur on cards and buttons — Avoid
Myturnstone uses glass cards (blur 14px) and a glass nav; openbot uses glass secondary buttons (blur 16–20px). **Alternative:** solid surfaces; keep blur for sticky nav bars only.

### B8. Low-contrast gray text for important copy — Avoid
Rewaa uses #919191 for some body text on white; raycast uses #6a6b6c for secondary text on near-black (computed). **Alternative:** keep body text at WCAG AA contrast (4.5:1 for normal text). Use lighter grays only for captions and meta text.

### B9. Repeating the same call-to-action button after every section — Avoid
Salla repeats its primary button under most feature rows (observed visually). **Alternative:** one primary CTA in the hero, contextual links in sections, and one closing CTA.

### B10. Overlays that cover hero content — Ban
Salla's cookie banner overlaps the bottom of the hero (observed visually). **Alternative:** compact banners placed so they do not cover the headline, buttons or product visual; test on mobile.

### B11. Decorative stat graphics (gradient rings, progress circles) — Avoid
Maqsam shows percentage rings with gradient strokes (observed visually). **Alternative:** plain numbers with labels, or no stats.

### B12. Many unequal tiles (bento grids) for similar content — Avoid
Openbot, myclaw and maqsam use bento-style grids (observed visually). When every tile has similar content, the uneven sizes look arbitrary. **Alternative:** use a bento only when one item is genuinely more important and has a richer visual; otherwise use equal rows or splits.

### B13. Default browser link color leaking into buttons — Ban (implementation defect)
On salla and maqsam some `<a>` elements compute to the browser default #0000ee because the visible color is on inner elements (computed). This is fine visually there, but generated code should set link and button colors explicitly. **Alternative:** set `color` on `a` and button elements, and reset default link styles.

### B14. Placeholder or meaningless content — Ban
Lorem ipsum, "Feature 1", fake logos, fake testimonials, and dummy charts. None of the reference sites show placeholder content. **Alternative:** write real copy for the business; if facts are unknown, write neutral copy that does not invent numbers, names or quotes.

### B15. Too many font families or weights — Avoid
Reference sites use one family (linear, t3, raycast, rewaa, maqsam) or two with clear roles (chatwoot: display + body; resend: serif display + sans + mono for code). **Alternative:** at most two families plus an optional mono for code; two or three weights.

### B16. Inconsistent radii and button shapes — Ban
Each reference site repeats one button shape. **Alternative:** define radius tokens (for example 6–8px for controls, 12–16px for panels, or pills) and use them consistently.

### B17. Centered everything — Avoid
Centering every heading, paragraph and list makes pages monotonous. Linear and resend use left-aligned heroes (observed visually). **Alternative:** center only short hero or closing sections; align feature text to the start edge.

### B18. Scroll animations on every element — Avoid
Rewaa applies fadeInUp to 33 elements. Mild, but repeating entrance animations everywhere slows reading. **Alternative:** animate at most the hero and maybe one key visual; respect `prefers-reduced-motion`.

---

## C. Quick check before delivery
- [ ] No emoji used as icons.
- [ ] No repeated identical cards with soft shadows as the default layout.
- [ ] At most one pill/badge, and it has a purpose.
- [ ] No decorative or unsourced big numbers.
- [ ] No boxed filter panels.
- [ ] No purple-blue gradients, glow, glass cards or animated backgrounds.
- [ ] Clear hierarchy: heading, subheading, body, label are visibly different.
- [ ] Arabic pages: `dir="rtl"`, Arabic-capable font, normal letter-spacing, mixed Latin isolated with `<bdi>`.
- [ ] No empty hype phrases.
- [ ] Real content only: no placeholders, fake logos or fake quotes.
- [ ] Consistent buttons, radii and spacing.
- [ ] Body text meets contrast requirements.
- [ ] Mobile: no horizontal overflow, no overlay covering content.
