# Raw-data execution case ledger

Protocol: [PUBLICATION_VALIDATION_PROTOCOL.md](PUBLICATION_VALIDATION_PROTOCOL.md). Frozen recommender: `81c15a4b0117c7bd0cea288414e6a99f7ce9a8cf`. No unverified artifact counts as a success.

| ID | Accession | Context | Goal | Planned/observed tools | Outcome | Intervention / notes |
|---|---|---|---|---|---|---|
| P01 | SRR42511586 | Illumina paired-end 16S V3–V4 | ASV table + taxonomy | Cutadapt → DADA2 → DADA2 assignTaxonomy | PARTIAL (retrospective pilot) | First two output checks passed. Final taxonomy export could not be verified. Primer-preservation and trim-length decisions, SILVA reference preparation, operator export bug. No analytical substitution. |
| E01 | [SRR42472218](https://www.ncbi.nlm.nih.gov/sra/?term=SRR42472218) | Illumina NovaSeq 6000 paired-end 16S V3–V4; synthetic bacterial consortium | ASV table + taxonomy | Cutadapt → DADA2 → DADA2 assignTaxonomy | PASS (assisted, FULL_DATA) | All three required steps verified; ASV and taxonomy tables matched. [Case evidence](E01_EXECUTION_EVIDENCE.json). |
| E02 | [SRR42217345](https://www.ncbi.nlm.nih.gov/sra/?term=SRR42217345) | Illumina NextSeq 2000 paired-end; soil-derived Bacillus subtilis isolate | Assembly + annotation | FastQC → fastp → SPAdes → QUAST → Bakta ([frozen response](E02_FROZEN_PLANNER_RESPONSE.json)) | PARTIAL (assisted, FULL_DATA) | FastQC, fastp, SPAdes and QUAST verified; Bakta infrastructure/API blocked. [Case evidence](E02_EXECUTION_EVIDENCE.json). |
| E03 | [SRR32243021](https://www.ncbi.nlm.nih.gov/sra/?term=SRR32243021) | Illumina NextSeq 2000 paired-end shotgun; subarctic thermokarst freshwater metagenome | Taxonomic profiling | FastQC → fastp → Kraken2 ([frozen response](E03_FROZEN_PLANNER_RESPONSE.json)) | PARTIAL (assisted, SUBSET_SMOKE_TEST) | 50,000 matched complete prefix pairs, FastQC and fastp verified; Kraken2 not yet attempted. [Case evidence](E03_EXECUTION_EVIDENCE.json). |
| E04 | [SRR41216197](https://www.ncbi.nlm.nih.gov/sra/?term=SRR41216197) | Illumina NovaSeq X Plus paired-end shotgun; wetland-upland transition soil | AMR profiling | FastQC → fastp → DeepARG ([frozen response](E04_FROZEN_PLANNER_RESPONSE.json)) | PLANNED (recommendation frozen) | Frozen 2026-12-24; environmental profiling only. |
| E05 | [SRR36344590](https://www.ncbi.nlm.nih.gov/sra/?term=SRR36344590) | Illumina NextSeq 2000 paired-end shotgun; defined synthetic reference DNA mock community | MAG reconstruction | FastQC → fastp → MEGAHIT → QUAST → Bowtie2 → SAMtools → jgi_depth → SemiBin2 → DAS Tool → CheckM2 → GTDB-Tk ([frozen response](E05_FROZEN_PLANNER_RESPONSE.json)) | PLANNED (recommendation frozen) | Frozen 2026-12-24; full run subject to budget; any subset is smoke test. |
| E06 | [SRR40894697](https://www.ncbi.nlm.nih.gov/sra/?term=SRR40894697) | Illumina HiSeq 2500 paired-end marine virome; Chuuk Lagoon | Viral sequence detection + quality assessment | fastp → MEGAHIT → geNomad → CheckV ([frozen response](E06_FROZEN_PLANNER_RESPONSE.json)) | PLANNED (recommendation frozen) | Frozen 2026-12-24; full run subject to budget. |
| E07 | [SRR35646191](https://www.ncbi.nlm.nih.gov/sra/?term=SRR35646191) | Illumina NovaSeq 6000 paired-end bulk RNA-seq; S. cerevisiae wild-type | Count/expression matrix (single sample; no DE) | STAR index → STAR alignment → SAMtools → featureCounts ([frozen response](E07_FROZEN_PLANNER_RESPONSE.json)) | PLANNED (recommendation frozen) | Frozen 2026-12-24; one sample, no differential expression. |

## E01 metadata screen (2026-12-23, before planner query)

- NCBI SRA search: `"AMPLICON"[Strategy] AND "ILLUMINA"[Platform] AND "PAIRED"[Layout] AND "16S" AND "mock community" AND 2025:2026[PDAT]`.
- The first returned SRA Entrez experiment ID (48797847) was queried via the public metadata service. Retrieved accession SRR42472218, sample S.7d.1, BioProject PRJNA1581826, experiment SRX36742067, BioSample SAMN66335882.
- Publicly released 2026-12-20; consent field public. Experiment metadata identifies Illumina paired-end V3–V4 16S gene amplicons from a laboratory-grown synthetic bacterial consortium (planktonic community); primers CCTAYGGGRBGCASCAG and GGACTACNNGGGTATCTAAT.
- The NCBI archive is small enough for the prespecified budget (roughly 15 MB as listed in RunInfo). No associated article methods were consulted. Accession/project not present in the archived 40/8 case JSON by identifier; case titles were also reviewed for obvious overlap. This does not claim independent curator review.
- Selection recorded before tool recommendations or analysis of this individual case. Complete cohort selection before new execution, and record exact planner response and artifact checks when run.

## Prospective cohort freeze (2026-12-24)

All seven accessions are now fixed prior to new planner queries or execution. See [RAW_DATA_COHORT_V1.json](RAW_DATA_COHORT_V1.json) for selected NCBI RunInfo metadata, exact selection searches, ENA paired FASTQ locations where retrieved, and screening rationales. Seven distinct public BioProjects; no identifier overlap identified in the archived 40/8 JSON and no obvious title overlap. This is a purposive feasibility cohort, not a random or independently curated sample. Source article methods were not consulted. Archive metadata, not raw file downloads, was verified. The metadata cannot guarantee valid biological outputs or that reference/database requirements fit the compute budget.

| Case | BioProject | SRA archive (MB, metadata) | Expected final artifact |
|---|---|---:|---|
| E01 | PRJNA1581826 | 15 | ASV abundance table, taxonomic assignment table |
| E02 | PRJNA1575228 | 42 | Assembly FASTA and genome annotation (e.g. GFF/GBK) |
| E03 | PRJNA1219667 | 243 | Taxonomic abundance/profile table |
| E04 | PRJNA1543198 | 62 | AMR profiling output table, including an explicitly checked valid empty result if applicable |
| E05 | PRJNA1337664 | 464 | Bin FASTA and bin quality report (not necessarily high-quality MAGs) |
| E06 | PRJNA1536628 | 605 | Candidate viral sequences and quality report |
| E07 | PRJNA1166665 | 199 | Gene/transcript expression or count matrix for a single sample |

At the time of cohort freeze, no case E01–E07 had been executed or counted as successful. P01 remains a separate retrospective partial pilot.

## Execution update — 2026-12-24

- **E01: PASS (assisted, FULL_DATA).** Full SRA normalized input, Cutadapt 5.2, DADA2 1.38.0 ASV inference, DADA2 1.38.0 assignTaxonomy using locally formatted official SILVA 138.2 prokaryotic reference. Matched ASV FASTA, abundance and taxonomy row counts and identifiers; final artifacts, exact planner response, scripts and logs are in [E01_EXECUTION_EVIDENCE.json](E01_EXECUTION_EVIDENCE.json). No analytical fallback. Manual primer/quality/reference and export decisions were required. Biological accuracy not assessed. The prior P01 partial result is unchanged.
- Recommendations for E02–E07 were captured from the exact frozen commit before execution, with full responses linked above. E06 uses the quality-assessment route because it covers both detection and quality; E07 has one sample and no differential expression.
- Subset amendment (before executing larger cases): use the tested [paired_subset.py](paired_subset.py) script for deterministic uniform sampling of paired records without replacement with recorded seed (`20261224`), paired IDs, retained fraction, and input/output checksums. Retain full datasets when feasible and actual depth is important for assembly/MAGs. Any subset outcome is a separately labelled feasibility smoke test, not full-data validation or evidence of biological sensitivity. No numerical discovery result is a prerequisite for this feasibility study; appropriate empty results must still be checked.

- **E02: PARTIAL (assisted, FULL_DATA).** FastQC, fastp, SPAdes and QUAST completed with validated artifacts. Bakta installation failed TLS verification; official Bakta Web accepted the public-data-derived assembly upload but rejected job start (HTTP 422, including documented minimal-config retry). No annotation counted and no analytical substitution. See [E02 case evidence](E02_EXECUTION_EVIDENCE.json).
- **E03: PARTIAL (assisted, SUBSET_SMOKE_TEST).** Incomplete ENA transfer failed expected MD5, and complete byte-range retry was interrupted by HTTP 503. Per user-authorized subset approach, selected first 50,000 matched complete paired FASTQ records from matching HTTP range responses, validated pair IDs, and documented range, hashes, fraction and script. This is a contiguous prefix, not random/representative; full archive MD5 was not verified. FastQC and fastp passed; Kraken2 remains unattempted. See [E03 case evidence](E03_EXECUTION_EVIDENCE.json). For subsequent subsets, prefer uniform pair sampling when entire input is accessible; otherwise label any verified archive-order prefix separately.
