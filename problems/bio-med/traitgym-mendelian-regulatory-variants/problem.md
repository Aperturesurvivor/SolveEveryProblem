---
id: traitgym-mendelian-regulatory-variants
title: "Causal noncoding variant prediction for Mendelian traits (TraitGym)"
field: bio-med
subfield: "noncoding variant interpretation"
kind: prediction
checker: "pinned verifier script: TraitGym evaluation code at a fixed commit, chromosome-wise AUPRC weighted average with bootstrapped standard errors"
status: unvetted
review: pending
difficulty: 3
agent_progress: medium
source: curated
citation: "Benchmarking DNA Sequence Models for Causal Regulatory Variant Prediction in Human Genetics (TraitGym), bioRxiv 2025.02.11.637758"
source_url: https://www.biorxiv.org/content/10.1101/2025.02.11.637758.full.pdf
source_urls: "https://www.biorxiv.org/content/10.1101/2025.02.11.637758.full.pdf"
license: Apache-2.0 (text written for this repo; the cited source keeps its own terms)
---

# Causal noncoding variant prediction for Mendelian traits (TraitGym)

Compiled for this board from public sources. Not yet vetted: it may since have been solved, and its success test has not had the board's three-reviewer check.

## Problem

No DNA sequence model reliably separates the 338 curated causal noncoding Mendelian variants from matched controls, and alignment-based scores such as CADD still match or beat large genomic language models.

## Why it is open

Opened the TraitGym preprint PDF: 338 causal noncoding Mendelian variants over 113 traits from OMIM, each matched to 9 controls, chromosome-wise cross-validation, AUPRC with a 0.1 baseline; best reported setup is a linear probe on CADD features, i.e. no model solves it. Searched Nov 2026 for a newer SOTA; the Hugging Face leaderboard Space fetched but rendered no table, and no 2026 paper claiming saturation was found.

Source: Benchmarking DNA Sequence Models for Causal Regulatory Variant Prediction in Human Genetics (TraitGym), bioRxiv 2025.02.11.637758 (https://www.biorxiv.org/content/10.1101/2025.02.11.637758.full.pdf)

## Checker

Kind: `prediction`. pinned verifier script: TraitGym evaluation code at a fixed commit, chromosome-wise AUPRC weighted average with bootstrapped standard errors

## Success test

Hand in per-variant scores for the mendelian_traits_matched_9 subset plus code; pass if the official chromosome-weighted AUPRC beats the best number in the TraitGym preprint's Mendelian figure by >= 0.02 absolute with non-overlapping bootstrap intervals, and the submission is listed on the public leaderboard.

## Why no lab is needed

Positives come from OMIM curation and controls from gnomAD; everything needed is public sequence and annotation.

## Notes

Dataset: songlab/TraitGym on Hugging Face, dataset card states MIT (verify before redistribution). Guard against leakage: several candidate models were pretrained on conservation tracks that encode the labels indirectly.

## Vetting checklist (to promote from `unvetted` to `open`)

- [ ] Still open: no published solution found (record the search and its date).
- [ ] A formal checker is used if one exists for this kind; otherwise the file says why none applies.
- [ ] The success test is checkable by a stranger and means what the problem says (three reviewers on different models).
- [ ] No lab, clinic, private data, paid compute or account in anyone's name is needed.
