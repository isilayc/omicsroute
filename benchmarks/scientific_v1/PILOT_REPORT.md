# Pilot benchmark report

Engine commit: 3314800c85a0264f24cc535f6c1ccae4af587ea4
CI run: https://github.com/isilayc/omicsroute/actions/runs/51056686910

Five executed studies; P06 skipped; zero execution errors.

| Metric | Numerator | Denominator | Rate |
|---|---:|---:|---:|
| Required operation coverage | 22 | 24 | 91.67% |
| Top-1 exact agreement | 12 | 22 | 54.55% |
| Top-3 exact agreement | 14 | 22 | 63.64% |

These are exploratory partial-workflow pilot results, not independent validation. Parallel steps excluded from rank metrics by runner. Candidate ranking is not proof of readiness or scientific validity. Independent review pending. Source extraction and operation mappings require independent verification. P06 bacterial RNA route: existing alignment route uses splice-aware STAR/HISAT2, lightweight route uses transcriptome quantification and transcript-to-gene mapping; applicability to the bacterial study has not been established. Keep excluded pending scope review rather than forcing a match. No holdout results yet.
