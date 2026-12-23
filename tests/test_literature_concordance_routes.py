import unittest

from engine.dependencies import validate_workflow, get_tool_routes
from engine.recommender import build_workflow, get_workflow_strategies
from api.main import WorkflowInspectRequest, workflow_inspect


class LiteratureRoutes(unittest.TestCase):
    def check_route(self, wid, sample_type, goal, expected):
        self.assertTrue(validate_workflow(wid)["valid"], wid)
        self.assertIn(wid, str(get_workflow_strategies(sample_type, "Illumina", "Paired-end", goal)))
        result = workflow_inspect(WorkflowInspectRequest(
            sample_type=sample_type, sequencing="Illumina", read_type="Paired-end",
            goal=goal, workflow_id=wid,
        ))
        actual = {s["operation"]: {t["id"] for t in s["tools"]} for s in result["workflow"]["steps"]}
        for operation, tools in expected.items():
            self.assertTrue(set(tools).issubset(actual[operation]), (wid, operation))
        return actual

    def test_functional_strategies(self):
        direct = self.check_route("metagenome_illumina_functional", "Metagenome", "Functional profiling", {"functional_profiling": ["humann"]})
        self.assertNotIn("gene_prediction", direct)
        assembled = self.check_route("metagenome_illumina_functional_assembly_annotation", "Metagenome", "Functional profiling", {
            "metagenome_assembly": ["megahit", "metaspades"], "gene_prediction": ["prodigal"], "functional_annotation": ["eggnog_mapper"]})
        self.assertNotIn("functional_profiling", assembled)

    def test_mag_dereplication_is_separate_strategy(self):
        base = self.check_route("metagenome_illumina_mag_coassembly", "Metagenome", "MAG reconstruction", {"mag_quality": ["checkm2", "checkm"]})
        self.assertNotIn("mag_dereplication", base)
        self.check_route("metagenome_illumina_mag_coassembly_dereplication", "Metagenome", "MAG reconstruction", {"mag_quality": ["checkm2", "checkm"], "mag_dereplication": ["drep"]})
        self.assertTrue(any("mag_quality_report" in r["requires"] for r in get_tool_routes("drep")))

    def test_rna_and_virome_quality(self):
        self.check_route("bulk_transcriptome_illumina_differential_expression_alignment", "Bulk transcriptome", "Differential expression", {"raw_read_qc": ["fastqc"], "read_preprocessing": ["trimmomatic"], "gene_quantification": ["htseq_count"]})
        self.check_route("virome_illumina_votu_clustering", "Virome", "Viral clustering / vOTU analysis", {"raw_read_qc": ["fastqc"], "read_preprocessing": ["cutadapt", "trimmomatic"], "metagenome_assembly": ["metaspades"]})

    def test_short_only_never_satisfies_hybrid_unicycler(self):
        self.check_route("bacterial_illumina_wgs", "Bacterial isolate", "Whole genome characterization", {"genome_assembly": ["unicycler_short"]})
        self.assertTrue(all("long_fastq" in r["requires"] for r in get_tool_routes("unicycler")))
        self.assertTrue(all("long_fastq" not in r["requires"] for r in get_tool_routes("unicycler_short")))


if __name__ == "__main__":
    unittest.main()
