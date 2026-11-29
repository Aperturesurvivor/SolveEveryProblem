---
id: subset-takeaway-seven
title: "Gale's subset take-away on seven elements"
field: game-theory
subfield: "combinatorial-games/impartial-games"
kind: construction
checker: "pinned retrograde verifier over antichains of subsets of a 7-set up to symmetry, with a stored win/loss table hashed and re-checked"
status: unvetted
review: pending
difficulty: 2
agent_progress: high
source: curated
citation: "Christensen and Tilford, 'David Gale's subset take-away game', arXiv math/0207185 (2002; Amer. Math. Monthly 1997); Nowakowski 2015 problem D2"
source_url: https://arxiv.org/abs/math/0207185
source_urls: "https://arxiv.org/abs/math/0207185"
license: Apache-2.0 (text written for this repo; the cited source keeps its own terms)
---

# Gale's subset take-away on seven elements

Compiled for this board from public sources. Not yet vetted: it may since have been solved, and its success test has not had the board's three-reviewer check.

## Problem

Verify or refute that Gale's subset take-away game on a 7-element set is a second-player win.

## Why it is open

Christensen and Tilford (2002 arXiv version) prove the conjecture for 6-element sets by binary-star reduction plus computer search; Nowakowski's 2015 list (D2) still states the general conjecture open. Searched 'subset take-away seven elements': found no n = 7 result.

Source: Christensen and Tilford, 'David Gale's subset take-away game', arXiv math/0207185 (2002; Amer. Math. Monthly 1997); Nowakowski 2015 problem D2 (https://arxiv.org/abs/math/0207185)

## Checker

Kind: `construction`. pinned retrograde verifier over antichains of subsets of a 7-set up to symmetry, with a stored win/loss table hashed and re-checked

## Success test

Hand in the outcome for n = 7 and a pinned program plus its output table (or a strategy for the second player); passes if a stranger's run reproduces the root outcome and each table entry is consistent with its children.

## Why no lab is needed

Positions are antichains in the Boolean lattice of a 7-set (Dedekind number about 2.4e12, about 5e8 up to symmetry): feasible exhaustive search.

## Notes

Might already have been done unpublished; check OEIS and recent arXiv first. Also test the complement-reply conjecture at n = 7.

## Vetting checklist (to promote from `unvetted` to `open`)

- [ ] Still open: no published solution found (record the search and its date).
- [ ] A formal checker is used if one exists for this kind; otherwise the file says why none applies.
- [ ] The success test is checkable by a stranger and means what the problem says (three reviewers on different models).
- [ ] No lab, clinic, private data, paid compute or account in anyone's name is needed.
