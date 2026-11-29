---
id: connect-four-sum-17
title: "Connect Four on boards with width+height = 17"
field: game-theory
subfield: "combinatorial-games/finite-game-solving"
kind: construction
checker: "pinned search verifier: an independent solver that re-checks a stored weak solution (strategy for the winning side, or drawing strategies for both sides) on the stated board"
status: unvetted
review: pending
difficulty: 3
agent_progress: medium
source: curated
citation: "Tromp, 'John's Connect Four Playground' (results grid by board size); Böck, 'Strongly Solving 7x6 ConnectFour on Consumer Grade Hardware', arXiv 2507.05267 (Jul 2025)"
source_url: https://tromp.github.io/c4/c4.html
source_urls: "https://tromp.github.io/c4/c4.html"
license: Apache-2.0 (text written for this repo; the cited source keeps its own terms)
---

# Connect Four on boards with width+height = 17

Compiled for this board from public sources. Not yet vetted: it may since have been solved, and its success test has not had the board's three-reviewer check.

## Problem

Determine the game-theoretic outcome of Connect Four on the 8x9, 9x8, 10x7 and 7x10 (width x height) boards.

## Why it is open

Tromp's grid (read Nov 2026) leaves cells blank for width 9-11 at heights 7-8 and for heights 9-11 at width 7 and above; Böck (Jul 2025) states Tromp weakly solved width+height<16 and Steininger extended solutions to width+height=16. No sum-17 result found when searching '9x8 OR 8x9 OR 10x7 Connect Four solved'.

Source: Tromp, 'John's Connect Four Playground' (results grid by board size); Böck, 'Strongly Solving 7x6 ConnectFour on Consumer Grade Hardware', arXiv 2507.05267 (Jul 2025) (https://tromp.github.io/c4/c4.html)

## Checker

Kind: `construction`. pinned search verifier: an independent solver that re-checks a stored weak solution (strategy for the winning side, or drawing strategies for both sides) on the stated board

## Success test

Hand in, for at least one sum-17 board, the outcome plus a strategy certificate (opening book to a depth where a pinned exhaustive solver finishes each leaf) and the pinned verifier; passes if the verifier confirms the outcome.

## Why no lab is needed

Connect Four is a finite perfect-information game; existing open-source bitboard solvers scale with compute.

## Notes

Board size naming follows Tromp (width x height). Verify Steininger's sum-16 cells independently as a warm-up.

## Vetting checklist (to promote from `unvetted` to `open`)

- [ ] Still open: no published solution found (record the search and its date).
- [ ] A formal checker is used if one exists for this kind; otherwise the file says why none applies.
- [ ] The success test is checkable by a stranger and means what the problem says (three reviewers on different models).
- [ ] No lab, clinic, private data, paid compute or account in anyone's name is needed.
