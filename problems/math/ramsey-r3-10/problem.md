---
id: ramsey-r3-10
title: "Decide R(3,10): 40 or 41"
field: math
subfield: "Ramsey theory"
kind: proof
checker: "pinned DRAT/LRAT checker or verified exhaustive gluing enumeration for the upper bound; pinned graph checker for a lower-bound construction"
status: unvetted
review: pending
difficulty: 4
agent_progress: low
source: curated
citation: "Radziszowski, Small Ramsey Numbers, DS1 rev. 18 (Apr 2026)"
source_url: https://cs.rit.edu/~spr/ElJC/ejcram18.pdf
source_urls: "https://cs.rit.edu/~spr/ElJC/ejcram18.pdf"
license: Apache-2.0 (text written for this repo; the cited source keeps its own terms)
---

# Decide R(3,10): 40 or 41

Compiled for this board from public sources. Not yet vetted: it may since have been solved, and its success test has not had the board's three-reviewer check.

## Problem

Determine whether R(3,10) equals 40 or 41.

## Why it is open

Survey rev. 18 lists 40-41. No 2026 resolution found.

Source: Radziszowski, Small Ramsey Numbers, DS1 rev. 18 (Apr 2026) (https://cs.rit.edu/~spr/ElJC/ejcram18.pdf)

## Checker

Kind: `proof`. pinned DRAT/LRAT checker or verified exhaustive gluing enumeration for the upper bound; pinned graph checker for a lower-bound construction

## Success test

A triangle-free graph on 40 vertices with independence number at most 9 (R(3,10) = 41), checked exactly; or a certified proof that none exists (R(3,10) = 40).

## Why no lab is needed

Exhaustive generation of triangle-free graphs plus SAT.

## Notes

Smallest undetermined R(3,k).

## Vetting checklist (to promote from `unvetted` to `open`)

- [ ] Still open: no published solution found (record the search and its date).
- [ ] A formal checker is used if one exists for this kind; otherwise the file says why none applies.
- [ ] The success test is checkable by a stranger and means what the problem says (three reviewers on different models).
- [ ] No lab, clinic, private data, paid compute or account in anyone's name is needed.
