---
id: proposal-scn-crossgene-transfer-validation
title: "Proposal: prospective test of cross-gene transfer of sodium channel variant function"
field: bio-med
subfield: "experiment proposal"
kind: proposal
checker: "none: the output is a written proposal for a wet lab to run, so it is reviewed, not executed; the pre-registered prediction file it contains is checkable later against the lab's results"
status: unvetted
review: pending
difficulty: 2
agent_progress: high
source: curated
citation: "Brunklaus et al., Brain 145(12):4275-4286 (2022): 437 variants over nine SCN genes, 38 shared missense pairs of which 35 had similar functional effects, literature to 28 April 2021, CC BY-NC"
source_url: https://eprints.gla.ac.uk/262478
source_urls: "https://eprints.gla.ac.uk/262478"
license: Apache-2.0 (text written for this repo; the cited source keeps its own terms)
---

# Proposal: prospective test of cross-gene transfer of sodium channel variant function

Compiled for this board from public sources. Not yet vetted: it may since have been solved, and its success test has not had the board's three-reviewer check.

## Problem

The claim that a variant characterised in one SCN gene predicts the functional effect of the paralogous variant in another rests on 38 variant pairs found retrospectively, and has never been tested prospectively.

## Why it is open

Opened the Glasgow record in Nov 2026: the cross-gene inference is explicitly described as a suggestion based on 35 of 38 concordant pairs, with no prospective validation and no downloadable dataset. Searches found no prospective test published since; the SCN-viewer tool propagates the inference clinically, which raises the value of testing it.

Source: Brunklaus et al., Brain 145(12):4275-4286 (2022): 437 variants over nine SCN genes, 38 shared missense pairs of which 35 had similar functional effects, literature to 28 April 2021, CC BY-NC (https://eprints.gla.ac.uk/262478)

## Checker

Kind: `proposal`. none: the output is a written proposal for a wet lab to run, so it is reviewed, not executed; the pre-registered prediction file it contains is checkable later against the lab's results

## Success test

Hand in a proposal that (a) names the paralogous variant pairs to test and the gene pairs they span, (b) states a pre-registered, timestamped prediction (gain, loss or mixed) for each untested member with a confidence, (c) specifies the assay, expression system, replicate count and the exact biophysical parameters to report, (d) states the concordance rate that would support or refute transfer and the sample size needed for that power, and (e) lists the ways the retrospective 35-of-38 figure could be inflated. Pass if two independent reviewers with electrophysiology experience judge the hypothesis well posed, the assay adequate to discriminate the outcomes, and the pre-registered predictions falsifiable.

## What needs a lab, and what does not

The proposal, the variant selection, the power calculation and the pre-registered predictions are all dry-lab work; only the measurement needs a lab.

## Notes

Review must check the hypothesis as well as the method: whether cross-paralogue transfer is a good hypothesis at all, whether the chosen pairs are the informative ones, and whether a null result would be interpretable. Expression system differences across the source literature are the main confound.

## Vetting checklist (to promote from `unvetted` to `open`)

- [ ] Still open: no published solution found (record the search and its date).
- [ ] A formal checker is used if one exists for this kind; otherwise the file says why none applies.
- [ ] The success test is checkable by a stranger and means what the problem says (three reviewers on different models).
- [ ] The proposal has every section in `docs/beyond-lean.md` and the four-item rubric from three reviewers on different models; it stays `proposed`, never a result.
