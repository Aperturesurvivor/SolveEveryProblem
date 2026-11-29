---
id: erdos-1082-distinct-distances-general-position
title: "Erdős #1082(i): distinct distances with no three collinear"
field: math
subfield: "discrete geometry"
kind: construction
checker: "pinned exact-arithmetic verifier (algebraic coordinates, collinearity and distance-count checks); Lean 4 + Mathlib against formal-conjectures @9097e2f9 (local clone) ErdosProblems/1082.lean theorem erdos_1082.parts.i"
status: unvetted
review: pending
difficulty: 4
agent_progress: low
source: curated
citation: "Erdős Problems #1082; Szemerédi (n/3 version); part (ii) refuted (Harborth 8-point set, 42-point set in comments)"
source_url: https://www.erdosproblems.com/1082
source_urls: "https://www.erdosproblems.com/1082"
license: Apache-2.0 (text written for this repo; the cited source keeps its own terms)
---

# Erdős #1082(i): distinct distances with no three collinear

Compiled for this board from public sources. Not yet vetted: it may since have been solved, and its success test has not had the board's three-reviewer check.

## Problem

Does every set of n points in the plane with no three on a line determine at least floor(n/2) distinct distances?

## Why it is open

Part (i) listed open on page last edited 11 Apr 2026; part (ii) has counterexamples. No 2026 resolution of part (i) found.

Source: Erdős Problems #1082; Szemerédi (n/3 version); part (ii) refuted (Harborth 8-point set, 42-point set in comments) (https://www.erdosproblems.com/1082)

## Checker

Kind: `construction`. pinned exact-arithmetic verifier (algebraic coordinates, collinearity and distance-count checks); Lean 4 + Mathlib against formal-conjectures @9097e2f9 (local clone) ErdosProblems/1082.lean theorem erdos_1082.parts.i

## Success test

An explicit point set with exact algebraic coordinates, no three collinear, with fewer than floor(n/2) distinct distances, verified by an exact checker; or a Lean proof.

## Why no lab is needed

Geometric search (lattice and regular-polygon families, evolutionary search) plus exact verification is pure compute.

## Notes

AI search already contributed to part (ii). Partial tier: exhaustive verification for small n via algebraic realizability.

## Vetting checklist (to promote from `unvetted` to `open`)

- [ ] Still open: no published solution found (record the search and its date).
- [ ] A formal checker is used if one exists for this kind; otherwise the file says why none applies.
- [ ] The success test is checkable by a stranger and means what the problem says (three reviewers on different models).
- [ ] No lab, clinic, private data, paid compute or account in anyone's name is needed.
