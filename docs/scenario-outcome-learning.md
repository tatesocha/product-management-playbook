# Scenario comparison and outcome learning

Use this companion when an investment decision compares operational options under uncertain demand, capacity, timing or resource constraints, or when recurring verified outcomes might improve future decisions. Start with the applicable primary skill: [solution economics](../skills/solution-economics/SKILL.md) to choose a method, [falsifiable experiments](../skills/falsifiable-experiments/SKILL.md) to compare it, [measurement contract](../skills/measurement-contract/SKILL.md) to measure outcomes, and [product decision gate](../skills/product-decision-gate/SKILL.md) to decide. Do not add an optimizer or learning system simply because the workflow repeats.

## 1. Make the decision comparable

Before modeling, freeze the decision owner, scope/entity, eligible work, input snapshot as-of date, source authority, incumbent/no-change option, objective, constraints, units, time horizon, unacceptable outcomes, comparison arms and stop conditions. Distinguish **hard constraints** (must never be violated) from **tradeoffs** (weighted or separately compared). Never hide a material service-quality loss inside a margin gain. Record assumptions and unknowns alongside observed inputs; unavailable or stale critical inputs yield HOLD, not a fabricated estimate. A scenario evaluates a proposed action; it does not forecast its own causal effect.

Start with a feasible human/native schedule, a deterministic greedy allocation, simple arithmetic or a spreadsheet. If those methods already answer the business question at the required quality and cost, stop. Compare a more complex method on the same input and objective.

| Question | Optional tool, never a default dependency | What to test before proposing adoption |
| --- | --- | --- |
| Which feasible allocation or route improves the objective? | [OR-Tools routing](https://developers.google.com/optimization/routing), e.g. time windows and capacity | Freeze approved travel-time matrix, task durations, required slots, capacities, mandatory visits and time limits. Use an independent feasibility check on returned candidates; explicitly report solver status, omitted work, timeout, constraint violations and uncertainty. A feasible result need not be optimal. Use no external maps/API or commercial solver without separate authorization. |
| What happens to waiting, throughput and capacity under different demand or service times? | [SimPy](https://simpy.readthedocs.io/en/stable/) discrete-event simulation | Compare with a simple queue or manual timestamp replay; preserve arrivals, service times, resource counts, queue rules, warm-up and horizon. Use multiple pre-fixed replications, common random inputs where appropriate, variability and sensitivity ranges; report unfinished work and tail waits. Validate simulated baseline against independent observed operating history before using a forecast for a decision. |
| Does a recorded probability meaningfully predict a later observed outcome? | [scikit-learn probability calibration](https://scikit-learn.org/stable/modules/calibration.html) and [cross-validation](https://scikit-learn.org/stable/modules/cross_validation.html) | Start with a frozen rule or historical-rate baseline, compare proper scoring and error budgets on held-out groups and future windows; use recorded predictions only in the first evaluation. No fit, training, distillation or promotion is implied. |
| Are experiment records too hard to replay or compare in the existing ledger? | [MLflow local tracking](https://mlflow.org/docs/latest/ml/tracking/) | Require observed tracking burden or reproducibility gaps and compare with a plain local manifest/SQLite ledger first. If separately approved, retain run/config/data-snapshot digests, metrics, failures and artifact scope, not raw confidential inputs. No automatic payload logging, external tracking, registry promotion or remote artifact store. |

These are upstream references, not installed capabilities. Check exact version, license, dependency chain, bounded local resource use and data terms before a separately authorized benchmark. Engineering owns implementation, failure-first verification, rollback, and release; design owns the display grammar for comparisons, accessible uncertainty and actual-versus-forecast distinctions.

## 2. Commit a decision packet, not an execution plan

For each option record decision ID, scope, exact input/model version, baseline, objective and constraints, proposed changes, affected units, expected cost/outcome with a range, material side effects, horizon, sensitivity, feasibility evidence, inaccessible inputs and assumptions. Keep the incumbent in the comparison. If a plausible assumption changes the ranking, state that explicitly and propose the smallest bounded test that would resolve it. Do not imply authority from an optimizer, simulation output, forecast, approval of an unrelated version or even a signed recommendation.

An authorized operator may later execute the exact accepted revision in their existing tools. A distinct receiving source or owner must independently establish what actually happened and the business result; completion signals alone are not proof. If the revision, authority, underlying data or scope changed, HOLD/reopen and require a fresh readback. Distinguish predicted value, observed outcome, and causal attribution; a counterfactual cannot be observed for the same unit at the same time without a valid comparison design.

## 3. Build the measurement and learning loop

Freeze the forecast cutoff, prediction identity, applicable cohort, outcome definition, observation horizon, acceptance/rejection criteria and cost ledger before looking at labels. Use only facts that could have been known when the prediction was made; delayed labels remain unknown until the observation horizon is independently resolved. Hold entire related groups (sites, accounts, batches or work families) apart and evaluate on a later period, with label maturation before each split. Reserve separate development/calibration and untouched final evaluation populations. A random split, GroupKFold alone or TimeSeriesSplit alone is not sufficient where both temporal and group separation are needed. If the dataset cannot meet the declared split, hold; never fit, tune or select thresholds on the final evaluation.

For probability predictions, compare against the frozen rule/historical-rate baseline with Brier score (mean squared probability error), calibration plots with counts/uncertainty, false clears and false holds/reviews separately, plus coverage (including abstentions/missing predictions). A proper score alone does not establish calibration, economic value or operating authority. For continuous predictions use predeclared scale, absolute error and forecast interval coverage/width; report tails and segments, not just a mean. Separate classification credit from operational disposition: a correct HOLD can be a correct prediction while the business record remains held. Do not silently convert uncertain predictions into accepted actions.

Measure all eligible work, including missed, held and reopened cases, not simply successful runs. Report **verified outcome rate** = independently accepted units / eligible units for the frozen cohort, and **settled cost per verified outcome** = (setup amortized on stated basis + every attempt, compute, human review, rework, support and verification cost) / independently accepted units. Denominator zero is undefined; include actuals versus forecasts, common costing basis, and whether freed labor was redeployed, reduced paid spending, or neither. Keep erroneous clearances and service/quality constraints visible. Compare repeat execution only within genuinely comparable scopes, separating startup from recurring cost. A speedup without equal quality, service, scope and coverage is not proof of improved economics.

A reusable learning record contains exact input and decision references, prediction and uncertainty, authorization scope, independent outcome and corrections, evidence source/time, review cost, group/window, and purpose-specific data rights, retention/revocation status and access boundary. Keep actual records private; no automatic dataset export, model training or cross-customer reuse. Only a separately authorized purpose and sufficient independent observations can qualify records for later training. Keep one existing evidence record as system of record; experiment tracking and lineage are indexes, not ground truth.

## Worked exercise (fictional; arithmetic only)

### Scheduling comparison

A fictional repair shop has eight eligible work orders, fixed crew and opening hours. The incumbent covers all eight with expected overtime of 8 hours; a paper alternative predicts 5–7 hours with the same mandatory work and service windows. The estimated reduction is 1–3 hours, not an observed effect. At an illustrative $30 per overtime hour this is $30–90 gross theoretical capacity value. If the alternative violates even one hard service window, hold it regardless of the arithmetic. Validate the baseline against actual timestamps before trusting a simulation. A later observed invoice, roster and receiving log would be separate evidence; no such records exist in this exercise.

### Economics and forecast scoring

Assume, solely for illustration, that independently verified acceptance and settled costs are as follows:

| | Eligible | Accepted | All costs | Cost per accepted |
| --- | ---: | ---: | ---: | ---: |
| Incumbent | 8 | 6 | $48 | $8.00 |
| Candidate | 8 | 6 | $35 | $5.83 (rounded) |

Both verify 6/8 = 75%; `(48 - 35) / 48 = 27.08%` comparative cost reduction in the invented numbers, not measured product improvement. One cannot conclude service or risk parity merely from matching totals.

For a separate hypothetical four-unit evaluation, the pre-frozen constant baseline probability is 0.5. Candidate probabilities are 0.2, 0.4, 0.6 and 0.8, and matured binary outcomes are 0, 0, 1 and 1. Baseline Brier score is 0.25; candidate Brier score is `(0.04 + 0.16 + 0.16 + 0.04)/4 = 0.10`. This small invented example explains arithmetic only. No real group/time split, independently observed outcome, relative calibration, or value is established. A missing prediction or immature outcome must be reported; it cannot be quietly deleted to make the score better.

Next decision: hold adoption of the complex method until the independent comparator, real operating owner, acceptable service guardrails and measured incremental benefit exist. Retain the simpler baseline in the meantime.
