---
id: hadwiger-nelson
title: "Chromatic number of the plane (Hadwiger-Nelson)"
field: math
subfield: "discrete geometry"
kind: construction
checker: "pinned SAT/UNSAT checker (DRAT) for non-5-colourability of an explicit unit-distance graph with exact coordinates; Lean 4 + Mathlib against formal-conjectures @9097e2f9 (local clone) ErdosProblems/508.lean"
status: unvetted
review: pending
difficulty: 5
agent_progress: low
source: curated
citation: "Wikipedia: Hadwiger-Nelson problem; Optimization Constants #27a; de Grey 2018"
source_url: https://en.wikipedia.org/wiki/Hadwiger%E2%80%93Nelson_problem
source_urls: "https://en.wikipedia.org/wiki/Hadwiger%E2%80%93Nelson_problem ; https://teorth.github.io/optimizationproblems"
license: Apache-2.0 (text written for this repo; the cited source keeps its own terms)
---

# Chromatic number of the plane (Hadwiger-Nelson)

Compiled for this board from public sources. Not yet vetted: it may since have been solved, and its success test has not had the board's three-reviewer check.

## Problem

Is the chromatic number of the plane 5, 6 or 7; in particular, is there a 6-chromatic finite unit-distance graph?

## Why it is open

Both sources give 5 <= chi <= 7 with no 2024-2026 change; erdosproblems #508 still open in the status DB.

Source: Wikipedia: Hadwiger-Nelson problem; Optimization Constants #27a; de Grey 2018 (https://en.wikipedia.org/wiki/Hadwiger%E2%80%93Nelson_problem ; https://teorth.github.io/optimizationproblems)

## Checker

Kind: `construction`. pinned SAT/UNSAT checker (DRAT) for non-5-colourability of an explicit unit-distance graph with exact coordinates; Lean 4 + Mathlib against formal-conjectures @9097e2f9 (local clone) ErdosProblems/508.lean

## Success test

A finite unit-distance graph with exact algebraic coordinates plus a DRAT proof that it is not 5-colourable.

## Why no lab is needed

Graph construction and SAT are pure compute (de Grey's bound came this way).

## Notes

Famous (1950). Partial tier: a 5-chromatic unit-distance graph with fewer than 509 vertices, DRAT-certified.

## Vetting checklist (to promote from `unvetted` to `open`)

- [ ] Still open: no published solution found (record the search and its date).
- [ ] A formal checker is used if one exists for this kind; otherwise the file says why none applies.
- [ ] The success test is checkable by a stranger and means what the problem says (three reviewers on different models).
- [ ] No lab, clinic, private data, paid compute or account in anyone's name is needed.
