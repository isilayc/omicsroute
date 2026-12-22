"""Offline checks for the public literature response. Run with unittest discovery."""
import unittest
from unittest.mock import patch

from api.main import WorkflowResearchRequest, strategies, workflow_research
from engine.workflow_research import analyze, research_workflow


class LiteratureTests(unittest.TestCase):
    @patch("engine.workflow_research._search_one")
    def test_one_step_and_sixteen_unrelated_publications(self, search):
        papers = [{"title": f"An unrelated report {i}", "doi": f"10.0000/test.{i}"}
                  for i in range(16)]
        search.side_effect = lambda provider, q, years, limit: (
            provider, q, {"results": papers[:8] if provider == "OpenAlex" else papers[8:]}
        )
        request = WorkflowResearchRequest(
            sample_type="Eukaryotic genome", data_state="genome_assembly",
            goal="Organism identification / closest reference match",
        )
        request.workflow_id = strategies(request)["strategies"][0]["id"]
        result = workflow_research(request)
        self.assertEqual(result["paper_count"], 16)
        self.assertEqual(result["planned_operation_count"], 1)
        self.assertEqual(result["assessed_operation_count"], 1)
        self.assertEqual(result["planner_alignment_fraction"], 0)
        row = result["operation_support"][0]
        self.assertEqual(row["operation"], "genome_identification")
        self.assertEqual(row["assessment"], "no_match")

    def test_distinct_planned_rows_in_route_order(self):
        result = analyze([{"title": "Genome assembly."}], [
            "unlisted", "genome_assembly", "hybrid_genome_assembly",
            "unlisted", "gene_prediction",
        ])
        rows = [r for r in result["operation_support"] if r["planned"]]
        self.assertEqual([r["assessment"] for r in rows], ["unmapped", "matched", "no_match"])
        self.assertEqual(result["planned_step_count"], 5)
        self.assertEqual(result["planned_operation_count"], 3)
        self.assertEqual(result["mapped_operation_count"], 2)
        self.assertEqual(result["unmapped_operations"], ["unlisted"])
        self.assertEqual(result["planner_alignment_fraction"], 0.5)

    def test_no_denominator_is_not_zero(self):
        for papers, planned in [
            ([], ["gene_prediction"]), ([{"title": None, "abstract": "  "}], ["gene_prediction"]),
            ([{"title": "Report"}], ["unlisted"]), ([{"title": "Report"}], []),
        ]:
            result = analyze(papers, planned)
            self.assertEqual(result["assessed_operation_count"], 0)
            self.assertIsNone(result["planner_alignment_fraction"])

    def test_word_and_field_boundaries(self):
        result = analyze([
            {"title": "Hypothesis: genome", "abstract": "identification"},
            {"title": "Closest reference genome."},
        ], ["assembly_polishing", "genome_identification"])
        first, second = result["operation_support"][:2]
        self.assertEqual(first["assessment"], "no_match")
        self.assertEqual(second["supporting_paper_count"], 1)
        self.assertEqual(second["papers"][0]["matched_signals"], ["closest reference genome"])

    @patch("engine.workflow_research._search_one", side_effect=TimeoutError("timeout"))
    def test_provider_failure(self, search):
        result = research_workflow("Example", None, None, "Test", None, ["genome_identification"])
        self.assertTrue(result["partial_errors"])
        self.assertEqual(result["operation_support"][0]["assessment"], "no_text")
        self.assertIsNone(result["planner_alignment_fraction"])
