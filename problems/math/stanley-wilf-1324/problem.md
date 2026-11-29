---
id: stanley-wilf-1324
title: "Stanley-Wilf limit of 1324"
field: math
subfield: "permutation patterns"
kind: proof
checker: "refereed proof with pinned verifier for any computational component"
status: unvetted
review: pending
difficulty: 4
agent_progress: low
source: curated
citation: "Optimization Constants in Mathematics #30; Bevan-Brignall-Elvey Price-Pantone 2017/2019"
source_url: https://teorth.github.io/optimizationproblems/constants/30a.html
source_urls: "https://teorth.github.io/optimizationproblems/constants/30a.html"
license: Apache-2.0 (text written for this repo; the cited source keeps its own terms)
---

# Stanley-Wilf limit of 1324

Compiled for this board from public sources. Not yet vetted: it may since have been solved, and its success test has not had the board's three-reviewer check.

## Problem

Narrow 10.27 <= L(1324) <= 13.5 for the growth rate of 1324-avoiding permutations.

## Why it is open

Best rigorous interval 10.27-13.5 since 2017-2019; numerical estimate about 11.60; no 2026 entry.

Source: Optimization Constants in Mathematics #30; Bevan-Brignall-Elvey Price-Pantone 2017/2019 (https://teorth.github.io/optimizationproblems/constants/30a.html)

## Checker

Kind: `proof`. refereed proof with pinned verifier for any computational component

## Success test

A rigorous new bound with every computational step reproducible from published code and data.

## Why no lab is needed

Structural decompositions plus computation.

## Notes

Exact enumeration of more terms of A061552 is a benchmark result, not a bound.

## Vetting checklist (to promote from `unvetted` to `open`)

- [ ] Still open: no published solution found (record the search and its date).
- [ ] A formal checker is used if one exists for this kind; otherwise the file says why none applies.
- [ ] The success test is checkable by a stranger and means what the problem says (three reviewers on different models).
- [ ] No lab, clinic, private data, paid compute or account in anyone's name is needed.
