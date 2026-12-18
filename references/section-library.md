# Section library

How to build each section of a marketing page so it looks like a real company made it. Patterns come from the reference sites (`site-fingerprints/`, `shared-analysis.md`). Examples are original; no copy is taken from any site.

General rules:
- One idea per section.
- Vary the layout between sections: don't repeat the same grid of cards.
- Give each section a heading that says something specific. Optional short intro of one or two lines.
- Keep section padding consistent (about 80–96px desktop, 56px mobile).

## 1. Header / navigation
**Build:** logo or wordmark at the start edge, 3–6 links, one small primary button at the end. Height 60–76px. Optional thin bottom border.
**Avoid:** many menu levels, colored buttons for every link, emoji.
**Reference:** linear (64px header token), chatwoot (61px, bottom border #ededf0).

## 2. Hero
**Build:**
- Headline: what the product or service is, for whom, or the main outcome. 4–10 words.
- One or two lines explaining how it works or what the customer gets.
- One primary button, optionally one secondary (outline or text link).
- Optional reassurance line under the buttons (for example "no card required", "first call is free") if it is true.
- A real visual: product UI, a screenshot, a real photo of the customer's world, or a useful summary panel (for services).
**Layouts:**
- Centered text with product visual below (t3, openbot, chatwoot; observed visually).
- Text on one side, visual or facts panel on the other (linear, resend left-aligned; salla split; observed visually).
**Avoid:** giant text without a clear message, gradient text beyond one phrase in the `<h1>`, abstract 3D blobs, three or more buttons, a row of badges.

## 3. Product section
**Build:** show the product doing its job: a dashboard, a workflow, a code sample, or a before/after of a document.
- Frame the visual with a 1px border and modest radius (10–12px).
- Add short captions that explain what is shown.
- For services without software, show a sample deliverable: a report excerpt, a checklist, a schedule.
**Avoid:** fake charts with random numbers, decorative mockups that show nothing.

## 4. Features
**Build options:**
- Alternating rows: text on one side, visual on the other, sides swapping each row (salla, observed visually).
- Ruled list: each feature is a row with a title and a description, separated by hairlines (used in the light editorial template).
- Split: one large feature with a visual, plus a short list of supporting points.
**Copy:** feature titles are short and specific; descriptions say what the user can do.
**Avoid:** six identical cards with icons, emoji icons, colored pills on each card.

## 5. Social proof
**Build:**
- Customer logos in one grayscale row, with a small caption (linear, chatwoot, resend; observed visually).
- Testimonials with name, role and company; short quotes.
- Case stories with a concrete result, if real.
**Rule:** never invent logos, quotes, customer counts or ratings. If the user has no proof yet, leave the section out or replace it with facts about the offer (what is delivered, timelines, guarantees the user confirms).
**Avoid:** big stat cards with unsourced numbers, star ratings without a source.

## 6. Pricing
**Build:**
- 2–4 plans, side by side on desktop, stacked on mobile.
- Plan name, price with period, who it is for, 3–6 key inclusions, one button.
- Separate plans with hairlines or a shared outer border rather than floating shadowed cards.
- For quote-based services, show what's included and a "request a quote" action (maqsam pricing, observed visually).
- Arabic: format the riyal consistently (see `arabic-rtl.md`).
**Avoid:** "most popular" badges on every plan, long feature matrices on the landing page.

## 7. FAQ
**Build:** a simple list of questions using `<details>`/`<summary>` or plain question-and-answer pairs, separated by hairlines. 4–8 questions.
**Copy:** answer real objections: price, time, setup, support, data.
**Avoid:** FAQ items inside separate shadowed cards.

## 8. Call to action (closing)
**Build:** one clear sentence and one button, sometimes with a secondary link. Can sit on a contrasting background (dark band on a light site, or the brand color).
**Avoid:** multiple competing actions, hype phrases.

## 9. Footer
**Build:** wordmark, a few link groups or a single row of links, contact details, legal line. Muted colors, smaller text.
**Avoid:** huge link dumps, social icon rows with emoji, newsletter forms that dominate.

## 10. Optional sections
- **How it works:** 3–4 numbered steps in a horizontal row with a top rule (used in the Arabic template).
- **Integrations:** a grid of names with hairlines, or a simple list (dark template).
- **Comparison:** a table with hairlines; keep columns few.
- **Sectors / use cases:** a text list separated by thin vertical rules, or rows.

## Page structure recipes
**SaaS landing page:** header → hero with product UI → logos (if real) → 3 feature rows → integrations → pricing → FAQ → closing CTA → footer.
**Services company:** header → hero with facts panel → services (ruled list) → sectors → process steps → pricing or packages → FAQ → contact CTA → footer.
**Startup (bilingual):** header with language switch → hero → problem/solution → product → how it works → early access CTA → footer.
