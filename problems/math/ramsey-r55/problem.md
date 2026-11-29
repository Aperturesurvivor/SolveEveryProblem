---
id: ramsey-r55
title: "Exact value of R(5,5)"
field: math
subfield: "Ramsey theory"
kind: proof
checker: "pinned SAT/UNSAT proof checker (DRAT/LRAT) for upper bounds, with the gluing argument checked; Lean 4 + Mathlib against formal-conjectures @9097e2f9 (local clone) Wikipedia/RamseyNumbers.lean theorem ramsey_number_five_five"
status: unvetted
review: pending
difficulty: 5
agent_progress: low
source: curated
citation: "Radziszowski, Small Ramsey Numbers, DS1 rev. 18 (Apr 2026); Angeltveit-McKay 2024 (upper 46)"
source_url: https://cs.rit.edu/~spr/ElJC/ejcram18.pdf
source_urls: "https://cs.rit.edu/~spr/ElJC/ejcram18.pdf"
license: Apache-2.0 (text written for this repo; the cited source keeps its own terms)
---

# Exact value of R(5,5)

Compiled for this board from public sources. Not yet vetted: it may since have been solved, and its success test has not had the board's three-reviewer check.

## Problem

Determine the classical Ramsey number R(5,5), currently known to satisfy 43 <= R(5,5) <= 46.

## Why it is open

Rev. 18 of the dynamic survey (24 Apr 2026) gives 43-46; upper bound 46 from Angeltveit-McKay; FC marks R(5,5) open. No later change found.

Source: Radziszowski, Small Ramsey Numbers, DS1 rev. 18 (Apr 2026); Angeltveit-McKay 2024 (upper 46) (https://cs.rit.edu/~spr/ElJC/ejcram18.pdf)

## Checker

Kind: `proof`. pinned SAT/UNSAT proof checker (DRAT/LRAT) for upper bounds, with the gluing argument checked; Lean 4 + Mathlib against formal-conjectures @9097e2f9 (local clone) Wikipedia/RamseyNumbers.lean theorem ramsey_number_five_five

## Success test

R(5,5) <= 45 (or exact value) with a published encoding and verified UNSAT certificates; or a 2-colouring of K_43 with no monochromatic K_5, checked by a pinned script.

## Why no lab is needed

Pure combinatorial computation.

## Notes

Famous. Strong evidence R(5,5) = 43 (McKay-Radziszowski).

## Vetting checklist (to promote from `unvetted` to `open`)

- [ ] Still open: no published solution found (record the search and its date).
- [ ] A formal checker is used if one exists for this kind; otherwise the file says why none applies.
- [ ] The success test is checkable by a stranger and means what the problem says (three reviewers on different models).
- [ ] No lab, clinic, private data, paid compute or account in anyone's name is needed.
