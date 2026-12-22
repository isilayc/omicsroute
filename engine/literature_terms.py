"""Title/abstract vocabulary for existing catalogue labels, not search queries.

Only scan these terms for operations already in the plan. Avoid standalone
tool names, generic topic words and ambiguous abbreviations. A lexical mention
does not imply that the authors used, recommended or evaluated the method.
"""

MENTIONS = {
    "alignment_processing": ("Alignment processing", (
        "alignment processing", "alignment postprocessing", "post processing of alignments",
        "alignment sorting", "bam sorting", "alignment file processing")),
    "alpha_diversity": ("Alpha diversity", (
        "alpha diversity", "α diversity", "alpha and beta diversity", "α and β diversity")),
    "alternative_splicing": ("Alternative splicing", (
        "alternative splicing", "alternative rna splicing", "alternative exon usage")),
    "amplicon_end_to_end": ("Amplicon analysis workflows", (
        "amplicon analysis pipeline", "amplicon sequencing pipeline", "amplicon sequencing analysis pipeline",
        "amplicon sequencing workflow", "amplicon analysis workflow", "metabarcoding pipeline",
        "metabarcoding workflow", "pipeline for amplicon sequencing", "amplicon data analysis pipeline")),
    "amr_detection": ("Resistance detection", (
        "antimicrobial resistance detection", "detection of antimicrobial resistance genes")),
    "asv_inference": ("Amplicon sequence variant inference", (
        "asv inference", "inference of amplicon sequence variants", "amplicon sequence variant inference",
        "inferring amplicon sequence variants", "asv denoising")),
    "auxiliary_metabolic_gene_analysis": ("Auxiliary metabolic gene analysis", (
        "auxiliary metabolic gene analysis", "analysis of auxiliary metabolic genes")),
    "beta_diversity": ("Beta diversity", (
        "beta diversity", "β diversity", "beta and alpha diversity", "β and α diversity")),
    "bin_refinement": ("Genome bin refinement", (
        "bin refinement", "refinement of genome bins", "genome bin refinement")),
    "comparative_genomics": ("Comparative genomics", (
        "comparative genomics", "comparative genomic analysis", "comparative genomic analyses",
        "genome synteny", "synteny analysis")),
    "core_genome_alignment": ("Core genome alignment", (
        "core genome alignment", "core genome alignments", "alignment of core genomes")),
    "coverage_estimation": ("Contig coverage estimation", (
        "contig coverage", "coverage of contigs", "per contig coverage", "contig depth estimation")),
    "differential_abundance": ("Differential abundance", (
        "differential abundance", "differentially abundant taxa", "differentially abundant features")),
    "differential_expression": ("Differential expression", (
        "differential gene expression", "differential expression", "differentially expressed genes",
        "differentially expressed transcripts", "differential transcript expression")),
    "functional_enrichment": ("Functional enrichment", (
        "functional enrichment", "gene set enrichment", "gene ontology enrichment", "go term enrichment")),
    "functional_profiling": ("Functional profiling", (
        "functional profiling", "gene family profiling", "functional profiles", "functional gene profiling")),
    "gene_quantification": ("Gene-level quantification", (
        "gene level quantification", "quantification of gene expression", "gene expression quantification",
        "gene level counts", "gene read counts")),
    "genome_annotation": ("Genome annotation", (
        "genome annotation", "genome annotations", "annotation of genomes", "genomic annotation")),
    "genome_binning": ("Genome binning", (
        "genome binning", "metagenomic binning", "metagenome binning", "contig binning")),
    "host_read_mapping": ("Host read mapping", (
        "host read mapping", "host genome alignment", "mapping to the host genome", "host read alignment")),
    "host_read_removal": ("Host read removal", (
        "host read removal", "removal of host reads", "host read depletion", "host subtraction")),
    "lightweight_quantification": ("Transcript-level quantification", (
        "transcript quantification", "transcript level quantification", "transcript abundance estimation",
        "quantification of transcript abundance", "isoform quantification")),
    "mag_quality": ("Metagenome-assembled genome quality", (
        "mag quality assessment", "mag completeness", "quality of metagenome assembled genomes")),
    "mag_taxonomy": ("Metagenome-assembled genome taxonomy", (
        "mag taxonomy", "taxonomic classification of mags", "taxonomic assignment of mags")),
    "marker_reconstruction": ("Marker reconstruction", (
        "marker gene reconstruction", "reconstruction of marker genes", "consensus marker reconstruction")),
    "metagenome_assembly": ("Metagenome assembly", (
        "metagenome assembly", "metagenomic assembly", "metagenomic assemblies", "metagenome assemblies",
        "assembly of metagenomes", "assembly of metagenomic reads", "metagenomic co assembly")),
    "mlst_typing": ("Multilocus sequence typing", (
        "multilocus sequence typing", "multi locus sequence typing")),
    "otu_clustering": ("Operational taxonomic unit clustering", (
        "otu clustering", "clustering into otus", "operational taxonomic unit clustering",
        "clustering into operational taxonomic units")),
    "pangenome_analysis": ("Pangenome analysis", (
        "pangenome analysis", "pan genome analysis", "pangenomic analysis", "pangenome analyses")),
    "pathway_analysis": ("Pathway analysis", (
        "pathway analysis", "pathway profiling", "pathway enrichment", "metabolic pathway reconstruction")),
    "phylogenetic_inference": ("Phylogenetic inference", (
        "phylogenetic inference", "phylogenetic reconstruction", "phylogeny reconstruction",
        "phylogenetic tree construction", "inference of phylogenetic trees")),
    "plasmid_detection": ("Plasmid detection", (
        "plasmid detection", "plasmid identification", "detection of plasmids")),
    "primer_trimming": ("Primer trimming", (
        "primer trimming", "primer removal", "removal of primer sequences", "trimming of primers")),
    "prophage_detection": ("Prophage detection", (
        "prophage detection", "prophage identification", "detection of prophages")),
    "read_mapping": ("Read mapping", (
        "read mapping", "mapping of reads", "mapping of sequencing reads", "read alignment",
        "reads were mapped", "short read mapping")),
    "resistome_profiling": ("Resistome profiling", (
        "resistome profiling", "resistome analysis", "resistome characterization")),
    "rna_alignment": ("RNA sequence alignment", (
        "rna seq alignment", "rna seq read alignment", "alignment of rna seq reads",
        "rna sequencing read alignment", "splice aware alignment")),
    "rrna_depletion_assessment": ("Ribosomal RNA filtering or assessment", (
        "rrna filtering", "ribosomal rna filtering", "rrna depletion efficiency", "residual rrna")),
    "sequence_selection": ("Representative sequence selection", (
        "selection of representative sequences", "representative sequence selection",
        "extraction of representative sequences")),
    "species_identification": ("Species identification", (
        "species identification", "species level identification", "species assignment", "genome taxonomy")),
    "strain_profiling": ("Strain profiling", (
        "strain profiling", "strain level profiling", "population microdiversity")),
    "taxonomic_profiling": ("Taxonomic profiling", (
        "taxonomic profiling", "taxonomic profiles", "taxonomic composition profiling")),
    "taxonomy_assignment": ("Taxonomic assignment", (
        "taxonomic assignment", "taxonomy assignment", "taxonomic assignments",
        "taxonomic classification", "assigning taxonomy")),
    "transcript_assembly": ("Transcriptome assembly", (
        "transcript assembly", "transcriptome assembly", "transcriptome reconstruction",
        "assembly of transcripts", "transcriptome assemblies")),
    "transcript_to_gene_summarization": ("Transcript-to-gene summarization", (
        "transcript to gene summarization", "transcript to gene summarisation",
        "gene level summarization", "gene level summarisation")),
    "transcriptome_indexing": ("Reference indexing", (
        "transcriptome indexing", "transcriptome index", "reference genome indexing", "genome index construction")),
    "variant_calling": ("Variant calling", (
        "variant calling", "variant calls", "calling of variants", "snp calling")),
    "variant_filtering": ("Variant filtering", (
        "variant filtering", "filtering of variants", "variant normalization", "variant normalisation")),
    "viral_abundance_profiling": ("Viral abundance profiling", (
        "viral abundance profiling", "viral abundance estimation", "estimation of viral abundance")),
    "viral_functional_annotation": ("Viral functional annotation", (
        "viral functional annotation", "functional annotation of viral proteins", "viral protein annotation")),
    "viral_gene_prediction": ("Viral gene prediction", (
        "viral gene prediction", "prediction of viral genes")),
    "viral_genome_quality": ("Viral genome quality", (
        "viral genome quality", "viral genome completeness", "completeness of viral genomes")),
    "viral_host_prediction": ("Viral host prediction", (
        "viral host prediction", "phage host prediction", "virus host prediction")),
    "viral_sequence_detection": ("Viral sequence detection", (
        "viral sequence detection", "detection of viral sequences", "identification of viral sequences",
        "viral sequence identification", "viral contig identification")),
    "viral_taxonomy": ("Viral taxonomy", (
        "viral taxonomy", "virus taxonomy", "viral taxonomic classification", "classification of viruses")),
    "viral_votu_clustering": ("Viral operational taxonomic unit clustering", (
        "votu clustering", "clustering into votus", "viral operational taxonomic unit clustering")),
    "virulence_profiling": ("Virulence profiling", (
        "virulence profiling", "virulence factor profiling")),
    "whole_genome_alignment": ("Whole genome alignment", (
        "whole genome alignment", "whole genome alignments", "alignment of whole genomes")),
}
