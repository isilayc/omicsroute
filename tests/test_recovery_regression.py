import unittest
from unittest.mock import patch

from api.main import _step_recovery
from engine.fallbacks import resolve_step_recovery


def candidate(name, status):
    return {"id": name, "name": name, "_assessment": {
        "dependency": {"status": "runnable"},
        "constraint": {"status": status},
    }}


class RecoveryRegression(unittest.TestCase):
    def test_status_matrix(self):
        cases = [
            ("block", "needs_input", "needs_input"),
            ("block", "pass", "continue"),
            ("block", "block", "blocked"),
            ("needs_input", "needs_input", "needs_input"),
            ("pass", "block", "continue"),
        ]
        with patch("api.main.resolve_step_recovery", return_value={}):
            for a, b, expected in cases:
                with self.subTest(a=a, b=b):
                    step = {"tools": [candidate("a", a), candidate("b", b)]}
                    result = _step_recovery({"steps": [step]}, step)
                    self.assertEqual(result["status"], expected)
                    if expected != "continue":
                        self.assertEqual(result["ready_tools"], [])

    def test_profile_forwarded_from_api(self):
        profile = {"example_field": 123}
        step = {"tools": [candidate("a", "block")]}
        with patch("api.main.resolve_step_recovery", return_value={}) as fallback:
            _step_recovery({"steps": [step]}, step, dataset_profile=profile)
            self.assertEqual(fallback.call_args.kwargs["profile"], profile)

    def test_fallback_profile_and_incomplete_candidate(self):
        profile = {"example_field": 123}
        step = {"operation": "example"}
        workflow = {"steps": [step]}
        record = {"source": "same_step", "tool_id": "b",
                  "constraint_status": "needs_input"}
        with patch("engine.fallbacks.find_constraint_fallbacks",
                   return_value={"alternatives": [record]}) as lookup:
            result = resolve_step_recovery(workflow, step, ["a"], profile=profile)
            self.assertEqual(lookup.call_args.kwargs["profile"], profile)
            self.assertEqual(result["direct_tool_ids"], [])
            self.assertTrue(result["remediations"])

    def test_eligible_fallback(self):
        step = {"operation": "example"}
        record = {"source": "same_step", "tool_id": "b",
                  "constraint_status": "pass"}
        with patch("engine.fallbacks.find_constraint_fallbacks",
                   return_value={"alternatives": [record]}):
            result = resolve_step_recovery({"steps": [step]}, step, ["a"])
            self.assertEqual(result["direct_tool_ids"], ["b"])


if __name__ == "__main__":
    unittest.main()
