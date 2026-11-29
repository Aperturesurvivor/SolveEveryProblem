---
id: grundys-game-periodicity
title: "Is Grundy's game ultimately periodic?"
field: game-theory
subfield: "combinatorial-games/impartial-games"
kind: construction
checker: "pinned periodicity verifier (the periodicity theorem for Grundy's game has its own finite-check form, to be stated and proved in Lean if used)"
status: unvetted
review: pending
difficulty: 5
agent_progress: low
source: curated
citation: "Nowakowski, 'Unsolved problems in combinatorial games', Games of No Chance 4 (2015), problem A2; Flammenkamp octal games status page"
source_url: http://wwwhomes.uni-bielefeld.de/achim/octal.html
source_urls: "http://wwwhomes.uni-bielefeld.de/achim/octal.html"
license: Apache-2.0 (text written for this repo; the cited source keeps its own terms)
---

# Is Grundy's game ultimately periodic?

Compiled for this board from public sources. Not yet vetted: it may since have been solved, and its success test has not had the board's three-reviewer check.

## Problem

Decide whether the Sprague-Grundy sequence of Grundy's game (split a heap into two unequal heaps) is ultimately periodic.

## Why it is open

Problem A2 (2015) lists Grundy's game as unresolved; Flammenkamp's page (read Nov 2026) lists it as unsettled, computed to about 2^39 heaps with largest known value 297 (first at heap 21544358589).

Source: Nowakowski, 'Unsolved problems in combinatorial games', Games of No Chance 4 (2015), problem A2; Flammenkamp octal games status page (http://wwwhomes.uni-bielefeld.de/achim/octal.html)

## Checker

Kind: `construction`. pinned periodicity verifier (the periodicity theorem for Grundy's game has its own finite-check form, to be stated and proved in Lean if used)

## Success test

Hand in n0, p and a pinned program plus the periodicity lemma used (Lean-checked if not in the literature); passes if the program confirms the finite condition and the lemma is accepted.

## Why no lab is needed

Computational sequence generation and search for periods.

## Notes

Grundy's game is not octal, so the standard octal periodicity theorem does not apply directly; the needed finite criterion must be supplied.

## Vetting checklist (to promote from `unvetted` to `open`)

- [ ] Still open: no published solution found (record the search and its date).
- [ ] A formal checker is used if one exists for this kind; otherwise the file says why none applies.
- [ ] The success test is checkable by a stranger and means what the problem says (three reviewers on different models).
- [ ] No lab, clinic, private data, paid compute or account in anyone's name is needed.
