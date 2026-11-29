---
id: square-packing-11
title: "Pack 11 unit squares in a smaller square"
field: math
subfield: "packing"
kind: construction
checker: "pinned exact verifier (algebraic coordinates; non-overlap and containment tests); Lean 4 + Mathlib against formal-conjectures @9097e2f9 (local clone) Wikipedia/SquarePacking.lean"
status: unvetted
review: pending
difficulty: 3
agent_progress: low
source: curated
citation: "Squares in squares table (Friedman, now maintained by D. Ellsworth); formal-conjectures least_eleven_square_packing_in_square"
source_url: https://kingbird.myphotos.cc/packing/squares_in_squares.html
source_urls: "https://kingbird.myphotos.cc/packing/squares_in_squares.html"
license: Apache-2.0 (text written for this repo; the cited source keeps its own terms)
---

# Pack 11 unit squares in a smaller square

Compiled for this board from public sources. Not yet vetted: it may since have been solved, and its success test has not had the board's three-reviewer check.

## Problem

Pack 11 unit squares in a square of side less than 3.87708359 (Trump 1979), or prove that side optimal.

## Why it is open

Table shows n=11 not proven optimal and unimproved since 1979, while many other n saw 2025-2026 records; FC marks it open.

Source: Squares in squares table (Friedman, now maintained by D. Ellsworth); formal-conjectures least_eleven_square_packing_in_square (https://kingbird.myphotos.cc/packing/squares_in_squares.html)

## Checker

Kind: `construction`. pinned exact verifier (algebraic coordinates; non-overlap and containment tests); Lean 4 + Mathlib against formal-conjectures @9097e2f9 (local clone) Wikipedia/SquarePacking.lean

## Success test

Exact coordinates and angles for 11 unit squares inside a square of side < 3.87708359, verified by an exact non-overlap checker.

## Why no lab is needed

Geometric optimization is pure compute.

## Notes

Many other n in the same table were improved in 2025-2026 and are easier targets (n=17, 18, 19 also open).

## Vetting checklist (to promote from `unvetted` to `open`)

- [ ] Still open: no published solution found (record the search and its date).
- [ ] A formal checker is used if one exists for this kind; otherwise the file says why none applies.
- [ ] The success test is checkable by a stranger and means what the problem says (three reviewers on different models).
- [ ] No lab, clinic, private data, paid compute or account in anyone's name is needed.
