# Fresh exploratory cohort following revision 1

Date: 2026-12-23.

## Design and provenance

The recommendation engine and catalogue changes were frozen at [65f6ae95560b1fa03b387d4d36dfaaea52e7142f](https://github.com/isilayc/omicsroute/commit/65f6ae95560b1fa03b387d4d36dfaaea52e7142f) before searching for these eight additional original studies (one domain each). Their scoped references were committed in [2a0e99846956ee0636821ff0320822c9bd8b2624](https://github.com/isilayc/omicsroute/commit/2a0e99846956ee0636821ff0320822c9bd8b2624), before running the new cohort. The input contexts and preselected routes are in [FRESH_EXPLORATORY_8.json](FRESH_EXPLORATORY_8.json). The study sources differ from the original 40; papers were selected by accessible method evidence and scope fit from targeted searches (some initial results were ineligible, duplicates, or had insufficient methods). This is a small convenience sample with a single curator aware of the project, not independent annotator validation or a representative systematic sample.

Metrics use the unchanged exact ID scoring from the [development baseline](REAL_WORLD_REPORT.md), without equivalence credit for alternative tools or mode-specific aliases. Missing steps count as misses when reference tools are named; no-ID/parallel rows are excluded from ranked metrics. Multi-tool rows remain any-match, not full pipeline equivalence.

## Actual GitHub Actions results

[Successful run 51283850225](https://github.com/isilayc/omicsroute/actions/runs/51283850225), job fresh-exploratory-cohort; engine commit `2f56277a070342ff7b700af10b8c87849a187e81`. All eight cases completed with zero skipped and zero errors.

| Metric | Result |
|---|---:|
| Operation coverage | 34/42 (81.0%) |
| Top-1 exact tool match | 16/40 (40.0%) |
| Top-3 exact tool match | 28/40 (70.0%) |

| Domain | Coverage | Top-1 | Top-3 |
|---|---:|---:|---:|
| AMR | 4/4 (100.0%) | 2/4 (50.0%) | 3/4 (75.0%) |
| Comparative genomics | 5/5 (100.0%) | 1/5 (20.0%) | 4/5 (80.0%) |
| MAG | 5/6 (83.3%) | 2/5 (40.0%) | 4/5 (80.0%) |
| RNA-seq | 4/6 (66.7%) | 1/6 (16.7%) | 4/6 (66.7%) |
| WGS | 5/7 (71.4%) | 3/7 (42.9%) | 4/7 (57.1%) |
| amplicon | 2/3 (66.7%) | 1/2 (50.0%) | 1/2 (50.0%) |
| shotgun | 4/5 (80.0%) | 2/5 (40.0%) | 3/5 (60.0%) |
| viral | 5/6 (83.3%) | 4/6 (66.7%) | 5/6 (83.3%) |

## Paired comparison on seven new cases with the same original route

Local execution on the pre-revision repository snapshot (main at 27a014cea026011050c597b0a8c29b6ba3463359, original 40 results reproduced) and the revised snapshot. F01 is excluded because the correct assembly-annotation strategy did not exist before the revision. All other seven cases use identical references and workflow IDs in both snapshots. No catalogue changes were made after inspecting fresh case scores.

| Metric | Pre-revision | Revision 1 |
|---|---:|---:|
| Operation coverage | 29/37 (78.4%) | 30/37 (81.1%) |
| Top-1 exact match | 14/35 (40.0%) | 14/35 (40.0%) |
| Top-3 exact match | 20/35 (57.1%) | 25/35 (71.4%) |

The paired seven-case comparison is local rather than a separate CI job. Reproduce by checking out each referenced commit, copying the frozen eight-case JSON and excluding F01, and running the unchanged scientific_benchmark module on that subset.

## Remaining gaps

The fresh cohort identifies missing or conditional operations such as post-trimming QC, gene catalogue dereplication, ASV contamination filtering, vOTU clustering in the generic metagenome viral route, transcript assembly, genome quality and contamination screening. Some are already supported under other objectives, and others need method/scope validation. A missing selected-route step does not automatically establish a scientific error. Do not tune on these eight and continue to call them a new holdout.

## Study links

- F01 (shotgun): [Dual roles of microbes in mediating soil carbon dynamics in response to warming](https://doi.org/10.1038/s41467-024-50800-4)
- F02 (amplicon): [First-year dynamics of the anaerobic microbiome and archaeome in infants’ oral and gastrointestinal systems](https://pmc.ncbi.nlm.nih.gov/articles/PMC11756582/)
- F03 (MAG): [Depth-dependent Metagenome-Assembled Genomes of Agricultural Soils under Managed Aquifer Recharge](https://doi.org/10.1038/s41597-025-05218-y)
- F04 (viral): [Seasonal variations of microbial communities and viral diversity in fishery-enhanced marine ranching sediments](https://doi.org/10.1186/s40168-024-01922-w)
- F05 (AMR): [Nationwide surveillance of carbapenem-resistant Gram-negative pathogens in the Lebanese environment](https://doi.org/10.1128/aem.01932-24)
- F06 (RNA-seq): [Transcriptomic and Physiological Analysis Reveals Genes Associated with Drought Stress Responses in Populus alba × Populus glandulosa](https://doi.org/10.3390/plants12183238)
- F07 (WGS): [Genomic and phenotypic insight into antimicrobial resistance of Pseudomonas fluorescens from King George Island, Antarctica](https://doi.org/10.3389/fmicb.2025.1535420)
- F08 (Comparative genomics): [The pangenome analysis of the environmental source Salmonella enterica highlights a diverse accessory genome and a distinct serotype clustering](https://doi.org/10.1093/femsle/fnae090)

For publication, obtain an independent curator, complete methods verification, explicit equivalence/adjudication rules and biological tool/I-O verification. Do not present these small-sample exact-match metrics as clinical or scientific correctness.
