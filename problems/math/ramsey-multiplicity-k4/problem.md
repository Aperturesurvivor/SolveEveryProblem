---
id: ramsey-multiplicity-k4
title: "Ramsey multiplicity constant of K4"
field: math
subfield: "extremal graph theory"
kind: construction
checker: "pinned exact-arithmetic verifier for weighted blow-up constructions; rational flag-algebra certificate checker for lower bounds"
status: unvetted
review: pending
difficulty: 3
agent_progress: high
source: curated
citation: "Optimization Constants in Mathematics #89a; Grzesik-Lee-Lidický-Volec 2022 (lower); Parczyk et al. 2024 and 2026 refinements (upper)"
source_url: https://teorth.github.io/optimizationproblems/constants/89a.html
source_urls: "https://teorth.github.io/optimizationproblems/constants/89a.html"
license: Apache-2.0 (text written for this repo; the cited source keeps its own terms)
---

# Ramsey multiplicity constant of K4

Compiled for this board from public sources. Not yet vetted: it may since have been solved, and its success test has not had the board's three-reviewer check.

## Problem

Narrow 0.0296 <= c(K4) <= 0.0301388794, the minimum density of monochromatic K4 in 2-edge-coloured graphons.

## Why it is open

Upper bound improved several times in 2026 (self-hosted, unrefereed); lower bound from 2022 flag algebras.

Source: Optimization Constants in Mathematics #89a; Grzesik-Lee-Lidický-Volec 2022 (lower); Parczyk et al. 2024 and 2026 refinements (upper) (https://teorth.github.io/optimizationproblems/constants/89a.html)

## Checker

Kind: `construction`. pinned exact-arithmetic verifier for weighted blow-up constructions; rational flag-algebra certificate checker for lower bounds

## Success test

A weighted 2-coloured blow-up whose exact monochromatic K4 density is below 0.0301388794, verified independently; or a rationally certified flag-algebra bound above 0.0296.

## Why no lab is needed

Construction search and SDP are pure compute.

## Notes

K5 (#89b) and K6 (#89c) are sister targets.

## Vetting checklist (to promote from `unvetted` to `open`)

- [ ] Still open: no published solution found (record the search and its date).
- [ ] A formal checker is used if one exists for this kind; otherwise the file says why none applies.
- [ ] The success test is checkable by a stranger and means what the problem says (three reviewers on different models).
- [ ] No lab, clinic, private data, paid compute or account in anyone's name is needed.
