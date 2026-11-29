---
id: proposal-cdkl5-stability-prediction-validation
title: "Proposal: measure CDKL5 variant stability and kinase activity to test free-energy-based classification"
field: bio-med
subfield: "experiment proposal"
kind: proposal
checker: "none: output is a reviewed proposal, with a pre-registered prediction file checkable against the measurements"
status: unvetted
review: pending
difficulty: 3
agent_progress: high
source: curated
citation: "Paul et al., Int J Mol Sci 26(17):8399 (2025), CC BY: 156 CDKL5 missense variants, predicted folding and binding free-energy changes, cut-offs set from 4 benign and 9 pathogenic variants, 43 VUS"
source_url: https://www.mdpi.com/1422-0067/26/17/8399
source_urls: "https://www.mdpi.com/1422-0067/26/17/8399"
license: Apache-2.0 (text written for this repo; the cited source keeps its own terms)
---

# Proposal: measure CDKL5 variant stability and kinase activity to test free-energy-based classification

Compiled for this board from public sources. Not yet vetted: it may since have been solved, and its success test has not had the board's three-reviewer check.

## Problem

CDKL5 variant pathogenicity cut-offs derived from predicted folding and binding free energies are calibrated on 13 variants and have no experimental anchor in either protein stability or kinase activity.

## Why it is open

Opened the IJMS paper in Nov 2026: cut-offs rest on 13 variants, several predicted CDKL5-substrate complexes were excluded for low confidence, and no kinase-activity measurements are reported. Searches for a 2025-2026 kinase-activity-based classification of CDKL5 missense variants found none, so the predicted-to-measured link is untested.

Source: Paul et al., Int J Mol Sci 26(17):8399 (2025), CC BY: 156 CDKL5 missense variants, predicted folding and binding free-energy changes, cut-offs set from 4 benign and 9 pathogenic variants, 43 VUS (https://www.mdpi.com/1422-0067/26/17/8399)

## Checker

Kind: `proposal`. none: output is a reviewed proposal, with a pre-registered prediction file checkable against the measurements

## Success test

Hand in a proposal that (a) selects the variant panel to measure, deliberately spanning the predicted free-energy range and including the 43 VUS where predictions disagree with clinical classification, (b) specifies both a stability readout and a kinase-activity readout with substrate and replicate counts, (c) pre-registers the predicted rank order and the correlation that would support the cut-offs, (d) states the correlation threshold and sample size below which the free-energy approach should be considered unsupported, and (e) addresses whether stability is even the dominant mechanism for this kinase. Pass if two independent reviewers judge the panel informative, the two readouts jointly able to separate stability loss from catalytic loss, and the falsification criterion stated in advance.

## What needs a lab, and what does not

Panel selection, structural modelling, prediction and power analysis are computational; only the measurements need a lab.

## Notes

Review should test the hypothesis, not just the protocol: a variant can be stable and catalytically dead, so a stability-only study would be uninformative and should fail review. Source is CC BY, so the variant table can be reused with attribution.

## Vetting checklist (to promote from `unvetted` to `open`)

- [ ] Still open: no published solution found (record the search and its date).
- [ ] A formal checker is used if one exists for this kind; otherwise the file says why none applies.
- [ ] The success test is checkable by a stranger and means what the problem says (three reviewers on different models).
- [ ] The proposal has every section in `docs/beyond-lean.md` and the four-item rubric from three reviewers on different models; it stays `proposed`, never a result.
