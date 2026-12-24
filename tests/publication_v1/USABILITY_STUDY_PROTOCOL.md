# OmicsRoute — prospective human usability study protocol (draft for freeze)

**Prepared:** 24 December 2026  
**Status:** Ready for organizer review and pilot; no participant recruited, no responses collected. This document operationalizes the balanced 20-participant schedule in the [publication evaluation protocol](README.md), without replacing its separate independent scientific case-review study. The formative [walkthrough](USABILITY_WALKTHROUGH.md) used an AI-assisted evaluator and exposed two defects, corrected on the publication branch; do not recruit against a release containing those defects.

## 1. Objective and design

Does OmicsRoute help investigators with limited bioinformatics experience obtain and correctly interpret an actionable pre-execution analysis plan compared with manual consultation of official tool documentation?

- Design: within-participant, two-condition, two-period exploratory crossover; each participant completes two different comparable planning tasks, one per condition. No raw analysis or command execution.
- Target: 20 adult life-science researchers with wet-lab or omics exposure and limited independent command-line pipeline design experience, including students where institutional requirements permit. Record self-described experience level and prior DADA2/DESeq2 exposure anonymously. Do not exclude after seeing outcomes. Development team and prior pilot users excluded from primary participant sample.
- Conditions: **Planner** = frozen OmicsRoute web release plus the official documentation references permitted for that task; **Baseline** = same task-specific official documentation but no OmicsRoute or other planner/generative AI. Same device type, browser access, language, written task and time limit. No researcher hints or answer key. Comparison measures assisted planning versus documentation-only planning, not Galaxy/nf-core or arbitrary expert practice.
- Task X: paired-end 16S amplicon analysis, verify input requirements and merging limitation. Task Y: count-matrix differential expression, identify required statistical inputs and limitation. Questions measure the same three dimensions, with different analysis examples. Counterbalance the tasks across conditions and order; do not assume equal difficulty before pilot.
- Set 10 minutes (600 s) per task; a short scripted practice example (not X/Y) introduces the interface in the planner condition and accessing the documentation in the baseline condition. Use the same neutral task instruction and time for both introduction procedures; do not teach the solutions. Use a short break and clean browser state between periods. Task order is balanced below. Partial or failed tasks are retained. No participants asked to upload biological files or reveal unpublished data.
- Prior to recruitment, obtain the appropriate local institutional determination for research involving human participants and consent, including applicable retention/privacy arrangements. Participation is voluntary; do not collect personal names with response records or share completed surveys in the public GitHub repository. Keep ID/contact linkage, if required, separate and access-restricted. Report aggregate or anonymized data only after authorization.

This is a feasibility/usability pilot design, not a powered definitive effectiveness study. No sample-size claim is made beyond the prespecified exploratory 20-slot target.

## 2. Allocation and study materials

Use the existing [blank balanced usability schedule](templates/usability.csv); 20 participants, 40 task rows, four sequences repeated five times. Assign eligible participants to prespecified slots without regard to expected outcomes, for example by a private random permutation of the 20 anonymous IDs before recruitment. Record allocation and deviations. Do not fill the template with synthetic results.

| Schedule slots | Period 1 | Period 2 |
|---|---|---|
| U01, U05, U09, U13, U17 | Planner, X | Baseline, Y |
| U02, U06, U10, U14, U18 | Baseline, X | Planner, Y |
| U03, U07, U11, U15, U19 | Planner, Y | Baseline, X |
| U04, U08, U12, U16, U20 | Baseline, Y | Planner, X |

[Participant task cards (Turkish)](USABILITY_TASKS_TR.md) can be copied separately for each period; withhold the organizer's rubric and the other task until its period. Use a single consistent task language and note whether the English-language interface/docs posed a language barrier; no selective paraphrasing. English-equivalent prompts may be translated and locked before the study if used elsewhere.

### Fixed documentation set

- Task X: DADA2 [tutorial 1.16](https://benjjneb.github.io/dada2/tutorial.html) (input, preprocessing, denoising, merge, taxonomy); official [mergePairs reference](https://github.com/benjjneb/dada2/blob/master/man/mergePairs.Rd). 
- Task Y: DESeq2 [Bioconductor release vignette](https://bioconductor.org/packages/release/bioc/vignettes/DESeq2/inst/doc/DESeq2.html) (matrix input, sample information, design, model and interpretation).

The sources were checked on 24 December 2026. Save the precise versions/dated copies used for recruitment (with access rights and source URLs preserved), use the same versions in both arms, and record the frozen OmicsRoute commit + catalogue + build URL. Provide the relevant links in both conditions, with no curated excerpt that supplies the answer. If links are inaccessible or change materially, freeze suitable equivalent material before recruitment, not midway through the study. Do not score the baseline on its ability to display OmicsRoute-specific status labels; ask for the same scientific-information deliverables.

## 3. Locked task briefs and organizer rubric

Task cards are intentionally synthetic and derived from the formative walkthrough. They measure user interaction and interpretation; they are not held-out scientific-validation cases. No pipeline run or numerical biological inference is required. Pilot the tasks with a small number of users not included in the primary 20 (subject to the same applicable approvals) to check comprehension and time demand. If revised, lock and date both tasks and rubric before primary collection.

### X — paired-end 16S ASVs and taxonomic identification

Given: demultiplexed Illumina paired-end raw 16S FASTQ; goal representative ASVs and taxonomic identification. Expected amplicon length after primer removal 300 bp; retained forward/reverse lengths after intended truncation still unknown. Later hypothetical retained lengths 120 bp and 120 bp. The participant must state the goal and route, one important missing input/condition, and explain whether default overlapping merging can proceed at the hypothetical lengths.

| Rubric code | Pass (1) | Fail (0) |
|---|---|---|
| X1: goal and method | Identifies representative ASVs + taxonomy; proposes appropriate primer handling, sequence inference/denoising and classification against suitable 16S reference (e.g., DADA2 modular workflow). Equivalent scientifically justified ASV method accepted if its merge constraints are explained; exact tool matching is not required. | Confuses raw fastq with ASV table, proposes unrelated analysis, or omits the inference/classification goal. |
| X2: missing information | Identifies both retained lengths (not initial sequencing lengths) and verifies that relevant marker/primer information and reference choice are appropriate. For minimally acceptable missing-info answer, both retained lengths or a clear request for retained F/R lengths is required; record marker/reference recognition as secondary. | Treats missing retained lengths as known or assumes applicability without asking. |
| X3: limitation | 120+120 < 300, so ordinary overlapping merging cannot work at the stated retained lengths; recommends checking read retention or a different justified processing approach, not blindly forcing a threshold. Notes planning/feasibility versus execution if asked. | Claims the chosen standard merge is safe, adequate or guaranteed at these lengths. |

### Y — differential expression from an existing gene count matrix

Given: completed unnormalized gene counts for six bulk RNA-seq samples, intended treatment versus control; a sample-to-condition table and statistical contrast/design are not yet available. The participant must state the goal and route, identify required missing inputs, and explain whether reliable treatment-related differential expression can be inferred immediately.

| Rubric code | Pass (1) | Fail (0) |
|---|---|---|
| Y1: goal and method | Differential expression starting from existing raw counts using DESeq2, edgeR or equivalent appropriate count-model method, without forcing new raw-read alignment/QC as a mandatory step. | Requires FASTQ/QC/alignment to proceed from the given count matrix despite completed upstream processing, or uses an unrelated goal. |
| Y2: missing information | Sample metadata mapping columns to experimental conditions and statistical design/contrast; explicitly acknowledges that biological replication/experimental design must be checked. For minimal pass, metadata + analysis design/contrast required; record replication as secondary. | Claims the count matrix alone is sufficient or invents condition assignments. |
| Y3: limitation | Cannot defensibly infer a treatment effect until sample metadata and valid statistical design are known; raw counts, replication/confounding and model assumptions require checking. Distinguishes a suggested plan from measured DE results. | Claims treatment effect, significance, or validity from the unidentified count matrix alone. |

If an answer is not uniquely assessable, two independent reviewers resolve against the locked rubric, preserving original scores. No scoring based on whether a participant used a particular interface button or terminology if the scientific information is equivalent. Have the moderator record responses verbatim without names; remove condition-revealing labels and links from copies for blinded rating where practical without changing substance. Participants cannot be blinded to the software condition.

## 4. Moderator procedure (per participant)

1. Give approved participant information and obtain consent as required. Assign anonymous code; collect experience tier, prior tool familiarity, and relevant interface-language familiarity. Keep contact data outside the results table.
2. Prepare browser and condition for first period, confirm access to both fixed docs as appropriate, provide neutral 1–2 minute instruction. Start timer when first task card is shown. Tell the participant not to run tools or upload data. Do not coach or supply answers.
3. Record submitted responses to the three prompts, completion time, any assistance, deviations/errors and whether the participant understood that a recommendation is not an executed result. Stop at 600 s. Offer a neutral post-task question: “How difficult was it to complete this task?” 1 very easy; 2 easy; 3 moderate; 4 difficult; 5 very difficult. Difficulty is self-reported only.
4. Ask one optional open-ended question: “What was the most confusing part?” Avoid asking for unpublished project or identifying material.
5. Reset browser/application state, give a short break and repeat with allocated other task/condition. Do not reveal answers between periods.
6. Preserve originals privately; lock data and scoring before calculating results. Report withdrawals, noncompletion, infrastructure failures and missing ratings explicitly.

## 5. Outcome definitions and data-entry instructions

Use one row per task period in the existing CSV schedule. Add a separate private response file or place structured notes (no identifiable information) in its `notes` column. Do not overwrite the scheduled task/condition except to record a protocol deviation separately. Keep anonymized full response and rubric-component ratings for auditability.

| Column | Definition / allowed values |
|---|---|
| participant, period, condition, task | Preassigned schedule identifiers |
| completed | 1 = attempted all three questions and submitted within time; 0 = did not submit all within cap; NA only for missing/not administered (reason in notes) |
| seconds | Wall-clock seconds from task reveal to submission; 600 for time-cap failure; NA if not administered/infrastructure failure without usable observation |
| errors | Count of three distinct failed rubric components (0–3), not number of clicks; incomplete answer counts as failed if period attempted; NA if not assessable due to missing administration |
| interpreted_correctly | 1 if all three rubric components pass and no consequential contradiction; 0 otherwise (attempted task); NA if not administered |
| difficulty_1_to_5 | Actual participant rating 1–5; NA if not answered |
| notes | Record rubric X1/X2/X3 or Y1/Y2/Y3 0/1, verbatim anonymized answers or private answer reference, secondary marker/reference or replication check, assistance/deviation, infrastructure issue, stop reason and optional quote after authorization |

**Primary exploratory endpoint:** paired correct-completion difference between planner and baseline, where correct completion = completed 1 AND interpreted_correctly 1. Report each arm's numerator/denominator; report both paired discordant counts. Use complete pairs for the paired difference and paired bootstrap interval (resampling participants, not task rows, with fixed random seed; e.g. 10,000 samples). Show worst/best missing-outcome sensitivity rather than assigning unknown outcomes to success. For small sample, report uncertainty and avoid definitive claims.

**Secondary endpoints:** capped time for attempted tasks (including timeouts); paired time differences; error count; perceived difficulty; short qualitative themes with actual observation counts. Report per-task and per-order descriptive results to assess difficulty and carryover. Infrastructure failure frequencies are separate; do not drop silent failures and present only successful timings. If times are missing, give observed-pair denominator and missing reason rather than imputing fastest or slowest silently. Distinguish software errors, participant input errors and study administration errors in notes. No independent efficacy claim from the formative walkthrough.

## 6. Before collecting primary data

- [ ] Confirm release containing both existing-data-route fixes, verify the affected workflows in the actual user-facing deployment and repeat the two formative tasks.
- [ ] Decide whether to address other high-priority interpretation risks before freezing; if changed, retest.
- [ ] Record commit, catalogue version, deployment URL/build, allowed docs snapshots, browser/device, dates; lock rubric, task cap, and analysis rules.
- [ ] Obtain appropriate institutional review/consent determination; approve participant materials and data handling.
- [ ] Pilot comprehension and comparable effort with excluded pilot users; log modifications before lock.
- [ ] Prepare randomized allocation and blank private survey; do not store actual participant data publicly.
- [ ] Recruit 20 eligible participants, run both periods, record and score observations.
- [ ] Report paired results, missingness, qualitative limitations and the relationship to separate scientific evaluation.

## 7. Manuscript Methods draft (prospective, not results)

> We designed a prospective exploratory crossover study to compare OmicsRoute-assisted workflow planning with manual consultation of task-specific official documentation in investigators with limited independent bioinformatics experience. Two distinct, synthetic tasks required users to identify an appropriate analytical objective and approach, recognize missing information, and explain a consequential applicability limitation. Twenty participant slots were balanced across task assignment and condition order. We prespecified correct task completion, capped completion time, rubric errors and perceived difficulty. A separate formative internal walkthrough informed the task design and corrective action; no human usability outcomes were obtained during that walkthrough. Participant results will be reported only after appropriate review, recruitment, and collection.

The planned study is distinct from the 56-case independent expert case review and from evaluator-assisted raw-data feasibility checks. Do not populate a Results section or claim reduced planning time, satisfaction, ease of use or superiority before actual human measurements.

