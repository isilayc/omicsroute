"""Development examples for lexical matching; not independent scientific ratings."""
import unittest
from unittest.mock import patch

from engine.literature_terms import MENTIONS
from engine.workflow_research import analyze, research_workflow

# PMID, title only, explicit mentions among the new operation labels.
# Source: https://pubmed.ncbi.nlm.nih.gov/<PMID>/
TITLES = [
    ("9675907", "Differential gene expression in Arabidopsis monitored using cDNA arrays.",
     ["differential_expression"]),
    ("11318142", "Bayesian phylogenetic inference via Markov chain Monte Carlo methods.",
     ["phylogenetic_inference"]),
    ("18630745", "Analysis of alternative splicing in plants with bioinformatics tools.",
     ["alternative_splicing"]),
    ("20014584", "Alpha and beta diversity of plants and animals along a tropical land-use gradient.",
     ["alpha_diversity", "beta_diversity"]),
    ("22690619", "Woody encroachment decreases diversity across North American grasslands and savannas.",
     []),
    ("22898705", "Comparative genomics approaches to understanding and manipulating plant metabolism.",
     ["comparative_genomics"]),
    ("27115644", "Functional Analysis of Metabolomics Data.",
     []),
    ("29040451", "An omnibus test for differential distribution analysis of microbiome sequencing data.",
     []),
    ("30945191", "De Novo Plant Transcriptome Assembly and Annotation Using Illumina RNA-Seq Reads.",
     ["transcript_assembly"]),
    ("36455295", "YMLA: A comparative platform to carry out functional enrichment analysis for multiple gene lists in yeast.",
     ["functional_enrichment"]),
    ("36617187", "Benchmarking differential abundance analysis methods for correlated microbiome sequencing data.",
     ["differential_abundance"]),
    ("37147282", "Clarifying the effect of biodiversity on productivity in natural ecosystems with longitudinal data and methods for causal inference.",
     []),
    ("37448139", "Interpreting phylogenetic placements for taxonomic assignment of environmental DNA.",
     ["taxonomy_assignment"]),
    ("41144790", "EasyAmplicon 2: Expanding PacBio and Nanopore Long Amplicon Sequencing Analysis Pipeline for Microbiome.",
     ["amplicon_end_to_end"]),
]


class MentionTests(unittest.TestCase):
    def test_pubmed_title_panel(self):
        for pmid, title, expected in TITLES:
            with self.subTest(pmid=pmid):
                result = analyze([{"title": title}], MENTIONS)
                hits = [row["operation"] for row in result["operation_support"]
                        if row["planned"] and row["assessment"] == "matched"]
                self.assertCountEqual(hits, expected)

    def test_mention_location_and_single_count_per_record(self):
        result = analyze([
            {"title": "α‑diversity", "abstract": "Alpha diversity and β–diversity"},
            {"title": "Beta diversity", "abstract": " "},
            {"abstract": "No differential gene expression was detected."},
            {"title": None},
        ], ["alpha_diversity", "beta_diversity", "differential_expression"])
        alpha, beta, expression = result["operation_support"][:3]
        self.assertEqual(alpha["supporting_paper_count"], 1)
        self.assertEqual(alpha["papers"][0]["matched_fields"],
                         {"title": ["α diversity"], "abstract": ["alpha diversity"]})
        self.assertEqual(beta["supporting_paper_count"], 2)
        # A negative finding is still a mention; do not classify it as validation.
        self.assertEqual(expression["assessment"], "matched")
        self.assertEqual(result["title_only_paper_count"], 1)
        self.assertEqual(result["papers_with_abstract"], 2)
        self.assertEqual(result["searchable_paper_count"], 3)

    def test_no_broad_topic_or_software_name_as_proxy(self):
        result = analyze([{"title": "Genome, diversity, abundance, RNA and assembly.",
                           "abstract": "SILVAngs. DRAM-v. Taxonomy. Mapping. Annotation."}],
                         [*MENTIONS, "silvangs_input_preparation", "dramv_preparation"])
        self.assertEqual(result["unmapped_operations"], ["silvangs_input_preparation", "dramv_preparation"])
        self.assertEqual(result["planned_operations_with_literature_signal"], 0)

    @patch("engine.workflow_research.search_workflow_literature")
    def test_retrieval_and_recommendations_are_unchanged(self, search):
        search.return_value = {"results": [
            {"title": "Differential gene expression in plants"},
            {"title": "Alternative splicing and comparative genomics"},
        ]}
        result = research_workflow("Example", None, None, "Example", None,
                                   ["differential_expression", "functional_enrichment"])
        search.assert_called_once()
        self.assertFalse(result["targeted_followup_triggered"])
        self.assertEqual(result["planned_operations_with_literature_signal"], 1)
        self.assertEqual(result["contextual_candidate_operations"], [])
        self.assertFalse(any(r["operation"] == "alternative_splicing"
                             for r in result["operation_support"]))
