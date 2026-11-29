---
id: proteingym-clinical-benchmark-auc
title: "Improve AUC on the ProteinGym clinical substitution benchmark"
field: bio-med
subfield: "clinical variant classification"
kind: prediction
checker: "pinned verifier script: ProteinGym clinical scoring code at a fixed commit, AUC aggregated by UniProt ID"
status: unvetted
review: pending
difficulty: 3
agent_progress: high
source: curated
citation: "ProteinGym v1.3 repository, clinical benchmark description (2,525 proteins for substitutions, 1,555 for indels; binary benign/pathogenic labels; AUC metric; dbNSFP 4.4a baselines)"
source_url: https://github.com/OATML-Markslab/ProteinGym
source_urls: "https://github.com/OATML-Markslab/ProteinGym"
license: Apache-2.0 (text written for this repo; the cited source keeps its own terms)
---

# Improve AUC on the ProteinGym clinical substitution benchmark

Compiled for this board from public sources. Not yet vetted: it may since have been solved, and its success test has not had the board's three-reviewer check.

## Problem

Zero-shot and alignment-based predictors still misclassify a substantial share of benign/pathogenic labels on ProteinGym's clinical substitution benchmark across 2,525 proteins.

## Why it is open

Opened the ProteinGym repository in Nov 2026: the clinical benchmark is still shipped with v1.3, baselines are drawn from dbNSFP 4.4a, and no saturating AUC is claimed; searched for a 2026 paper declaring the clinical benchmark solved and found none.

Source: ProteinGym v1.3 repository, clinical benchmark description (2,525 proteins for substitutions, 1,555 for indels; binary benign/pathogenic labels; AUC metric; dbNSFP 4.4a baselines) (https://github.com/OATML-Markslab/ProteinGym)

## Checker

Kind: `prediction`. pinned verifier script: ProteinGym clinical scoring code at a fixed commit, AUC aggregated by UniProt ID

## Success test

Hand in scores for every variant in the clinical substitution benchmark plus code; pass if official aggregation shows AUC above the best dbNSFP 4.4a baseline shipped with v1.3 by >= 0.01 absolute, and the gain survives leave-one-gene-out recomputation.

## Why no lab is needed

Labels come from existing clinical databases bundled with the benchmark; only compute is needed.

## Notes

Watch circularity: many dbNSFP predictors trained on ClinVar. Report whether the submitted model saw ClinVar labels; a clean zero-shot gain is worth more than a supervised one.

## Vetting checklist (to promote from `unvetted` to `open`)

- [ ] Still open: no published solution found (record the search and its date).
- [ ] A formal checker is used if one exists for this kind; otherwise the file says why none applies.
- [ ] The success test is checkable by a stranger and means what the problem says (three reviewers on different models).
- [ ] No lab, clinic, private data, paid compute or account in anyone's name is needed.
