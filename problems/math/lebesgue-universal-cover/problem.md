---
id: lebesgue-universal-cover
title: "Lebesgue's universal cover problem"
field: math
subfield: "convex geometry"
kind: proof
checker: "pinned interval-arithmetic verifier (Arb/MPFR) for branch-and-bound lower bounds; exact geometric checker for explicit covers"
status: unvetted
review: pending
difficulty: 3
agent_progress: medium
source: curated
citation: "Optimization Constants in Mathematics #13b; Brass-Sharifi 2005; Gibbs 2018; 2026 unrefereed lower bounds"
source_url: https://teorth.github.io/optimizationproblems/constants/13b.html
source_urls: "https://teorth.github.io/optimizationproblems/constants/13b.html"
license: Apache-2.0 (text written for this repo; the cited source keeps its own terms)
---

# Lebesgue's universal cover problem

Compiled for this board from public sources. Not yet vetted: it may since have been solved, and its success test has not had the board's three-reviewer check.

## Problem

Narrow 0.832 <= A <= 0.8440935944 for the minimum area of a convex set containing a congruent copy of every planar set of diameter 1.

## Why it is open

Published bounds 0.832-0.8440935944; 2026 computer-assisted lower bounds 0.8344* and 0.83645* are not yet independently confirmed.

Source: Optimization Constants in Mathematics #13b; Brass-Sharifi 2005; Gibbs 2018; 2026 unrefereed lower bounds (https://teorth.github.io/optimizationproblems/constants/13b.html)

## Checker

Kind: `proof`. pinned interval-arithmetic verifier (Arb/MPFR) for branch-and-bound lower bounds; exact geometric checker for explicit covers

## Success test

An explicit cover with area below 0.8440935944 verified exactly, or an interval-certified lower bound above the best confirmed value, replayed by an independent checker.

## Why no lab is needed

Computer-assisted geometry only.

## Notes

Independent replay of the 2026 starred lower bounds is a useful first tier. Moser's worm (#13a) is a sister problem.

## Vetting checklist (to promote from `unvetted` to `open`)

- [ ] Still open: no published solution found (record the search and its date).
- [ ] A formal checker is used if one exists for this kind; otherwise the file says why none applies.
- [ ] The success test is checkable by a stranger and means what the problem says (three reviewers on different models).
- [ ] No lab, clinic, private data, paid compute or account in anyone's name is needed.
