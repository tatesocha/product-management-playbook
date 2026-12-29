---
name: falsifiable-experiments
description: When validating a hypothesis, designing a pilot test or A/B comparison, comparing operational scenarios, or distinguishing prototype feedback from outcome evidence.
---

# Falsifiable experiments

Decide what observation could disconfirm an important belief before committing.

## Procedure

Identify the exact decision, current alternative and single risky assumption; specify target segment, unit of randomization if applicable, outcome, guardrail, window, expected threshold and stopping/hold rules before observing results. Freeze comparison arms, assignment method, eligible denominator, exclusion criteria, holdouts and measurement procedure. Match test type to uncertainty: observational confirmation for behavior, controlled comparison for causal effect when feasible; name limitations. Distinguish synthetic, usability, and real outcome cohorts. Small samples may reveal failures but not establish uplift.

Forecast cost including reviewer time, and explicitly name what evidence cannot be acquired; if no ethical/authorized test is possible, hold. A null/inconclusive result is informative, not proof of equivalence. For nondeterministic systems, freeze task IDs, number of same-task reruns, state reset, evaluator version and outcome rubric before collecting trials. Record every attempt by task and index. Mean pass rate answers the per-trial question; observed all-k reliability asks which tasks passed every fixed trial. Report both, do not derive all-k from average or assume independence; hold when required trials are unseen. Calibrate probabilistic evaluators using separately labeled calibration and unseen holdouts; label critical false accepts, adjudicate disagreement, and do not call judge approval customer acceptance. Analyze every eligible assigned case including failed/held/missed; do not stop early on a positive signal or relabel a failed metric. Reopen with a new revision and independent future cohort if assumptions change; engineering owns implementation and frozen harness.

For uncertain resource, capacity or timing decisions, read the [scenario comparison companion](../../docs/scenario-outcome-learning.md). Compare with the current feasible alternative; freeze constraints and independent acceptance, then distinguish simulated outcomes from observed and causally supported results. For prospective forecasts, reserve separate whole-group and later-period evaluation evidence before labels mature.

## Deliverable

Return pre-registered plan, falsifying outcome, sample/denominator/window, paired comparison, guardrails, evidence needs, allowed next decision for success/failure/inconclusive and owner.

## Example (fictional)

Eight fictional tasks improve on speed but two require human correction: retain all eight in reported denominator and check the review-time guardrail; do not report just six successful cases.
