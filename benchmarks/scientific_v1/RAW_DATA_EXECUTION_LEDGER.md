# Raw-data execution case ledger

Protocol: [PUBLICATION_VALIDATION_PROTOCOL.md](PUBLICATION_VALIDATION_PROTOCOL.md). Frozen recommender: `81c15a4b0117c7bd0cea288414e6a99f7ce9a8cf`. No unverified artifact counts as a success.

| ID | Accession | Context | Goal | Planned/observed tools | Outcome | Intervention / notes |
|---|---|---|---|---|---|---|
| P01 | SRR42511586 | Illumina paired-end 16S V3–V4 | ASV table + taxonomy | Cutadapt → DADA2 → DADA2 assignTaxonomy | PARTIAL (retrospective pilot) | First two output checks passed. Final taxonomy export could not be verified. Primer-preservation and trim-length decisions, SILVA reference preparation, operator export bug. No analytical substitution. |
| E01 | [SRR42472218](https://www.ncbi.nlm.nih.gov/sra/?term=SRR42472218) | Illumina NovaSeq 6000 paired-end 16S V3–V4; synthetic bacterial consortium | ASV table + taxonomy | Not yet queried for this case | PLANNED | Accession screened/recorded 2026-12-23 before execution. |
| E02 | Pending accession | Bacterial isolate WGS | Assembly + annotation | — | PLANNED | — |
| E03 | Pending accession | Shotgun metagenome | Taxonomic profiling | — | PLANNED | — |
| E04 | Pending accession | Shotgun metagenome | AMR profiling | — | PLANNED | — |
| E05 | Pending accession | Shotgun metagenome | MAG reconstruction | — | PLANNED | — |
| E06 | Pending accession | Viromics | Viral sequence detection + quality assessment | — | PLANNED | — |
| E07 | Pending accession | Bulk RNA-seq | Count/expression matrix | — | PLANNED | — |

## E01 metadata screen (2026-12-23, before planner query)

- NCBI SRA search: `"AMPLICON"[Strategy] AND "ILLUMINA"[Platform] AND "PAIRED"[Layout] AND "16S" AND "mock community" AND 2025:2026[PDAT]`.
- The first returned SRA Entrez experiment ID (48797847) was queried via the public metadata service. Retrieved accession SRR42472218, sample S.7d.1, BioProject PRJNA1581826, experiment SRX36742067, BioSample SAMN66335882.
- Publicly released 2026-12-20; consent field public. Experiment metadata identifies Illumina paired-end V3–V4 16S gene amplicons from a laboratory-grown synthetic bacterial consortium (planktonic community); primers CCTAYGGGRBGCASCAG and GGACTACNNGGGTATCTAAT.
- The NCBI archive is small enough for the prespecified budget (roughly 15 MB as listed in RunInfo). No associated article methods were consulted. Accession/project not present in the archived 40/8 case JSON by identifier; case titles were also reviewed for obvious overlap. This does not claim independent curator review.
- Selection recorded before tool recommendations or analysis of this individual case. Complete cohort selection before new execution, and record exact planner response and artifact checks when run.
