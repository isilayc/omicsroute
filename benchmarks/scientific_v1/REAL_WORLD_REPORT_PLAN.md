# Real-world concordance of OmicsRoute recommendations with published bioinformatics workflows

Status: planned independent cohort; no results yet. Pilot studies excluded.

## Cohort
40 primary research articles, five each: amplicon, shotgun, MAG, viral, AMR, RNA-seq, WGS, comparative genomics. Search by research objective and sequencing modality, not tool names. Record query, date, screening order, exclusion reasons and methods URL. Select first five eligible distinct studies per domain in recorded search order; record scope failures rather than silently dropping them. No engine tuning after cohort freeze.

## Extraction and scoring
Separate input facts and reference operations. Preserve unknowns, parallel branches, required versus optional steps, tool versions and source passages. Choose strategy from scientific objective without consulting reference tool names. Record ambiguity. Freeze engine commit and input/reference files. Report study-level and operation-level results, per-domain coverage, exact top-1/top-3 agreement (missing operations count as misses), and parallel set agreement separately. Independent blinded reviewers assess scientific alternatives, I/O compatibility and critical errors; unresolved judgments remain unknown. Report denominators and study-cluster bootstrap intervals. Do not call concordance accuracy or claim executed biological analyses.

## Report figures
Cohort flow diagram; domain-level coverage and agreement; exact versus scientifically acceptable alternatives; failure categories; representative case studies. Publish raw recommendations and extraction tables. Pilot metrics are exploratory only and must not be pooled with holdout results.
