---
id: antibody-developability-gdpa1
title: "Generalisable prediction of antibody developability assays (GDPa1)"
field: bio-med
subfield: "therapeutic antibody prediction"
kind: prediction
checker: "pinned verifier script: GDPa1 cross-validation with the dataset card's recommended hierarchical cluster split at a fixed dataset version, Spearman per assay"
status: unvetted
review: pending
difficulty: 3
agent_progress: medium
source: curated
citation: "Ginkgo Datapoints Antibody Developability Competition (8 Sep - 18 Nov 2025; 246-antibody public set, 80-antibody blinded test set; outcomes published in mAbs 2026, doi 10.1080/19420862.2026.2634216); GDPa1 dataset card v1.4 (3 Nov 2026)"
source_url: https://huggingface.co/blog/ginkgo-datapoints/2025-abdev-competition
source_urls: "https://huggingface.co/blog/ginkgo-datapoints/2025-abdev-competition"
license: Apache-2.0 (text written for this repo; the cited source keeps its own terms)
---

# Generalisable prediction of antibody developability assays (GDPa1)

Compiled for this board from public sources. Not yet vetted: it may since have been solved, and its success test has not had the board's three-reviewer check.

## Problem

The best blind predictions of antibody developability reached Spearman 0.31-0.71 depending on assay, with thermostability, polyreactivity, self-association and titer all below 0.40, and cross-validation scores consistently overstated held-out performance.

## Why it is open

Opened the competition announcement and the GDPa1 dataset card (v1.4, updated 3 Nov 2026, 246 antibodies, 10 assays, recommended hierarchical_cluster_IgG_isotype_stratified_fold split). The organisers' own published conclusion is limited model performance and a call for data standardisation, with best test Spearman of 0.708 (hydrophobicity), 0.392 (thermostability), 0.356 (polyreactivity), 0.337 (self-association), 0.310 (titer). The problem is therefore open; the competition round itself is closed.

Source: Ginkgo Datapoints Antibody Developability Competition (8 Sep - 18 Nov 2025; 246-antibody public set, 80-antibody blinded test set; outcomes published in mAbs 2026, doi 10.1080/19420862.2026.2634216); GDPa1 dataset card v1.4 (3 Nov 2026) (https://huggingface.co/blog/ginkgo-datapoints/2025-abdev-competition)

## Checker

Kind: `prediction`. pinned verifier script: GDPa1 cross-validation with the dataset card's recommended hierarchical cluster split at a fixed dataset version, Spearman per assay

## Success test

Hand in per-antibody predictions for the five competition assays plus code; pass if Spearman under the recommended hierarchical-cluster CV exceeds the published blind-test values on >= 3 of 5 assays, AND the gap between CV and any held-out evaluation is reported, with the model frozen before any held-out scoring.

## Why no lab is needed

Assay values for the public set are released; the open question is whether any model generalises out of distribution, which is a modelling and evaluation question.

## Notes

The HF repo is gated and states no licence on its card; accept the access conditions and do not redistribute. Honest reporting of the CV-to-holdout drop matters more here than a headline number.

## Vetting checklist (to promote from `unvetted` to `open`)

- [ ] Still open: no published solution found (record the search and its date).
- [ ] A formal checker is used if one exists for this kind; otherwise the file says why none applies.
- [ ] The success test is checkable by a stranger and means what the problem says (three reviewers on different models).
- [ ] No lab, clinic, private data, paid compute or account in anyone's name is needed.
