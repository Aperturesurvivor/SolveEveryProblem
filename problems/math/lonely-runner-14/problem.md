---
id: lonely-runner-14
title: "Lonely runner conjecture for 14 runners"
field: math
subfield: "number theory / Diophantine approximation"
kind: proof
checker: "Lean 4 + Mathlib against formal-conjectures @9097e2f9 (local clone) Wikipedia/LonelyRunnerConjecture.lean (instantiate n); computational parts as pinned certificate checkers"
status: unvetted
review: pending
difficulty: 4
agent_progress: medium
source: curated
citation: "Wikipedia: Lonely runner conjecture; Rosenfeld 2025 (8, 9), Trakulthongchai 2025 (9, 10), Sungkawichai-Trakulthongchai 2026 (11-13)"
source_url: https://en.wikipedia.org/wiki/Lonely_runner_conjecture
source_urls: "https://en.wikipedia.org/wiki/Lonely_runner_conjecture"
license: Apache-2.0 (text written for this repo; the cited source keeps its own terms)
---

# Lonely runner conjecture for 14 runners

Compiled for this board from public sources. Not yet vetted: it may since have been solved, and its success test has not had the board's three-reviewer check.

## Problem

Prove the lonely runner conjecture for 14 runners, the smallest open case.

## Why it is open

Wikipedia states the conjecture is proved up to 13 runners (2026) and 14 is the smallest open case. Rapid computer-assisted progress 2025-2026.

Source: Wikipedia: Lonely runner conjecture; Rosenfeld 2025 (8, 9), Trakulthongchai 2025 (9, 10), Sungkawichai-Trakulthongchai 2026 (11-13) (https://en.wikipedia.org/wiki/Lonely_runner_conjecture)

## Checker

Kind: `proof`. Lean 4 + Mathlib against formal-conjectures @9097e2f9 (local clone) Wikipedia/LonelyRunnerConjecture.lean (instantiate n); computational parts as pinned certificate checkers

## Success test

A proof for 14 runners whose finite reduction and computer search are published with a pinned checker that reproduces, ideally formalized in Lean against the FC statement.

## Why no lab is needed

The recent cases were reduced to finite computations over speed tuples.

## Notes

The general conjecture is difficulty 5. Reproducing the 11-13 runner computations independently is a useful tier.

## Vetting checklist (to promote from `unvetted` to `open`)

- [ ] Still open: no published solution found (record the search and its date).
- [ ] A formal checker is used if one exists for this kind; otherwise the file says why none applies.
- [ ] The success test is checkable by a stranger and means what the problem says (three reviewers on different models).
- [ ] No lab, clinic, private data, paid compute or account in anyone's name is needed.
