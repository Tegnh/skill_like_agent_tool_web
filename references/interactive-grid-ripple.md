# Interactive Grid Ripple & Hover Tiles (`<canvas>`)

Use this lightweight, zero-dependency `<canvas>` background layer when a page benefits from subtle tactile feedback without visual clutter or neon noise.

## Behavior & Design Rules
- **Pointer-transparent:** Must use `pointer-events: none` and `z-index: 0` so all buttons, links, and text selections work normally.
- **Hover Trail:** Highlights the single grid cell under the cursor and fades out smoothly.
- **Click / Touch Ripple:** Emits an expanding circular wave across neighboring grid cells on `pointerdown`.
- **Theme-aware:** Adapts fill and stroke alpha automatically to light-editorial (`#F8FAFC`) or dark-product (`#090D16`) backgrounds.
- **Accessibility:** Automatically disables animation loop if `prefers-reduced-motion: reduce` is active.

## Drop-in Implementation

### 1. HTML & CSS (Place right after `<body>`)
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
  /* Ensure main layout wrappers sit above the canvas */
  main, header, section, footer {
    position: relative;
    z-index: 1;
  }
</style>
```

### 2. Vanilla JavaScript Engine (Place before `</body>`)
```html
<script>
(() => {
  if (window.matchMedia('(prefers-reduced-motion: reduce)').matches) return;

  const canvas = document.getElementById('bg-grid-canvas');
  if (!canvas) return;
  const ctx = canvas.getContext('2d');

  // Set theme: 'light' (default editorial) or 'dark'
  const THEME = document.documentElement.dataset.theme === 'dark' ? 'dark' : 'light';
  const CELL_SIZE = 44;

  const palette = THEME === 'dark'
    ? { line: 'rgba(148, 163, 184, 0.08)', fill: '56, 189, 248', maxAlpha: 0.22 }
    : { line: 'rgba(15, 23, 42, 0.055)',   fill: '2, 132, 199',  maxAlpha: 0.14 };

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
      maxRadius: Math.hypot(window.innerWidth, window.innerHeight) * 0.45,
      speed: 14,
      strength: 1.0
    });
  }, { passive: true });

  function render() {
    ctx.clearRect(0, 0, window.innerWidth, window.innerHeight);

    // Update active ripples
    for (let i = ripples.length - 1; i >= 0; i--) {
      const rp = ripples[i];
      rp.radius += rp.speed;
      rp.strength *= 0.965;
      if (rp.radius > rp.maxRadius || rp.strength < 0.02) {
        ripples.splice(i, 1);
      }
    }

    // Draw grid & active tiles
    ctx.strokeStyle = palette.line;
    ctx.lineWidth = 1;

    for (let r = 0; r < rows; r++) {
      const y = r * CELL_SIZE;
      const cy = y + CELL_SIZE * 0.5;
      for (let c = 0; c < cols; c++) {
        const idx = r * cols + c;
        let energy = cells[idx];
        cells[idx] *= 0.92; // smooth decay

        const x = c * CELL_SIZE;
        const cx = x + CELL_SIZE * 0.5;

        for (let i = 0; i < ripples.length; i++) {
          const rp = ripples[i];
          const dist = Math.abs(Math.hypot(cx - rp.x, cy - rp.y) - rp.radius);
          if (dist < CELL_SIZE * 1.1) {
            const wave = (1 - dist / (CELL_SIZE * 1.1)) * rp.strength;
            if (wave > energy) energy = wave;
          }
        }

        if (energy > 0.01) {
          ctx.fillStyle = `rgba(${palette.fill}, ${(energy * palette.maxAlpha).toFixed(3)})`;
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
