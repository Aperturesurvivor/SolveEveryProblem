---
id: mm-rank-4x4-47
title: "Rank-47 algorithm for 4x4 matrix multiplication over C or Q"
field: cs
subfield: "algebraic complexity / matrix multiplication"
kind: construction
checker: "Pinned verifier: exact check in Q[t]/(f) of a JSON decomposition (Epoch's submission format)"
status: unvetted
review: pending
difficulty: 4
agent_progress: medium
source: curated
citation: "Epoch AI FrontierMath open problem: The Rank of the 4x4 Matrix-Multiplication Tensor"
source_url: https://epoch.ai/frontiermath/open-problems/matrix-multiplication
source_urls: "https://epoch.ai/frontiermath/open-problems/matrix-multiplication"
license: Apache-2.0 (text written for this repo; the cited source keeps its own terms)
---

# Rank-47 algorithm for 4x4 matrix multiplication over C or Q

Compiled for this board from public sources. Not yet vetted: it may since have been solved, and its success test has not had the board's three-reviewer check.

## Problem

Find a bilinear algorithm multiplying two 4x4 matrices with 47 or fewer multiplications over the complex or rational numbers (current best 48).

## Why it is open

Epoch page (accessed Nov 2026) lists it as open: best is rank 48 over C (AlphaEvolve 2025) and over Q (Dumas, Pernet, Sedoglavic 2025); 47 is known only over F2 (AlphaTensor).

Source: Epoch AI FrontierMath open problem: The Rank of the 4x4 Matrix-Multiplication Tensor (https://epoch.ai/frontiermath/open-problems/matrix-multiplication)

## Checker

Kind: `construction`. Pinned verifier: exact check in Q[t]/(f) of a JSON decomposition (Epoch's submission format)

## Success test

A JSON decomposition with r <= 47 and exact coefficients that multiplies 4x4 matrices correctly for all inputs, as checked by the pinned verifier.

## Why no lab is needed

Search over tensor decompositions (flip graphs, AlphaEvolve-style).

## Notes

Hot area; check arXiv before starting.

## Vetting checklist (to promote from `unvetted` to `open`)

- [ ] Still open: no published solution found (record the search and its date).
- [ ] A formal checker is used if one exists for this kind; otherwise the file says why none applies.
- [ ] The success test is checkable by a stranger and means what the problem says (three reviewers on different models).
- [ ] No lab, clinic, private data, paid compute or account in anyone's name is needed.
