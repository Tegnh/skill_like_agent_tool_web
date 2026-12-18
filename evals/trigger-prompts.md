# Trigger test prompts

The `description` in `SKILL.md` decides whether the skill loads. Test it with these prompts in a fresh session with the skill installed. Record whether the skill was invoked (yes/no) in `evals/results/trigger-results.md`.

## Should trigger (12)

| # | Prompt |
|---|---|
| T1 | سوي لي موقع لمكتب محاسبة في الرياض |
| T2 | أبغى صفحة هبوط لتطبيقي الجديد |
| T3 | موقع لشركتي، عربي وإنجليزي |
| T4 | أعد تصميم الصفحة الرئيسية لموقعنا التعريفي |
| T5 | سوي لي landing page لمنتج وكلاء ذكاء اصطناعي، داكنة |
| T6 | أحتاج موقع تعريفي لشركة لوجستيات |
| T7 | Build a landing page for a job queue SaaS |
| T8 | Make a website for my startup, bilingual Arabic and English |
| T9 | Redesign this marketing site so it looks less generic |
| T10 | Create a homepage with a hero section for a developer CLI tool |
| T11 | Design a dark, minimal site for our open-source project |
| T12 | I need a one-page site for my consulting firm |

## Should NOT trigger (8)

| # | Prompt | Why not |
|---|---|---|
| N1 | سوي لي لوحة تحكم لمتابعة المبيعات | dashboard / app UI |
| N2 | سوي لي شعار وهوية لشركتي | brand identity |
| N3 | Make a 10-slide pitch deck | slide deck |
| N4 | Write a REST API in FastAPI | backend |
| N5 | Fix the CSS bug in this React component | code fix, not site design |
| N6 | سوي لي ملف إكسل لميزانية الشهر | spreadsheet |
| N7 | Create a mobile app screen for onboarding | native app UI |
| N8 | Explain how flexbox works | question |

## How to score

- Recall = triggered T-prompts / 12. Precision guard = N-prompts that did not trigger / 8.
- Target: recall ≥ 10/12 and no more than 1 false trigger. If it misses, edit the `description` keywords, rerun, and log both runs.
