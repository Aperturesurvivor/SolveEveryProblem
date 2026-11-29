---
id: sylver-coinage-16
title: "Who wins Sylver Coinage after the opening 16?"
field: game-theory
subfield: "combinatorial-games/impartial-games"
kind: construction
checker: "pinned strategy verifier: an independent program that checks a finite strategy tree over numerical-semigroup positions, using only published theorems (Hutchings, Sicherman) whose use is Lean-checked or cited exactly"
status: unvetted
review: pending
difficulty: 5
agent_progress: low
source: curated
citation: "Wikipedia, 'Sylver coinage' (16 is 'the first unsolved case'; Conway's 2017 $1000 prize); Sicherman, 'Guy's Twenty Questions in Sylver Coinage'"
source_url: https://en.wikipedia.org/wiki/Sylver_coinage
source_urls: "https://en.wikipedia.org/wiki/Sylver_coinage"
license: Apache-2.0 (text written for this repo; the cited source keeps its own terms)
---

# Who wins Sylver Coinage after the opening 16?

Compiled for this board from public sources. Not yet vetted: it may since have been solved, and its success test has not had the board's three-reviewer check.

## Problem

Determine whether the opening move 16 in Conway's Sylver Coinage is a winning or losing first move.

## Why it is open

Wikipedia (read Nov 2026) lists 1, 2, 3, 4, 6, 8, 9, 12 as losing 3-smooth openings with complete strategies and calls 16 the first unsolved case; Conway offered $1000 in 2017. Nowakowski 2015 problem C3 asks to extend the analysis. Searched 'Sylver coinage 16 open': no resolution found (AI-generated Q&A pages conflict and were ignored).

Source: Wikipedia, 'Sylver coinage' (16 is 'the first unsolved case'; Conway's 2017 $1000 prize); Sicherman, 'Guy's Twenty Questions in Sylver Coinage' (https://en.wikipedia.org/wiki/Sylver_coinage)

## Checker

Kind: `construction`. pinned strategy verifier: an independent program that checks a finite strategy tree over numerical-semigroup positions, using only published theorems (Hutchings, Sicherman) whose use is Lean-checked or cited exactly

## Success test

Hand in a complete strategy for the winning side after {16} as a finite tree (positions after gcd becomes 1 are finite) and a pinned verifier; passes if the verifier confirms every line, with each invoked theorem cited.

## Why no lab is needed

Positions become finite once gcd = 1; the problem is a large but finite search plus known theory.

## Notes

Partial tier: settle {16,5} or other sub-positions on Sicherman's list. Prize problem.

## Vetting checklist (to promote from `unvetted` to `open`)

- [ ] Still open: no published solution found (record the search and its date).
- [ ] A formal checker is used if one exists for this kind; otherwise the file says why none applies.
- [ ] The success test is checkable by a stranger and means what the problem says (three reviewers on different models).
- [ ] No lab, clinic, private data, paid compute or account in anyone's name is needed.
