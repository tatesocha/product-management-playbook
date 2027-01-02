---
name: product-decision-gate
description: When deciding whether to ship, hold, stop or retire a product bet after evidence, or reconsider an existing product based on outcomes.
---

# Product decision gate

Recommend a product decision without impersonating release authority.

## Procedure

Read exact outcome contract and frozen experiment/measurement record; use offline [contract](../../docs/decision-contract.md) with independent expected plan hash when a structured receipt exists. If the frozen plan explicitly requires judge calibration, repeat reliability, full-cost/latency or comprehension, use the optional quality-evidence extension in the shared receipt. It supplements, never substitutes for, the named receiver's acceptance and independently verified outcome. Evaluate the extension on the exact frozen plan and fresh evidence; missing required checks HOLD or fail validation rather than silently reverting to legacy mode. Check all required decision evidence individually, including acceptance, rights/safety, verified customer result, engineering readiness and named approval. Check source/revision, freshness, denominator, scope, customer consequence and independent reviewer. No back-filled proof or approval by silence. If required evidence missing or stale, recommend HOLD; a genuine explicit stop or strong contrary evidence can support STOP (never irreversible action). Recommend SHIP only when prerequisites and realistic customer outcome target match; still separate authorization and engineering gate. Retiring an existing product requires owner review of commitments, dependencies, communication, data/retention, migration and safe rollback/exit, not immediate termination.

Write one clear decision, strongest contrary evidence, unresolved questions, exact revision, next action with owner and revisit trigger. Reconcile existing record; no duplicate tasks. After deployment, require separate independent readback and observed outcome before claiming success. Synthetic receipt remains synthetic.

For a scenario-based recommendation, check the [scenario packet](../../docs/scenario-outcome-learning.md): exact version, incumbent comparison, independent hard-constraint feasibility, uncertainty and approved scope. Forecast-only or simulated evidence supports a bounded test proposal, never real execution or a claimed observed outcome. Treat a changed input or stale revision as a reason to reopen. Require separately labeled modeled opportunity, independently observed contribution and cash/investment implications, and preserve the accepted condition with a scoped recheck trigger.

For recurring decisions, compare the recorded prediction, authorized action, independent observed outcome and settled
cost (when applicable), keeping missing, held, reopened and rejected cases in the eligible denominator. Route a confirmed
capability gap first to [capability gap radar](../capability-gap-radar/SKILL.md), then if justified to the shared
[evidence-gated learning loop](https://github.com/tatesocha/engineering-playbook/blob/main/skills/evidence-gated-learning/SKILL.md): one bounded proposal, frozen
baseline, untouched evaluation cases and independent promotion. Handoff only scoped evidence IDs and unresolved
questions to engineering, design or research/content; a corrected skill is not approval of a product decision, deployment,
publication or training reuse. Record the next falsifiable product hypothesis and recheck trigger in the existing decision record.

## Deliverable

Return SHIP/HOLD/STOP recommendation or explicit simulated label, evidence table/unknowns, alternatives, owner/decision receipt, next step and recheck conditions; no action taken.

## Example (fictional)

A fictional all-green local test with unverified external record yields HOLD; a signed consent for a pilot is not proof that its output was accepted.
