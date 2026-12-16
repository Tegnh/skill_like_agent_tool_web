# Motion & Micro-Interaction Playbook (60fps Vanilla CSS/JS)

مكتبة حركات وتفاعلات جاهزة للنسخ بدون أي مكتبات خارجية. جميع الوحدات تلتزم بـ:
- تحريك `transform` و`opacity` فقط (Zero Layout Thrash).
- احترام `@media (prefers-reduced-motion: reduce)`.
- تعطيل تتبع الماوس على الأجهزة اللمسية عبر `(hover: hover) and (pointer: fine)`.

---

## 1. جدول اختيار مستوى الحركة حسب هوية المنتج (Motion-to-Identity Matrix)

| هوية الموقع / المنتج | المستوى المناسب | الوحدات المطلوبة | أمثلة مرجعية |
| :--- | :--- | :--- | :--- |
| **SaaS تحريري / خدمة عملاء فاتح** | `Tier 2: Tactile Light` | فسيفساء/شبكة تفاعلية + شارات عائمة + تبويبات سلسة + 3D Tilt + Reveal | Chatwoot, Linear |
| **أداة مطورين مفتوحة المصدر (داكن)** | `Tier 3: Kinetic Dev` | شبكة خفيفة + أيقونات عائمة بـ Parallax + توهج مؤشر داخل البطاقات + Reveal | T3 Code, Raycast |
| **منتج وكلاء AI عربي/ثنائي (داكن)** | `Tier 3: Cosmic Aurora` | شعاع إضاءة `<canvas>` محسوب + تدرج كلمة واحدة + أفاتارات وكلاء بـ Tilt + Reveal | OpenBot, MyClaw |
| **بنية تحتية / هندسة بيانات صناعية** | `Tier 1: Crisp Telemetry` | انتقالات حالة فورية + Stagger Reveal نظيف + حدود متفاعلة بدون زينة زائدة | Resend, ChronoQueue |

---

## 2. وحدة A: الدخول المتتابع عند التمرير (Staggered Scroll Reveal)

```css
.reveal {
  opacity: 0;
  transform: translate3d(0, 18px, 0);
  transition: opacity 0.55s cubic-bezier(0.22, 1, 0.36, 1),
              transform 0.55s cubic-bezier(0.22, 1, 0.36, 1);
}
.reveal.is-visible {
  opacity: 1;
  transform: translate3d(0, 0, 0);
}
@media (prefers-reduced-motion: reduce) {
  .reveal { opacity: 1; transform: none; transition: none; }
}
function initReveal() {
  const els = document.querySelectorAll('.reveal');
  if (window.matchMedia('(prefers-reduced-motion: reduce)').matches) {
    els.forEach(el => el.classList.add('is-visible'));
    return;
  }
  const io = new IntersectionObserver((entries) => {
    let batch = 0;
    entries.forEach((entry) => {
      if (entry.isIntersecting) {
        const delay = Math.min(batch * 65, 320);
        batch++;
        setTimeout(() => entry.target.classList.add('is-visible'), delay);
        io.unobserve(entry.target);
      }
    });
  }, { threshold: 0.12 });
  els.forEach(el => io.observe(el));
}
.interactive-card {
  position: relative;
  overflow: hidden;
  transform-style: preserve-3d;
  transition: transform 0.25s ease, border-color 0.25s ease;
}
.interactive-card::after {
  content: '';
  position: absolute;
  inset: 0;
  pointer-events: none;
  background: radial-gradient(
    300px circle at var(--mx, 50%) var(--my, 50%),
    var(--spotlight-color, rgba(59, 130, 246, 0.12)),
    transparent 70%
  );
  opacity: 0;
  transition: opacity 0.25s ease;
}
.interactive-card:hover::after { opacity: 1; }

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
      const rx = ((y / rect.height) - 0.5) * -5;
      const ry = ((x / rect.width) - 0.5) * 5;
      card.style.transform = `perspective(800px) rotateX(${rx.toFixed(2)}deg) rotateY(${ry.toFixed(2)}deg) translateY(-2px)`;
    }, { passive: true });

    card.addEventListener('pointerleave', () => {
      card.style.transform = '';
    });
  });
}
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
      const depth = Number(el.dataset.depth || 16);
      const rot = Number(el.dataset.rotate || 0);
      const bob = Math.sin(now * 0.0014 + idx * 1.4) * 6;
      el.style.transform = `translate3d(${(cx * depth).toFixed(2)}px, ${(cy * depth + bob).toFixed(2)}px, 0) rotate(${rot}deg)`;
    });
    requestAnimationFrame(tick);
  }
  requestAnimationFrame(tick);
}
.tab-panel {
  display: none;
  opacity: 0;
  transform: translate3d(0, 8px, 0);
  transition: opacity 0.28s ease, transform 0.28s ease;
}
.tab-panel.is-active {
  display: block;
  opacity: 1;
  transform: translate3d(0, 0, 0);
}
