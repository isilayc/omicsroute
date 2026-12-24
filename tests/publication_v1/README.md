# OmicsRoute: technical audit and proposed independent evaluation

**22 December 2026 · internal audit, not an external validation.** Baseline:
[805daf2](https://github.com/isilayc/omicsroute/commit/805daf28ed4d3ffc2368a5c3f343bfb320711ea1).
The results below describe the changes in this branch. No outside raters or users have supplied results.

## What we checked

| Check | Result | What this establishes |
|---|---:|---|
| Selectable contexts | 7 sample types, 200 goal contexts | The tested selection matrix reached 283 strategies. |
| Plan generation | 283/283; 0 dependency-invalid | Plans built with compute checks disabled. No external analysis was run. |
| Internal v1 suite | 17 cases, 252/252 hard assertions | Agreement with curated repository expectations, not 252 independent observations. |
| Additional v1 validators | 5/5 after correction | The baseline lacked expected fit labels for two hybrid records. All four records now reference the same existing classification rule. No candidate added. |
| Literature dictionary | 69/71 raw operation codes, 545/550 step occurrences | Previously 10/71 and 177/550. Counts describe vocabulary, not publication counts or recall. |
| Static workflows | 148 fully mapped, 5 partly mapped, 0 unmapped | Previously 8 / 70 / 75. Excludes dynamically generated plans. |
| Selectable plans | 278 fully mapped, 5 partly mapped, 0 unmapped | Previously 58 / 106 / 119. Counts strategy occurrences across contexts, not unique workflows. |
| Web smoke test | Local production build, HTTP flow and browser fixture passed | Selection, export endpoints and rendered literature counts, not live external-service availability. |

**Interpretation.** Before this change, operations missing from the dictionary disappeared
from the total. The API now counts distinct canonical operations in plan order, and
reports repeated step occurrences separately. The new closest-reference vocabulary
applies to a dynamic route; it does not increase the static counts above.
A local browser check with 16 synthetic unrelated publications and one such operation
displayed 16 retrieved, 1 planned, 1 assessed, 0 matched.

In workflow literature response 2.5, `planner_alignment_fraction` is matched / assessed
(null when none assessed). Version 2.4 changed the denominator and 2.5 expanded
the vocabulary. Do not pool fractions across these versions.
An operation needs a keyword list and at least one searchable title or abstract.
A partial search can yield matches but must retain the provider warning.
Legacy confidence labels describe match counts only. Keyword boundaries reduce
substring errors but miss variants and cannot detect negation or assess relevance.
Targeted second searches preferentially seek mentions of planned operations.
Do not use this fraction as an independent endpoint. Archive query strings, dates,
provider errors and record IDs separately if reporting literature results.

### What changed in 2.5

[Mention-only terms](../../engine/literature_terms.py) apply to existing planned
labels only. They do not trigger additional searches or suggest extra steps.
Two equivalent quality labels share one vocabulary. Two software-specific
preparation codes remain unassessed: a product name alone is not evidence
of that particular preparation step. Hyphen and space variants are recognized;
titles and abstracts are checked separately. Each matching record counts once
per operation even when both fields match. The API includes the field and
normalized terms on up to five examples per operation. The panel reports
records lacking an abstract separately.

[Title fixtures](test_mentions.py) link 14 deliberately chosen PubMed records
by PMID. Ten have expected mentions; four are contrasts without those phrases.
These are development checks only. They do not cover every term, establish
precision or recall, or test provider ranking. Future validation should sample
records independently of the keywords, include both hits and misses, and have
reviewers label explicit mentions separately from relevance and actual use.

## Reproduce from the repository root

Use a fresh environment with the API dependencies in requirements.txt, plus httpx
for the HTTP test and Node/npm for the web build. The benchmark rewrites its
local results directory; use a clean checkout. Older committed reports are historical.

```text
python -m tests.publication_v1.audit_catalog
python -m unittest discover -s tests/publication_v1 -v
python tests/all_selection_matrix_v1/validate_all_selection_matrix_v1.py
python tests/benchmark_v1/run_benchmark.py
python tests/web_parity_v1/validate_web_parity_v1.py
python -m tests.workflow_literature_v2_1.validate_workflow_literature_v2_1
python -m tests.workflow_literature_ui_v2_2.validate_workflow_literature_ui_v2_2
python -m tests.workflow_literature_v2_3.validate_workflow_literature_v2_3
python build_vercel.py
python tests/vercel_migration/test_http_flow.py
```

## External study draft — freeze before collection

Preview the blank [case briefs](templates/cases.csv), [paired responses](templates/outputs.csv)
and [usability schedule](templates/usability.csv). Run the first command once
with a private destination outside the repository. The
second requires completed case and output sheets. It randomizes case order and
the two labels within each case separately for each reviewer. Keep the key private.

```text
python tests/publication_v1/make_review_kit.py prepare ../private-review
python tests/publication_v1/make_review_kit.py blind ../private-review
```

1. **Cases.** Seven strata × eight briefs = 56 slots, not completed cases.
   Independent authors write new, non-sensitive planning vignettes and cite their
   reference criteria before viewing system outputs. Exclude duplicates of training,
   demo and regression cases. Include uncertain and out-of-scope requests. Record
   required elements, acceptable alternatives and prohibited claims. Agree on a
   reference by independent review and adjudication, then lock and date it.
2. **Comparator.** Freeze the code commit, catalogue, settings, versions, task
   instructions and analysis plan. Compare the first default plan with a manual
   plan prepared from a fixed documentation set by a separate analyst without
   OmicsRoute or the answer key. Use the same case text, fields and predefined time
   limit. Record abstentions and failures explicitly. Do not select the best result
   after seeing the reference. Remove branding, links that identify the arm and
   formatting cues without changing meaning. Inspect for residual cues.
3. **Rating.** Three independent domain reviewers each receive only their own
   blinded CSV and this rubric. Do not share other scores or the assignment key.
   Score each response separately: 1=yes, 0=no, NA=unable to assess with a reason.
   Goal fit includes appropriate abstention. Critical omission means missing an
   indispensable element or warning. Dependency error means relying on unavailable
   inputs. Unjustified claim means an inference beyond the supplied evidence.
   Acceptable requires goal fit and none of the three errors. Cite a reason for
   every decision. Lock ratings before the coordinator reconciles differences with
   the reference. Retain original scores and record adjudications separately.
4. **Analysis.** Primary outcome: difference in paired case-level majority
   acceptability (planner minus manual). Require two matching valid votes per arm;
   report unresolved cases per arm and the complete-pair denominator. Include
   worst/best-case missing-data bounds. Report 95% intervals from 10,000 paired
   case bootstrap samples within strata, the four binary secondary rates and raw
   unanimous agreement before adjudication. Report Fleiss' kappa on complete
   three-rater sets per arm if defined. Do not treat ratings or steps as independent.
   Describe this as exploratory unless justified by a prospective power analysis.
5. **Usability.** The usability sheet schedules 20 participants across four
   balanced orders. Define two comparable tasks X and Y before testing: identify
   the goal, find missing information and explain a limitation. Use different
   examples in each period. Compare planner and manual documentation in opposite
   orders. Log completion, time to the same cap, errors, correct interpretation
   and difficulty (1 easy, 5 hard). Report paired differences and failures, not
   only successful timings. Use anonymous IDs and arrange institutional review
   and consent as applicable before recruitment.

Before submission: review unmapped vocabulary with specialists on a separate
development set; freeze a new held-out set if cases influence revisions. Resolve
licensing with the rights holders, verify author and citation metadata, tag the
tested release and archive it with a persistent identifier. Neither this protocol
nor the regression results constitute external evidence of effectiveness.

## Follow-up publication preparation (24 December 2026)

- [Related-work comparison](RELATED_WORK_COMPARISON.md): narrative comparison of eight platform families; not a performance benchmark.
- [Formative usability walkthrough and corrective action](USABILITY_WALKTHROUGH.md): two live web tasks; local source audit identified two dependency-invalid routes, corrected in the publication branch (285/285 valid dependency paths after correction). Original raw-read route definitions preserved. Updated live deployment not yet verified.
- [Human usability study protocol](USABILITY_STUDY_PROTOCOL.md) and [Turkish task cards](USABILITY_TASKS_TR.md): balanced 20-slot pilot, scoring rubric and instructions. The [schedule](templates/usability.csv) is blank. No human participants or independent usability outcomes have been collected.
- [Targeted API regression tests](test_existing_data_routes.py): four tests covering the two downstream fixes and unchanged raw-read routes.

The preceding 22 December matrix figures are historical. The later source-level
285-strategy audit refers to a changed catalogue, not additional independent
scientific test cases. Keep the prospective human study and external raw-data
execution evidence separate from internal software validation.

## Proposed usability expansion V2 (before collection)

The four-task, 24-participant exploratory crossover design adds bacterial WGS and shotgun metagenomic profiling to the existing X/Y tasks. See [USABILITY_STUDY_PROTOCOL_V2.md](USABILITY_STUDY_PROTOCOL_V2.md) for allocation, new task rubrics and analysis. The [Google Forms V2 upgrade](upgrade_google_forms_v2.gs) and [Turkish setup guide](GOOGLE_FORMS_UPGRADE_V2_TR.md) extend the existing private form collection without duplicating its four original forms. Code is locally mock-tested, not run in the researcher's Google account. Adopt V2 only before recruitment/collection and applicable protocol approval; no human results exist in these files. V1 remains a historical draft.
