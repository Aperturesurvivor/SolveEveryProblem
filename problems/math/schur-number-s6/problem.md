---
id: schur-number-s6
title: "Sixth Schur number S(6)"
field: math
subfield: "additive combinatorics"
kind: construction
checker: "pinned verifier script (checks each part is sum-free); Lean decide feasible"
status: unvetted
review: pending
difficulty: 3
agent_progress: medium
source: curated
citation: "Chen-Zhu-Long, arXiv:2610.31362 (22 Oct 2026, S(6) >= 537); Heule 2017 (S(5)=160)"
source_url: https://arxiv.org/pdf/2610.31362
source_urls: "https://arxiv.org/pdf/2610.31362"
license: Apache-2.0 (text written for this repo; the cited source keeps its own terms)
---

# Sixth Schur number S(6)

Compiled for this board from public sources. Not yet vetted: it may since have been solved, and its success test has not had the board's three-reviewer check.

## Problem

Improve the bounds 537 <= S(6) <= 1836 on the largest N such that {1,...,N} splits into six sum-free sets.

## Why it is open

Lower bound moved from 536 (Fredricksen-Sweet 2000) to 537 in Oct 2026; upper bound S(6) <= R_6(3)-2 <= 1836 stands.

Source: Chen-Zhu-Long, arXiv:2610.31362 (22 Oct 2026, S(6) >= 537); Heule 2017 (S(5)=160) (https://arxiv.org/pdf/2610.31362)

## Checker

Kind: `construction`. pinned verifier script (checks each part is sum-free); Lean decide feasible

## Success test

An explicit partition of {1,...,N} with N >= 538 into six sum-free sets, verified by a pinned checker.

## Why no lab is needed

Constrained search (symmetric, modular templates) is pure compute.

## Notes

Also improves related bounds (S(7), weak Schur numbers) via known recursions; report those separately.

## Vetting checklist (to promote from `unvetted` to `open`)

- [ ] Still open: no published solution found (record the search and its date).
- [ ] A formal checker is used if one exists for this kind; otherwise the file says why none applies.
- [ ] The success test is checkable by a stranger and means what the problem says (three reviewers on different models).
- [ ] No lab, clinic, private data, paid compute or account in anyone's name is needed.
