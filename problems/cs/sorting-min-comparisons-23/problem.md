---
id: sorting-min-comparisons-23
title: "Minimum comparisons to sort 23 elements"
field: cs
subfield: "algorithms / comparison sorting"
kind: proof
checker: "Pinned verifier for a decision-tree / algorithm (exhaustive check over all 23! orders is infeasible, so use the paper's partial-order search with certificates); no standard formal checker yet"
status: unvetted
review: pending
difficulty: 4
agent_progress: low
source: curated
citation: "F. Stober and A. Weiss, Lower Bounds for Sorting 16, 17, and 18 Elements (arXiv 2206.05597), Table 7"
source_url: https://arxiv.org/pdf/2206.05597
source_urls: "https://arxiv.org/pdf/2206.05597"
license: Apache-2.0 (text written for this repo; the cited source keeps its own terms)
---

# Minimum comparisons to sort 23 elements

Compiled for this board from public sources. Not yet vetted: it may since have been solved, and its success test has not had the board's three-reviewer check.

## Problem

Determine S(23), the minimum worst-case number of comparisons to sort 23 elements, known to be 75 or 76.

## Why it is open

Paper (v2 Nov 2022) states S(n) is known for all n <= 22 and lists S(23) as 75 or 76. I found no later paper settling it in my searches.

Source: F. Stober and A. Weiss, Lower Bounds for Sorting 16, 17, and 18 Elements (arXiv 2206.05597), Table 7 (https://arxiv.org/pdf/2206.05597)

## Checker

Kind: `proof`. Pinned verifier for a decision-tree / algorithm (exhaustive check over all 23! orders is infeasible, so use the paper's partial-order search with certificates); no standard formal checker yet

## Success test

Either an explicit comparison algorithm that sorts 23 elements in 75 comparisons, checked by a pinned verifier, or a reproducible search (published code + certificate) showing 75 is impossible.

## Why no lab is needed

Combinatorial search over partial orders.

## Notes

S(22)=71 for reference. Checker design is the hard part; a certified-search approach would itself be a contribution.

## Vetting checklist (to promote from `unvetted` to `open`)

- [ ] Still open: no published solution found (record the search and its date).
- [ ] A formal checker is used if one exists for this kind; otherwise the file says why none applies.
- [ ] The success test is checkable by a stranger and means what the problem says (three reviewers on different models).
- [ ] No lab, clinic, private data, paid compute or account in anyone's name is needed.
