---
id: erdos-107-happy-ending-7
title: "Happy ending problem, first open case: ES(7) = 33?"
field: math
subfield: "discrete geometry"
kind: proof
checker: "pinned SAT/UNSAT proof checker (DRAT via drat-trim or cake_lpr) on a published encoding of order types; a counterexample is a 32-or-more point set checked by exact integer orientation tests"
status: unvetted
review: pending
difficulty: 4
agent_progress: low
source: curated
citation: "Erdős Problems #107; Szekeres-Peters 2006 (ES(6)=17); Dumitru, arXiv:2512.24061 (Dec 2025, partial SAT)"
source_url: https://www.erdosproblems.com/107
source_urls: "https://www.erdosproblems.com/107 ; https://arxiv.org/abs/2512.24061v1"
license: Apache-2.0 (text written for this repo; the cited source keeps its own terms)
---

# Happy ending problem, first open case: ES(7) = 33?

Compiled for this board from public sources. Not yet vetted: it may since have been solved, and its success test has not had the board's three-reviewer check.

## Problem

Does every set of 33 points in the plane in general position contain the vertices of a convex heptagon (i.e. is ES(7) = 2^5+1)?

## Why it is open

Page (last edited 11 Apr 2026) lists the full conjecture open; Dec 2025 preprint calls ES(7) the first open case and only certifies anchored subfamilies. No 2026 resolution found.

Source: Erdős Problems #107; Szekeres-Peters 2006 (ES(6)=17); Dumitru, arXiv:2512.24061 (Dec 2025, partial SAT) (https://www.erdosproblems.com/107 ; https://arxiv.org/abs/2512.24061v1)

## Checker

Kind: `proof`. pinned SAT/UNSAT proof checker (DRAT via drat-trim or cake_lpr) on a published encoding of order types; a counterexample is a 32-or-more point set checked by exact integer orientation tests

## Success test

Either 33-point UNSAT: a published CNF encoding plus a DRAT proof that checks, with a reviewed reduction; or a set of 33 integer points in general position with no convex 7-gon, verified by an exact checker.

## Why no lab is needed

Order-type SAT encoding and cube-and-conquer are pure compute (ES(6) was settled this way).

## Notes

Erdős #107 general conjecture f(n)=2^(n-2)+1 is difficulty 5. Partial tier: certify more anchored subfamilies; find better symmetry breaking that cuts solve time measurably.

## Vetting checklist (to promote from `unvetted` to `open`)

- [ ] Still open: no published solution found (record the search and its date).
- [ ] A formal checker is used if one exists for this kind; otherwise the file says why none applies.
- [ ] The success test is checkable by a stranger and means what the problem says (three reviewers on different models).
- [ ] No lab, clinic, private data, paid compute or account in anyone's name is needed.
