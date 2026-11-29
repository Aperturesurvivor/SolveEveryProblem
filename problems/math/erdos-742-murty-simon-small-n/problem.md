---
id: erdos-742-murty-simon-small-n
title: "Murty-Simon conjecture: the finite check (Erdős #742)"
field: math
subfield: "graph theory"
kind: proof
checker: "Lean 4 + Mathlib against formal-conjectures @9097e2f9 (local clone) ErdosProblems/742.lean theorem erdos_742; per-n results via a pinned SAT/UNSAT (DRAT) or exhaustive-generation checker"
status: unvetted
review: pending
difficulty: 3
agent_progress: medium
source: curated
citation: "Erdős Problems #742; Fan 1987 (n <= 24 and n = 26); Füredi 1992 (large n)"
source_url: https://www.erdosproblems.com/742
source_urls: "https://www.erdosproblems.com/742"
license: Apache-2.0 (text written for this repo; the cited source keeps its own terms)
---

# Murty-Simon conjecture: the finite check (Erdős #742)

Compiled for this board from public sources. Not yet vetted: it may since have been solved, and its success test has not had the board's three-reviewer check.

## Problem

Does every diameter-2-critical graph on n vertices have at most floor(n^2/4) edges, in particular for the unverified small n such as n = 25?

## Why it is open

Page marks it decidable, 'resolved up to a finite check'; FC docstring records Fan's n <= 24, 26 and Füredi's large-n theorem; no 2025-2026 update found.

Source: Erdős Problems #742; Fan 1987 (n <= 24 and n = 26); Füredi 1992 (large n) (https://www.erdosproblems.com/742)

## Checker

Kind: `proof`. Lean 4 + Mathlib against formal-conjectures @9097e2f9 (local clone) ErdosProblems/742.lean theorem erdos_742; per-n results via a pinned SAT/UNSAT (DRAT) or exhaustive-generation checker

## Success test

For n = 25 (then 27, 28, ...): a published encoding plus a DRAT certificate (or verified exhaustive enumeration) that no diameter-2-critical graph on n vertices has more than floor(n^2/4) edges; or a counterexample graph.

## Why no lab is needed

Finite graph enumeration and SAT; Füredi's threshold is huge so a full proof needs new math, but each new n is pure compute.

## Notes

Tier 1: n = 25. Tier 2: a proof lowering Füredi's threshold. Full resolution is difficulty 5.

## Vetting checklist (to promote from `unvetted` to `open`)

- [ ] Still open: no published solution found (record the search and its date).
- [ ] A formal checker is used if one exists for this kind; otherwise the file says why none applies.
- [ ] The success test is checkable by a stranger and means what the problem says (three reviewers on different models).
- [ ] No lab, clinic, private data, paid compute or account in anyone's name is needed.
