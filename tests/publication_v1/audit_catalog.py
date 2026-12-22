"""Count dictionary coverage only. No searches or workflow execution."""
from collections import Counter
from pathlib import Path

import yaml

from engine.workflow_research import SIGNALS, canonical_operation


def audit():
    root = Path(__file__).resolve().parents[2]
    workflows = yaml.safe_load((root / "data/workflows.yaml").read_text(encoding="utf-8"))
    totals = Counter()
    codes = Counter()
    for workflow in workflows.values():
        steps = [step["operation"] for step in workflow["steps"]]
        codes.update(steps)
        n = sum(canonical_operation(op) in SIGNALS for op in steps)
        totals["full" if steps and n == len(steps) else "partial" if n else "none"] += 1
    mapped = [code for code in codes if canonical_operation(code) in SIGNALS]
    print(f"Static workflows: {len(workflows)}; all / some / no steps mapped: "
          f"{totals['full']} / {totals['partial']} / {totals['none']}")
    print(f"Mapped raw operation codes: {len(mapped)}/{len(codes)}")
    print(f"Mapped step occurrences: {sum(codes[k] for k in mapped)}/{sum(codes.values())}")
    print("Unmapped codes by occurrence count:")
    for code, n in codes.most_common():
        if code not in mapped:
            print(f"{n:4}  {code}")


if __name__ == "__main__":
    audit()
