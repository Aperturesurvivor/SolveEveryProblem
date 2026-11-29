---
id: explicit-circuit-lower-bound
title: "Superlinear circuit lower bound for an explicit function"
field: cs
subfield: "circuit complexity"
kind: proof
checker: "Lean 4 + Mathlib"
status: unvetted
review: pending
difficulty: 5
agent_progress: low
source: curated
citation: "Short Point Lists for CNFs and Stronger Constant-Depth Circuit Hardness (arXiv 2610.27127), citing Mishra-Santhanam ECCC TR26-260"
source_url: https://arxiv.org/pdf/2610.27127
source_urls: "https://arxiv.org/pdf/2610.27127"
license: Apache-2.0 (text written for this repo; the cited source keeps its own terms)
---

# Superlinear circuit lower bound for an explicit function

Compiled for this board from public sources. Not yet vetted: it may since have been solved, and its success test has not had the board's three-reviewer check.

## Problem

Prove an explicit Boolean function in NP needs more than c*n gates in fan-in-two B2 circuits, improving the current 3.5n - o(n) bound.

## Why it is open

Oct 2026 paper cites a 2026 preprint by Mishra and Santhanam claiming 3.5n - o(n), up from Li-Yang 3.1n (STOC 2022). Any superlinear bound is a famous open problem.

Source: Short Point Lists for CNFs and Stronger Constant-Depth Circuit Hardness (arXiv 2610.27127), citing Mishra-Santhanam ECCC TR26-260 (https://arxiv.org/pdf/2610.27127)

## Checker

Kind: `proof`. Lean 4 + Mathlib

## Success test

A Lean 4 proof of a lower bound above 3.5n - o(n) for an explicit function family.

## Why no lab is needed

Pure mathematics.

## Notes

(none)

## Vetting checklist (to promote from `unvetted` to `open`)

- [ ] Still open: no published solution found (record the search and its date).
- [ ] A formal checker is used if one exists for this kind; otherwise the file says why none applies.
- [ ] The success test is checkable by a stranger and means what the problem says (three reviewers on different models).
- [ ] No lab, clinic, private data, paid compute or account in anyone's name is needed.
