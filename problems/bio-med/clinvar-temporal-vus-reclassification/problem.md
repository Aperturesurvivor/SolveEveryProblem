---
id: clinvar-temporal-vus-reclassification
title: "Predict which variants of uncertain significance will be reclassified"
field: bio-med
subfield: "clinical variant classification"
kind: prediction
checker: "pinned verifier script: two archived ClinVar monthly releases by date, VariationID join, ACMG/AMP tier mapping, average precision and precision at fixed recall, with the model trained only on fields present in the earlier release"
status: unvetted
review: pending
difficulty: 3
agent_progress: high
source: curated
citation: "Explainable Machine Learning for Classification Tasks in Genomics, Universita di Padova MSc thesis (ClinVar 2018-12 vs 2025-09, matched by VariationID, temporal split on LastEvaluated); RENOVO retrospective evaluation, Journal of Translational Medicine (Jul 2024)"
source_url: https://thesis.unipd.it/handle/20.500.12608/102085
source_urls: "https://thesis.unipd.it/handle/20.500.12608/102085"
license: Apache-2.0 (text written for this repo; the cited source keeps its own terms)
---

# Predict which variants of uncertain significance will be reclassified

Compiled for this board from public sources. Not yet vetted: it may since have been solved, and its success test has not had the board's three-reviewer check.

## Problem

Predicting which ClinVar VUS will move to a different ACMG/AMP tier is barely better than chance: a published temporal benchmark reports average precision near 0.062 against a 0.032 random baseline.

## Why it is open

Opened the thesis record: test-set average precision about 0.062 vs about 0.032 expected at random, roughly twofold enrichment, benefit concentrated in VUS and low-evidence review categories; the 2024 RENOVO study separately reports reclassification is linear and slow relative to VUS accrual. Searched Nov 2026 for a shared community benchmark on this task and found only theses, preprints and single-tool studies, so neither the task nor a standard benchmark is settled.

Source: Explainable Machine Learning for Classification Tasks in Genomics, Universita di Padova MSc thesis (ClinVar 2018-12 vs 2025-09, matched by VariationID, temporal split on LastEvaluated); RENOVO retrospective evaluation, Journal of Translational Medicine (Jul 2024) (https://thesis.unipd.it/handle/20.500.12608/102085)

## Checker

Kind: `prediction`. pinned verifier script: two archived ClinVar monthly releases by date, VariationID join, ACMG/AMP tier mapping, average precision and precision at fixed recall, with the model trained only on fields present in the earlier release

## Success test

Publish a versioned benchmark (two pinned ClinVar releases, tier mapping code, split definition) and a model; pass if average precision on the held-out temporal split exceeds 0.15 with a bootstrapped interval excluding 0.062, and an independent rerun on a third, later ClinVar release reproduces the gain.

## Why no lab is needed

ClinVar monthly archives are public; the labels are the later release.

## Notes

The versioned benchmark itself is the main deliverable; existing work is not reusable as a shared standard. Avoid leakage from submitter identity and review status that simply encode future curation activity.

## Vetting checklist (to promote from `unvetted` to `open`)

- [ ] Still open: no published solution found (record the search and its date).
- [ ] A formal checker is used if one exists for this kind; otherwise the file says why none applies.
- [ ] The success test is checkable by a stranger and means what the problem says (three reviewers on different models).
- [ ] No lab, clinic, private data, paid compute or account in anyone's name is needed.
