# OmicsRoute: exploratory real-world literature concordance (40 studies)

**Date:** 2026-12-23. **Status:** exploratory single-curator baseline; NOT an independently validated accuracy estimate.

## Reproduction

- Frozen reference cohort: [real_world_40.json](real_world_40.json).
- Engine/benchmark commit: [`685590d6b67fac53b7c2c18d53419c3a9334a58b`](https://github.com/isilayc/omicsroute/commit/685590d6b67fac53b7c2c18d53419c3a9334a58b).
- Successful [GitHub Actions run](https://github.com/isilayc/omicsroute/actions/runs/51276695676), job `real-world-cohort`, artifact `real-world-cohort` (summary.json, operations.csv, per-case engine outputs).
- Command: `python -m scripts.scientific_benchmark --cases benchmarks/scientific_v1/real_world_40.json --out real-world-results`.
- 40/40 cases were executed; no skipped cases or execution errors. The original pilot cases.json is separate. No recommendation engine or tool catalogue edits were made during this evaluation.

## Scope and metrics

Eight categories, five published original research studies per category, identified with targeted literature searches. Case records preserve source links, input context, scoped methods, operation and tool IDs, and search provenance. An exact preselected workflow was inspected by the actual API engine, rather than testing automatic route selection. The papers' reported tools are observations of practice, not a unique correct answer.

- **Operation coverage:** a reference operation ID occurs in the workflow steps. Denominator: required reference operations.
- **Top-1 / top-3 exact-tool agreement:** at least one reported tool ID is in the first one / first three recommended tools for the reference operation. Missing operations count as misses where a reported tool is available. Parallel recommendation steps and references without explicit tool IDs are excluded from rank metrics. Multiple tools on a reference row are scored as *any-match*, not all tools or full workflow equivalence.
- Results are micro-averages of reference-operation observations, not paper-level pass rates.

## Results

| Metric | Result |
|---|---:|
| Papers run | 40/40 |
| Required operation coverage | 148/186 (79.6%) |
| First-ranked exact-tool agreement | 53/175 (30.3%) |
| Top-three exact-tool agreement | 73/175 (41.7%) |
| Execution errors / skipped cases | 0 / 0 |

| Domain | Studies | Operation coverage | Top-1 exact match | Top-3 exact match |
|---|---:|---:|---:|---:|
| AMR | 5 | 19/20 (95.0%) | 10/19 (52.6%) | 14/19 (73.7%) |
| Comparative genomics | 5 | 22/23 (95.7%) | 8/23 (34.8%) | 13/23 (56.5%) |
| MAG | 5 | 32/38 (84.2%) | 9/33 (27.3%) | 11/33 (33.3%) |
| RNA-seq | 5 | 16/23 (69.6%) | 3/20 (15.0%) | 7/20 (35.0%) |
| WGS | 5 | 16/18 (88.9%) | 8/18 (44.4%) | 10/18 (55.6%) |
| amplicon | 5 | 10/13 (76.9%) | 5/11 (45.5%) | 5/11 (45.5%) |
| shotgun | 5 | 12/27 (44.4%) | 3/27 (11.1%) | 4/27 (14.8%) |
| viral | 5 | 21/24 (87.5%) | 7/24 (29.2%) | 9/24 (37.5%) |

There are 38 uncovered reference-operation observations. The largest exact top-three mismatch category among covered operations is read preprocessing (18 occurrences); other recurring categories include MAG quality (5), genome assembly (5), functional profiling (4), metagenome assembly (4) and pangenome analysis (4).

## Interpretation and prioritized improvements

1. Shotgun functional profiling is the weakest baseline (12/27 covered). Review routing of assembly-based gene prediction and functional annotation versus direct read-based profiling. Some included studies also have MAG branches, so scope and workflow choice require careful review.
2. WGS AMR and comparative genomics have high operation coverage; the relatively lower exact-tool agreement motivates a tool-alias and functional-equivalence audit rather than automatically treating alternative tools as wrong.
3. Revisit RNA-seq preprocessing/QC and transcript assembly when the selected biological objective requires them; examine MAG dereplication/reassembly; examine viral clustering and binning as explicit optional branches. Avoid adding every operation to every workflow.
4. Manually review discrepancies against input/output compatibility, versions, assumptions and biological purpose before changing recommendations. Distinguish absent optional steps, supported but unselected routes, genuine gaps, and acceptable alternative software.
5. Produce a development benchmark from these cases for iterative improvement, then validate once on a newly sampled, independently annotated holdout. Do not tune and claim unbiased performance on this same 40-case set.

## Scientific limitations

Single-curator, exploratory convenience sample with category quotas; not a PRISMA search, random sample or blinded review. Some methods were extracted from accessible indexed excerpts rather than an independently verified complete full text; some reference labels are abbreviated. Only explicitly reported/scoped operations were encoded; mixed protocols were restricted to relevant branches. Search hits that lacked sufficient method evidence, did not fit the input/goal, duplicated a study, or were tool-development/review articles could be excluded. Search ranks reflect the returned result order, not a population sampling frame. Detailed exclusions were not logged exhaustively.

Operation and tool IDs are manually normalized, with potential semantic and alias mismatches. Exact matching can penalize legitimate substitutes, newer packages and wrappers; any-match can overstate agreement when studies use multiple tools. A selected reference operation may be outside the specific engine route. Missing operations therefore do not automatically establish a scientific error. Conversely, presence of an operation is not proof of correctness. The benchmark does not execute the biological tools on raw data, test scientific validity, assess every I/O relationship, verify automatic workflow selection, or measure biological reproducibility. The existing evaluator explicitly marks scientific validity, I/O compatibility and critical errors as pending review.

A publication-ready validation must include full-text verification, independent annotation and adjudication, explicit selection/exclusion log, operation semantics and equivalence policy, I/O/critical-error review, and prospective holdout evaluation. These exploratory results should not be presented as validated tool recommendation accuracy.

## Study index

| ID | Domain | Study label (source link) | Reference operations |
|---|---|---|---:|
| HS01 | shotgun | [Juan de Fuca deep-sea sediments](https://doi.org/10.3389/fmicb.2023.1241810) | 6 |
| HS02 | shotgun | [Gut microbiome in preeclampsia](https://doi.org/10.3389/fcimb.2022.933523) | 9 |
| HS03 | shotgun | [Cheddar cheese microbiome](https://doi.org/10.3390/microorganisms11082052) | 2 |
| HS04 | shotgun | [Thermal spring microbiome](https://doi.org/10.1186/s40168-019-0625-6) | 4 |
| HS05 | shotgun | [Sinai desert rhizosphere](https://doi.org/10.1186/s40793-023-00463-3) | 6 |
| HA01 | amplicon | [Gut particle size and microbial ecology](https://doi.org/10.1093/ismejo/wrae168) | 3 |
| HA02 | amplicon | [Fresh produce distribution centers](https://doi.org/10.3389/fmicb.2023.1041936) | 2 |
| HA03 | amplicon | [Microbiome of human surface organs](https://doi.org/10.1038/s41467-024-44720-6) | 2 |
| HA04 | amplicon | [Clostridia diversity and obesity](https://doi.org/10.1128/msystems.00627-24) | 4 |
| HA05 | amplicon | [Water chlorination and sourdough starters](https://doi.org/10.1128/spectrum.01121-23) | 2 |
| HM01 | MAG | [Freshwater lake biogeochemical cycling](https://doi.org/10.1186/s40168-018-0556-7) | 6 |
| HM02 | MAG | [Red Sea MAG catalogue](https://doi.org/10.1038/sdata.2016.50) | 7 |
| HM03 | MAG | [Antarctic hydrothermal refugium](https://doi.org/10.1186/s40793-024-00655-5) | 7 |
| HM04 | MAG | [Leafy greens phytobiome MAGs](https://doi.org/10.1038/s41597-020-00617-9) | 9 |
| HM05 | MAG | [Bank vole gut MAGs](https://doi.org/10.1038/s41597-020-00656-2) | 9 |
| HV01 | viral | [Groundwater virome catalogue](https://doi.org/10.1038/s41467-024-51230-y) | 5 |
| HV02 | viral | [Permafrost thaw gradient soil viruses](https://doi.org/10.1038/s41564-018-0190-y) | 3 |
| HV03 | viral | [Deep-sea sediment viral diversity](https://doi.org/10.1038/s41467-025-65207-y) | 5 |
| HV04 | viral | [Pearl River estuary microbial and viral genomes](https://doi.org/10.1038/s41597-022-01153-4) | 6 |
| HV05 | viral | [Yongle Blue Hole oxic/anoxic viromes](https://doi.org/10.1186/s40793-025-00778-3) | 5 |
| HR01 | AMR | [Genomic insights into resistant Pseudomonas isolates](https://pmc.ncbi.nlm.nih.gov/articles/PMC11435151/) | 5 |
| HR02 | AMR | [Resistance surveillance in Sardinia](https://doi.org/10.3390/microorganisms11092354) | 5 |
| HR03 | AMR | [Wales genomic epidemiology of ST131](https://doi.org/10.1038/s41467-024-45608-1) | 3 |
| HR04 | AMR | [Within-host diversity of resistant Enterobacterales](https://doi.org/10.1038/s41467-023-44285-w) | 3 |
| HR05 | AMR | [Microevolution of antimicrobial resistance in Egyptian clinical isolates](https://doi.org/10.1038/s41598-024-65178-y) | 4 |
| HT01 | RNA-seq | [Sugarcane drought transcriptional response](https://doi.org/10.3389/fpls.2023.1182461) | 4 |
| HT02 | RNA-seq | [Elephant grass drought response](https://doi.org/10.3389/fpls.2023.1186718) | 5 |
| HT03 | RNA-seq | [Oak drought and rewatering](https://doi.org/10.3389/fpls.2024.1430485) | 5 |
| HT04 | RNA-seq | [Wheat drought response transcriptomics](https://doi.org/10.1186/s12870-025-06603-w) | 4 |
| HT05 | RNA-seq | [Soybean leaf drought response](https://doi.org/10.1007/s11032-023-01385-1) | 5 |
| HW01 | WGS | [Genomic characterization of a clonal emergent Salmonella Minnesota lineage in Brazil](https://pmc.ncbi.nlm.nih.gov/articles/PMC11577784/) | 3 |
| HW02 | WGS | [Genome-Scale Characterization of Mycobacterium abscessus Complex Isolates from Portugal](https://www.mdpi.com/1422-0067/24/20/15402) | 5 |
| HW03 | WGS | [Pathogenomics analysis of high-risk clone ST147 multidrug-resistant Klebsiella pneumoniae isolated from a patient in Egypt](https://doi.org/10.1186/s12866-024-03389-z) | 3 |
| HW04 | WGS | [Widespread Detection of Yersiniabactin Gene Cluster and Its Encoding Integrative Conjugative Elements](https://pmc.ncbi.nlm.nih.gov/articles/PMC10434048/) | 3 |
| HW05 | WGS | [First Detection and Genomic Characterization of Linezolid-Resistant Enterococcus faecalis Clinical Isolates in Bulgaria](https://www.mdpi.com/2076-2607/13/1/195) | 4 |
| HC01 | Comparative genomics | [Comparative genomics of clinical strains of Pseudomonas aeruginosa strains isolated from different geographic sites](https://pmc.ncbi.nlm.nih.gov/articles/PMC6199293/) | 5 |
| HC02 | Comparative genomics | [An Escherichia coli ST131 pangenome atlas reveals population structure and evolution across 4,071 isolates](https://www.nature.com/articles/s41598-019-54004-5) | 5 |
| HC03 | Comparative genomics | [Genomic Diversity of Hospital-Acquired Infections Revealed through Prospective Whole-Genome Sequencing-Based Surveillance](https://doi.org/10.1128/msystems.01384-21) | 6 |
| HC04 | Comparative genomics | [Genomic Characterization of Imipenem- and Imipenem-Relebactam-Resistant Clinical Isolates of Pseudomonas aeruginosa](https://doi.org/10.1128/msphere.00836-21) | 4 |
| HC05 | Comparative genomics | [Pangenomic analysis reveals metabolic adaptation of Haemophilus parainfluenzae to the urogenital tract](https://doi.org/10.1080/21505594.2026.2613506) | 3 |
