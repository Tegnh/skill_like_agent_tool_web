# Evidence

Updated 2026-12-18. Two things are measured today; one is not.

## Measured: the templates and demos against the numeric gates

`python scripts/audit.py` (gates G1–G20, `references/quality-gates.md`). Raw output: `evals/results/audit-baseline.json`.

| Target | Before gate fixes (FAIL) | Now (FAIL) |
|---|---|---|
| `light-editorial` | 4 (contrast 1.41:1 on nav button, 9 font sizes, 38px button, no `overflow-x: clip`) | 0 |
| `dark-product` | 4 (15 low-contrast texts, 11 font sizes, 34px button, no clip) | 0 |
| `arabic-services-rtl` | 3 (9 font sizes, brand link height, no clip) | 0 |
| `dark-aurora-rtl` | 1 (brand link height) | 0 |
| `light-interactive-mosaic` | 1 (pointer listener not gated by fine pointer) | 0 |
| `examples/accounting-arabic-rtl` | – | 3 |
| `examples/insitu-redesign` | – | 4 |
| `examples/saas-english` | – | 4 |
| `examples/startup-bilingual` | – | 4 |

The five templates had 13 failing gates before this change and 0 after. The four demos in `examples/` were built before the gates existed and still fail; they were left unchanged so this table stays honest. They are the first candidates for a re-run.

## Not measured: improvement over using no skill

No A/B comparison has been run, so there is no evidence yet that the skill produces better pages than the same model without it. `evals/ab-protocol.md` defines the test (30 pages, automated + blind manual scoring). Until it runs, treat the gates as quality checks, not as proof of improvement.

## Not measured: triggering

`evals/trigger-prompts.md` lists 12 prompts that should load the skill and 8 that should not. No results are recorded yet.
