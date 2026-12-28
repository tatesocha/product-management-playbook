---
name: outcome-contract
description: When converting an opportunity into a PRD, user stories, measurable acceptance criteria or scope for engineering/design; not for code implementation.
---

# Outcome contract

Decide what must be true for this useful result to count as accepted.

## Procedure

Name task actor, intended result, input/output and recipient. Specify expected scope, negative states, measurable behavior, exact evidence and named decision maker. Separate requested, built, verified, accepted, activated and observed-outcome states. For each criterion specify exact entry path and observable independently verifiable output, source/revision, representative variation, failure behavior, acceptance threshold and unmet behavior (HOLD/FAIL). A passed UI test is not external-system evidence. Distinguish a decision waiver by the authorized owner from actual successful outcome; preserve failed or skipped conditions.

For human-facing decision or exception states, add a comprehension test when scope warrants: can the intended operator explain the outcome, what remains unknown and next safe action unaided? Test contradictory, stale, unresolved and rejected cases, not preference or visual polish alone. Design owns the mockup and review; PM owns the comprehension question and qualified denominator. A judge score or correct prototype answer is not customer acceptance, real usage, or release authorization. Use compact spec then stories only where they clarify a handoff. State non-goals, data permissions, tradeoffs and dependency boundary; shipping requires separate engineering checks and actual release authorization. Design receives real copy/evidence/visual requirements; engineering receives invariants, tests and scope. A changed spec/revision supersedes earlier receipts; verify exact new target before passing.

## Deliverable

Return concise PRD/acceptance table, IDs per criterion, positive/negative behavior, exact revision target, dependencies, release boundaries, named acceptance owner and re-test triggers.

## Example (fictional)

A synthetic 'sent' badge cannot count as delivered; acceptance needs independently observed destination receipt for the exact version. No receipt: mark not verified, not completed.
