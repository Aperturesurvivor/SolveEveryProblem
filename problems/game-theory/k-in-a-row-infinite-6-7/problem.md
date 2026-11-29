---
id: k-in-a-row-infinite-6-7
title: "Six or seven in a row on the infinite board"
field: game-theory
subfield: "combinatorial-games/positional-games"
kind: proof
checker: "Lean 4 + Mathlib for the argument, with any finite strategy (e.g. a periodic tiling/pairing for Breaker) checked by a pinned program or by decide in Lean"
status: unvetted
review: pending
difficulty: 5
agent_progress: low
source: curated
citation: "Wikipedia, 'm,n,k-game' ('It is not known if the second player can force a draw when k is 6 or 7 on an infinite board'); Győrffy, London, Makay, Acta Cybernetica 23(2), 2017 on pairing strategies"
source_url: https://en.wikipedia.org/wiki/M,n,k-game
source_urls: "https://en.wikipedia.org/wiki/M,n,k-game"
license: Apache-2.0 (text written for this repo; the cited source keeps its own terms)
---

# Six or seven in a row on the infinite board

Compiled for this board from public sources. Not yet vetted: it may since have been solved, and its success test has not had the board's three-reviewer check.

## Problem

Decide whether the second player can force a draw in k-in-a-row on the infinite square grid for k = 6 and k = 7.

## Why it is open

The m,n,k-game article (read Nov 2026) states k = 6, 7 open and k >= 8 a draw; pairing strategies are known for k >= 9 (Hales-Jewett) and tiling-based for k = 8. Searched 'k-in-a-row infinite board open k=6 k=7': found only generalized-pairing partial tools, no resolution.

Source: Wikipedia, 'm,n,k-game' ('It is not known if the second player can force a draw when k is 6 or 7 on an infinite board'); Győrffy, London, Makay, Acta Cybernetica 23(2), 2017 on pairing strategies (https://en.wikipedia.org/wiki/M,n,k-game)

## Checker

Kind: `proof`. Lean 4 + Mathlib for the argument, with any finite strategy (e.g. a periodic tiling/pairing for Breaker) checked by a pinned program or by decide in Lean

## Success test

Hand in a drawing strategy for Breaker for k = 7 (or 6), given as a periodic tile with local responses, plus a Lean proof (or a pinned exhaustive checker over the tile) that it blocks every line of k cells; passes if Lean (or the checker) accepts.

## Why no lab is needed

A periodic Breaker strategy is a finite object that can be searched for by SAT/ILP; correctness reduces to a finite check over the tile.

## Notes

Maker-Breaker k=7 is the most plausible target. A Maker win would need a different, unbounded certificate.

## Vetting checklist (to promote from `unvetted` to `open`)

- [ ] Still open: no published solution found (record the search and its date).
- [ ] A formal checker is used if one exists for this kind; otherwise the file says why none applies.
- [ ] The success test is checkable by a stranger and means what the problem says (three reviewers on different models).
- [ ] No lab, clinic, private data, paid compute or account in anyone's name is needed.
