---
id: mms-negative-example
title: "A worse maximin-share counterexample"
field: game-theory
subfield: "algorithmic-game-theory/fair-division"
kind: construction
checker: "pinned exact-rational verifier: computes each agent's MMS by exhaustive partition (or a verified ILP with an exact rational re-check) and checks that every allocation leaves some agent below the claimed fraction"
status: unvetted
review: pending
difficulty: 3
agent_progress: medium
source: curated
citation: "Feige, Sapir, Tauber, 'A tight negative example for MMS fair allocations', arXiv 2104.04977 (2021); Heidari et al., 'Improved Maximin Share Guarantee for Additive Valuations', arXiv 2510.10423 (Oct 2025)"
source_url: https://arxiv.org/abs/2104.04977
source_urls: "https://arxiv.org/abs/2104.04977"
license: Apache-2.0 (text written for this repo; the cited source keeps its own terms)
---

# A worse maximin-share counterexample

Compiled for this board from public sources. Not yet vetted: it may since have been solved, and its success test has not had the board's three-reviewer check.

## Problem

Find an additive-goods instance in which no allocation gives every agent at least 39/40 of its maximin share, or for four agents an instance beating the 1 - 1/4^4 bound.

## Why it is open

Feige, Sapir, Tauber (2021) give a 3-agent, 9-good instance capped at 39/40 and prove it is the worst with 9 goods and none exist with goods minus agents below 6; for n >= 4 their examples give 1 - 1/n^4. The positive side moved to 10/13 (Heidari et al., Oct 2025, improving Akrami-Garg 3/4 + 3/3836). Searched for 2025 counterexamples below 39/40: none found.

Source: Feige, Sapir, Tauber, 'A tight negative example for MMS fair allocations', arXiv 2104.04977 (2021); Heidari et al., 'Improved Maximin Share Guarantee for Additive Valuations', arXiv 2510.10423 (Oct 2025) (https://arxiv.org/abs/2104.04977)

## Checker

Kind: `construction`. pinned exact-rational verifier: computes each agent's MMS by exhaustive partition (or a verified ILP with an exact rational re-check) and checks that every allocation leaves some agent below the claimed fraction

## Success test

Hand in an instance with rational values and a claimed ratio r; passes if a pinned program computes every agent's MMS exactly and confirms that the best allocation's minimum MMS ratio equals r and r < 39/40 (or, for n = 4, r < 255/256).

## Why no lab is needed

Search over small instances with ILP/SAT; verification is exact and finite.

## Notes

UNSURE whether a 4-agent example below 39/40 is already known; check the literature first. Chores version (gap 1/43 for three agents) is a parallel target.

## Vetting checklist (to promote from `unvetted` to `open`)

- [ ] Still open: no published solution found (record the search and its date).
- [ ] A formal checker is used if one exists for this kind; otherwise the file says why none applies.
- [ ] The success test is checkable by a stranger and means what the problem says (three reviewers on different models).
- [ ] No lab, clinic, private data, paid compute or account in anyone's name is needed.
