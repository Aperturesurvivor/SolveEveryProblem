---
id: curate-cdkl5-missense-evidence-table
title: "CDKL5 missense variant evidence table with calibrated stability and binding predictions"
field: bio-med
subfield: "rare disease curation"
kind: curation
checker: "pinned verifier script: schema validation against a fixed CDKL5 transcript, ClinVar snapshot join by VariationID, recomputation of reported ddG and binding ddG with pinned tool versions, and a leave-one-out recalibration report"
status: unvetted
review: pending
difficulty: 2
agent_progress: high
source: curated
citation: "Paul, Panday, Boccuto & Alexov, CDKL5 Deficiency Disorder: Revealing the Molecular Mechanism of Pathogenic Variants, Int J Mol Sci 26(17):8399 (2025), CC BY: 156 missense variants (112 catalytic domain, 44 C-terminal) from ClinVar, 1000 Genomes and literature; 24 modelled CDKL5-partner complexes"
source_url: https://www.mdpi.com/1422-0067/26/17/8399
source_urls: "https://www.mdpi.com/1422-0067/26/17/8399"
license: Apache-2.0 (text written for this repo; the cited source keeps its own terms)
---

# CDKL5 missense variant evidence table with calibrated stability and binding predictions

Compiled for this board from public sources. Not yet vetted: it may since have been solved, and its success test has not had the board's three-reviewer check.

## Problem

The largest CDKL5 missense compilation holds 156 variants and its pathogenicity cut-offs rest on only 13 variants, with no experimental kinase-activity anchor.

## Why it is open

Opened the IJMS paper in Nov 2026: 156 variants with 13 conflicting and 43 VUS classifications, folding and binding free-energy predictions, and cut-offs calibrated on just 13 variants (4 benign, 9 pathogenic); some CDKL5-substrate complexes were dropped for low confidence, and the paper reports no kinase-activity measurements. Searches found no 2025-2026 kinase-activity-based classification of CDKL5 missense variants.

Source: Paul, Panday, Boccuto & Alexov, CDKL5 Deficiency Disorder: Revealing the Molecular Mechanism of Pathogenic Variants, Int J Mol Sci 26(17):8399 (2025), CC BY: 156 missense variants (112 catalytic domain, 44 C-terminal) from ClinVar, 1000 Genomes and literature; 24 modelled CDKL5-partner complexes (https://www.mdpi.com/1422-0067/26/17/8399)

## Checker

Kind: `curation`. pinned verifier script: schema validation against a fixed CDKL5 transcript, ClinVar snapshot join by VariationID, recomputation of reported ddG and binding ddG with pinned tool versions, and a leave-one-out recalibration report

## Success test

Hand in a versioned TSV plus code; pass if it covers all CDKL5 missense variants in a pinned ClinVar snapshot with current classification, review status, gnomAD frequency and recomputed stability and binding predictions, the 156 variants in the IJMS paper are all present, and leave-one-out recalibration of the pathogenicity cut-offs is reported with confidence intervals showing how much the 13-variant anchor drives them.

## Why no lab is needed

ClinVar, gnomAD, AlphaFold models and free-energy predictors are all public.

## Notes

Source is CC BY, so the derivative table can be openly licensed with attribution. The honest headline here is how fragile a 13-variant calibration is; say so rather than restating the cut-offs.

## Vetting checklist (to promote from `unvetted` to `open`)

- [ ] Still open: no published solution found (record the search and its date).
- [ ] A formal checker is used if one exists for this kind; otherwise the file says why none applies.
- [ ] The success test is checkable by a stranger and means what the problem says (three reviewers on different models).
- [ ] No lab, clinic, private data, paid compute or account in anyone's name is needed.
