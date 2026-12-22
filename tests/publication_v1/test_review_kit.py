"""Exercise the review kit with labelled dummy records, not study data."""
import csv
from pathlib import Path
from tempfile import TemporaryDirectory
import unittest

from tests.publication_v1.make_review_kit import blind, prepare, read


class ReviewKitTests(unittest.TestCase):
    def test_blind_round_trip(self):
        with TemporaryDirectory() as temp:
            folder = Path(temp) / "kit"
            prepare(folder)
            with self.assertRaises(ValueError):
                blind(folder)
            for name in ("cases", "outputs"):
                path = folder / f"{name}.csv"
                with path.open(newline="", encoding="utf-8") as f:
                    items = list(csv.DictReader(f))
                with path.open("w", newline="", encoding="utf-8") as f:
                    writer = csv.DictWriter(f, fieldnames=items[0].keys())
                    writer.writeheader()
                    for record in items:
                        if name == "outputs":
                            record["response"] = record["case_id"] + record["arm"]
                        writer.writerow({k: v or "dummy" for k, v in record.items()})
            blind(folder)
            key = read(folder / "PRIVATE_key.csv", ["reviewer", "case_id", "label"])
            self.assertEqual(len(key), 336)
            for reviewer in ("R1", "R2", "R3"):
                with (folder / "blinded" / f"{reviewer}.csv").open(
                    newline="", encoding="utf-8"
                ) as f:
                    rows = list(csv.DictReader(f))
                self.assertEqual(len(rows), 112)
                self.assertNotIn("arm", rows[0])
                self.assertNotIn("required_elements", rows[0])
                self.assertNotIn("reference", rows[0])
                for row in rows:
                    case = row["case_id"]
                    arm = key[reviewer, case, row["label"]]["arm"]
                    self.assertEqual(row["response"], case + arm)
                    self.assertEqual(row["acceptable"], "")
