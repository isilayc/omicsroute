# OmicsRoute — formative usability walkthrough and corrective action

**Date:** 24 December 2026  
**Scope:** Live public-beta desktop web interface, followed by local source/API regression testing.  
**Evaluator:** AI-assisted internal evaluator, not an independent human participant.  
**Site:** https://omicsroute.vercel.app/  
**Source baseline:** [81c15a4](https://github.com/isilayc/omicsroute/tree/81c15a4b0117c7bd0cea288414e6a99f7ce9a8cf). Live deployment commit not independently identified; observed behavior was reproduced from this source.  
**Correction:** [5080021](https://github.com/isilayc/omicsroute/commit/50800218e917add9cee3ca5970c171a29dd58b5e), publication-validation branch only. The tested code blob is `5c16583ea7a544aabe74bbb135489d6a6f77b517`. Regression checks at [d59d85a](https://github.com/isilayc/omicsroute/commit/d59d85a0715f640116cc12fd7478d0c3e2a4cf04).

## Purpose and method

A formative task walkthrough evaluated whether an unfamiliar investigator can progress from an experimentally defined data state to an inspectable plan, find missing requirements, interpret warnings and distinguish a plan from an executed analysis. The review considered recognition, feedback, error prevention, recovery, consistency and help, drawing on Nielsen's interaction-design heuristics [1]. This was not formal accessibility conformance testing, a participant experiment, or a benchmark of biological outputs. No FASTQ, sample count files or personal data were uploaded. Synthetic task values were entered through the UI. Desktop browser only; no mobile or independent assistive-technology testing. No human completion times or satisfaction scores were collected. The document records actual visible observations separately from anticipated user difficulties.

## 1. Observed live-browser results

### UX-W01 — Illumina paired-end 16S amplicon workflow

Start at landing page. Select Amplicon → Raw amplicon reads → Illumina → Paired-end → 16S rRNA analysis → ASV · DADA2 modular (16S) → Build workflow plan.

| Check | Observed result | Assessment |
|---|---|---|
| Initial system status and progressive selection | API status became connected. Sample options and dependent data/platform/read/goal inputs became available. | Observed functional |
| Route selection | Ten route cards, covering different ASV/OTU/MOTU workflow strategies, were available for this specific context. | Observed functional; density may burden beginners |
| Plan result | Three operations, five tool candidates and two required input categories. Primer removal (Cutadapt), ASV inference (DADA2), taxonomic assignment (DADA2 assignTaxonomy, QIIME 2 feature-classifier, DECIPHER IdTaxa). | Observed functional; not raw-data execution |
| Missing profile | DADA2 showed `More information needed`. Its details asked for retained forward/reverse read length and expected amplicon length. The route also asked for marker/primer-region confirmation. | Observed functional |
| Invalid default merging example | Synthetic marker confirmed, retained 120 bp + 120 bp, expected 300 bp. After evaluating, DADA2 changed to `WARNING` with explanation that theoretical overlap was below the default 12 bp. | Observed warning; not hard-blocked, see H02 |
| Corrected default merging example | Synthetic retained 200 bp + 200 bp, expected 300 bp. DADA2 changed to `PASS`; explanation stated that theoretical overlap met the default minimum. | Observed recovery; does not measure read quality or actual merged-read yield |
| Literature context | Search completed with 16 retrieved, 3 assessed and 3 mentioned operations during this session. Visible wording stated that title/abstract mentions do not validate methods or infer executable order. | Observed search/display; numbers are session-specific, not validation rates |
| Export and reset | Markdown and JSON export controls visible. Reset analysis cleared result and selections, returning to 0/4 stages. | Export discoverability and reset observed; downloads not inspected on this walkthrough |

A synthetic overlap estimate is retained-forward + retained-reverse − amplicon length: −60 bp and +100 bp, respectively. The DADA2 tutorial explains the default paired-read merge threshold [2]; sufficient theoretical overlap does not guarantee successful merging. The negative estimate means the ordinary overlapping merge cannot proceed with those input lengths, even though a different read-processing strategy may be possible. The application distinguishes applicability from the artifact dependency path.

### UX-W02 — differential expression starting from an existing gene count matrix

After reset, select Bulk transcriptome → Gene count matrix → Differential expression → Build workflow plan (single available route).

| Check | Observed result | Assessment |
|---|---|---|
| Goal availability | Differential expression marked Ready. Goals needing raw reads or other downstream artifacts displayed missing-input explanations. | Observed functional |
| Selection-to-route match | The route stated that completed upstream steps were removed, but result still included raw RNA-seq QC and read preprocessing before differential expression. | **Failed** |
| Dependency feedback | `Workflow path is incomplete`, `BLOCK`, `fastqc: missing paired_fastq`. No ready candidate remained for FastQC. | Correctly flagged implementation error; not evidence that the user's count matrix was wrong |
| Required input display | Gene-level count matrix, sample metadata table, statistical analysis design. | Observed functional |
| Recovery | UI advised restoring the raw upstream artifact. This is inappropriate for the already-completed inputs; the correct route must omit raw-read steps. | **Failed** |

DESeq2's documented matrix-based interface accepts the count matrix, sample-level information and design [3]. Therefore, for the specified task, a raw-read QC step cannot be a mandatory dependency after the gene count matrix has already been produced. The same issue was reproduced locally at the pinned source.

## 2. Follow-up source audit and implemented fixes

The frozen source was copied to an isolated local working directory. The entire selectable-context matrix was rerun before modification. It identified **two** dependency-invalid strategies among 285 (the live RNA-seq case plus another identified by the local matrix audit, not by a second browser walkthrough).

| ID | Issue | Root cause and correction | Verification |
|---|---|---|---|
| BUG-UX01 (high) | Bulk transcriptome, existing gene count matrix → differential expression | In `engine/context_intake.py`, the template's `remove_operations` omitted `raw_read_qc` and `read_preprocessing`. Added them for that specific existing-data route only. | API result now only differential expression, with DESeq2 and edgeR runnable and required inputs exactly count matrix, sample metadata, design. |
| BUG-UX02 (high) | Virome, existing viral FASTA → vOTU clustering | The route did not remove `raw_read_qc`, so FastQC expected paired FASTQ. Added raw-read QC to this specific existing-data route's removal list. | API result now CheckV quality assessment then Vclust clustering, using viral FASTA; valid dependency path. |

No changes were made to raw-read strategy definitions or to the data catalogues. The corrected branch has **not** been merged into main or verified against a new live deployment. Both original live observations remain historical. The source correction is not evidence of the usability of the updated live interface. No scientific execution test was performed.

### Reproducible technical evidence

| Metric | Frozen baseline | Locally patched source |
|---|---:|---:|
| Sample types | 7 | 7 |
| Selectable goal contexts | 200 | 200 |
| Strategies built | 285/285 | 285/285 |
| Dependency-invalid strategies | 2 | 0 |
| Four targeted API regression tests | 2 pass, 2 fail | 4 pass |
| Publication-unit-test discovery (including 4 new tests) | Not rerun as a complete baseline suite | 14/14 pass |

The matrix script reports dependency-invalid strategies but does not fail solely because such cases exist: therefore the reported invalid-case count, not its decorative PASS header, is the relevant endpoint. Four new assertions explicitly require valid dependencies, correct retained operations and, for new routes, expected user-supplied inputs and runnable candidate IDs. The two affected raw-read strategies preserve their complete original operation order. The pinned-source catalogue/compiler is a current revision and has 285 rather than the earlier 283 routes reported in the 22 December audit.

Reproduce from a checkout including the correction and regression file, with the API requirements and httpx installed:

```bash
python -m unittest discover -s tests/publication_v1 -v
python tests/all_selection_matrix_v1/validate_all_selection_matrix_v1.py
```

Record the version and output; expect zero dependency-invalid cases. To demonstrate sensitivity, running the new four-test file against the frozen pre-fix source yields two expected failures. The testing is internal and asserts technical paths, not scientific validity or complete biological applicability.

## 3. Heuristic findings and follow-up backlog

The severity labels below are internal prioritization, not ratings from independent evaluators. High = prevents intended planning or risks a consequential wrong interpretation; medium = meaningful discoverability/interpretation friction; low = minor consistency. These are qualitative observations; their frequency and effect must be evaluated with real participants.

| ID | Visible observation / prospective concern | Priority | Suggested follow-up |
|---|---|---|---|
| H01 | Existing-data workflows could include unavailable upstream inputs; the dependency validator reported failure but directed user to restore FASTQ. | High | Corrected two routes in source branch; verify after deployment. Include regression coverage and fresh user walkthrough. |
| H02 | A tool card simultaneously showed `Top recommendation`, `Runnable`, and `WARNING` even with negative theoretical overlap. Separate labels are logically different (ranking, artifact path and dataset applicability), but novices may read Runnable as confirmation of real-data feasibility. | High, interpretation risk | Keep the separate dimensions; change display wording to explicit artifact compatibility and add a prominent next-action warning when known overlap is impossible for default merging. Do not universally block alternative strategies. Consider a context-specific hard/conditional decision with scientific review. |
| H03 | Marker confirmation and retained-read fields became visible in a separate suitability section only after building the plan. Missing-data guidance was visible in the result, but locating each relevant field required scanning. | Medium | Link each missing-input warning directly to its field or expand/scroll to profile, with clear indication that changes require evaluation. |
| H04 | Ten 16S route cards were visible in a single list; route choices include ASV, OTU and MOTU terminology. | Medium | Add concise contextual explanations and meaningful route-comparison criteria for a beginner; preserve all supported options and avoid claiming one route is always scientifically superior. |
| H05 | Two 16S taxonomic tools displayed the same score of 100 and both `Top recommendation`. Without explanation this may appear like a universal quality measure. | Medium | Make tie handling explicit; illustrate what the catalogue support score means, and present meaningful differences in input/reference choice. |
| H06 | Initial disabled selections were accompanied by a system-level `Checking API` indicator; later dependent lists loaded asynchronously. | Medium | Show context-local loading, error and empty states next to dependent fields/goals, and provide retry if retrieval fails. This was not a persistent service outage in the walkthrough. |
| H07 | Some route/tool descriptions retain the previous internal name `BioFlow`; the count-matrix route title retains `Alignment-based` though upstream alignment is not required. | Low | Standardize product naming and clarify starting-state-specific route titles. |
| H08 | `Technically complete` was shown although dataset-specific information could still be missing. Literature section explicitly disclaimed validation, which is good. | Medium | Display a concise summary separating artifact-path validity, unresolved dataset suitability, resource assessment and evidence; preserve existing caveats. |

Strengths observed: accessible semantic controls, clear statement of non-upload/non-execution scope, progressive context selection, explicit missing input explanations, ability to inspect the dependency path and official tool links, literature disclaimer, plan export controls and reset. The browser check does not establish WCAG compliance. The follow-up backlog is not implemented except the two route fixes.

## 4. Publication interpretation

Suggested manuscript Methods wording:

> A formative internal walkthrough exercised representative pre-execution planning tasks on the public web beta. The evaluator examined context selection, visibility of recommendations, missing-input and applicability feedback, and navigation recovery. Identified route-selection defects were reproduced against a frozen source revision, corrected in an isolated working copy, and tested using paired existing-data and raw-read API regression checks. The full selectable-context matrix was rerun to identify dependency-invalid strategies. This formative evaluation was conducted by an AI-assisted evaluator and was not a study of human usability.

Suggested Results wording (use only when citing the audited revision):

> The walkthrough identified an erroneous upstream raw-read dependency in a count-matrix-derived differential-expression plan. A subsequent catalogue-wide audit identified a similar issue in an existing viral-FASTA-to-vOTU plan. After context-specific correction, all 285 tested selectable strategies generated plans with valid dependency paths (two dependency-invalid paths before correction). Four targeted API regression checks passed, including checks that raw-read routes retained their original operation sequences. These internal checks establish technical consistency of the exercised planning paths, not human usability or scientific correctness.

**Next:** [Human usability protocol](USABILITY_STUDY_PROTOCOL.md), followed by actual independent participant recruitment, after institution-specific ethics/consent determinations and verification of the frozen candidate deployment. The planned participant study is separate from the internal walkthrough and must not be reported as completed.

## References

1. Nielsen, J. [10 Usability Heuristics for User Interface Design](https://www.nngroup.com/articles/ten-usability-heuristics/). Nielsen Norman Group, 1994, reviewed 2024. Used as qualitative guidance, not a validated scoring instrument.
2. DADA2. [Pipeline Tutorial 1.16](https://benjjneb.github.io/dada2/tutorial.html). Official tutorial, paired read merging and input preparation.
3. DESeq2. [Analyzing RNA-seq data with DESeq2](https://bioconductor.org/packages/release/bioc/vignettes/DESeq2/inst/doc/DESeq2.html). Bioconductor release vignette, count matrix, sample data and design. Consulted 24 December 2026.

