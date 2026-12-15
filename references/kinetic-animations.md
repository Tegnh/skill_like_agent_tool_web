# Kinetic Web Animations Suite (4-Layer System)

Use this zero-dependency, 60fps `<canvas>` and physics-driven motion system when building interactive landing pages, product showcases, or technical dashboards. Layers can be used individually or combined together.

## Architectural Rules
- **Pointer Transparency:** All decorative `<canvas>` elements MUST use `pointer-events: none` so buttons, links, and text selection remain unobstructed.
- **Layer Stacking (`z-index`):** Keep `#bg-grid-canvas` fixed at `z-index: 0` and primary layout containers (`header`, `main`, `section`, `footer`) at `position: relative; z-index: 1`.
- **Sticky Scroll Safety:** Never set `overflow: hidden` or `overflow-x: hidden` on `html` or `body`, as it disables `position: sticky` for stacking cards. Always use `overflow-x: clip` on `body`.
- **Retina & Accessibility:** Cap `devicePixelRatio` at `2` and disable continuous animation loops when `prefers-reduced-motion: reduce` is active.

---

## Layer 1: Interactive Grid Ripple & Hover Tiles (`#bg-grid-canvas`)

Place immediately after `<body>`. Illuminates grid tiles under the cursor and emits circular ripples on click/tap.

```html
<canvas id="bg-grid-canvas" aria-hidden="true"></canvas>

<style>
  #bg-grid-canvas {
    position: fixed;
    inset: 0;
    width: 100vw;
    height: 100vh;
    z-index: 0;
    pointer-events: none;
  }
</style>

<script>
(() => {
  if (window.matchMedia('(prefers-reduced-motion: reduce)').matches) return;
  const canvas = document.getElementById('bg-grid-canvas');
  if (!canvas) return;
  const ctx = canvas.getContext('2d');

  const CELL_SIZE = 44;
  let cols = 0, rows = 0, dpr = 1;
  let cells = new Float32Array(0);
  const ripples = [];

  function resize() {
    dpr = Math.min(window.devicePixelRatio || 1, 2);
    canvas.width = Math.floor(window.innerWidth * dpr);
    canvas.height = Math.floor(window.innerHeight * dpr);
    ctx.setTransform(dpr, 0, 0, dpr, 0, 0);
    cols = Math.ceil(window.innerWidth / CELL_SIZE) + 1;
    rows = Math.ceil(window.innerHeight / CELL_SIZE) + 1;
    cells = new Float32Array(cols * rows);
  }

  window.addEventListener('resize', resize, { passive: true });
  resize();

  window.addEventListener('pointermove', (e) => {
    const c = Math.floor(e.clientX / CELL_SIZE);
    const r = Math.floor(e.clientY / CELL_SIZE);
    if (c >= 0 && c < cols && r >= 0 && r < rows) {
      cells[r * cols + c] = 1.0;
    }
  }, { passive: true });

  window.addEventListener('pointerdown', (e) => {
    ripples.push({
      x: e.clientX,
      y: e.clientY,
      radius: 0,
      maxRadius: Math.hypot(window.innerWidth, window.innerHeight) * 0.48,
      speed: 14,
      strength: 1.0
    });
  }, { passive: true });

  function render() {
    ctx.clearRect(0, 0, window.innerWidth, window.innerHeight);

    for (let i = ripples.length - 1; i >= 0; i--) {
      const rp = ripples[i];
      rp.radius += rp.speed;
      rp.strength *= 0.965;
      if (rp.radius > rp.maxRadius || rp.strength < 0.02) ripples.splice(i, 1);
    }

    ctx.strokeStyle = 'rgba(15, 23, 42, 0.055)';
    ctx.lineWidth = 1;

    for (let r = 0; r < rows; r++) {
      const y = r * CELL_SIZE;
      const cy = y + CELL_SIZE * 0.5;
      for (let c = 0; c < cols; c++) {
        const idx = r * cols + c;
        let energy = cells[idx];
        cells[idx] *= 0.92;

        const x = c * CELL_SIZE;
        const cx = x + CELL_SIZE * 0.5;

        for (let i = 0; i < ripples.length; i++) {
          const rp = ripples[i];
          const dist = Math.abs(Math.hypot(cx - rp.x, cy - rp.y) - rp.radius);
          if (dist < CELL_SIZE * 1.15) {
            const wave = (1 - dist / (CELL_SIZE * 1.15)) * rp.strength;
            if (wave > energy) energy = wave;
          }
        }

        if (energy > 0.01) {
          ctx.fillStyle = `rgba(2, 132, 199, ${(energy * 0.15).toFixed(3)})`;
          ctx.fillRect(x + 1, y + 1, CELL_SIZE - 2, CELL_SIZE - 2);
        }
        ctx.strokeRect(x + 0.5, y + 0.5, CELL_SIZE, CELL_SIZE);
      }
    }
    requestAnimationFrame(render);
  }
  requestAnimationFrame(render);
})();
</script>
```

---

## Layer 2: Cosmic Purple Laser Aurora & Halftone Dot Matrix (`Hero`)

Features a deep cosmic backdrop (`#090312` to `#230a42`), proximity-reactive halftone dot matrix, white-hot vertical laser beam with violet plasma bloom, curved horizontal sweep, dotted trails, and `window.triggerAuroraPulse()`.

```html
<section class="cosmic-hero">
  <canvas id="aurora-hero-canvas" aria-hidden="true"></canvas>
  <div class="cosmic-hero-content">
    <!-- Hero title, subtitle, and CTA button (onclick="triggerAuroraPulse()") -->
  </div>
</section>

<style>
  .cosmic-hero {
    position: relative;
    overflow: hidden;
    background: radial-gradient(circle at 50% 25%, #230a42 0%, #120624 55%, #090312 100%);
    color: #F8FAFC;
  }
  #aurora-hero-canvas {
    position: absolute;
    inset: 0;
    width: 100%;
    height: 100%;
    pointer-events: none;
    z-index: 0;
  }
  .cosmic-hero-content {
    position: relative;
    z-index: 1;
  }
</style>

<script>
(() => {
  if (window.matchMedia('(prefers-reduced-motion: reduce)').matches) return;
  const canvas = document.getElementById('aurora-hero-canvas');
  if (!canvas) return;
  const ctx = canvas.getContext('2d');

  let w = 0, h = 0, dpr = 1, t = 0, surge = 0;
  const particles = Array.from({ length: 48 }, () => ({
    x: Math.random(),
    y: Math.random(),
    r: 0.8 + Math.random() * 1.8,
    vy: 0.0004 + Math.random() * 0.0008,
    alpha: 0.25 + Math.random() * 0.65
  }));

  window.triggerAuroraPulse = () => { surge = 1.0; };

  function resize() {
    const rect = canvas.parentElement.getBoundingClientRect();
    dpr = Math.min(window.devicePixelRatio || 1, 2);
    w = rect.width;
    h = rect.height;
    canvas.width = Math.floor(w * dpr);
    canvas.height = Math.floor(h * dpr);
    ctx.setTransform(dpr, 0, 0, dpr, 0, 0);
  }
  window.addEventListener('resize', resize, { passive: true });
  resize();

  function render() {
    t += 0.02;
    surge *= 0.94;
    ctx.clearRect(0, 0, w, h);

    const beamX = w * 0.5 + Math.sin(t * 0.7) * 14;
    const baseY = h * 0.76;

    // 1. Reactive Halftone Dot Matrix
    const spacing = 22;
    for (let y = 12; y < h; y += spacing) {
      for (let x = 12; x < w; x += spacing) {
        const dx = Math.abs(x - beamX);
        const dyBase = Math.abs(y - baseY);
        const prox = Math.max(0, 1 - dx / 220) + Math.max(0, 1 - dyBase / 130) * 0.7;
        const alpha = Math.min(0.45, 0.06 + prox * 0.24);
        const radius = 1.4 + Math.min(2.2, prox * 1.6);
        ctx.fillStyle = `rgba(216, 180, 254, ${alpha.toFixed(3)})`;
        ctx.beginPath();
        ctx.arc(x, y, radius, 0, Math.PI * 2);
        ctx.fill();
      }
    }

    // 2. Vertical Laser Glow & Curved Plasma Sweep
    ctx.save();
    ctx.globalCompositeOperation = 'lighter';

    const glowWidth = 110 + surge * 55 + Math.sin(t * 1.6) * 12;
    const grad = ctx.createLinearGradient(beamX - glowWidth, 0, beamX + glowWidth, 0);
    grad.addColorStop(0, 'rgba(168, 85, 247, 0)');
    grad.addColorStop(0.35, 'rgba(192, 38, 211, 0.28)');
    grad.addColorStop(0.5, 'rgba(245, 208, 254, 0.72)');
    grad.addColorStop(0.65, 'rgba(192, 38, 211, 0.28)');
    grad.addColorStop(1, 'rgba(168, 85, 247, 0)');
    ctx.fillStyle = grad;
    ctx.fillRect(beamX - glowWidth, 0, glowWidth * 2, baseY + 30);

    const sweepGrad = ctx.createRadialGradient(beamX, baseY, 10, beamX, baseY, w * 0.45);
    sweepGrad.addColorStop(0, 'rgba(255, 255, 255, 0.92)');
    sweepGrad.addColorStop(0.22, 'rgba(232, 121, 249, 0.55)');
    sweepGrad.addColorStop(0.55, 'rgba(126, 34, 206, 0.18)');
    sweepGrad.addColorStop(1, 'rgba(88, 28, 135, 0)');
    ctx.fillStyle = sweepGrad;
    ctx.beginPath();
    ctx.ellipse(beamX, baseY, w * 0.44, 54 + surge * 18, 0, 0, Math.PI * 2);
    ctx.fill();

    // White-hot core beam
    const coreW = 8 + surge * 6;
    const coreGrad = ctx.createLinearGradient(beamX - coreW, 0, beamX + coreW, 0);
    coreGrad.addColorStop(0, 'rgba(255, 255, 255, 0)');
    coreGrad.addColorStop(0.5, 'rgba(255, 255, 255, 0.98)');
    coreGrad.addColorStop(1, 'rgba(255, 255, 255, 0)');
    ctx.fillStyle = coreGrad;
    ctx.fillRect(beamX - coreW, 0, coreW * 2, baseY + 6);

    // Dotted trajectory curves
    ctx.strokeStyle = 'rgba(240, 171, 252, 0.38)';
    ctx.lineWidth = 1.5;
    ctx.setLineDash([3, 7]);
    ctx.lineDashOffset = -t * 18;
    [-1, 1].forEach((dir) => {
      ctx.beginPath();
      ctx.moveTo(beamX + dir * 18, baseY - 190);
      ctx.quadraticCurveTo(beamX + dir * 32, baseY - 12, beamX + dir * 240, baseY + 8);
      ctx.stroke();
    });
    ctx.setLineDash([]);

    // Floating dust particles
    particles.forEach((p) => {
      p.y -= p.vy;
      if (p.y < 0) p.y = 1;
      const px = beamX + (p.x - 0.5) * 320;
      const py = p.y * baseY;
      ctx.fillStyle = `rgba(250, 232, 255, ${p.alpha})`;
      ctx.beginPath();
      ctx.arc(px, py, p.r, 0, Math.PI * 2);
      ctx.fill();
    });

    ctx.restore();
    requestAnimationFrame(render);
  }
  requestAnimationFrame(render);
})();
</script>
```

---

## Layer 3: Physics-Interpolated Sticky Scroll-Stacking Cards

```html
<div class="stack-container">
  <article class="stack-card">Card 1</article>
  <article class="stack-card">Card 2</article>
  <article class="stack-card">Card 3</article>
  <article class="stack-card">Card 4</article>
</div>

<style>
  body { overflow-x: clip; }
  .stack-container {
    display: flex;
    flex-direction: column;
    gap: 2.5rem;
    padding-bottom: 4rem;
  }
  .stack-card {
    position: sticky;
    top: 96px;
    border-radius: 20px;
    padding: 2rem;
    background: #FFFFFF;
    border: 1px solid rgba(15, 23, 42, 0.1);
    box-shadow: 0 18px 40px -15px rgba(15, 23, 42, 0.12);
    transform-origin: top center;
    will-change: transform, filter;
  }
</style>

<script>
(() => {
  const cards = Array.from(document.querySelectorAll('.stack-card'));
  if (!cards.length) return;

  const state = cards.map(() => ({ scale: 1, y: 0, dim: 1 }));

  function updateStack() {
    cards.forEach((card, i) => {
      const stickyTop = 96 + i * 20;
      card.style.top = `${stickyTop}px`;

      let targetScale = 1, targetY = 0, targetDim = 1;
      const nextCard = cards[i + 1];

      if (nextCard) {
        const rect = card.getBoundingClientRect();
        const nextRect = nextCard.getBoundingClientRect();
        const overlap = Math.max(0, Math.min(1, 1 - (nextRect.top - stickyTop) / Math.max(rect.height, 1)));
        targetScale = 1 - overlap * 0.045;
        targetY = -overlap * 10;
        targetDim = 1 - overlap * 0.06;
      }

      state[i].scale += (targetScale - state[i].scale) * 0.14;
      state[i].y += (targetY - state[i].y) * 0.14;
      state[i].dim += (targetDim - state[i].dim) * 0.14;

      card.style.transform = `translate3d(0, ${state[i].y.toFixed(2)}px, 0) scale(${state[i].scale.toFixed(4)})`;
      card.style.filter = `brightness(${state[i].dim.toFixed(3)})`;
    });

    requestAnimationFrame(updateStack);
  }
  requestAnimationFrame(updateStack);
})();
</script>
```

---

## Layer 4: Harmonic Stepped Wave Footer

```html
<footer class="wave-footer">
  <canvas id="footer-wave-canvas" aria-hidden="true"></canvas>
  <div class="wave-footer-inner">
    <!-- Footer links and copyright -->
  </div>
</footer>

<style>
  .wave-footer {
    position: relative;
    overflow: hidden;
    min-height: 240px;
  }
  #footer-wave-canvas {
    position: absolute;
    inset: 0;
    width: 100%;
    height: 100%;
    pointer-events: none;
    z-index: 0;
  }
  .wave-footer-inner {
    position: relative;
    z-index: 1;
  }
</style>

<script>
(() => {
  if (window.matchMedia('(prefers-reduced-motion: reduce)').matches) return;
  const canvas = document.getElementById('footer-wave-canvas');
  if (!canvas) return;
  const ctx = canvas.getContext('2d');

  let w = 0, h = 0, dpr = 1, phase = 0;
  let lastScrollY = window.scrollY;
  let scrollBoost = 0;
  let mouseX = -1000;

  const palette = [
    { fill: 'rgba(56, 189, 248, 0.14)', cap: 'rgba(2, 132, 199, 0.45)' },
    { fill: 'rgba(167, 139, 250, 0.14)', cap: 'rgba(124, 58, 237, 0.45)' },
    { fill: 'rgba(52, 211, 153, 0.14)', cap: 'rgba(5, 150, 105, 0.45)' },
    { fill: 'rgba(251, 191, 36, 0.14)', cap: 'rgba(217, 119, 6, 0.45)' }
  ];

  function resize() {
    const rect = canvas.parentElement.getBoundingClientRect();
    dpr = Math.min(window.devicePixelRatio || 1, 2);
    w = rect.width;
    h = rect.height;
    canvas.width = Math.floor(w * dpr);
    canvas.height = Math.floor(h * dpr);
    ctx.setTransform(dpr, 0, 0, dpr, 0, 0);
  }
  window.addEventListener('resize', resize, { passive: true });
  resize();

  window.addEventListener('scroll', () => {
    const delta = Math.abs(window.scrollY - lastScrollY);
    lastScrollY = window.scrollY;
    scrollBoost = Math.min(28, scrollBoost + delta * 0.15);
  }, { passive: true });

  window.addEventListener('pointermove', (e) => {
    mouseX = e.clientX;
  }, { passive: true });

  function render() {
    phase += 0.025 + scrollBoost * 0.002;
    scrollBoost *= 0.92;
    ctx.clearRect(0, 0, w, h);

    const stepW = 28;
    const cols = Math.ceil(w / stepW) + 1;

    for (let i = 0; i < cols; i++) {
      const x = i * stepW;
      const center = x + stepW * 0.5;
      const distMouse = Math.abs(center - mouseX);
      const hoverLift = Math.max(0, 1 - distMouse / 160) * 26;

      const wave =
        Math.sin(i * 0.24 + phase) * 18 +
        Math.cos(i * 0.13 - phase * 0.7) * 12;

      const barH = Math.max(24, 58 + wave + scrollBoost + hoverLift);
      const y = h - barH;
      const color = palette[i % palette.length];

      ctx.fillStyle = color.fill;
      ctx.fillRect(x + 2, y, stepW - 4, barH);

      ctx.fillStyle = color.cap;
      ctx.fillRect(x + 2, y, stepW - 4, 3);
    }

    requestAnimationFrame(render);
  }
  requestAnimationFrame(render);
})();
</script>
```
