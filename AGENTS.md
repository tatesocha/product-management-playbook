# Product management agent guidance

Ask what decision is being made and who owns it. Choose the most specific route in [README](README.md); don't invoke all ten skills. Use a decision receipt only when a decision gate or cross-stage handoff actually needs it. Preserve confirmed existing scope, explicit user authorizations and existing canonical work items.

Separate observations, inference, assumptions and unknowns. Evidence must refer to the population, exact artifact/revision, date/window and recipient when relevant. A dashboard, approval or completed activity is not an independently confirmed customer outcome. Unknown is valid; don't invent SPICED fields, demand, measurements, urgency or purchasing intent. Use the [decision contract](docs/decision-contract.md), [references](docs/references.md), and delegated playbooks for their specific scope:

- [Design skills](https://github.com/tatesocha/design-skills) owns visual hierarchy, brand craft and page/copy production, not product entitlement.
- [Engineering playbook](https://github.com/tatesocha/engineering-playbook) owns technical delivery, regression, independent verification, real rollout, CI and release gates.
- [Content and research](https://github.com/tatesocha/content-research-playbook) owns source claims, market/peer research and publication, not customer consent.

For material buyer-facing marketing after discovery, follow the [pinned SPICED transfer in buyer evidence](skills/buyer-evidence/SKILL.md) using the existing authorized private record, never a second ledger. See [current handoff references](docs/references.md#current-canonical-spiced-handoff-separate-from-comparison-snapshots).

Decision evidence is separate from execution authorization. A simulated case, passed local check, generated proposal or accepted spec does not authorize external actions, spend, data collection, customer communication, production changes or release. No customer data in this repo. Don't persist secrets. Record the outcome, unknowns, owner and exact next action in the existing private record. No parallel to-do lists.
