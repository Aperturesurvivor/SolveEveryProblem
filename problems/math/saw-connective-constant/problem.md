---
id: saw-connective-constant
title: "Square-lattice self-avoiding walk connective constant bounds"
field: math
subfield: "probability / enumerative combinatorics"
kind: proof
checker: "pinned exact big-integer transfer-matrix verifier"
status: unvetted
review: pending
difficulty: 3
agent_progress: medium
source: curated
citation: "Optimization Constants in Mathematics #38; Jensen 2004; Pönitz-Tittmann 2000"
source_url: https://teorth.github.io/optimizationproblems/constants/38a.html
source_urls: "https://teorth.github.io/optimizationproblems/constants/38a.html"
license: Apache-2.0 (text written for this repo; the cited source keeps its own terms)
---

# Square-lattice self-avoiding walk connective constant bounds

Compiled for this board from public sources. Not yet vetted: it may since have been solved, and its success test has not had the board's three-reviewer check.

## Problem

Narrow the rigorous bounds 2.6273856 <= mu <= 2.679193 on the connective constant of the square lattice.

## Why it is open

Lower bound 2.6273856 (2026, self-reported); upper bound unchanged since 2000; numerical value about 2.638.

Source: Optimization Constants in Mathematics #38; Jensen 2004; Pönitz-Tittmann 2000 (https://teorth.github.io/optimizationproblems/constants/38a.html)

## Checker

Kind: `proof`. pinned exact big-integer transfer-matrix verifier

## Success test

A rigorous bound tighter than the interval, from an enumeration whose counts and final inequality are reproduced by an independent checker.

## Why no lab is needed

Exact enumeration and transfer matrices are pure compute.

## Notes

The upper bound, untouched since 2000, is the better target.

## Vetting checklist (to promote from `unvetted` to `open`)

- [ ] Still open: no published solution found (record the search and its date).
- [ ] A formal checker is used if one exists for this kind; otherwise the file says why none applies.
- [ ] The success test is checkable by a stranger and means what the problem says (three reviewers on different models).
- [ ] No lab, clinic, private data, paid compute or account in anyone's name is needed.
