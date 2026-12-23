# OmicsRoute publication validation protocol (v1)

**Protocol date:** 2026-12-23  
**Frozen recommender source:** [81c15a4b0117c7bd0cea288414e6a99f7ce9a8cf](https://github.com/isilayc/omicsroute/commit/81c15a4b0117c7bd0cea288414e6a99f7ce9a8cf)  
**Observed deployment:** [OmicsRoute](https://omicsroute.vercel.app/) — Vercel reported success for the frozen commit on 2026-12-23.  
**Scope:** evaluate a context-aware workflow planning/decision-support system, not the intrinsic accuracy of third-party software. This is a versioned prospective protocol in the repository, not an independent external preregistration.

## 1. Freeze policy

Use the immutable source commit above for all new validation cases. Record the exact planner response, inputs, available routes, scores, chosen route and ordered tools before execution. Saved tool and database versions, commands, input accession and resulting artifacts must travel with the result. Do not silently update the planner, tool catalog, rules or ranking while the cohort is evaluated. Any bug fix or new route requires a new commit identifier and a separately labelled rerun; keep original results. Live deployment may change, so recheck its source version or use a local checkout of the pinned commit.

## 2. Existing evidence (separate cohorts)

- Development benchmark: 40 published studies, 186 operation instances; after revision exact operation coverage 154/186 (82.8%), exact top-1 tool concordance 55/175 (31.4%), exact top-3 91/175 (52.0%). These studies influenced development, so do not call them independent validation. See REAL_WORLD_REVISION_1.md.
- Fresh exploratory cohort: eight new studies not used for the initial 40-study tuning; exact operation coverage 34/42 and top-3 28/40. Seven comparable cases showed a paired top-3 change from 20/35 to 25/35. The same evaluator curated the cases, so this is an exploratory holdout, not an independently annotated external evaluation. Exact match is not the same as scientific equivalence; keep denominators and missing entries explicit.
- Raw-data pilot: SRR42511586, Illumina paired-end 16S V3–V4. Actual frozen first route Cutadapt → DADA2 → DADA2 assignTaxonomy. Cutadapt and DADA2 passed with usable outputs; taxonomy computation ran but the reporting wrapper used an incompatible result field, and the final corrected output was not retained/verified after session interruption. Status: PARTIAL, not end-to-end success. Operator-selected primer-preservation parameters, trim lengths, SILVA reference preparation and export code were required. No alternative analytical tool was substituted. This previously viewed pilot is retrospective and excluded from the prospective primary endpoint.

## 3. Prospective raw-data execution cohort

Plan seven new public, non-controlled-access cases across the following distinct goals. Select accession(s) before running the planner; avoid studies used in the 40/8 cohorts, with accession and source metadata recorded. Prefer manageable public datasets with complete metadata and appropriate input types; select by predeclared eligibility and computational budget, not by recommendation success. When a case requires multiple biological samples, choose the required set rather than treating one run as a study. A case may use a deterministic read subset when needed, but label this as a smoke test and report the fraction; do not claim full-dataset validation.

| Case | Context / intended endpoint |
|---|---|
| E01 | 16S amplicon / ASV table + taxonomic assignment |
| E02 | Bacterial isolate WGS / assembly + annotation |
| E03 | Shotgun metagenome / taxonomic profiling |
| E04 | Shotgun metagenome / AMR profiling |
| E05 | Shotgun metagenome / MAG reconstruction (compute budget permitting) |
| E06 | Viromics / viral sequence detection + quality assessment |
| E07 | Bulk RNA-seq / count or expression matrix; differential expression only if design/replication supports it |

All entries are planned, not completed. Freeze actual accession list and endpoint definitions in the result ledger before execution; do not describe this template as a completed dataset cohort.

### Procedure

1. Record metadata, plain-language analytical objective, input format, sequencing technology and resource limits. Do not consult the source article's software methods until the plan and outputs have been frozen.
2. Query the pinned planner using only this intake information. Save the full response. Choose the first scientifically compatible displayed route matching the predefined goal (not the easiest route discovered after execution). If multiple routes or equal scores exist, use displayed order, record the tie and preserve the choices.
3. Run the first recommended compatible tool per required operation, following versioned official tool documentation. Separate execution preparation (data retrieval, package installation, file conversion, reference acquisition) from analytical substitutions. Record all necessary operator decisions, parameters and reference versions. Only skip an explicitly conditional operation with recorded input evidence.
4. Confirm each tool returned a valid artifact and that the next step accepts it. Confirm final output type, nonempty structure where appropriate, and consistency with the input; no need for exhaustive biological interpretation. Validate a legitimate empty output against controls/expected format rather than declaring failure solely by size.
5. Preserve logs, tools/versions, commands, output checks and a short case verdict. If a tool fails, record one documented repair attempt; use a planner-listed fallback only as a separate outcome, never overwrite the primary result. Stop within the predefined budget (per case: 30 minutes actual analysis compute, 12 GB storage, 8 CPU threads, 8 GB RAM unless an alternative resource profile was stated before the cohort). Distinguish tool/planner mismatch from inaccessible infrastructure, installation/reference problems and evaluator scripting errors.
6. Checkpoint artifacts and result ledger after each stage in persistent storage. Do not count unverified outputs as successes.

### Endpoints

Primary: number of cases where every required operation ran using the frozen recommended tools (or an evidence-supported conditional skip), valid inter-step artifacts were transferred and a valid final artifact was verified, divided by all eligible planned cases attempted. Report both unassisted and assisted/directly documented execution rather than treating operator actions as automatic planner capabilities.

Secondary: per-tool verified success, dependency/input-output compatibility, fallback-assisted completion, number/type of external interventions and failures. Categorize each case as PASS (primary), FALLBACK PASS, PARTIAL, FAIL, or INFRASTRUCTURE BLOCKED. Report all categories with denominators, including unattempted cases separately. No minimum publication acceptance rate is assumed. This is an execution feasibility evaluation; a biologically correct result requires additional ground-truth or expert validation.

## 4. Independent assessment

Recruit approximately 5–10 consenting users across novice and experienced levels for a pilot usability assessment. Give the same blinded, prespecified task cases (without original author tools) to participants. Collect task completion, time, number of clarifications, perceived workload, and appropriateness/readability ratings. Have independent domain experts assess recommendations against the task/input requirements; preferably use two raters per case and adjudicate disagreement, recording exact agreement separately from equivalence of fit. With small samples, report descriptive results rather than asserting population-level effectiveness. Participation voluntary, minimize identifying data, obtain institutional ethics review/approval or documented exemption if required before collecting data; do not collect or publish personal identifiers.

## 5. Comparison and manuscript readiness

Define an apples-to-apples comparison of decision-support features against related software (e.g. Galaxy tools/workflows, bio.tools catalog and nf-core pipelines), accurately distinguishing a curated workflow engine, a registry and general workflow planning. Use reproducible test cases and feature evidence rather than promotional claims. A future baseline (e.g. unguided tool search or general-purpose assistant with a fixed prompt/model/date) must use the same input constraints and independently adjudicated rubric.

Archive the release with a persistent identifier when validated, including license, README, worked examples, test fixtures, instructions for rerunning benchmarks, and limitations: curated scope, changing databases, literature API failures, incomplete execution automation, need for parameter and expert review. Check deployment, documentation, test-data access, code availability, data availability and maintenance plan before submission. Do not publish a DOI, manuscript or final release until the validated version is ready.

## 6. Evidence ledger (one row per attempt)

Required columns: case_id, planned_or_pilot, accession, data_context, intended_endpoint, planner_commit, chosen_route, tool_chain, versions_and_reference, input_check, step_artifact_checks, final_artifact_check, manual_interventions, fallback_used, failure_type, verdict, evidence_path, date. Retain failed attempts and original rankings. Report the execution test in the manuscript separately from literature concordance and usability.
