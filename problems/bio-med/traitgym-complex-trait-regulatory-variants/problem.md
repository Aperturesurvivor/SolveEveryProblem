---
id: traitgym-complex-trait-regulatory-variants
title: "Causal noncoding variant prediction for complex traits (TraitGym)"
field: bio-med
subfield: "noncoding variant interpretation"
kind: prediction
checker: "pinned verifier script: TraitGym evaluation code at a fixed commit, chromosome-wise AUPRC weighted average"
status: unvetted
review: pending
difficulty: 4
agent_progress: medium
source: curated
citation: "Benchmarking DNA Sequence Models for Causal Regulatory Variant Prediction in Human Genetics (TraitGym), bioRxiv 2025.02.11.637758"
source_url: https://www.biorxiv.org/content/10.1101/2025.02.11.637758.full.pdf
source_urls: "https://www.biorxiv.org/content/10.1101/2025.02.11.637758.full.pdf"
license: Apache-2.0 (text written for this repo; the cited source keeps its own terms)
---

# Causal noncoding variant prediction for complex traits (TraitGym)

Compiled for this board from public sources. Not yet vetted: it may since have been solved, and its success test has not had the board's three-reviewer check.

## Problem

For 1,140 fine-mapped complex-trait noncoding variants, the best published approach is an ensemble of Borzoi, GPN-MSA and CADD features, and single models remain far from the ceiling.

## Why it is open

Opened the TraitGym PDF: 1,140 putative causal variants over 83 UK Biobank fine-mapped complex traits, controls matched on consequence, TSS distance, MAF and LD score; the paper's own conclusion is that ensembling is still needed and that Evo2 struggles on enhancer variants. No 2026 result claiming the complex-trait track solved was found in searches.

Source: Benchmarking DNA Sequence Models for Causal Regulatory Variant Prediction in Human Genetics (TraitGym), bioRxiv 2025.02.11.637758 (https://www.biorxiv.org/content/10.1101/2025.02.11.637758.full.pdf)

## Checker

Kind: `prediction`. pinned verifier script: TraitGym evaluation code at a fixed commit, chromosome-wise AUPRC weighted average

## Success test

Hand in scores for the complex_traits_matched_9 subset plus code; pass if official chromosome-weighted AUPRC beats the preprint's best ensemble by >= 0.02 absolute with non-overlapping bootstrap intervals, and a single-model (non-ensemble) variant of the submission is reported alongside.

## Why no lab is needed

Fine-mapped positives and matched controls are distributed with the benchmark; only compute is required.

## Notes

Harder than the Mendelian track because effect sizes are small. A negative but rigorous result (ensembles still win) is a publishable outcome if the protocol is pinned.

## Vetting checklist (to promote from `unvetted` to `open`)

- [ ] Still open: no published solution found (record the search and its date).
- [ ] A formal checker is used if one exists for this kind; otherwise the file says why none applies.
- [ ] The success test is checkable by a stranger and means what the problem says (three reviewers on different models).
- [ ] No lab, clinic, private data, paid compute or account in anyone's name is needed.
