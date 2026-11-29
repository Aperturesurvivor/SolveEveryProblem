---
id: snake-in-the-box-dim9
title: "Snake-in-the-box in dimension 9"
field: math
subfield: "combinatorics (hypercube codes)"
kind: construction
checker: "pinned verifier script (induced-path check in Q_9); Lean 4 + Mathlib decide against formal-conjectures @9097e2f9 (local clone) Wikipedia/SnakeInTheBox.lean"
status: unvetted
review: pending
difficulty: 3
agent_progress: medium
source: curated
citation: "Wikipedia: Snake-in-the-box (records table); formal-conjectures snake_dim_nine"
source_url: https://en.wikipedia.org/wiki/Snake-in-the-box
source_urls: "https://en.wikipedia.org/wiki/Snake-in-the-box"
license: Apache-2.0 (text written for this repo; the cited source keeps its own terms)
---

# Snake-in-the-box in dimension 9

Compiled for this board from public sources. Not yet vetted: it may since have been solved, and its success test has not had the board's three-reviewer check.

## Problem

Find a longer induced path (snake) in the 9-dimensional hypercube than the best known length 191, or prove optimality.

## Why it is open

Wikipedia lists 191 as best known for dim 9 (maxima known only up to dim 8); FC marks dim 9 open.

Source: Wikipedia: Snake-in-the-box (records table); formal-conjectures snake_dim_nine (https://en.wikipedia.org/wiki/Snake-in-the-box)

## Checker

Kind: `construction`. pinned verifier script (induced-path check in Q_9); Lean 4 + Mathlib decide against formal-conjectures @9097e2f9 (local clone) Wikipedia/SnakeInTheBox.lean

## Success test

An explicit vertex sequence in Q_9 forming an induced path of length 192 or more, verified by the pinned checker.

## Why no lab is needed

Heuristic search (NRPA, beam search) is pure compute.

## Notes

Dims 10-13 records (379, 746, 1476, 2932) are sister targets.

## Vetting checklist (to promote from `unvetted` to `open`)

- [ ] Still open: no published solution found (record the search and its date).
- [ ] A formal checker is used if one exists for this kind; otherwise the file says why none applies.
- [ ] The success test is checkable by a stranger and means what the problem says (three reviewers on different models).
- [ ] No lab, clinic, private data, paid compute or account in anyone's name is needed.
