---
id: ramsey-small-lower-bounds
title: "Improve lower bounds for small classical Ramsey numbers R(s,t)"
field: math
subfield: "Ramsey theory"
kind: construction
checker: "pinned verifier script (exact clique and independent-set search on the published adjacency matrix); optional Lean decide for small n"
status: unvetted
review: pending
difficulty: 2
agent_progress: high
source: curated
citation: "Radziszowski DS1 rev. 18; Nagda-Raghavan-Thakurta, arXiv:2603.09172 v5 (Apr 2026, nine new bounds via AlphaEvolve)"
source_url: https://cs.rit.edu/~spr/ElJC/ejcram18.pdf
source_urls: "https://cs.rit.edu/~spr/ElJC/ejcram18.pdf ; https://arxiv.org/abs/2603.09172"
license: Apache-2.0 (text written for this repo; the cited source keeps its own terms)
---

# Improve lower bounds for small classical Ramsey numbers R(s,t)

Compiled for this board from public sources. Not yet vetted: it may since have been solved, and its success test has not had the board's three-reviewer check.

## Problem

Find new 2-colourings of K_n with no red K_s and no blue K_t that beat the lower bounds listed for any R(s,t) in Radziszowski's Table I.

## Why it is open

Bounds are being improved in 2026 by AI-driven search (R(3,13) >= 61, R(3,18) >= 100, and R(4,16..20), Apr 2026). Most table entries are still gaps.

Source: Radziszowski DS1 rev. 18; Nagda-Raghavan-Thakurta, arXiv:2603.09172 v5 (Apr 2026, nine new bounds via AlphaEvolve) (https://cs.rit.edu/~spr/ElJC/ejcram18.pdf ; https://arxiv.org/abs/2603.09172)

## Checker

Kind: `construction`. pinned verifier script (exact clique and independent-set search on the published adjacency matrix); optional Lean decide for small n

## Success test

An adjacency matrix on N vertices with no K_s and no independent t-set, where N >= current lower bound, so R(s,t) >= N+1; a stranger runs the pinned checker on the matrix.

## Why no lab is needed

Search over circulant, Cayley and evolved graphs is pure compute.

## Notes

Report which survey revision the beaten bound comes from. Multicolour and hypergraph entries in the survey work the same way.

## Vetting checklist (to promote from `unvetted` to `open`)

- [ ] Still open: no published solution found (record the search and its date).
- [ ] A formal checker is used if one exists for this kind; otherwise the file says why none applies.
- [ ] The success test is checkable by a stranger and means what the problem says (three reviewers on different models).
- [ ] No lab, clinic, private data, paid compute or account in anyone's name is needed.
