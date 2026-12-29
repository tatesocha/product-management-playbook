---
name: measurement-contract
description: When defining product metrics, instrumentation requirements, prospective forecast evaluation, customer outcome economics, KPI hierarchy or a measurement dashboard before metrics are gathered.
---

# Measurement contract

Decide whether a metric actually represents the intended product and customer outcome.

## Procedure

Build one causal hypothesis connecting activity, accepted outcome and business outcome; explicitly mark which links are unproven. Define cohort eligibility, exact numerator/denominator, unit, window, dedup identity, version, source of truth, missing/late data treatment and pre-specified exclusions. Include eligible attempted, held, reopened, missed and failed work where required. Report numerator/denominator beside percentages; no divide-by-zero; use fixed windows/cohorts and same comparisons. Separate engagement/passed checks from customer confirmation and commercial cash. Model cost and human review cost per accepted outcome; cash/freed labor/capacity are different. Include countermetrics for safety, time, errors, support and quality.

For optional quality claims, freeze minimum independently labeled calibration and holdout samples, error budgets by actual accept/reject class and zero critical false accepts; grade the judge, not the receiving owner's decision. Track same-task all-k reliability and mean separately, count held/missed attempts as unsuccessful rather than retesting until green. Compare only exact plan/revision and fixed window; preserve uncertainty and don't infer independence. Distinguish economic costs (all attempts, fallback, human review, rework and ongoing support) and end-to-end latency from inference-only cost or token rate. The optional decision-contract checks validate submitted arithmetic/coverage, not truth. Write data requirements rather than implement instrumentation. Engineering owns event schema and readback; design owns appropriate chart and accessibility. On missing metric or skew, hold inference rather than interpolate, silently remove cases or extrapolate. If source revisions change, establish compatible measurement or rebaseline and mark break in series.

For forecasting and recurring outcome learning, use the [scenario outcome companion](../../docs/scenario-outcome-learning.md): freeze as-of predictions, whole-group and future-window holdouts, coverage, outcome maturity and genuine independent readback. Compare with the predeclared simple baseline, score held/missed work explicitly and report settled cost per independently verified unit. Keep learning rights distinct from source access and operational authority.

## Deliverable

Return metric card, population/exclusions, formula, owner/source, ground-truth method, guardrails, known limitations, evidence ID and display suggestion.

## Example (fictional)

A fictional flow of 100 eligible cases, 75 checked, 61 confirmed, 10 held and 15 unattempted shows confirmed outcome 61/100; checked 75/100 is an activity measure, not outcome.
