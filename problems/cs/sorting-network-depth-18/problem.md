---
id: sorting-network-depth-18
title: "Optimal depth of sorting networks on 18 channels"
field: cs
subfield: "algorithms / sorting networks"
kind: construction
checker: "Pinned 0-1 principle verifier for a network; DRAT-checked UNSAT proof for non-existence"
status: unvetted
review: pending
difficulty: 4
agent_progress: medium
source: curated
citation: "C. Wang, Depth-13 Sorting Networks for 28 Channels (arXiv 2511.04107), Table 1"
source_url: https://arxiv.org/html/2511.04107v2
source_urls: "https://arxiv.org/html/2511.04107v2"
license: Apache-2.0 (text written for this repo; the cited source keeps its own terms)
---

# Optimal depth of sorting networks on 18 channels

Compiled for this board from public sources. Not yet vetted: it may since have been solved, and its success test has not had the board's three-reviewer check.

## Problem

Decide whether an 18-input sorting network of depth 10 exists (the best known has depth 11 and the lower bound is 10).

## Why it is open

Table 1 (Nov 2025): depths are proven optimal only for n <= 17; n=18 has lower bound 10 and upper bound 11; n=27-28 improved to 13 in that paper. Dobbelaere's table agrees.

Source: C. Wang, Depth-13 Sorting Networks for 28 Channels (arXiv 2511.04107), Table 1 (https://arxiv.org/html/2511.04107v2)

## Checker

Kind: `construction`. Pinned 0-1 principle verifier for a network; DRAT-checked UNSAT proof for non-existence

## Success test

Either a depth-10 network on 18 channels that sorts all 2^18 binary inputs, or a DRAT/LRAT-certified proof that none exists; for larger n, any network beating the Table 1 depth upper bound.

## Why no lab is needed

SAT-based search; precedent: depths 11-17 were all settled by SAT.

## Notes

Also open: depth upper bounds for n=19..32 (11-14 vs lower bound 10).

## Vetting checklist (to promote from `unvetted` to `open`)

- [ ] Still open: no published solution found (record the search and its date).
- [ ] A formal checker is used if one exists for this kind; otherwise the file says why none applies.
- [ ] The success test is checkable by a stranger and means what the problem says (three reviewers on different models).
- [ ] No lab, clinic, private data, paid compute or account in anyone's name is needed.
