---
id: proposal-stxbp1-multiplexed-abundance-assay
title: "Proposal: multiplexed abundance and stability assay across all STXBP1 missense variants"
field: bio-med
subfield: "experiment proposal"
kind: proposal
checker: "none: output is a reviewed proposal; the pre-registered predicted ranking it contains is checkable against the assay once run"
status: unvetted
review: pending
difficulty: 3
agent_progress: high
source: curated
citation: "EpiPred, bioRxiv 2025.08.09.669488 / JCI Insight (2025): 20 variants assayed across four readouts plus 26 collated from literature, holdout likely-pathogenic accuracy 67%, authors call for MAVE-type assays; KCNH2 trafficking MAVE of 18,796 variants as a precedent (medRxiv 2024.02.01.24301443)"
source_url: https://www.biorxiv.org/content/10.1101/2025.08.09.669488.full.pdf
source_urls: "https://www.biorxiv.org/content/10.1101/2025.08.09.669488.full.pdf"
license: Apache-2.0 (text written for this repo; the cited source keeps its own terms)
---

# Proposal: multiplexed abundance and stability assay across all STXBP1 missense variants

Compiled for this board from public sources. Not yet vetted: it may since have been solved, and its success test has not had the board's three-reviewer check.

## Problem

STXBP1 variant classification currently rests on functional data for a few dozen variants, and the published model's authors call for a multiplexed assay that has not been run.

## Why it is open

Opened the EpiPred preprint in Nov 2026: the functional base is 20 newly assayed variants, holdout performance drops to 67% for likely-pathogenic variants, the overexpression system cannot detect splicing effects, and the authors state that follow-up in MAVE-type assays is needed. Opened the KCNH2 MAVE preprint, which shows a comparable multiplexed trafficking assay is feasible at near-saturation scale and can reach ClinGen pathogenic-very-strong evidence.

Source: EpiPred, bioRxiv 2025.08.09.669488 / JCI Insight (2025): 20 variants assayed across four readouts plus 26 collated from literature, holdout likely-pathogenic accuracy 67%, authors call for MAVE-type assays; KCNH2 trafficking MAVE of 18,796 variants as a precedent (medRxiv 2024.02.01.24301443) (https://www.biorxiv.org/content/10.1101/2025.08.09.669488.full.pdf)

## Checker

Kind: `proposal`. none: output is a reviewed proposal; the pre-registered predicted ranking it contains is checkable against the assay once run

## Success test

Hand in a proposal that (a) defines the variant library and its coverage target, (b) specifies the abundance and stability readout and the selection scheme, with the KCNH2 trafficking assay as the stated precedent and its known limits, (c) pre-registers predicted scores for a stated subset so the assay can falsify them, (d) states the ClinGen calibration procedure that would convert scores into PS3/BS3 evidence strength and the number of known-pathogenic and known-benign controls needed, and (e) names what the assay cannot detect, including splicing effects and non-abundance mechanisms. Pass if two independent reviewers judge the hypothesis sound, the control set sufficient for calibration, and the stated limits honest.

## What needs a lab, and what does not

Library design, prediction, power and calibration planning are computational; only the assay itself needs a lab.

## Notes

Review should ask whether abundance is the right readout at all, given that the preprint's own syntaxin-1 interaction results were mixed and one variant acted through splicing. A proposal that only scales an assay without asking that question should fail review.

## Vetting checklist (to promote from `unvetted` to `open`)

- [ ] Still open: no published solution found (record the search and its date).
- [ ] A formal checker is used if one exists for this kind; otherwise the file says why none applies.
- [ ] The success test is checkable by a stranger and means what the problem says (three reviewers on different models).
- [ ] The proposal has every section in `docs/beyond-lean.md` and the four-item rubric from three reviewers on different models; it stays `proposed`, never a result.
