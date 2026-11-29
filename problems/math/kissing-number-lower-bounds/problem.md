---
id: kissing-number-lower-bounds
title: "Improve kissing-number lower bounds in dimensions 9-31"
field: math
subfield: "discrete geometry"
kind: construction
checker: "pinned verifier script (exact rational or algebraic coordinates; checks unit norms and pairwise inner products <= 1/2)"
status: unvetted
review: pending
difficulty: 3
agent_progress: high
source: curated
citation: "Wikipedia: Kissing number (table); Cohn-Li 2024 (dims 17-21); Ho 2026 (dim 19)"
source_url: https://en.wikipedia.org/wiki/Kissing_number
source_urls: "https://en.wikipedia.org/wiki/Kissing_number"
license: Apache-2.0 (text written for this repo; the cited source keeps its own terms)
---

# Improve kissing-number lower bounds in dimensions 9-31

Compiled for this board from public sources. Not yet vetted: it may since have been solved, and its success test has not had the board's three-reviewer check.

## Problem

Construct sphere arrangements beating the best known kissing configurations in any dimension 9 to 31 (e.g. dim 11 >= 604, dim 12 >= 841).

## Why it is open

Wikipedia table lists lower/upper gaps in every dimension 9-31 except 24 and cites 2024-2026 improvements (Cohn-Li 2024; Ho 2026; RL search 2025).

Source: Wikipedia: Kissing number (table); Cohn-Li 2024 (dims 17-21); Ho 2026 (dim 19) (https://en.wikipedia.org/wiki/Kissing_number)

## Checker

Kind: `construction`. pinned verifier script (exact rational or algebraic coordinates; checks unit norms and pairwise inner products <= 1/2)

## Success test

An explicit list of N unit vectors in R^d with pairwise inner product <= 1/2, N above the table's lower bound, checked exactly.

## Why no lab is needed

Lattice/code-based constructions and optimization search are pure compute.

## Notes

Exact coordinates required; floating-point near-misses do not count.

## Vetting checklist (to promote from `unvetted` to `open`)

- [ ] Still open: no published solution found (record the search and its date).
- [ ] A formal checker is used if one exists for this kind; otherwise the file says why none applies.
- [ ] The success test is checkable by a stranger and means what the problem says (three reviewers on different models).
- [ ] No lab, clinic, private data, paid compute or account in anyone's name is needed.
