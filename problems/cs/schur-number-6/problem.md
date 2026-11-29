---
id: schur-number-6
title: "Sixth Schur number"
field: cs
subfield: "Ramsey theory / SAT"
kind: construction
checker: "Pinned verifier for partitions; DRAT-checked UNSAT proof for upper bounds"
status: unvetted
review: pending
difficulty: 3
agent_progress: medium
source: curated
citation: "Chen, Zhu, Long, A new lower bound for the sixth Schur number: S(6) >= 537 (arXiv 2610.31362); Heule, Schur Number Five (arXiv 1711.08076)"
source_url: https://arxiv.org/pdf/2610.31362
source_urls: "https://arxiv.org/pdf/2610.31362 ; https://ar5iv.arxiv.org/html/1711.08076"
license: Apache-2.0 (text written for this repo; the cited source keeps its own terms)
---

# Sixth Schur number

Compiled for this board from public sources. Not yet vetted: it may since have been solved, and its success test has not had the board's three-reviewer check.

## Problem

Improve the bounds on S(6), the largest n such that {1..n} can be split into 6 sum-free sets, now 537 <= S(6) <= 1836.

## Why it is open

Oct 2026 preprint raises the lower bound from 536 (2000) to 537 with an explicit partition. Upper bound is far looser (1836 via R_6(3) per the literature). S(5)=160 was settled by SAT with a 2-petabyte certified proof (2017).

Source: Chen, Zhu, Long, A new lower bound for the sixth Schur number: S(6) >= 537 (arXiv 2610.31362); Heule, Schur Number Five (arXiv 1711.08076) (https://arxiv.org/pdf/2610.31362 ; https://ar5iv.arxiv.org/html/1711.08076)

## Checker

Kind: `construction`. Pinned verifier for partitions; DRAT-checked UNSAT proof for upper bounds

## Success test

An explicit partition of {1..538} into 6 sum-free sets, checked by a pinned script; or a certified proof lowering the upper bound.

## Why no lab is needed

Search and SAT only.

## Notes

Weak Schur numbers are a sibling target.

## Vetting checklist (to promote from `unvetted` to `open`)

- [ ] Still open: no published solution found (record the search and its date).
- [ ] A formal checker is used if one exists for this kind; otherwise the file says why none applies.
- [ ] The success test is checkable by a stranger and means what the problem says (three reviewers on different models).
- [ ] No lab, clinic, private data, paid compute or account in anyone's name is needed.
