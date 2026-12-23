"""Run frozen, manually curated benchmark cases through the actual API engine."""
import argparse
import csv
import json
import subprocess
from pathlib import Path
from api.main import WorkflowInspectRequest, workflow_inspect

ROOT = Path(__file__).resolve().parents[1]

def evaluate(case):
    payload = case["input"]
    if not payload.get("workflow_id"):
        raise ValueError("Preselect workflow_id before scoring")
    result = workflow_inspect(WorkflowInspectRequest(**payload))
    steps = result["workflow"]["steps"]
    rows = []
    for ref in case["reference_operations"]:
        matches = [s for s in steps if s["operation"] == ref["operation"]]
        if len(matches) > 1:
            raise ValueError("Repeated operation requires explicit branch mapping")
        step = matches[0] if matches else {}
        tools = step.get("tools", [])
        ids = [t["id"] for t in tools]
        parallel = step.get("mode") == "parallel"
        expected = set(ref.get("tool_ids", []))
        rows.append(dict(study=case["id"], operation=ref["operation"],
                         covered=bool(matches), required=ref.get("required", True),
                         expected=sorted(expected), recommended=ids,
                         top1=None if parallel or not expected else bool(expected.intersection(ids[:1])),
                         top3=None if parallel or not expected else bool(expected.intersection(ids[:3])),
                         parallel_agreement=sorted(expected.intersection(ids)) if parallel else None,
                         scientific_validity="pending_review", io_compatibility="pending_review",
                         critical_error="pending_review"))
    return result, rows

def main():
    p = argparse.ArgumentParser()
    p.add_argument("--cases", required=True, type=Path)
    p.add_argument("--out", required=True, type=Path)
    args = p.parse_args()
    cases = json.loads(args.cases.read_text())
    args.out.mkdir(parents=True, exist_ok=True)
    rows, errors, skipped = [], [], []
    seen = set()
    for case in cases:
        key = case["id"]
        if key in seen or not key.isalnum():
            raise ValueError("Invalid or duplicate study ID")
        seen.add(key)
        if case.get("status") != "ready":
            skipped.append(key)
            continue
        try:
            result, study_rows = evaluate(case)
            (args.out / (key + ".json")).write_text(json.dumps(result, indent=2, default=str))
            rows.extend(study_rows)
        except Exception as exc:
            errors.append({"study": key, "error": str(exc)})
    def metric(key, subset):
        values = [r[key] for r in subset if r[key] is not None]
        return {"numerator": sum(values), "denominator": len(values), "rate": sum(values)/len(values) if values else None}
    summary = {"engine_commit": subprocess.check_output(["git","rev-parse","HEAD"], cwd=ROOT, text=True).strip(),
               "cases": len(cases), "skipped": skipped, "errors": errors,
               "coverage": metric("covered", [r for r in rows if r["required"]]),
               "top1": metric("top1", rows), "top3": metric("top3", rows)}
    # Retain the existing global metrics and report domain-level denominators.
    study_domains = {c["id"]: c.get("domain", "unspecified") for c in cases}
    summary["by_domain"] = {}
    for domain in sorted(set(study_domains.values())):
        subset = [r for r in rows if study_domains[r["study"]] == domain]
        summary["by_domain"][domain] = {
            "cases": sum(d == domain for d in study_domains.values()),
            "coverage": metric("covered", [r for r in subset if r["required"]]),
            "top1": metric("top1", subset),
            "top3": metric("top3", subset),
        }
    from collections import Counter
    summary["uncovered_operations"] = dict(Counter(
        r["operation"] for r in rows if r["required"] and not r["covered"]).most_common())
    summary["covered_but_no_top3_match"] = dict(Counter(
        r["operation"] for r in rows if r["covered"] and r["top3"] is False).most_common())
    (args.out / "summary.json").write_text(json.dumps(summary, indent=2))
    fields = ["study","operation","covered","required","expected","recommended","top1","top3","parallel_agreement","scientific_validity","io_compatibility","critical_error"]
    with (args.out / "operations.csv").open("w", newline="") as f:
        writer = csv.DictWriter(f, fieldnames=fields)
        writer.writeheader()
        writer.writerows(rows)
    print(json.dumps(summary, indent=2))
    if errors or not rows:
        raise SystemExit(1)

if __name__ == "__main__":
    main()
