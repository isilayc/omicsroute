# Raw-data execution case ledger

Protocol: [PUBLICATION_VALIDATION_PROTOCOL.md](PUBLICATION_VALIDATION_PROTOCOL.md). Frozen recommender: `81c15a4b0117c7bd0cea288414e6a99f7ce9a8cf`. No unverified artifact counts as a success.

| ID | Accession | Context | Goal | Planned/observed tools | Outcome | Intervention / notes |
|---|---|---|---|---|---|---|
| P01 | SRR42511586 | Illumina paired-end 16S V3–V4 | ASV table + taxonomy | Cutadapt → DADA2 → DADA2 assignTaxonomy | PARTIAL (retrospective pilot) | First two output checks passed. Final taxonomy export could not be verified. Primer-preservation and trim-length decisions, SILVA reference preparation, operator export bug. No analytical substitution. |
| E01 | [SRR42472218](https://www.ncbi.nlm.nih.gov/sra/?term=SRR42472218) | Illumina NovaSeq 6000 paired-end 16S V3–V4; synthetic bacterial consortium | ASV table + taxonomy | Not yet queried for this case | PLANNED | Frozen 2026-12-23; see E01 metadata screen below. |
| E02 | [SRR42217345](https://www.ncbi.nlm.nih.gov/sra/?term=SRR42217345) | Illumina NextSeq 2000 paired-end; soil-derived Bacillus subtilis isolate | Assembly + annotation | Not yet queried for this case | PLANNED | Frozen 2026-12-24. |
| E03 | [SRR32243021](https://www.ncbi.nlm.nih.gov/sra/?term=SRR32243021) | Illumina NextSeq 2000 paired-end shotgun; subarctic thermokarst freshwater metagenome | Taxonomic profiling | Not yet queried for this case | PLANNED | Frozen 2026-12-24. |
| E04 | [SRR41216197](https://www.ncbi.nlm.nih.gov/sra/?term=SRR41216197) | Illumina NovaSeq X Plus paired-end shotgun; wetland-upland transition soil | AMR profiling | Not yet queried for this case | PLANNED | Frozen 2026-12-24; environmental profiling only. |
| E05 | [SRR36344590](https://www.ncbi.nlm.nih.gov/sra/?term=SRR36344590) | Illumina NextSeq 2000 paired-end shotgun; defined synthetic reference DNA mock community | MAG reconstruction | Not yet queried for this case | PLANNED | Frozen 2026-12-24; full run subject to budget; any subset is smoke test. |
| E06 | [SRR40894697](https://www.ncbi.nlm.nih.gov/sra/?term=SRR40894697) | Illumina HiSeq 2500 paired-end marine virome; Chuuk Lagoon | Viral sequence detection + quality assessment | Not yet queried for this case | PLANNED | Frozen 2026-12-24; full run subject to budget. |
| E07 | [SRR35646191](https://www.ncbi.nlm.nih.gov/sra/?term=SRR35646191) | Illumina NovaSeq 6000 paired-end bulk RNA-seq; S. cerevisiae wild-type | Count/expression matrix (single sample; no DE) | Not yet queried for this case | PLANNED | Frozen 2026-12-24; one sample, no differential expression. |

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

No case E01–E07 has been executed or counted as successful. P01 remains a separate retrospective partial pilot. The next stage is to query the pinned recommender and execute its first compatible recommendations on the fixed data.
