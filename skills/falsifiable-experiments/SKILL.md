---
name: falsifiable-experiments
description: When validating a hypothesis, designing a pilot test or A/B comparison, or distinguishing prototype feedback from outcome evidence.
---

# Falsifiable experiments

Decide what observation could disconfirm an important belief before committing.

## Procedure

Identify the exact decision, current alternative and single risky assumption; specify target segment, unit of randomization if applicable, outcome, guardrail, window, expected threshold and stopping/hold rules before observing results. Freeze comparison arms, assignment method, eligible denominator, exclusion criteria, holdouts and measurement procedure. Match test type to uncertainty: observational confirmation for behavior, controlled comparison for causal effect when feasible; name limitations. Distinguish synthetic, usability, and real outcome cohorts. Small samples may reveal failures but not establish uplift.

Forecast cost including reviewer time, and explicitly name what evidence cannot be acquired; if no ethical/authorized test is possible, hold. A null/inconclusive result is informative, not proof of equivalence. Analyze every eligible assigned case including failed/held/missed; do not stop early on a positive signal or relabel a failed metric. Reopen with a new revision and independent future cohort if assumptions change; engineering owns implementation and frozen harness.

## Deliverable

Return pre-registered plan, falsifying outcome, sample/denominator/window, paired comparison, guardrails, evidence needs, allowed next decision for success/failure/inconclusive and owner.

## Example (fictional)

Eight fictional tasks improve on speed but two require human correction: retain all eight in reported denominator and check the review-time guardrail; do not report just six successful cases.
