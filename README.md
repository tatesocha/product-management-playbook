# Product management playbook

A small, original, evidence-first operating system for PM work, not a general template library. Each skill advances a decision and produces a portable record. Thirteen skills can be used separately or chained; choose one lead for the decision and add only a companion that resolves a separate uncertainty.

**Start:** [AGENTS.md](AGENTS.md) (Claude: [CLAUDE.md](CLAUDE.md)). Use the route and the [decision contract](docs/decision-contract.md). For the selection rationale and overlap analysis see [SWOT and selection](docs/selection.md). For personal study see [learning index](docs/learning.md). References and licenses are [here](docs/references.md); see also [commercial references](docs/commercial-references.md).

| Skill | Primary decision |
| --- | --- |
| [Product strategy](skills/product-strategy/SKILL.md) | Where should we compete, and how will we earn advantage? |
| [Buyer evidence](skills/buyer-evidence/SKILL.md) + [deeper discovery](skills/buyer-evidence/references/deeper-discovery.md) | Is there observed demand for a named problem? |
| [Opportunity investment](skills/opportunity-investment/SKILL.md) | Which opportunity deserves scarce capacity, and why now? |
| [Distribution economics](skills/distribution-economics/SKILL.md) | Which acquisition or expansion motion earns the next investment? |
| [Pricing and packaging](skills/pricing-packaging/SKILL.md) | Which offer earns sustainable, understood customer value? |
| [Falsifiable experiments](skills/falsifiable-experiments/SKILL.md) | What observation would change our mind, including a scenario comparison? |
| [Solution economics](skills/solution-economics/SKILL.md) | Build, buy, manual, optimization, simulation, model or no solution? |
| [Outcome contract](skills/outcome-contract/SKILL.md) | What exactly must be demonstrated to accept the work? |
| [Pilot agreement](skills/pilot-agreement/SKILL.md) | Who has authority and what will count as first value? |
| [Measurement contract](skills/measurement-contract/SKILL.md) | Which denominator, comparison and economics establish outcome? |
| [Adoption diagnosis](skills/adoption-diagnosis/SKILL.md) | Is retained value real, and where is it failing? |
| [Product decision gate](skills/product-decision-gate/SKILL.md) | Ship, hold, stop, or retire this specific bet? |

## Maintenance

[Capability gap radar](skills/capability-gap-radar/SKILL.md) reviews whether to improve, pair, create or leave skills alone. It is not a required customer decision stage.

The shared [evidence-gated learning loop](https://github.com/tatesocha/engineering-playbook/blob/main/skills/evidence-gated-learning/SKILL.md) turns recurring
verified failure into a bounded candidate change, held-out evaluation and independent promotion, without altering
decision or release authority. Link product decisions and measured outcomes to the appropriate
[Engineering Playbook](https://github.com/tatesocha/engineering-playbook),
[Design Skills](https://github.com/tatesocha/design-skills) or
[Content & Research Playbook](https://github.com/tatesocha/content-research-playbook) work; verified editorial and
commercial observations can inform later hypotheses, not authorize outreach or substitute for customer outcome proof.

## Useful pairings

| Decision | Lead → companion |
| --- | --- |
| New market or pivot | Product strategy → buyer evidence → opportunity investment |
| Reach and activation | Distribution economics → measurement contract / adoption diagnosis |
| Price and package | Pricing and packaging → solution economics / distribution economics |
| Uncertain product bet | Opportunity investment → buyer evidence / falsifiable experiments |
| Pilot and delivery | Pilot agreement → outcome contract / measurement contract |
| Evidence review | Product decision gate → only the skill that owns the unresolved proof |

A slash means choose the relevant companion(s); this is not a mandatory chain. Pass the same evidence IDs, revision, owner and unanswered question to the next skill.

For scenario-driven operations and recurring outcome learning, use the [scenario comparison and outcome learning companion](docs/scenario-outcome-learning.md) alongside the applicable primary skill. It pairs optional tools with a native baseline, independent feasibility/readback and settled economics. It is a companion, not an additional skill, execution permission or a dependency.

Explore the [commercial decision cases](examples/commercial-cases.md) for the eight fictional product models and one public evidence-boundary case.

## Run

Open a clone in your chosen agent. Point it to AGENTS.md and the relevant SKILL.md file. No plugins, services, packages or commands are automatically installed or run. Skills can be read independently; for the shared receipt copy the repository as a whole. A clone does not activate analytics, authorize outreach, or release software.

The offline executable evidence gate checks submitted record consistency against an externally pinned plan digest, not factual authenticity or real model behavior:

```sh
python3 -I scripts/check.py
python3 -I -m unittest discover -s tests -v
python3 -I scripts/decision_gate.py examples/positive.json --expected-plan-sha256 "$(cat examples/positive.plan.sha256)"
```

The last example uses synthetic evidence and returns a **simulated** disposition. It cannot grant authority. No source company data is included. Store real records only in approved private project stores; reference them by scoped ID, not raw confidential content. Never copy a private record into a reusable repository. The public-facing design and engineering playbooks retain their own authority.

Optional quality evidence for calibrated judges, repeated-run reliability, settled outcome economics and user comprehension uses the same CLI gate with a separately frozen plan. Read the [worked synthetic exercise](examples/quality-worked-case.md). It never substitutes for independent acceptance or real proof.
