# skill_like_agent_tool_web

## العربية

### وش هو؟
Skill (حزمة تعليمات) يخلّي وكلاء الذكاء الاصطناعي يصممون مواقع شركات ومشاريع، مثل صفحات الهبوط والمواقع التعريفية، بجودة شركة برمجيات أو تصميم حقيقية، وبعيد عن شكل تصاميم الذكاء الاصطناعي المعتادة: بطاقات متكررة، شارات ملونة، تدرجات، إيموجي، وعبارات تسويقية فارغة.

مبني على تحليل فعلي لـ 11 موقع (5 أساسية و6 إضافية)، منها مواقع عربية مثل سلة ورواء ومقسم. القيم في ملفات البصمات مأخوذة من الأنماط المحسوبة أو من ملفات CSS، وأي شيء غير مؤكد مكتوب عنده "غير مؤكد".

### وش فيه؟
- `SKILL.md`: التعليمات الأساسية وسير العمل من 7 خطوات.
- `AGENTS.md`: نفس التعليمات بصيغة عامة لأي وكيل.
- `references/`: فلسفة التصميم، قائمة الممنوعات، البصمات، التحليل المشترك، التوكنز، دليل العربية وRTL، مكتبة الأقسام، وكتابة النصوص.
- `assets/templates/`: ثلاثة قوالب HTML/CSS، كل واحد يشتغل لحاله:
  - `light-editorial.html`: فاتح وهادئ للمكاتب والشركات الخدمية.
  - `dark-product.html`: داكن لمنتجات SaaS وأدوات المطورين.
  - `arabic-services-rtl.html`: عربي RTL للشركات الخدمية.
- `examples/`: مواقع تجريبية مبنية باستخدام الـ Skill، ومعها ملاحظات قبل/بعد.
- عرض إعادة تصميم InSitu: <https://tegnh.github.io/skill_like_agent_tool_web/> (`examples/insitu-redesign/`).
- `scripts/screenshot.py`: يلتقط لقطات كاملة للصفحة على الكمبيوتر (1440) والجوال (390).

### كيف تستخدمه؟
**Claude (claude.ai):** ارفع مجلد الـ Skill كملف مضغوط من إعدادات Skills (Skills upload). لازم يكون فيه `SKILL.md` في جذر المجلد أو داخل مجلد باسم الـ Skill.

**Claude Code:** انسخ مجلد المستودع إلى `~/.claude/skills/pro-web-design/` (لكل مشاريعك) أو إلى `.claude/skills/pro-web-design/` داخل المشروع.

**Cursor:** انسخ محتوى `AGENTS.md` إلى ملف داخل `.cursor/rules/`، أو حط `AGENTS.md` في جذر المشروع. خل مجلد `references/` و`assets/` موجودين عشان الوكيل يقدر يقرأها.

**Codex:** حط `AGENTS.md` في جذر المشروع أو في مجلد الإعدادات العام، وخله يشير إلى ملفات `references/`.

**وكلاء ثانيين:** أعط الوكيل `AGENTS.md` كتعليمات نظام أو كملف في المشروع، مع مجلد `references/`.

### أمثلة على الطلبات
- "سوي لي موقع لمكتب محاسبة في الرياض"
- "أبغى صفحة هبوط لتطبيقي الجديد"
- "موقع لشركتي، عربي وإنجليزي"
- "Build a landing page for a job queue SaaS"
- "Make a website for my startup, bilingual Arabic and English"

### قواعد مهمة
- لا تنسخ شعارات أو نصوص أو صور أو عناصر مميزة من مواقع ثانية. خذ المبادئ فقط.
- لا تخترع أرقام أو عملاء أو شهادات.
- لا تعتمد على التخمين: إذا ما قدرت تتأكد من شيء، اكتب "غير مؤكد".

### الترخيص
MIT، انظر `LICENSE`.

---

## English

### What is it?
A Skill (instruction pack) that helps AI agents design company and product websites, such as landing pages and marketing sites, at the quality of a real software or design company. It steers away from typical AI-generated design: repeated cards, colored badges, gradients, emoji icons, and empty marketing phrases.

It is based on hands-on analysis of 11 websites (5 mandatory, 6 additional), including Arabic sites such as Salla, Rewaa, and Maqsam. Values in the fingerprints come from computed styles or stylesheets; anything not verified is marked "غير مؤكد" (unverified).

### Contents
- `SKILL.md`: core instructions and the 7-step workflow.
- `AGENTS.md`: the same instructions in a general form for any agent.
- `references/`: design philosophy, bans list, fingerprints, shared analysis, tokens, Arabic/RTL guide, section library, copywriting.
- `assets/templates/`: three self-contained HTML/CSS templates:
  - `light-editorial.html`: light and calm, for firms and service businesses.
  - `dark-product.html`: dark, for SaaS and developer tools.
  - `arabic-services-rtl.html`: Arabic RTL, for service companies.
- `examples/`: demo sites built with the Skill, each with before/after notes.
- InSitu redesign showcase: <https://tegnh.github.io/skill_like_agent_tool_web/> (`examples/insitu-redesign/`).
- `scripts/screenshot.py`: full-page screenshots at desktop (1440) and mobile (390).

### How to use it
**Claude (claude.ai):** upload the Skill folder as a zip from the Skills settings (Skills upload). `SKILL.md` must be at the folder root or inside a folder named after the Skill.

**Claude Code:** copy the repository folder to `~/.claude/skills/pro-web-design/` (all projects) or `.claude/skills/pro-web-design/` (one project).

**Cursor:** copy `AGENTS.md` into a file under `.cursor/rules/`, or place `AGENTS.md` in the project root. Keep `references/` and `assets/` available so the agent can read them.

**Codex:** place `AGENTS.md` in the project root or the global config folder, keeping links to `references/`.

**Other agents:** give the agent `AGENTS.md` as system instructions or as a project file, together with `references/`.

### Example prompts
- "سوي لي موقع لمكتب محاسبة في الرياض"
- "أبغى صفحة هبوط لتطبيقي الجديد"
- "موقع لشركتي، عربي وإنجليزي"
- "Build a landing page for a job queue SaaS"
- "Make a website for my startup, bilingual Arabic and English"

### Screenshot script
```bash
pip install playwright pillow
playwright install chromium
python scripts/screenshot.py examples/saas-english/index.html --out shots --slices
```

### Important rules
- Don't copy logos, text, images, or signature elements from other sites. Take principles only.
- Don't invent numbers, clients, or testimonials.
- Don't guess: if something can't be verified, mark it "غير مؤكد".

### License
MIT, see `LICENSE`.
