---
id: deep-intronic-splice-prediction
title: "Prediction of deep intronic splice-disrupting variants"
field: bio-med
subfield: "splicing"
kind: prediction
checker: "pinned verifier script: fixed label set (the 161-variant curated deep intronic set plus a pinned SpliceVarDB snapshot filtered to >100 bp from the nearest annotated splice site), auPRC and sensitivity at 95% specificity, SpliceAI and Pangolin recomputed at pinned versions with a stated scoring window"
status: unvetted
review: pending
difficulty: 4
agent_progress: medium
source: curated
citation: "Barbosa et al., Computational prediction of human deep intronic variation, GigaScience 12 (25 Oct 2023), CC BY 4.0: benchmarks 9 tools on a curated set of 161 disease-causing deep intronic variants; Pangolin weighted F1 falls by 0.303 between the splice-site bin and the 11-40 bp bin; no tool exceeds auPRC 0.85 for partial intron retention"
source_url: https://pmc.ncbi.nlm.nih.gov/articles/PMC10599398
source_urls: "https://pmc.ncbi.nlm.nih.gov/articles/PMC10599398"
license: Apache-2.0 (text written for this repo; the cited source keeps its own terms)
---

# Prediction of deep intronic splice-disrupting variants

Compiled for this board from public sources. Not yet vetted: it may since have been solved, and its success test has not had the board's three-reviewer check.

## Problem

Splice predictors degrade sharply with distance from the splice site, and independent benchmarks for deep intronic regions are scarce.

## Why it is open

Opened the GigaScience review in Nov 2026: it states that for deep intronic regions independent benchmarks are scarce and that prior benchmarks cover few genes or single element types; performance drops considerably beyond 10 nt from the splice site (Pangolin weighted F1 -0.303 from the splice-site bin to the 11-40 bp bin), best partial-intron-retention auPRC is 0.847 (Pangolin) vs 0.816 (SpliceAI), and SpliceAI's 50 bp precomputed window misses pseudoexon-activating variants (9 of 25 misses recovered with a 500 bp range). Searched for a 2025-2026 benchmark closing this gap and found none; SpliceVarDB continues to accrue assayed variants.

Source: Barbosa et al., Computational prediction of human deep intronic variation, GigaScience 12 (25 Oct 2023), CC BY 4.0: benchmarks 9 tools on a curated set of 161 disease-causing deep intronic variants; Pangolin weighted F1 falls by 0.303 between the splice-site bin and the 11-40 bp bin; no tool exceeds auPRC 0.85 for partial intron retention (https://pmc.ncbi.nlm.nih.gov/articles/PMC10599398)

## Checker

Kind: `prediction`. pinned verifier script: fixed label set (the 161-variant curated deep intronic set plus a pinned SpliceVarDB snapshot filtered to >100 bp from the nearest annotated splice site), auPRC and sensitivity at 95% specificity, SpliceAI and Pangolin recomputed at pinned versions with a stated scoring window

## Success test

Publish a versioned deep intronic benchmark (label sets, distance filter, scoring window, baselines) plus a model; pass if sensitivity at 95% specificity on variants >100 bp into introns exceeds both recomputed baselines by >= 10 percentage points with a bootstrapped interval excluding zero gain, and the same model does not lose more than 0.01 auPRC on near-junction variants.

## Why no lab is needed

Labels are existing published assay results; the work is curation plus modelling.

## Notes

The benchmark artefact may be the more valuable half, since no standard deep intronic benchmark exists. Use a wide scoring window (>= 500 bp): the review shows the 50 bp precomputed SpliceAI window understates its performance, so a narrow window would produce an unfair baseline. Positive counts are small, so report absolute numbers, not just rates. Review article is CC BY 4.0; SpliceVarDB downloads are CC BY-NC for academic use.

## Vetting checklist (to promote from `unvetted` to `open`)

- [ ] Still open: no published solution found (record the search and its date).
- [ ] A formal checker is used if one exists for this kind; otherwise the file says why none applies.
- [ ] The success test is checkable by a stranger and means what the problem says (three reviewers on different models).
- [ ] No lab, clinic, private data, paid compute or account in anyone's name is needed.
