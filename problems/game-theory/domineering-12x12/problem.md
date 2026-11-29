---
id: domineering-12x12
title: "Solve 12x12 Domineering"
field: game-theory
subfield: "combinatorial-games/finite-game-solving"
kind: construction
checker: "pinned search verifier: an independent solver or proof-tree replayer for Domineering with combinatorial-game-theory endgame values re-derived by a pinned CGT engine (e.g. CGSuite at a pinned version)"
status: unvetted
review: pending
difficulty: 4
agent_progress: low
source: curated
citation: "Uiterwijk, '11 x 11 Domineering is Solved: The first player wins', arXiv 1602.05404 (Feb 2016); Maastricht DKE Domineering results table"
source_url: https://arxiv.org/abs/1602.05404v1
source_urls: "https://arxiv.org/abs/1602.05404v1"
license: Apache-2.0 (text written for this repo; the cited source keeps its own terms)
---

# Solve 12x12 Domineering

Compiled for this board from public sources. Not yet vetted: it may since have been solved, and its success test has not had the board's three-reviewer check.

## Problem

Determine whether the first player (Vertical or Horizontal moving first) wins 12x12 Domineering.

## Why it is open

Uiterwijk (Feb 2016) solved 11x11 (first player wins) after about 2.6e11 nodes and half a year on one desktop, plus several rectangles up to 12x15 and 17x6; the Maastricht results table (read Nov 2026) has no entry for 12x12. Searched 'Domineering 12x12 solved': nothing newer found.

Source: Uiterwijk, '11 x 11 Domineering is Solved: The first player wins', arXiv 1602.05404 (Feb 2016); Maastricht DKE Domineering results table (https://arxiv.org/abs/1602.05404v1)

## Checker

Kind: `construction`. pinned search verifier: an independent solver or proof-tree replayer for Domineering with combinatorial-game-theory endgame values re-derived by a pinned CGT engine (e.g. CGSuite at a pinned version)

## Success test

Hand in the outcome for 12x12 (both starting conventions) plus a proof tree whose leaves are positions with CGT values checked by a pinned engine; passes if the verifier confirms the root outcome.

## Why no lab is needed

Pure game-tree search with CGT decomposition; 11x11 took half a CPU-year in 2016, so 12x12 is plausible with parallel compute.

## Notes

Tier: other blank rectangular cells in the DKE table (e.g. 9x12, 12x9) count as checkable partial progress.

## Vetting checklist (to promote from `unvetted` to `open`)

- [ ] Still open: no published solution found (record the search and its date).
- [ ] A formal checker is used if one exists for this kind; otherwise the file says why none applies.
- [ ] The success test is checkable by a stranger and means what the problem says (three reviewers on different models).
- [ ] No lab, clinic, private data, paid compute or account in anyone's name is needed.
