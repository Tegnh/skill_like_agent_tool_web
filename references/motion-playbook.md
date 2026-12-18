# Motion & Micro-Interaction Playbook (60fps vanilla CSS/JS)

Copy-ready motion modules with no external libraries. Choose a tier first, then use only the modules that tier allows. "Where appropriate" is not a rule: the tables below are.

Rules for every module and tier:
- Loops, scroll and pointer effects animate `transform` and `opacity` only. One-shot hover/focus state changes may also use `color`, `background-color`, `border-color`, `box-shadow` (≤ 200ms). Never `transition: all`.
- Respect `@media (prefers-reduced-motion: reduce)`: no loops, no transforms, content visible immediately.
- Pointer effects (tilt, spotlight, mouse parallax, grid hover) run only when `window.matchMedia('(hover: hover) and (pointer: fine)').matches`.
- `<canvas>`: `pointer-events: none`, `aria-hidden="true"`, `devicePixelRatio` capped at 2.
- Enforced by `scripts/audit.py` gates G16–G20 (see `quality-gates.md`).

## 1. Choosing the tier (deterministic)

Walk the questions in order; the first "yes" decides. State the result in one line before writing code, for example: `Motion: Tier 2 (light SaaS)`. If the user names a tier or says "minimal" / "بدون حركة", that wins.

1. Is the product infrastructure, data, finance, legal, health, government, or did the user ask for a serious/minimal look? → **Tier 1**
2. Is the theme light? → **Tier 2**
3. Dark theme and a developer tool, CLI or open-source project? → **Tier 3A**
4. Dark theme and an AI-agent, consumer AI or creative product? → **Tier 3B**
5. Still unsure → **Tier 1**

## 2. Tier budgets (hard limits)

| | Tier 1 Crisp Telemetry | Tier 2 Tactile Light | Tier 3A Kinetic Dev | Tier 3B Cosmic Aurora |
|---|---|---|---|---|
| Typical template | `light-editorial`, `dark-product`, `arabic-services-rtl` | `light-interactive-mosaic` (or Tier 1 templates + modules) | `dark-product` + modules | `dark-aurora-rtl` |
| A. Scroll reveal | yes, no stagger, translate ≤ 12px | yes, stagger step 65ms, cap 320ms | same as Tier 2 | same as Tier 2 |
| B. Card tilt + cursor spotlight | no | yes, ≤ 6 cards, tilt ≤ 5°, spotlight alpha ≤ 0.14 | same as Tier 2 | same as Tier 2 |
| C. Floating icons with mouse parallax | no | no | yes: 4–6 icons, pointer depth ≤ 16px, bob ≤ 6px, hidden below 820px | no |
| D. Tab crossfade | yes (opacity only) | yes, 280ms | yes | yes |
| Ambient canvas (grid/mosaic) | no | max 1, hero only, idle alpha ≤ 0.3 (full-page grid ≤ 0.08) | max 1, alpha ≤ 0.08 | no |
| Focal light canvas (aurora/laser) | no | no | no | exactly 1, hero only |
| Static tilted proof chips (`rotate` ±3°) | no | ≤ 2 | ≤ 2 | ≤ 2 |
| Continuous `requestAnimationFrame` loops | 0 | 0 (hover trail may run only while cells decay) | ≤ 1 | ≤ 1 |
| Scroll-linked parallax | banned | banned | banned | banned |

**Parallax defined:** a decorative element that moves at a different rate from the pointer or scroll. Only module C in Tier 3A may do it, with the limits above. Scroll-linked parallax is banned in every tier.

## 3. Kinetic layers (`kinetic-animations.md`) per tier

| Layer | Tier 1 | Tier 2 | Tier 3A | Tier 3B |
|---|---|---|---|---|
| 1. Grid ripple canvas (`interactive-grid-ripple.md`) | no | yes (counts as the ambient canvas) | yes (counts as the ambient canvas) | no |
| 2. Cosmic aurora + halftone | no | no | no | yes (the focal canvas) |
| 3. Sticky scroll-stacking cards | no | max 1 section | max 1 section | max 1 section |
| 4. Stepped wave footer | no | no | yes | yes, only if Layer 2 is not used |

Never combine more than two layers on one page.

## 4. Module durations and distances

| Module | Duration | Distance / angle | Easing |
|---|---|---|---|
| A reveal | 550ms (Tier 1: 200ms) | translate Y 18px (Tier 1: 12px) | `cubic-bezier(0.22, 1, 0.36, 1)` |
| B tilt | 250ms return | ≤ 5° | `ease` |
| C float | continuous | depth ≤ 16px, bob ≤ 6px | lerp 0.08 |
| D tab | 280ms | translate Y 8px | `ease` |

---

## 5. Modules

### Module A: Scroll reveal (all tiers)
Add `data-tier="1"` (or 2, 3) on `<html>`. Tier 1 uses 12px / 200ms and no stagger.

```css
:root { --reveal-y: 18px; --reveal-ms: 550ms; }
:root[data-tier="1"] { --reveal-y: 12px; --reveal-ms: 200ms; }
.reveal {
  opacity: 0;
  transform: translate3d(0, var(--reveal-y), 0);
  transition: opacity var(--reveal-ms) cubic-bezier(0.22, 1, 0.36, 1),
              transform var(--reveal-ms) cubic-bezier(0.22, 1, 0.36, 1);
}
.reveal.is-visible { opacity: 1; transform: translate3d(0, 0, 0); }
@media (prefers-reduced-motion: reduce) {
  .reveal { opacity: 1; transform: none; transition: none; }
}
```

```js
function initReveal() {
  const els = document.querySelectorAll('.reveal');
  if (window.matchMedia('(prefers-reduced-motion: reduce)').matches) {
    els.forEach((el) => el.classList.add('is-visible'));
    return;
  }
  const step = Number(document.documentElement.dataset.tier) === 1 ? 0 : 65;
  const io = new IntersectionObserver((entries) => {
    let batch = 0;
    entries.forEach((entry) => {
      if (!entry.isIntersecting) return;
      const delay = Math.min(batch++ * step, 320);
      setTimeout(() => entry.target.classList.add('is-visible'), delay);
      io.unobserve(entry.target);
    });
  }, { threshold: 0.12 });
  els.forEach((el) => io.observe(el));
}
```

### Module B: Card tilt + cursor spotlight (Tier 2, 3A, 3B; at most 6 cards)

```css
.interactive-card {
  position: relative;
  overflow: hidden;
  transform-style: preserve-3d;
  transition: transform 0.25s ease, border-color 0.2s ease;
}
.interactive-card::after {
  content: '';
  position: absolute;
  inset: 0;
  pointer-events: none;
  background: radial-gradient(300px circle at var(--mx, 50%) var(--my, 50%),
              var(--spotlight-color, rgba(59, 130, 246, 0.12)), transparent 70%);
  opacity: 0;
  transition: opacity 0.2s ease;
}
.interactive-card:hover::after { opacity: 1; }
```

```js
function initCardPointerFX() {
  const reduced = window.matchMedia('(prefers-reduced-motion: reduce)').matches;
  const finePointer = window.matchMedia('(hover: hover) and (pointer: fine)').matches;
  if (reduced || !finePointer) return;

  document.querySelectorAll('.interactive-card').forEach((card) => {
    card.addEventListener('pointermove', (e) => {
      const rect = card.getBoundingClientRect();
      const x = e.clientX - rect.left;
      const y = e.clientY - rect.top;
      card.style.setProperty('--mx', `${x.toFixed(1)}px`);
      card.style.setProperty('--my', `${y.toFixed(1)}px`);
      const rx = ((y / rect.height) - 0.5) * -5;   // max 2.5° each way = 5° total range
      const ry = ((x / rect.width) - 0.5) * 5;
      card.style.transform = `perspective(800px) rotateX(${rx.toFixed(2)}deg) rotateY(${ry.toFixed(2)}deg) translateY(-2px)`;
    }, { passive: true });
    card.addEventListener('pointerleave', () => { card.style.transform = ''; });
  });
}
```

### Module C: Floating icons with mouse parallax (Tier 3A only; 4–6 icons)
Markup: `<span data-float data-depth="14" data-rotate="-6">…</span>`; depth ≤ 16.

```css
@media (max-width: 819px) { [data-float] { display: none; } }
```

```js
function initFloatingParallax(selector = '[data-float]') {
  const reduced = window.matchMedia('(prefers-reduced-motion: reduce)').matches;
  const finePointer = window.matchMedia('(hover: hover) and (pointer: fine)').matches;
  const items = Array.from(document.querySelectorAll(selector));
  if (!items.length || reduced) return;

  let tx = 0, ty = 0, cx = 0, cy = 0;
  if (finePointer) {
    window.addEventListener('pointermove', (e) => {
      tx = (e.clientX / window.innerWidth) - 0.5;
      ty = (e.clientY / window.innerHeight) - 0.5;
    }, { passive: true });
  }
  function tick(now) {
    cx += (tx - cx) * 0.08;
    cy += (ty - cy) * 0.08;
    items.forEach((el, idx) => {
      const depth = Math.min(Number(el.dataset.depth || 16), 16);
      const rot = Number(el.dataset.rotate || 0);
      const bob = Math.sin(now * 0.0014 + idx * 1.4) * 6;
      el.style.transform = `translate3d(${(cx * depth).toFixed(2)}px, ${(cy * depth + bob).toFixed(2)}px, 0) rotate(${rot}deg)`;
    });
    requestAnimationFrame(tick);
  }
  requestAnimationFrame(tick);
}
```

### Module D: Tab crossfade (all tiers)
Panels share one grid cell, so the crossfade is real (a `display: none` swap cannot animate).

```css
.tab-panels { display: grid; }
.tab-panel {
  grid-area: 1 / 1;
  opacity: 0;
  visibility: hidden;
  transform: translate3d(0, 8px, 0);
  transition: opacity 0.28s ease, transform 0.28s ease, visibility 0s linear 0.28s;
}
.tab-panel.is-active {
  opacity: 1;
  visibility: visible;
  transform: translate3d(0, 0, 0);
  transition-delay: 0s;
}
@media (prefers-reduced-motion: reduce) {
  .tab-panel, .tab-panel.is-active { transition: none; transform: none; }
}
```

```js
function initTabs(root) {
  const tabs = root.querySelectorAll('[role="tab"]');
  const panels = root.querySelectorAll('.tab-panel');
  tabs.forEach((tab, i) => tab.addEventListener('click', () => {
    tabs.forEach((t, j) => t.setAttribute('aria-selected', String(i === j)));
    panels.forEach((p, j) => p.classList.toggle('is-active', i === j));
  }));
}
```
