---
id: gomoku-smallest-winning-board
title: "Smallest square board where five-in-a-row is a first-player win"
field: game-theory
subfield: "combinatorial-games/finite-game-solving"
kind: construction
checker: "pinned proof-tree verifier (threat-space search certificate replayed by an independent rules engine), or for a draw a pinned checker of a pairing/blocking strategy"
status: unvetted
review: pending
difficulty: 3
agent_progress: medium
source: curated
citation: "Wikipedia, 'm,n,k-game' (compiles known results: (m,n,5) draw for m,n <= 8; (15,15,5) win by Allis)"
source_url: https://en.wikipedia.org/wiki/M,n,k-game
source_urls: "https://en.wikipedia.org/wiki/M,n,k-game"
license: Apache-2.0 (text written for this repo; the cited source keeps its own terms)
---

# Smallest square board where five-in-a-row is a first-player win

Compiled for this board from public sources. Not yet vetted: it may since have been solved, and its success test has not had the board's three-reviewer check.

## Problem

Determine for which n between 9 and 14 the (n,n,5) game (freestyle five-in-a-row on an n x n board) is a first-player win rather than a draw.

## Why it is open

The m,n,k-game article (read Nov 2026) records (m,n,5) as a draw for m,n <= 8 and (15,15,5) as a first-player win (Allis, 1994), with nothing stated for 9 <= n <= 14. I did not find a primary source settling any of 9x9 to 14x14; this needs a further literature check before work starts.

Source: Wikipedia, 'm,n,k-game' (compiles known results: (m,n,5) draw for m,n <= 8; (15,15,5) win by Allis) (https://en.wikipedia.org/wiki/M,n,k-game)

## Checker

Kind: `construction`. pinned proof-tree verifier (threat-space search certificate replayed by an independent rules engine), or for a draw a pinned checker of a pairing/blocking strategy

## Success test

Hand in, for some n in 9..14, either a first-player winning strategy tree or a drawing strategy for the second player, with a pinned verifier; passes if the verifier accepts it for the stated board and rules.

## Why no lab is needed

Finite perfect-information game; threat-space and proof-number search are compute-only.

## Notes

UNSURE about open status: amateur or Asian-language results for 9x9-14x14 may exist. Draw proofs for larger boards may come from pairing strategies; win proofs from search.

## Vetting checklist (to promote from `unvetted` to `open`)

- [ ] Still open: no published solution found (record the search and its date).
- [ ] A formal checker is used if one exists for this kind; otherwise the file says why none applies.
- [ ] The success test is checkable by a stranger and means what the problem says (three reviewers on different models).
- [ ] No lab, clinic, private data, paid compute or account in anyone's name is needed.
