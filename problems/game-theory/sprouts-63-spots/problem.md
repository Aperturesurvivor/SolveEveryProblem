---
id: sprouts-63-spots
title: "Outcome of 63-spot Sprouts"
field: game-theory
subfield: "combinatorial-games/impartial-games"
kind: construction
checker: "pinned certificate checker: the Lemoine-Viennot (GLOP) verification software or an independent re-implementation at a pinned commit, checking a database of Grundy values"
status: unvetted
review: pending
difficulty: 2
agent_progress: high
source: curated
citation: "Čížek, Balko, Schmid, 'Massively Parallel Proof-Number Search for Impartial Games and Beyond', arXiv 2511.10339 (Nov 2025, AAAI 2026)"
source_url: https://arxiv.org/pdf/2511.10339
source_urls: "https://arxiv.org/pdf/2511.10339"
license: Apache-2.0 (text written for this repo; the cited source keeps its own terms)
---

# Outcome of 63-spot Sprouts

Compiled for this board from public sources. Not yet vetted: it may since have been solved, and its success test has not had the board's three-reviewer check.

## Problem

Determine the normal-play winner of Sprouts starting from 63 spots, the smallest unsolved case.

## Why it is open

Čížek et al. (Nov 2025) solved all n <= 62 and 27 of the least complex cases with 63 <= n <= 104; Table 2 leaves 63, 66, 69, ... blank; all results agree with the Sprouts conjecture (first player wins iff n mod 6 is 3, 4 or 5), which remains open. Their Grundy-number databases act as certificates checked by Lemoine-Viennot verification software. Nowakowski 2015 problem C2 asks to extend the analysis.

Source: Čížek, Balko, Schmid, 'Massively Parallel Proof-Number Search for Impartial Games and Beyond', arXiv 2511.10339 (Nov 2025, AAAI 2026) (https://arxiv.org/pdf/2511.10339)

## Checker

Kind: `construction`. pinned certificate checker: the Lemoine-Viennot (GLOP) verification software or an independent re-implementation at a pinned commit, checking a database of Grundy values

## Success test

Hand in the outcome for n = 63 with its Grundy-number certificate database; passes if the pinned verifier (not the solver that produced it) accepts the database and derives the stated outcome.

## Why no lab is needed

Pure search over Sprouts positions; open-source SPOTS solver (github.com/cizektom/spots) is a baseline.

## Notes

Tiers: n = 63, then the other blanks up to 104. Any counterexample to the conjecture would be major news. A proof of the full conjecture is far harder (difficulty 5).

## Vetting checklist (to promote from `unvetted` to `open`)

- [ ] Still open: no published solution found (record the search and its date).
- [ ] A formal checker is used if one exists for this kind; otherwise the file says why none applies.
- [ ] The success test is checkable by a stranger and means what the problem says (three reviewers on different models).
- [ ] No lab, clinic, private data, paid compute or account in anyone's name is needed.
