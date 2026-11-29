---
id: hex-10x10-remaining-openings
title: "Solve the remaining 10x10 Hex openings"
field: game-theory
subfield: "combinatorial-games/finite-game-solving"
kind: construction
checker: "pinned proof-tree verifier: an independent program that replays a first-player strategy tree (or second-player refutation tree) and checks every leaf is a completed connection or a virtual connection re-proved by brute force on its carrier"
status: unvetted
review: pending
difficulty: 4
agent_progress: medium
source: curated
citation: "Hayward group Hex page (University of Alberta), solving milestones; Hayward talk 'Solving 10x10 Hex'"
source_url: https://sites.ualberta.ca/~hayward/hex/
source_urls: "https://sites.ualberta.ca/~hayward/hex/"
license: Apache-2.0 (text written for this repo; the cited source keeps its own terms)
---

# Solve the remaining 10x10 Hex openings

Compiled for this board from public sources. Not yet vetted: it may since have been solved, and its success test has not had the board's three-reviewer check.

## Problem

Determine, for each first move on the 10x10 Hex board other than the already solved ones, whether it wins or loses for the first player.

## Why it is open

Hayward's page (read Nov 2026) lists 7x7 all openings (2003), 8x8 (2009), 9x9 all openings (Apr 2012) and for 10x10 only that the centre wins (Mar 2013); a Gao/Hayward overview says only 2 of the 10x10 openings are solved. Searched 'Hex 10x10 openings solved 2024/2025': no newer solve found; a 2025 arXiv paper on Hex templates (2507.08247) reports no new 10x10 openings.

Source: Hayward group Hex page (University of Alberta), solving milestones; Hayward talk 'Solving 10x10 Hex' (https://sites.ualberta.ca/~hayward/hex/)

## Checker

Kind: `construction`. pinned proof-tree verifier: an independent program that replays a first-player strategy tree (or second-player refutation tree) and checks every leaf is a completed connection or a virtual connection re-proved by brute force on its carrier

## Success test

Hand in, for at least one unsolved 10x10 opening, a strategy/proof tree in a documented format plus the pinned checker; it passes if the checker (built from a pinned commit, independent of the solver) accepts the tree and the result is stated as win or loss for that opening.

## Why no lab is needed

Hex is a finite perfect-information game; solving an opening is pure search (depth-first proof-number search with virtual-connection pruning) on commodity hardware.

## Notes

Tiers: one new opening solved; all openings in an edge band; full board. Open-source solvers (MoHex/Benzene) exist as baselines. The checker must not reuse the solver's pruning rules unverified.

## Vetting checklist (to promote from `unvetted` to `open`)

- [ ] Still open: no published solution found (record the search and its date).
- [ ] A formal checker is used if one exists for this kind; otherwise the file says why none applies.
- [ ] The success test is checkable by a stranger and means what the problem says (three reviewers on different models).
- [ ] No lab, clinic, private data, paid compute or account in anyone's name is needed.
