# Product management playbook

A small, original, evidence-first operating system for PM work, not a general template library. Each skill advances a decision and produces a portable record. The ten skills can be used separately or chained.

**Start:** [AGENTS.md](AGENTS.md) (Claude: [CLAUDE.md](CLAUDE.md)). Use the route and the [decision contract](docs/decision-contract.md). For the selection rationale and overlap analysis see [SWOT and selection](docs/selection.md). For personal study see [learning index](docs/learning.md). References and licenses are [here](docs/references.md).

| Skill | Primary decision |
| --- | --- |
| [Buyer evidence](skills/buyer-evidence/SKILL.md) | Is there observed demand for a named problem? |
| [Opportunity investment](skills/opportunity-investment/SKILL.md) | Which opportunity deserves scarce capacity, and why now? |
| [Falsifiable experiments](skills/falsifiable-experiments/SKILL.md) | What observation would change our mind, including a scenario comparison? |
| [Solution economics](skills/solution-economics/SKILL.md) | Build, buy, manual, optimization, simulation, model or no solution? |
| [Outcome contract](skills/outcome-contract/SKILL.md) | What exactly must be demonstrated to accept the work? |
| [Pilot agreement](skills/pilot-agreement/SKILL.md) | Who has authority and what will count as first value? |
| [Measurement contract](skills/measurement-contract/SKILL.md) | Which denominator, comparison and economics establish outcome? |
| [Adoption diagnosis](skills/adoption-diagnosis/SKILL.md) | Is retained value real, and where is it failing? |
| [Product decision gate](skills/product-decision-gate/SKILL.md) | Ship, hold, stop, or retire this specific bet? |
| [Capability gap radar](skills/capability-gap-radar/SKILL.md) | Improve a skill, pair skills, create one, or do nothing? |

For scenario-driven operations and recurring outcome learning, use the [scenario comparison and outcome learning companion](docs/scenario-outcome-learning.md) alongside the applicable primary skill. It pairs optional tools with a native baseline, independent feasibility/readback and settled economics. It does not add an eleventh skill, execution permission or a dependency.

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
