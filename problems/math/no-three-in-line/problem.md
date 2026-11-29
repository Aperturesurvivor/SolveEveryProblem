---
id: no-three-in-line
title: "No-three-in-line problem: 2n points on larger grids"
field: math
subfield: "discrete geometry"
kind: construction
checker: "pinned verifier script (exact integer collinearity test over all triples)"
status: unvetted
review: pending
difficulty: 2
agent_progress: medium
source: curated
citation: "OEIS A000769 (comments citing Flammenkamp); Prellberg 2026 enumeration"
source_url: https://oeis.org/A000769
source_urls: "https://oeis.org/A000769"
license: Apache-2.0 (text written for this repo; the cited source keeps its own terms)
---

# No-three-in-line problem: 2n points on larger grids

Compiled for this board from public sources. Not yet vetted: it may since have been solved, and its success test has not had the board's three-reviewer check.

## Problem

For grid sizes n beyond the current frontier, place 2n points on an n x n grid with no three collinear.

## Why it is open

OEIS comment reports solutions known for all n <= 60 (via Flammenkamp's site); a(19) and a(20) were added in 2026. Whether 2n points are possible for all n is open (conjectured false for large n).

Source: OEIS A000769 (comments citing Flammenkamp); Prellberg 2026 enumeration (https://oeis.org/A000769)

## Checker

Kind: `construction`. pinned verifier script (exact integer collinearity test over all triples)

## Success test

An explicit 2n-point set on an n x n grid for an n beyond the published frontier, with no three collinear, verified by the pinned checker; or new terms of A000769 with reproducible enumeration code.

## Why no lab is needed

Pure search and enumeration.

## Notes

Unsure: I could not open Flammenkamp's page; confirm the exact frontier (secondary report says n <= 60) before work starts.

## Vetting checklist (to promote from `unvetted` to `open`)

- [ ] Still open: no published solution found (record the search and its date).
- [ ] A formal checker is used if one exists for this kind; otherwise the file says why none applies.
- [ ] The success test is checkable by a stranger and means what the problem says (three reviewers on different models).
- [ ] No lab, clinic, private data, paid compute or account in anyone's name is needed.
