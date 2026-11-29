---
id: megascale-folding-stability-ddg-holdout
title: "Predict folding stability changes on held-out domains in the mega-scale stability dataset"
field: bio-med
subfield: "protein biophysics"
kind: prediction
checker: "pinned verifier script: fixed domain-level split by sequence identity (<30% to any training domain), Spearman and RMSE on ddG, plus a double-mutant extrapolation split"
status: unvetted
review: pending
difficulty: 3
agent_progress: high
source: curated
citation: "Tsuboyama et al., Mega-scale experimental analysis of protein folding stability in biology and design, Nature 620 (10 Aug 2023), ~776,000 curated dG values over 331 natural and 148 designed domains plus >210,000 double mutants"
source_url: https://www.nature.com/articles/s41586-023-06328-6.pdf
source_urls: "https://www.nature.com/articles/s41586-023-06328-6.pdf"
license: Apache-2.0 (text written for this repo; the cited source keeps its own terms)
---

# Predict folding stability changes on held-out domains in the mega-scale stability dataset

Compiled for this board from public sources. Not yet vetted: it may since have been solved, and its success test has not had the board's three-reviewer check.

## Problem

Predicting folding free-energy changes for point mutations remains unsolved on domains unseen in training, despite about 776,000 curated experimental stability values being public.

## Why it is open

Opened the Nature PDF: the authors state progress in modelling folding stability has arguably stalled, which is their motivation for releasing the data; the dataset is deposited on Zenodo. Searched Nov 2026 for a model reported to solve ddG prediction on held-out domains and found no such claim; ddG prediction remains an active benchmark area.

Source: Tsuboyama et al., Mega-scale experimental analysis of protein folding stability in biology and design, Nature 620 (10 Aug 2023), ~776,000 curated dG values over 331 natural and 148 designed domains plus >210,000 double mutants (https://www.nature.com/articles/s41586-023-06328-6.pdf)

## Checker

Kind: `prediction`. pinned verifier script: fixed domain-level split by sequence identity (<30% to any training domain), Spearman and RMSE on ddG, plus a double-mutant extrapolation split

## Success test

Hand in predicted ddG for every single mutant of the held-out domains plus code and the split file; pass if Spearman >= 0.75 and RMSE <= 0.75 kcal/mol on domains with <30% identity to training domains, and the same model, unchanged, reaches Spearman >= 0.60 on held-out double mutants.

## Why no lab is needed

All measurements are already published and downloadable; only compute and careful splitting are required.

## Notes

Dataset licence is stated on the Zenodo deposit linked from the paper's data availability section; confirm before redistribution. Assay dynamic range is about 5 kcal/mol and domains are 40-72 residues, so bound claims to that regime.

## Vetting checklist (to promote from `unvetted` to `open`)

- [ ] Still open: no published solution found (record the search and its date).
- [ ] A formal checker is used if one exists for this kind; otherwise the file says why none applies.
- [ ] The success test is checkable by a stranger and means what the problem says (three reviewers on different models).
- [ ] No lab, clinic, private data, paid compute or account in anyone's name is needed.
