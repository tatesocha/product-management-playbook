#!/usr/bin/env python3
"""Validate source structure without installing anything or running models."""
from pathlib import Path
import re
import sys
ROOT = Path(__file__).resolve().parents[1]
expected = {"buyer-evidence", "opportunity-investment", "falsifiable-experiments", "solution-economics",
            "outcome-contract", "pilot-agreement", "measurement-contract", "adoption-diagnosis",
            "product-decision-gate", "capability-gap-radar",
            "product-strategy", "distribution-economics", "pricing-packaging"}
skills = {p.parent.name: p for p in (ROOT / "skills").glob("*/SKILL.md")}
assert set(skills) == expected, "skill coverage"
r = (ROOT / "README.md").read_text()
for name,p in skills.items():
    content = p.read_text()
    m = re.match(r"\A---\nname: ([a-z-]+)\ndescription: ([^\n]+)\n---\n", content)
    assert m and m[1] == name and 25 <= len(m[2]) <= 260, name
    assert all(h in content for h in ("## Procedure", "## Deliverable", "## Example (fictional)")), name
    assert f"skills/{name}/SKILL.md" in r, name
assert "[AGENTS.md](AGENTS.md)" in (ROOT / "CLAUDE.md").read_text()
links = 0
for p in ROOT.rglob("*.md"):
    for ref in re.findall(r"\]\(([^ )]+)\)", p.read_text()):
        if ref.startswith(("http://", "https://", "#")):
            continue
        path = (p.parent / ref.split("#")[0]).resolve()
        assert path.is_relative_to(ROOT) and path.exists(), f"broken/escaping link: {p.name} {ref}"
        links += 1
print(f"PASS {len(skills)} original skills; {links} local links; canonical instructions")
