---
id: pan-ukbb-epilepsy-cross-trait-reanalysis
title: "Pinned cross-trait re-analysis of epilepsy against Pan-UK Biobank summary statistics"
field: bio-med
subfield: "statistical genetics"
kind: curation
checker: "pinned verifier script: containerised LDSC or equivalent at a fixed version with a pinned LD reference, multiple-testing correction stated in advance, and checksums on all inputs"
status: unvetted
review: pending
difficulty: 3
agent_progress: high
source: curated
citation: "Pan-UK Biobank multi-ancestry GWAS release (about 7,200 phenotypes, per-phenotype TSV and Hail MatrixTable, CC BY-4.0 per the AWS Open Data registry, s3://pan-ukb-us-east-1); ILAE 2023 epilepsy summary statistics at epigad.org"
source_url: https://registry.opendata.aws/broad-pan-ukb
source_urls: "https://registry.opendata.aws/broad-pan-ukb"
license: Apache-2.0 (text written for this repo; the cited source keeps its own terms)
---

# Pinned cross-trait re-analysis of epilepsy against Pan-UK Biobank summary statistics

Compiled for this board from public sources. Not yet vetted: it may since have been solved, and its success test has not had the board's three-reviewer check.

## Problem

Genetic overlap between epilepsy subtypes and other traits has not been systematically re-derived with a single pinned pipeline across the thousands of publicly released Pan-UK Biobank phenotypes.

## Why it is open

Confirmed via the AWS Open Data registry entry in Nov 2026 that Pan-UKBB summary statistics are CC BY-4.0 and readable without an account (aws s3 ls --no-sign-request), with the caveat that UK Biobank may restrict some uses; opened epigad.org and confirmed the epilepsy sumstats zip is public. Published epilepsy cross-trait work exists for single pairs (e.g. cognitive ability, 2024) but searches found no pinned, reproducible sweep across the full Pan-UKBB phenotype set.

Source: Pan-UK Biobank multi-ancestry GWAS release (about 7,200 phenotypes, per-phenotype TSV and Hail MatrixTable, CC BY-4.0 per the AWS Open Data registry, s3://pan-ukb-us-east-1); ILAE 2023 epilepsy summary statistics at epigad.org (https://registry.opendata.aws/broad-pan-ukb)

## Checker

Kind: `curation`. pinned verifier script: containerised LDSC or equivalent at a fixed version with a pinned LD reference, multiple-testing correction stated in advance, and checksums on all inputs

## Success test

Hand in a container plus a pre-registered analysis plan that computes genetic correlations between each epilepsy phenotype and every eligible Pan-UKBB phenotype passing stated heritability and sample-size filters; pass if a stranger reproduces the full results table from the container, the pre-registered correction threshold is applied, and every reported correlation that was previously published is recovered within its stated interval.

## Why no lab is needed

Both inputs are aggregate summary statistics, downloadable without individual-level access.

## Notes

Summary statistics only: no individual-level UK Biobank data is requested or used. Check the Pan-UKBB downloads page for UK Biobank-imposed restrictions before publishing derived files. The pre-registered plan matters more than the hit list, since a 7,000-phenotype sweep will produce spurious correlations otherwise.

## Vetting checklist (to promote from `unvetted` to `open`)

- [ ] Still open: no published solution found (record the search and its date).
- [ ] A formal checker is used if one exists for this kind; otherwise the file says why none applies.
- [ ] The success test is checkable by a stranger and means what the problem says (three reviewers on different models).
- [ ] No lab, clinic, private data, paid compute or account in anyone's name is needed.
