---
id: curate-stxbp1-functional-evidence-table
title: "Versioned functional evidence table for STXBP1 missense variants"
field: bio-med
subfield: "rare disease curation"
kind: curation
checker: "pinned verifier script: schema validation (variant on a fixed transcript, assay, readout, direction, replicate count, PMID, table locator), plus recomputation of the published principal-component score from the curated rows"
status: unvetted
review: pending
difficulty: 2
agent_progress: high
source: curated
citation: "EpiPred: a gene-specific machine learning model for classifying missense variants in STXBP1, bioRxiv 2025.08.09.669488 / JCI Insight (2025): 20 variants newly assayed (abundance, cycloheximide-chase stability, solubility, syntaxin-1 co-IP), 26 further variants collated from literature; PRESR (Biological Psychiatry 2024), 11 disease and 5 neutral variants"
source_url: https://www.biorxiv.org/content/10.1101/2025.08.09.669488.full.pdf
source_urls: "https://www.biorxiv.org/content/10.1101/2025.08.09.669488.full.pdf"
license: Apache-2.0 (text written for this repo; the cited source keeps its own terms)
---

# Versioned functional evidence table for STXBP1 missense variants

Compiled for this board from public sources. Not yet vetted: it may since have been solved, and its success test has not had the board's three-reviewer check.

## Problem

Only a few dozen STXBP1 missense variants have published functional data, the published model was trained on that small set, and holdout accuracy for likely-pathogenic variants fell to 67%.

## Why it is open

Opened the EpiPred preprint in Nov 2026: 20 newly tested variants plus 26 literature-collated ones, supplementary Tables S5-S7 and S13, no stated data or code licence, holdout likely-pathogenic accuracy 67%, nine holdout variants reclassified to VUS by expert judgement, and the authors explicitly call for MAVE-type assays. The variant count is internally inconsistent in the preprint (3,939 vs 3,492), so the curated base is small and unsettled.

Source: EpiPred: a gene-specific machine learning model for classifying missense variants in STXBP1, bioRxiv 2025.08.09.669488 / JCI Insight (2025): 20 variants newly assayed (abundance, cycloheximide-chase stability, solubility, syntaxin-1 co-IP), 26 further variants collated from literature; PRESR (Biological Psychiatry 2024), 11 disease and 5 neutral variants (https://www.biorxiv.org/content/10.1101/2025.08.09.669488.full.pdf)

## Checker

Kind: `curation`. pinned verifier script: schema validation (variant on a fixed transcript, assay, readout, direction, replicate count, PMID, table locator), plus recomputation of the published principal-component score from the curated rows

## Success test

Hand in a versioned TSV plus code; pass if it covers every STXBP1 missense variant with any published functional readout through a stated cut-off, each row carries assay, direction, replicate count, PMID and locator, the EpiPred principal-component score recomputes within 5% for the 20 assayed variants, and 20 sampled rows pass second-reader agreement >= 90%.

## Why no lab is needed

All readouts are published in papers and supplements; curation is a reading task.

## Notes

Preprint states no licence for data or code: cite and re-extract rather than republish. Flag the p.Asp207Gly splicing case and p.Arg536His discordance explicitly, since both are known limits of the overexpression assay.

## Vetting checklist (to promote from `unvetted` to `open`)

- [ ] Still open: no published solution found (record the search and its date).
- [ ] A formal checker is used if one exists for this kind; otherwise the file says why none applies.
- [ ] The success test is checkable by a stranger and means what the problem says (three reviewers on different models).
- [ ] No lab, clinic, private data, paid compute or account in anyone's name is needed.
