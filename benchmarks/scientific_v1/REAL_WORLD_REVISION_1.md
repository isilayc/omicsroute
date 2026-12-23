# 40-study development benchmark: revision 1

Baseline cohort unchanged. These measurements are development-set scores, not independent scientific accuracy. The benchmark is exact matching, not functional equivalence.

| Measure | Baseline | Revision 1 |
|---|---:|---:|
| Operation coverage | 148/186 (79.6%) | 154/186 (82.8%) |
| Top-1 exact match | 53/175 (30.3%) | 55/175 (31.4%) |
| Top-3 exact match | 73/175 (41.7%) | 91/175 (52.0%) |

| Category | Baseline coverage | Revised coverage | Baseline top-3 | Revised top-3 |
|---|---:|---:|---:|---:|
| AMR | 19/20 (95.0%) | 19/20 (95.0%) | 14/19 (73.7%) | 15/19 (78.9%) |
| Comparative genomics | 22/23 (95.7%) | 22/23 (95.7%) | 13/23 (56.5%) | 15/23 (65.2%) |
| MAG | 32/38 (84.2%) | 32/38 (84.2%) | 11/33 (33.3%) | 16/33 (48.5%) |
| RNA-seq | 16/23 (69.6%) | 21/23 (91.3%) | 7/20 (35.0%) | 10/20 (50.0%) |
| WGS | 16/18 (88.9%) | 16/18 (88.9%) | 10/18 (55.6%) | 13/18 (72.2%) |
| amplicon | 10/13 (76.9%) | 10/13 (76.9%) | 5/11 (45.5%) | 5/11 (45.5%) |
| shotgun | 12/27 (44.4%) | 12/27 (44.4%) | 4/27 (14.8%) | 5/27 (18.5%) |
| viral | 21/24 (87.5%) | 22/24 (91.7%) | 9/24 (37.5%) | 12/24 (50.0%) |

## Decisions

- Added documented alternatives: Trimmomatic, HTSeq-count, CheckM v1 (legacy), Unicycler short-read mode. CheckM2 remains preferred. The short-mode ID intentionally differs from hybrid Unicycler; original exact-match score is not modified.
- Added raw-read QC and preprocessing to alignment-based RNA-seq, plus raw QC and assembler/trimmer alternatives to the vOTU route.
- Added two explicit strategies: assembly-based metagenomic functional annotation (MEGAHIT/metaSPAdes, QUAST, Prodigal, eggNOG-mapper) and coassembly MAG reconstruction with dRep quality-aware dereplication. These new routes are not silently assigned to the frozen cases, and their route-specific benefit is not in the fixed-route score.
- Kept pangenome and vOTU alternatives under review instead of blindly adding old tools or equating CD-HIT with standardized vOTUs.

## Row-level audit

The [186-row discrepancy audit](REAL_WORLD_DISCREPANCY_AUDIT.csv) is a provisional triage with original and revised recommendations. Categories are based on the existing extracted methods, scope and engineering review, not a fresh independent full-text review.
- alternative_or_semantic_review: 25
- alternative_requires_review: 18
- conditional_new_strategy: 2
- conditional_or_missing_operation: 17
- exact_agreement_after_revision: 18
- exact_baseline_agreement: 73
- mode_specific_alias: 3
- parallel_branch_review: 5
- reference_tool_unspecified: 6
- scope_or_strategy_difference: 18
- unresolved_operation: 1

## Verification and next steps

The baseline was reproduced in a local repository snapshot. New strategies are discoverable through the recommender and pass artifact path validation; tests exercise actual API inspection and separation of short/hybrid tool modes. These do not execute the biological software, prove equivalence, or certify scientific validity. Review each remaining conditional operation and alternative against full-text methods, then use a new independently annotated and frozen holdout that has not been used to tune the recommender.

## Official method references

- Trimmomatic: https://github.com/usadellab/Trimmomatic
- Unicycler: https://github.com/rrwick/Unicycler/blob/main/README.md
- HTSeq: https://htseq.readthedocs.io/en/latest/counting.html
- CheckM: https://ecogenomics.github.io/CheckM/
- Prodigal: https://github.com/hyattpd/Prodigal
- eggNOG-mapper: https://github.com/eggnogdb/eggnog-mapper
- dRep: https://github.com/MrOlm/drep
- Roary (scope limitations): https://sanger-pathogens.github.io/Roary/
