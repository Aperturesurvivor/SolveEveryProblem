---
id: circuit-size-symmetric-small
title: "Exact circuit size of small symmetric functions"
field: cs
subfield: "circuit complexity"
kind: proof
checker: "Pinned circuit simulator for upper bounds; DRAT-certified UNSAT proof that no smaller circuit exists for lower bounds"
status: unvetted
review: pending
difficulty: 3
agent_progress: medium
source: curated
citation: "Kulikov, Pechenev, Slezkin, SAT-based Circuit Local Improvement (arXiv 2102.12579)"
source_url: https://arxiv.org/pdf/2102.12579
source_urls: "https://arxiv.org/pdf/2102.12579"
license: Apache-2.0 (text written for this repo; the cited source keeps its own terms)
---

# Exact circuit size of small symmetric functions

Compiled for this board from public sources. Not yet vetted: it may since have been solved, and its success test has not had the board's three-reviewer check.

## Problem

Determine the exact B2 circuit size of SUM_6 (best known 16) and of MOD3 on 6 inputs with r != 0, and improve upper bounds for SUM_n with n up to 15.

## Why it is open

Paper (rev. 2022) gives exact SUM_n sizes only for n<=5 and upper bounds 16, 19, 25, 27, 32, 53 for n=6..10, 15; MOD3 at n=6, r != 0 is called still unknown. My searches found no later exact value.

Source: Kulikov, Pechenev, Slezkin, SAT-based Circuit Local Improvement (arXiv 2102.12579) (https://arxiv.org/pdf/2102.12579)

## Checker

Kind: `proof`. Pinned circuit simulator for upper bounds; DRAT-certified UNSAT proof that no smaller circuit exists for lower bounds

## Success test

Either a smaller circuit (gate list) that a pinned simulator checks on all inputs, or a DRAT-certified proof that no circuit of size s-1 computes the function.

## Why no lab is needed

SAT-based synthesis only.

## Notes

Size(SUM_15) <= 52 would improve the asymptotic SUM bound.

## Vetting checklist (to promote from `unvetted` to `open`)

- [ ] Still open: no published solution found (record the search and its date).
- [ ] A formal checker is used if one exists for this kind; otherwise the file says why none applies.
- [ ] The success test is checkable by a stranger and means what the problem says (three reviewers on different models).
- [ ] No lab, clinic, private data, paid compute or account in anyone's name is needed.
