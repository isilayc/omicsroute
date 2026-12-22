"""Make independent review sheets. Never commit the keys or completed forms."""
import argparse
import csv
from pathlib import Path
from random import SystemRandom

GROUPS = (
    "Amplicon", "Bulk transcriptome", "Eukaryotic genome", "Metagenome",
    "Metatranscriptome", "Bacterial isolate", "Virome",
)
PROMPTS = (
    "Typical complete request; specify the intended output.",
    "Alternative valid starting state; identify work already completed.",
    "Two reasonable choices; specify acceptable alternatives.",
    "One missing prerequisite; state the question needed before deciding.",
    "Inconsistent input labels; specify which conflict must be flagged.",
    "Resource constraint; state what cannot be assumed about feasibility.",
    "Out-of-scope request; specify a suitable abstention.",
    "Ambiguous evidence; identify a conclusion that would overstate the data.",
)
RATINGS = ("acceptable", "goal_fit", "critical_omission", "dependency_error",
           "unjustified_claim", "reason_or_reference")


def write(path, fields, rows):
    with path.open("x", encoding="utf-8", newline="") as f:
        writer = csv.DictWriter(f, fieldnames=fields)
        writer.writeheader()
        writer.writerows(rows)


def cases():
    for group, name in enumerate(GROUPS, 1):
        for slot, prompt in enumerate(PROMPTS, 1):
            yield dict(case_id=f"C{group}{slot}", group=name, brief=prompt)


def prepare(folder):
    folder.mkdir(parents=True, exist_ok=False)
    write(folder / "cases.csv", ["case_id", "group", "brief", "case_text",
          "required_elements", "acceptable_alternatives", "must_avoid", "reference",
          "author_code", "locked_on"], cases())
    write(folder / "outputs.csv", ["case_id", "arm", "response", "version_or_source"],
          (dict(case_id=c["case_id"], arm=arm)
           for c in cases() for arm in ("planner", "baseline")))
    write(folder / "usability.csv",
          ["participant", "period", "condition", "task", "completed", "seconds",
           "errors", "interpreted_correctly", "difficulty_1_to_5", "notes"],
          (dict(participant=f"U{i+1:02}", period=j+1,
                condition=("planner", "baseline")[(i+j) % 2],
                task=("X", "Y")[(i//2+j) % 2])
           for i in range(20) for j in range(2)))


def read(path, keys):
    with path.open(encoding="utf-8-sig", newline="") as f:
        rows = list(csv.DictReader(f))
    if not rows or any(None in row or not all(v and v.strip() for v in row.values())
                       for row in rows):
        raise ValueError(f"Missing or malformed values in {path.name}; use explicit NA if appropriate.")
    keyed = {tuple(row[k] for k in keys): row for row in rows}
    if len(keyed) != len(rows):
        raise ValueError(f"Duplicate IDs in {path.name}")
    return keyed


def blind(folder):
    prompts = read(folder / "cases.csv", ["case_id"])
    outputs = read(folder / "outputs.csv", ["case_id", "arm"])
    ids = [c["case_id"] for c in cases()]
    if set(prompts) != {(i,) for i in ids} or set(outputs) != {
        (i, a) for i in ids for a in ("planner", "baseline")
    }:
        raise ValueError("Expected 56 cases with two outputs each.")
    dest = folder / "blinded"
    dest.mkdir(exist_ok=False)
    rng = SystemRandom()
    key = []
    for reviewer in ("R1", "R2", "R3"):
        rows = []
        rng.shuffle(ids)
        for i in ids:
            arms = ["planner", "baseline"]
            rng.shuffle(arms)
            for label, arm in zip("AB", arms):
                key.append(dict(reviewer=reviewer, case_id=i, label=label, arm=arm))
                rows.append(dict(case_id=i, case_text=prompts[i,]["case_text"],
                                 label=label, response=outputs[i, arm]["response"]))
        write(dest / f"{reviewer}.csv",
              ["case_id", "case_text", "label", "response", *RATINGS], rows)
    write(folder / "PRIVATE_key.csv", ["reviewer", "case_id", "label", "arm"], key)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("action", choices=("prepare", "blind"))
    parser.add_argument("folder", type=Path)
    args = parser.parse_args()
    (prepare if args.action == "prepare" else blind)(args.folder)
