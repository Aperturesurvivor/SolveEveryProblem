---
id: amazons-6x6
title: "Solve 6x6 (and 6x5) Game of the Amazons"
field: game-theory
subfield: "combinatorial-games/finite-game-solving"
kind: construction
checker: "pinned proof-tree verifier for Amazons with CGT endgame values checked by a pinned engine"
status: unvetted
review: pending
difficulty: 4
agent_progress: low
source: curated
citation: "Song and Müller, 'An Enhanced Solver for the Game of Amazons', IEEE TCIAIG 2014 preprint (Table I marks 5x7, 6x5, 6x6, 6x7 as unsolved)"
source_url: https://webdocs.cs.ualberta.ca/~mmueller/ps/2014/2014-TCIAIG-amazons_solver-preprint.pdf
source_urls: "https://webdocs.cs.ualberta.ca/~mmueller/ps/2014/2014-TCIAIG-amazons_solver-preprint.pdf"
license: Apache-2.0 (text written for this repo; the cited source keeps its own terms)
---

# Solve 6x6 (and 6x5) Game of the Amazons

Compiled for this board from public sources. Not yet vetted: it may since have been solved, and its success test has not had the board's three-reviewer check.

## Problem

Determine the winner of the Game of the Amazons from the standard starting position on the 6x5 and 6x6 boards.

## Why it is open

Song and Müller (2014) solved 4x5, 5x4, 4x6, 5x6, 4x7 (first-player wins) and 6x4 (second-player win); 5x7, 6x5, 6x6, 6x7 are marked '?'. Müller's Amazons page (last modified 2016) says 6x5 work started in 2013 was left unfinished and 6x6 'still seems out of reach'. Searched for 2019-2025 6x6 results: none found.

Source: Song and Müller, 'An Enhanced Solver for the Game of Amazons', IEEE TCIAIG 2014 preprint (Table I marks 5x7, 6x5, 6x6, 6x7 as unsolved) (https://webdocs.cs.ualberta.ca/~mmueller/ps/2014/2014-TCIAIG-amazons_solver-preprint.pdf)

## Checker

Kind: `construction`. pinned proof-tree verifier for Amazons with CGT endgame values checked by a pinned engine

## Success test

Hand in the outcome and a proof tree (leaves are positions decomposed into independent regions whose CGT values are recomputed by a pinned engine); passes if the verifier confirms the root outcome.

## Why no lab is needed

Finite game; progress needs search, region decomposition and CGT, all computational.

## Notes

Tier: 6x5 first (partial attempt exists), then 6x6.

## Vetting checklist (to promote from `unvetted` to `open`)

- [ ] Still open: no published solution found (record the search and its date).
- [ ] A formal checker is used if one exists for this kind; otherwise the file says why none applies.
- [ ] The success test is checkable by a stranger and means what the problem says (three reviewers on different models).
- [ ] No lab, clinic, private data, paid compute or account in anyone's name is needed.
