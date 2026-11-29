---
id: mm-rank-3x3-char0
title: "Rank of 3x3 matrix multiplication over the rationals or complex numbers"
field: cs
subfield: "algebraic complexity / matrix multiplication"
kind: construction
checker: "Pinned verifier: exact arithmetic check that a rank-r decomposition reproduces the tensor; lower bounds would need a Lean 4 + Mathlib proof"
status: unvetted
review: pending
difficulty: 5
agent_progress: low
source: curated
citation: "T. S. Tomar, The Rank of 3x3 Matrix Multiplication over F2 is 23 (arXiv 2610.11823)"
source_url: https://arxiv.org/pdf/2610.11823
source_urls: "https://arxiv.org/pdf/2610.11823"
license: Apache-2.0 (text written for this repo; the cited source keeps its own terms)
---

# Rank of 3x3 matrix multiplication over the rationals or complex numbers

Compiled for this board from public sources. Not yet vetted: it may since have been solved, and its success test has not had the board's three-reviewer check.

## Problem

Determine the tensor rank of 3x3 matrix multiplication over Q or C, known only to lie between 19 and 23.

## Why it is open

Oct 2026 paper proves rank 23 over F2 only (Lean 4 checked) and states the rank over characteristic-zero fields remains open between 19 (Blaser) and 23 (Laderman 1976). Rank over F3 and border rank over F2 also open.

Source: T. S. Tomar, The Rank of 3x3 Matrix Multiplication over F2 is 23 (arXiv 2610.11823) (https://arxiv.org/pdf/2610.11823)

## Checker

Kind: `construction`. Pinned verifier: exact arithmetic check that a rank-r decomposition reproduces the tensor; lower bounds would need a Lean 4 + Mathlib proof

## Success test

A rank-22 (or less) decomposition with exact rational or algebraic coefficients that a pinned script verifies, or a Lean 4 proof that rank >= 20 over Q.

## Why no lab is needed

Pure algebra and search.

## Notes

Easier tiers: rank over F3; border rank over F2.

## Vetting checklist (to promote from `unvetted` to `open`)

- [ ] Still open: no published solution found (record the search and its date).
- [ ] A formal checker is used if one exists for this kind; otherwise the file says why none applies.
- [ ] The success test is checkable by a stranger and means what the problem says (three reviewers on different models).
- [ ] No lab, clinic, private data, paid compute or account in anyone's name is needed.
