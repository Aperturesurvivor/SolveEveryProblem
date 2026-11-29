---
id: magic-square-of-squares
title: "3x3 magic square of squares (LaBar)"
field: math
subfield: "Diophantine equations"
kind: construction
checker: "pinned verifier script; Lean 4 + Mathlib against formal-conjectures @9097e2f9 (local clone) Wikipedia/MagicSquares.lean theorem exists_magic_square_squares"
status: unvetted
review: pending
difficulty: 4
agent_progress: low
source: curated
citation: "Wikipedia: Magic square of squares; LaBar 1984; Guy, Unsolved Problems in Number Theory D15"
source_url: https://en.wikipedia.org/wiki/Magic_square_of_squares
source_urls: "https://en.wikipedia.org/wiki/Magic_square_of_squares"
license: Apache-2.0 (text written for this repo; the cited source keeps its own terms)
---

# 3x3 magic square of squares (LaBar)

Compiled for this board from public sources. Not yet vetted: it may since have been solved, and its success test has not had the board's three-reviewer check.

## Problem

Is there a 3x3 magic square whose nine entries are distinct perfect squares?

## Why it is open

Wikipedia lists it open with unclaimed prizes; a 2026 arXiv paper (2609.09351) seen in search results also calls it open. No resolution found.

Source: Wikipedia: Magic square of squares; LaBar 1984; Guy, Unsolved Problems in Number Theory D15 (https://en.wikipedia.org/wiki/Magic_square_of_squares)

## Checker

Kind: `construction`. pinned verifier script; Lean 4 + Mathlib against formal-conjectures @9097e2f9 (local clone) Wikipedia/MagicSquares.lean theorem exists_magic_square_squares

## Success test

Nine distinct squares in a 3x3 array with all rows, columns and both diagonals summing equally, verified by exact arithmetic; or a Lean proof of nonexistence.

## Why no lab is needed

Search via elliptic-curve parametrizations is pure compute.

## Notes

Believed not to exist by several experts; a nonexistence proof is the more likely and harder outcome.

## Vetting checklist (to promote from `unvetted` to `open`)

- [ ] Still open: no published solution found (record the search and its date).
- [ ] A formal checker is used if one exists for this kind; otherwise the file says why none applies.
- [ ] The success test is checkable by a stranger and means what the problem says (three reviewers on different models).
- [ ] No lab, clinic, private data, paid compute or account in anyone's name is needed.
