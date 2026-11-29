---
id: costas-arrays-32-33
title: "Costas arrays of order 32 and 33"
field: cs
subfield: "combinatorial design / sequences"
kind: construction
checker: "Pinned verifier script (permutation with all displacement vectors distinct)"
status: unvetted
review: pending
difficulty: 4
agent_progress: low
source: "K. Drakakis, Open problems in Costas arrays (arXiv 1102.5727)"
source_url: https://arxiv.org/pdf/1102.5727
license: Apache-2.0 (text written for this repo; the cited source keeps its own terms)
---

# Costas arrays of order 32 and 33

Compiled for this board from public sources. Not yet vetted: it may since have been solved, and its success test has not had the board's three-reviewer check.

## Problem

Find a Costas array of order 32 or 33, or prove none exists; these are the smallest orders with no known example.

## Why it is open

Survey (first posted Feb 2011, copy dated Nov 2024) names 32 and 33 as the smallest orders with no known Costas array; enumeration is complete through order 29 (Drakakis et al. 2011). I found no 2025-2026 report of one.

Source: K. Drakakis, Open problems in Costas arrays (arXiv 1102.5727) (https://arxiv.org/pdf/1102.5727)

## Checker

Kind: `construction`. Pinned verifier script (permutation with all displacement vectors distinct)

## Success test

A permutation of order 32 or 33 whose displacement vectors are all distinct, checked by a pinned script.

## Why no lab is needed

Search only.

## Notes

Exhaustive non-existence proof is far beyond current compute; the construction side is the realistic target.

## Vetting checklist (to promote from `unvetted` to `open`)

- [ ] Still open: no published solution found (record the search and its date).
- [ ] A formal checker is used if one exists for this kind; otherwise the file says why none applies.
- [ ] The success test is checkable by a stranger and means what the problem says (three reviewers on different models).
- [ ] No lab, clinic, private data, paid compute or account in anyone's name is needed.
