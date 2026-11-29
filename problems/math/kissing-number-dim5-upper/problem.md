---
id: kissing-number-dim5-upper
title: "Kissing number in dimension 5: lower the upper bound 44"
field: math
subfield: "discrete geometry"
kind: proof
checker: "rigorous SDP certificate verified in exact or interval arithmetic by a pinned checker"
status: unvetted
review: pending
difficulty: 4
agent_progress: low
source: curated
citation: "Optimization Constants in Mathematics #29 (Mittelmann-Vallentin 2010 SDP bound 44)"
source_url: https://teorth.github.io/optimizationproblems/constants/29a.html
source_urls: "https://teorth.github.io/optimizationproblems/constants/29a.html"
license: Apache-2.0 (text written for this repo; the cited source keeps its own terms)
---

# Kissing number in dimension 5: lower the upper bound 44

Compiled for this board from public sources. Not yet vetted: it may since have been solved, and its success test has not had the board's three-reviewer check.

## Problem

Prove that the kissing number in dimension 5 is at most 43 (it is known to lie between 40 and 44).

## Why it is open

Page gives 40 <= tau_5 <= 44 with no recent progress entries; Cohn-Rajagopal 2024 study 5-d configurations but prove no new bound.

Source: Optimization Constants in Mathematics #29 (Mittelmann-Vallentin 2010 SDP bound 44) (https://teorth.github.io/optimizationproblems/constants/29a.html)

## Checker

Kind: `proof`. rigorous SDP certificate verified in exact or interval arithmetic by a pinned checker

## Success test

A semidefinite (or higher-order) bound below 44 with a rational/interval-verified dual certificate a stranger can recheck.

## Why no lab is needed

SDP hierarchies and certificate rounding are pure compute.

## Notes

Conjectured value 40.

## Vetting checklist (to promote from `unvetted` to `open`)

- [ ] Still open: no published solution found (record the search and its date).
- [ ] A formal checker is used if one exists for this kind; otherwise the file says why none applies.
- [ ] The success test is checkable by a stranger and means what the problem says (three reviewers on different models).
- [ ] No lab, clinic, private data, paid compute or account in anyone's name is needed.
