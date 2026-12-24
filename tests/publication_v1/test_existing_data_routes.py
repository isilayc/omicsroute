"""Regression tests for existing-data routes discovered in the 2026-12-24 UX walkthrough."""
from __future__ import annotations

import unittest

from fastapi.testclient import TestClient

from api.main import app


class ExistingDataRouteTests(unittest.TestCase):
    def setUp(self):
        self.client = TestClient(app)

    def inspect(self, sample, data_state, goal, template_id=None):
        request = {"sample_type": sample, "data_state": data_state, "goal": goal}
        if data_state == "raw_reads":
            request.update(sequencing="Illumina", read_type="Paired-end")
        strategies = self.client.post("/v1/strategies", json=request)
        self.assertEqual(strategies.status_code, 200)
        routes = strategies.json()["strategies"]
        if template_id:
            routes = [route for route in routes if route["id"] == template_id]
        self.assertEqual(len(routes), 1)
        request["workflow_id"] = routes[0]["id"]
        response = self.client.post("/v1/workflow/inspect", json=request)
        self.assertEqual(response.status_code, 200)
        data = response.json()
        self.assertTrue(data["dependency"]["valid"], data["dependency"])
        return data

    def test_bulk_rna_existing_gene_count_matrix(self):
        route = self.inspect("Bulk transcriptome", "gene_count_matrix",
                             "Differential expression")
        self.assertEqual([s["operation"] for s in route["workflow"]["steps"]],
                         ["differential_expression"])
        self.assertEqual(set(route["dependency"]["steps"][0]["runnable_tools"]),
                         {"deseq2", "edger"})
        self.assertEqual({s["id"] for s in route["required_inputs"]},
                         {"gene_count_matrix", "sample_metadata", "analysis_design"})

    def test_virome_existing_viral_fasta_votu(self):
        route = self.inspect("Virome", "viral_fasta", "Viral clustering / vOTU analysis")
        self.assertEqual([s["operation"] for s in route["workflow"]["steps"]],
                         ["viral_genome_quality", "viral_votu_clustering"])
        self.assertEqual({s["id"] for s in route["required_inputs"]}, {"viral_fasta"})
        self.assertEqual(route["dependency"]["steps"][0]["runnable_tools"], ["checkv"])
        self.assertEqual(route["dependency"]["steps"][1]["runnable_tools"], ["vclust"])

    def test_bulk_rna_raw_read_route_unchanged(self):
        route = self.inspect("Bulk transcriptome", "raw_reads", "Differential expression",
                             "bulk_transcriptome_illumina_differential_expression_alignment")
        self.assertEqual([s["operation"] for s in route["workflow"]["steps"]],
                         ["raw_read_qc", "read_preprocessing", "transcriptome_indexing",
                          "rna_alignment", "alignment_processing", "gene_quantification",
                          "differential_expression"])

    def test_virome_raw_read_route_unchanged(self):
        route = self.inspect("Virome", "raw_reads", "Viral clustering / vOTU analysis",
                             "virome_illumina_votu_clustering")
        self.assertEqual([s["operation"] for s in route["workflow"]["steps"]],
                         ["raw_read_qc", "read_preprocessing", "metagenome_assembly",
                          "viral_sequence_detection", "viral_genome_quality",
                          "viral_votu_clustering"])


if __name__ == "__main__":
    unittest.main()
