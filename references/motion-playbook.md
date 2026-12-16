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
