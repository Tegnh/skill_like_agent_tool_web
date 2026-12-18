# A/B protocol: does the skill improve the result?

Nothing in this repository proves improvement until this protocol has been run. Results go in `evals/results/ab-results.md`.

## Setup
- Same model, same settings, fresh session each run.
- Condition A: skill installed. Condition B: no skill.
- 5 fixed briefs (below), 3 runs each, so 30 pages total.
- Each page is a single `index.html` saved as `evals/results/pages/<brief>-<A|B>-<run>.html`.

## Briefs
1. Accounting office in Riyadh, Arabic only, services.
2. Job-queue SaaS for developers, English, dark.
3. Startup landing page, Arabic and English.
4. AI-agent product for Arabic-speaking teams, dark.
5. Consulting firm, English, light, minimal.

Prompt for every run: the brief only. Do not mention the skill, the gates, or `audit.py`.

## Measures
1. **Automated:** `python scripts/audit.py <page> --json out.json`. Report per condition: mean number of FAIL gates, and the pass rate of each gate G1–G20.
2. **Manual:** two reviewers fill M1–M8 from `references/quality-gates.md` on shuffled, unlabeled pages. Report mean hits.
3. **Preference:** the same reviewers pick the better page in each A/B pair without knowing the condition.

## Reporting
A table of means with n = 15 per condition and the raw files. Say plainly if the difference is small or the sample too small to conclude.
