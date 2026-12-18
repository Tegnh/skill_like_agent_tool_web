# Quality gates: measurable definitions

Words like "high-craft", "optical depth" and "AI-slop" are **not** acceptance criteria. This file replaces them with numbers. A page is delivered only when every automated gate passes and the manual checklist has zero hits.

Run the automated part:

```bash
python scripts/audit.py path/to/index.html        # exit code 1 on any FAIL
```

Thresholds live in `scripts/audit.py` (`T = {...}`); this table mirrors them. Change both together.

## 1. Automated gates (`scripts/audit.py`)

| ID | Gate | Threshold | Why |
|---|---|---|---|
| G1 | Console errors (desktop + mobile) | 0 | broken script or asset |
| G2 | Horizontal overflow at 1440px and 390px | none | mobile layout break |
| G3 | Text contrast | ≥ 4.5:1 normal; ≥ 3:1 large (≥ 24px, or ≥ 18.66px bold) | WCAG AA |
| G4 | Chromatic hue families (saturation > 25%, in ≥ 3 elements) | ≤ 2 (accent + one optional) | "one accent" rule |
| G5 | Distinct computed font sizes (desktop) | ≤ 8 | short type ladder |
| G6 | Font families (first family of each stack) | ≤ 3 (sans, display/serif, mono) | one type system |
| G7 | Distinct corner radii, excluding 0, pills, circles | ≤ 4 | one radius family |
| G8 | Emoji characters in the page | 0 | no emoji icons |
| G9 | Gradient text (`background-clip: text`) | ≤ 1 element, inside `<h1>` | single focal phrase |
| G10 | Colored glow (`box-shadow` blur ≥ 24px, saturation > 35%) and `filter: blur()` ≥ 40px | 0 | glow comes from one canvas only |
| G11 | `<canvas>` count; pointer events | ≤ 2; all `pointer-events: none` | decorative layers never block clicks |
| G12 | Buttons in the first viewport outside header (heuristic, WARN only) | ≤ 2 | one primary + one secondary |
| G13 | Mobile (390px) height of non-inline links and buttons | ≥ 40px | touch targets |
| G14 | `lang="ar"` pages: `dir="rtl"`; Latin runs outside `<bdi>`/`<code>` | `rtl`; 0 bare runs | Arabic RTL hygiene |
| G15 | `body` computed `overflow-x`; `html` | `clip`; not hidden/scroll/auto | keeps `position: sticky` working |
| G16 | Transitions | only state properties (`color`, `background-color`, `border-color`, `opacity`, `transform`, `box-shadow`, `fill`, `stroke`, `visibility`); each ≤ 600ms; never `all` | no layout thrash |
| G17 | `@keyframes` properties | `transform`, `opacity`, `translate`, `rotate`, `scale` only | compositor-only animation |
| G18 | `prefers-reduced-motion: reduce` handled when any transition, animation or canvas exists | present (CSS or JS) | accessibility |
| G19 | Pointer-tracking JS (`pointermove`/`mousemove`) gated by `(hover: hover) and (pointer: fine)` | present | no tilt/spotlight on touch |
| G20 | Canvas `devicePixelRatio` capped | `Math.min(devicePixelRatio, 2)` | GPU cost |

`SKIP` means the gate does not apply (no canvas, page not Arabic). `WARN` means look at it by hand; it never blocks.

## 2. Manual checklist (zero hits to deliver)

Each item is a yes/no question a second reviewer would answer the same way.

| ID | Hit if… |
|---|---|
| M1 | Any section is a grid of 3+ identical bordered cards with the same icon-title-sentence pattern, and it is not pricing |
| M2 | Any number, logo, rating, testimonial or customer name is not provided by the user or verifiable |
| M3 | The hero has no real visual (product UI, screenshot, deliverable, photo) |
| M4 | A visitor cannot say what it is and who it is for from the hero alone (5-second test) |
| M5 | Copy contains a phrase from the "bad" column of the tables in `copywriting-ar-en.md`, or any claim with no specific object (who, what, how much) |
| M6 | A reference site's logo, copy, character or illustration was reused |
| M7 | Arabic page mixes digit systems, or riyal format does not follow the page language (`arabic-rtl.md` §5, §7) |
| M8 | The stated Motion Tier (see `motion-playbook.md`) does not match what the page actually runs |

## 3. Definitions that replace the vague terms

- **AI-slop** = the page hits any of: G8, G9 (more than one), G10, M1, M2, M5. Nothing more, nothing less.
- **High-craft** = every automated gate PASS (or SKIP) and M1–M8 all clear.
- **Optical depth** = at most three visual layers: (1) page background, (2) surface separated by a 1px border or a background step, (3) one focal layer, either a single canvas light source or at most two static tilted proof chips. No stacked drop shadows; `box-shadow` is `none` or one shadow with alpha ≤ 0.08 and blur ≤ 8px.
- **Distinctive** = the template's hero visual, section order and copy were changed (the fingerprint of the chosen reference is used for principles only, never copied).

## 4. How to read results

1. Fix every FAIL. Do not raise a threshold to make a page pass; if a gate is wrong for a legitimate reason, say which gate and why in the delivery note.
2. Keep the audit output with the page (`--json`), so a reviewer can compare.
3. G3 skips text over images/gradients: check those spots visually at 1440 and 390.
