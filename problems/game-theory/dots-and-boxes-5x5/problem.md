---
id: dots-and-boxes-5x5
title: "Value of 5x5 Dots-and-Boxes"
field: game-theory
subfield: "combinatorial-games/finite-game-solving"
kind: construction
checker: "pinned search verifier: an independent alpha-beta/retrograde checker that re-verifies a stored solution DAG with exact margins at every node (transposition table keyed by canonical position)"
status: unvetted
review: pending
difficulty: 4
agent_progress: low
source: curated
citation: "Barker and Korf, 'Solving Dots-and-Boxes', AAAI 2012 (4x5 board is a tie, 'the largest game solved to date')"
source_url: https://mlanthology.org/aaai/2012/barker2012aaai-solving-a
source_urls: "https://mlanthology.org/aaai/2012/barker2012aaai-solving-a"
license: Apache-2.0 (text written for this repo; the cited source keeps its own terms)
---

# Value of 5x5 Dots-and-Boxes

Compiled for this board from public sources. Not yet vetted: it may since have been solved, and its success test has not had the board's three-reviewer check.

## Problem

Determine the exact game-theoretic value (final box margin under optimal play) of Dots-and-Boxes on a 5x5-box board, or of the intermediate 4x6 board.

## Why it is open

Barker and Korf (AAAI 2012) solved 4x5 boxes as a tie; Buzzard and Ciere (arXiv 1305.2156, 2014) only solve simple loony endgames that arise on 5x5. Searched 'dots-and-boxes 5x5 solved' and 2023-2026 arXiv: no full 5x5 or 4x6 solution found.

Source: Barker and Korf, 'Solving Dots-and-Boxes', AAAI 2012 (4x5 board is a tie, 'the largest game solved to date') (https://mlanthology.org/aaai/2012/barker2012aaai-solving-a)

## Checker

Kind: `construction`. pinned search verifier: an independent alpha-beta/retrograde checker that re-verifies a stored solution DAG with exact margins at every node (transposition table keyed by canonical position)

## Success test

Hand in the claimed value plus a solution DAG and pinned verifier; it passes if the verifier, run by a stranger, confirms the root value and that every internal node's value equals the max/min over all legal moves (with chain-capture rules applied exactly).

## Why no lab is needed

Finite perfect-information game; progress is search, symmetry reduction and endgame theory (chains and loops) on CPUs.

## Notes

Tiers: 4x6 boxes first, then 5x5. Prior work's solver ideas are published; storage of the certificate is the main engineering cost.

## Vetting checklist (to promote from `unvetted` to `open`)

- [ ] Still open: no published solution found (record the search and its date).
- [ ] A formal checker is used if one exists for this kind; otherwise the file says why none applies.
- [ ] The success test is checkable by a stranger and means what the problem says (three reviewers on different models).
- [ ] No lab, clinic, private data, paid compute or account in anyone's name is needed.
