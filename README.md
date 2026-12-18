# skill_like_agent_tool_web

Skill name: `web-design-artisan`

## العربية

### وش هو؟
Skill (حزمة تعليمات) يخلّي وكلاء الذكاء الاصطناعي يصممون مواقع الشركات والمنتجات وصفحات الهبوط بجودة فريق تصميم حقيقي، بعيدًا عن شكل تصاميم الذكاء الاصطناعي المعتادة: بطاقات متكررة، شارات ملونة، تدرجات، إيموجي، وعبارات تسويقية فارغة.

مبني على تحليل 11 موقعًا (منها سلة ورواء ومقسم). القيم في ملفات البصمات مأخوذة من الأنماط المحسوبة أو ملفات CSS، وأي شيء غير مؤكد مكتوب عنده "غير مؤكد".

### الحالة والأدلة (بصراحة)
- **مقاس فعليًا:** القوالب الخمسة تمر كلها على 20 بوابة رقمية (`scripts/audit.py`). قبل الإصلاح كان فيها 13 بوابة فاشلة. الأمثلة الأربعة في `examples/` بُنيت قبل البوابات وما زالت تفشل في بعضها.
- **غير مقاس:** هل الـ Skill يحسّن النتيجة مقارنة بدونه. ما تم تشغيل مقارنة A/B بعد. البروتوكول في `evals/ab-protocol.md`، والتفاصيل في `docs/evidence.md`.

### وش فيه؟
- `SKILL.md`: سير عمل من 5 خطوات، وكل خطوة تحدد أي ملف يُقرأ ومتى.
- `AGENTS.md`: قائمة فحص قبل التسليم لأي وكيل.
- `references/`: فلسفة التصميم، الممنوعات، **بوابات الجودة الرقمية** (`quality-gates.md`)، **مستويات الحركة بحدود صارمة** (`motion-playbook.md`)، البصمات (11 موقعًا)، التوكنز، العربية وRTL، مكتبة الأقسام، الكتابة، والحركات التفاعلية.
- `assets/templates/`: خمسة قوالب HTML تشتغل لحالها:
  - `light-editorial.html`: فاتح وهادئ للمكاتب والشركات الخدمية.
  - `light-interactive-mosaic.html`: فاتح لـ SaaS مع فسيفساء تفاعلية وتبويبات.
  - `dark-product.html`: داكن لأدوات المطورين وSaaS.
  - `dark-aurora-rtl.html`: داكن عربي لمنتجات الذكاء الاصطناعي، بتوهج `<canvas>` واحد.
  - `arabic-services-rtl.html`: عربي RTL للشركات الخدمية.
- `scripts/audit.py`: يفحص الصفحة رقميًا (التباين، الألوان، الخطوط، الحركة، RTL، الأخطاء) ويرجع كود خروج 1 عند أي فشل.
- `scripts/screenshot.py`: لقطات كاملة على 1440 و390.
- `scripts/check_consistency.py`: يتأكد أن README وSKILL.md وAGENTS.md والملفات ما تتعارض.
- `evals/`: برومبتات اختبار التفعيل وبروتوكول المقارنة.
- `examples/`: مواقع تجريبية، منها عرض InSitu: <https://tegnh.github.io/skill_like_agent_tool_web/>.

### كيف تستخدمه؟
**Claude (claude.ai):** ارفع مجلد الـ Skill كملف مضغوط من إعدادات Skills. لازم `SKILL.md` يكون في الجذر أو داخل مجلد باسم الـ Skill.

**Claude Code:** انسخ المجلد إلى `~/.claude/skills/web-design-artisan/` (لكل مشاريعك) أو `.claude/skills/web-design-artisan/` (للمشروع).

**Cursor / Codex / وكلاء ثانيين:** حط `AGENTS.md` في جذر المشروع (أو في `.cursor/rules/`) وخل `references/` و`assets/` و`scripts/` متاحة للوكيل.

### أمثلة على الطلبات
- "سوي لي موقع لمكتب محاسبة في الرياض"
- "أبغى صفحة هبوط لتطبيقي الجديد"
- "موقع لشركتي، عربي وإنجليزي"
- "Build a landing page for a job queue SaaS"

### قواعد مهمة
- لا تنسخ شعارات أو نصوص أو صور من مواقع ثانية. خذ المبادئ فقط.
- لا تخترع أرقام أو عملاء أو شهادات.
- لا ترفع حد أي بوابة لتمرير صفحة؛ أصلح السبب.

### الترخيص
MIT، انظر `LICENSE`.

---

## English

### What is it?
A Skill (instruction pack) that helps AI agents design company and product websites and landing pages at the quality of a real design team. It steers away from typical AI-generated design: repeated cards, colored badges, gradients, emoji, and empty marketing phrases.

It is based on hands-on analysis of 11 sites, including Arabic sites such as Salla, Rewaa and Maqsam. Values in the fingerprints come from computed styles or stylesheets; anything not verified is marked "غير مؤكد" (unverified).

### Status and evidence (stated plainly)
- **Measured:** all five templates pass the 20 numeric gates in `scripts/audit.py`. Before the fixes they had 13 failing gates. The four demos in `examples/` were built before the gates and still fail some.
- **Not measured:** whether the skill beats the same model without it. No A/B run exists yet. The protocol is in `evals/ab-protocol.md`; details in `docs/evidence.md`.

### Contents
- `SKILL.md`: a 5-step workflow; each step says which file to read and when.
- `AGENTS.md`: pre-delivery checklist for any agent.
- `references/`: design philosophy, bans, **numeric quality gates** (`quality-gates.md`), **motion tiers with hard budgets** (`motion-playbook.md`), 11 fingerprints, tokens, Arabic/RTL, section library, copywriting, kinetic animations.
- `assets/templates/`: five self-contained HTML templates:
  - `light-editorial.html`: light and calm, for firms and service businesses.
  - `light-interactive-mosaic.html`: light SaaS with an interactive mosaic and tabs.
  - `dark-product.html`: dark, for developer tools and SaaS.
  - `dark-aurora-rtl.html`: dark Arabic AI product with a single focal `<canvas>` glow.
  - `arabic-services-rtl.html`: Arabic RTL, for service companies.
- `scripts/audit.py`: numeric audit (contrast, palette, type, motion, RTL, errors); exits 1 on any FAIL.
- `scripts/screenshot.py`: full-page screenshots at 1440 and 390.
- `scripts/check_consistency.py`: fails when README, SKILL.md, AGENTS.md and the file tree disagree.
- `evals/`: trigger test prompts and the A/B protocol.
- `examples/`: demo sites, including the InSitu redesign: <https://tegnh.github.io/skill_like_agent_tool_web/>.

### How to use it
**Claude (claude.ai):** upload the Skill folder as a zip in Skills settings. `SKILL.md` must be at the root or inside a folder named after the Skill.

**Claude Code:** copy the folder to `~/.claude/skills/web-design-artisan/` (all projects) or `.claude/skills/web-design-artisan/` (one project).

**Cursor / Codex / other agents:** place `AGENTS.md` in the project root (or `.cursor/rules/`) and keep `references/`, `assets/` and `scripts/` reachable.

### Example prompts
- "سوي لي موقع لمكتب محاسبة في الرياض"
- "أبغى صفحة هبوط لتطبيقي الجديد"
- "Build a landing page for a job queue SaaS"
- "Make a website for my startup, bilingual Arabic and English"

### Audit and screenshots
```bash
pip install playwright pillow
playwright install chromium
python scripts/audit.py path/to/index.html            # exit 1 on any FAIL
python scripts/screenshot.py path/to/index.html --out shots --slices
python scripts/check_consistency.py                   # docs vs files
```

### Important rules
- Don't copy logos, text, images or signature elements from other sites. Take principles only.
- Don't invent numbers, clients or testimonials.
- Don't raise a gate threshold to pass a page; fix the cause.

### License
MIT, see `LICENSE`.
