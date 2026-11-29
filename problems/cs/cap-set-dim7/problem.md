---
id: cap-set-dim7
title: "Largest cap set in dimension 7"
field: cs
subfield: "additive combinatorics / cap sets"
kind: construction
checker: "Pinned verifier script (checks no three distinct points sum to 0 mod 3); upper bounds need a DRAT-certified SAT proof or Lean 4"
status: unvetted
review: pending
difficulty: 4
agent_progress: medium
source: curated
citation: "H. R. Thackeray, The Cap Set Problem: Up to Dimension 7 (arXiv 2206.09804); Romera-Paredes et al., FunSearch, Nature 625 (2024)"
source_url: https://arxiv.org/pdf/2206.09804
source_urls: "https://arxiv.org/pdf/2206.09804 ; https://www.nature.com/articles/s41586-023-06924-6.pdf"
license: Apache-2.0 (text written for this repo; the cited source keeps its own terms)
---

# Largest cap set in dimension 7

Compiled for this board from public sources. Not yet vetted: it may since have been solved, and its success test has not had the board's three-reviewer check.

## Problem

Determine the largest cap set (no three points on a line) in F_3^7, known to be between 236 and 288.

## Why it is open

Thackeray (2022) shows no 289-cap exists in dimension 7. FunSearch (Nature, Dec 2023) matched but did not beat 236. My searches found no 2025-2026 improvement.

Source: H. R. Thackeray, The Cap Set Problem: Up to Dimension 7 (arXiv 2206.09804); Romera-Paredes et al., FunSearch, Nature 625 (2024) (https://arxiv.org/pdf/2206.09804 ; https://www.nature.com/articles/s41586-023-06924-6.pdf)

## Checker

Kind: `construction`. Pinned verifier script (checks no three distinct points sum to 0 mod 3); upper bounds need a DRAT-certified SAT proof or Lean 4

## Success test

A set of 237+ vectors in F_3^7 with no three collinear, checked by the pinned script, or a certified proof lowering the 288 upper bound.

## Why no lab is needed

Search and SAT only.

## Notes

(none)

## Vetting checklist (to promote from `unvetted` to `open`)

- [ ] Still open: no published solution found (record the search and its date).
- [ ] A formal checker is used if one exists for this kind; otherwise the file says why none applies.
- [ ] The success test is checkable by a stranger and means what the problem says (three reviewers on different models).
- [ ] No lab, clinic, private data, paid compute or account in anyone's name is needed.
