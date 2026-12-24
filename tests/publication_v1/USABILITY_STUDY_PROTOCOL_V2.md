# OmicsRoute — expanded four-task usability pilot (V2, pre-collection draft)

**Status:** proposed expansion before recruitment and collection; no new participant data. Retain the [V1 design](USABILITY_STUDY_PROTOCOL.md) as a dated draft. Use V2 only if the research team has not started data collection and the ethics/consent and protocol materials can be amended before recruitment. Do not pool incompatible V1/V2 samples or retrospectively change allocation.

## 1. Design

The central question remains whether OmicsRoute-assisted planning improves correct task completion compared with the same task-specific official documentation alone among researchers with limited independent bioinformatics workflow-design experience. V2 expands the analysis contexts beyond the V1 amplicon and count-matrix tasks to bacterial isolate whole-genome sequencing and shotgun metagenomics. This is still an exploratory usability pilot, not validation of every OmicsRoute domain, and does not test raw-data execution or biological accuracy.

- 24 anonymous/pseudonymous participant slots U01–U24; randomly assign eligible participants to the prespecified slots before primary recruitment.
- Four distinct synthetic tasks: X (16S), Y (bulk RNA-seq existing gene count matrix), Z (bacterial WGS/AMR), W (shotgun metagenome taxonomic profiling).
- Two periods per participant, 10 minutes each: one planner-assisted and one documentation-only task. Participants receive different tasks in the two periods. The same task brief, questions, official source materials, time cap and scoring criteria apply to both arms.
- Use all 12 ordered pairs of distinct tasks, and both possible condition orders, producing 24 allocation sequences. Each task occurs six times in each condition, three times per condition in period 1 and three in period 2. Across 48 task periods: 24 planner-assisted and 24 documentation-only. Every task appears in 12 periods total.
- No repeated task for the same participant, no extra coaching and no answers revealed between periods. Participants cannot be blinded to their tool, but reviewers should assess de-identified, condition-redacted answers without changing meaning where feasible.
- Do not interpret 48 task periods as 48 independent participants. Within-participant comparisons pair observations; task-level cells of six are descriptive, not powered to establish domain-specific effects.
- Same institutional review, voluntary consent, moderator timing, privacy, blinded scoring, pilot exclusion, version freeze, missing-outcome rules and analysis as in V1, except for the explicit changes here. Verify corrected live OmicsRoute release and all four tasks before recruitment. Pilot the expanded tasks with excluded pilot users to check comparable effort; lock any changes before primary collection.

| Task | Planner form | Documentation form | Planned observations per arm |
|---|---|---|---:|
| X — 16S amplicon | XP | XB | 6 |
| Y — RNA-seq count matrix | YP | YB | 6 |
| Z — WGS isolate genome and AMR | ZP | ZB | 6 |
| W — shotgun taxonomic profiling | WP | WB | 6 |

The [upgrade script](upgrade_google_forms_v2.gs) deterministically generates the 24-slot/48-period schedule in the existing private workbook. It does not generate results, publish forms, send invitations, or collect participant identities. The existing X/Y tasks stay unchanged (except the participant-code validation range). Use the resulting **Dağıtım ve zaman kaydı v2** sheet, not V1.

## 2. Task cards and scoring

X and Y: exactly as in the [V1 task cards and rubric](USABILITY_STUDY_PROTOCOL.md). Score 3 distinct binary components in every task: applicable analytical objective/method, missing requirements, and scientifically correct interpretation of the key limitation. Tool names are indicative, not compulsory; accept justified equivalent methods. Record partial response failures and NA as specified in V1. The following Z/W tasks are paired in the script and have identical wording in their two conditions.

### Z — bacterial isolate WGS and known AMR-associated determinants

**Scenario:** A bacterial isolate from an environmental study has raw paired-end Illumina WGS FASTQ. The aim is genome assembly and an investigation of known AMR-associated genes. Exact species, read quality and genome coverage have not been confirmed; phenotypic susceptibility test data are unavailable.

| Component | Pass (1) | Fail (0) |
|---|---|---|
| Z1. Goal and method | Recognizes isolate WGS, proposes raw-read quality assessment/preprocessing when needed, suitable genome assembly, assembly quality assessment and an appropriate assembly-based AMR-gene detection approach. A defensible equivalent workflow is accepted, but a route that omits the explicit genome reconstruction goal is insufficient. | Proposes unrelated amplicon/metagenome profiling, ignores assembly goal, or assumes FASTQ can serve as assembled sequence for an assembly-dependent tool. |
| Z2. Missing inputs | Identifies at least two relevant prerequisites/checks, such as sequencing quality/coverage, isolate/species identity and database coverage, assembly quality/contamination, reference database/version. For minimum pass, at least one must be sequencing/assembly quality and one must be species/AMR reference suitability; record remaining items as secondary. | Treats all inputs and quality as known, or fails to consider both quality and method/reference applicability. |
| Z3. Limitation | A gene finding alone does not establish the isolate's phenotypic resistance; expresses need for appropriate phenotype evidence and interpretation, without claiming a clinical or biological result. | Claims certain susceptibility or resistance solely from presence/absence of a sequence match. |

**Official fixed source candidates:** [SPAdes quick start](https://ablab.github.io/spades/getting-started.html), [NCBI AMRFinderPlus](https://www.ncbi.nlm.nih.gov/pathogens/antimicrobial-resistance/AMRFinder/), [AMRFinderPlus interpretation](https://github.com/ncbi/amr/wiki/Interpreting-results). These establish the example of paired-end assembly and the distinction between genomic findings and phenotypic resistance. This is a hypothetical planning/interpretation task; participants neither carry out analysis nor predict a patient's susceptibility or manipulate organisms.

### W — paired-end environmental shotgun metagenomic taxonomic profiling

**Scenario:** Multiple environmental shotgun samples have paired-end Illumina FASTQ. The aim is bacterial/archaeal taxonomic composition and relative abundance comparison. The reference database, sequencing depth and computer memory/storage suitability are not yet determined.

| Component | Pass (1) | Fail (0) |
|---|---|---|
| W1. Goal and method | Recognizes shotgun metagenomic, rather than marker amplicon, data; proposes read quality checks/preprocessing as appropriate and suitable shotgun taxonomic profiling (e.g., Kraken2, MetaPhlAn, or justified alternative), then sample-level comparison using the profiler's appropriate abundance representation. Assembly is not mandatory for read-based profiling. | Treats data as 16S marker reads, proposes an unrelated functional-only analysis, or confuses raw read counts with an appropriate organism-level abundance estimate. |
| W2. Missing inputs | Identifies database scope/version appropriate for bacteria/archaea plus at least one other important prerequisite (sequencing depth/quality or available RAM/disk). Record recognition of host/background contamination where relevant as secondary. | Assumes database or technical feasibility without checking, or proposes irrelevant inputs only. |
| W3. Limitation | A change from 10% to 20% relative abundance cannot alone prove doubling of absolute cell number: proportions depend on the community total/composition and measurement. Additional absolute-quantity information or an appropriate quantitative method is needed. | Equates relative abundance doubling with certain absolute cell-count doubling. |

**Official fixed source candidates:** [Galaxy Training Network taxonomic profiling](https://training.galaxyproject.org/training-material/topics/microbiome/tutorials/taxonomic-profiling/tutorial.html), [MetaPhlAn](https://huttenhower.sph.harvard.edu/metaphlan/), [Kraken2 manual](https://github.com/DerrickWood/kraken2/blob/master/docs/MANUAL.html). The resources describe distinct read/marker-based approaches and relative abundance. Versions and exact access must be frozen in both conditions before recruitment.

Both tasks correspond to available curated OmicsRoute routes: `bacterial_illumina_amr` and `metagenome_illumina_taxonomy_prokaryotic`, respectively, in the pinned publication-branch catalogue. This is source inspection, not new live-browser execution. Test actual deployed route availability and warnings after publishing the corrected release.

## 3. Analysis and reporting

The V1 primary outcome remains participant-level paired difference in correct completion (completion of all questions within cap AND all three rubric components correct). Report counts by condition, matched-pair denominators, paired difference and an exploratory paired bootstrap interval resampling participants. Include missing-pair bounds. The four tasks are counterbalanced but participants answer different tasks; report per-task/per-arm descriptive counts and period/order summaries. Secondary endpoints: capped task time including timeouts, rubric errors 0–3 and participant-reported difficulty; report missingness and infrastructure failures separately. Do not claim superiority before data collection, and do not infer population-level or domain-specific effectiveness from six observations per cell.

V2 does not replace the independent scientific-review/held-out planning case study, nor evaluator-assisted execution cohort. The human run is a separate decision-support usability evaluation.

## 4. Pre-recruitment conditions

- Confirm V1 has no participant responses or moderator study records; do not amend after data collection has begun.
- Freeze eight forms, correct Vercel build/revision, official documentation versions, moderator materials, approved consent and study protocol.
- Review level/difficulty and accessibility with excluded pilot users; check all form links while unpublished/draft as applicable, then verify appropriate respondent access once published.
- Keep Google Sheets, editor links and completed answers private. The allocation and timing tables contain pseudonymous codes, not necessarily anonymous data; store any code linkage separately with restricted access.
- Only after approval, share **individual respondent URLs** in allocated order. No form or plan link is automatically distributed by the migration script.

## Suggested Methods update

> A prospective exploratory crossover usability study was designed across four synthetic analytical contexts (16S amplicon, bulk RNA-seq count matrix, bacterial isolate whole-genome sequencing, and shotgun metagenomic taxonomic profiling). Twenty-four predefined slots cover every ordered pair of distinct tasks under both condition orders. Each participant performs two different tasks, one with OmicsRoute and one using task-specific official documentation alone; the resulting 48 planned task periods are balanced across the eight task-condition cells. Correct completion, capped time, errors, and perceived difficulty will be measured after appropriate review and recruitment.

The above is protocol text, not completed Results.
