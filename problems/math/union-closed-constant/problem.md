---
id: union-closed-constant
title: "Union-closed sets conjecture constant"
field: math
subfield: "extremal set theory"
kind: proof
checker: "Lean 4 + Mathlib against formal-conjectures @9097e2f9 (local clone) OptimizationConstants/6a.lean and Wikipedia/UnionClosed.lean"
status: unvetted
review: pending
difficulty: 5
agent_progress: low
source: curated
citation: "Optimization Constants in Mathematics #6; Wikipedia: Union-closed sets conjecture; Gilmer 2022"
source_url: https://teorth.github.io/optimizationproblems
source_urls: "https://teorth.github.io/optimizationproblems ; https://en.wikipedia.org/wiki/Union-closed_sets_conjecture"
license: Apache-2.0 (text written for this repo; the cited source keeps its own terms)
---

# Union-closed sets conjecture constant

Compiled for this board from public sources. Not yet vetted: it may since have been solved, and its success test has not had the board's three-reviewer check.

## Problem

Improve the constant c = 0.38271 such that every union-closed family has an element in at least a c fraction of its sets (conjecture: c = 1/2).

## Why it is open

Constants table lists 0.38271 <= C <= 0.5 with no 2026 progress entry; Wikipedia lists nothing after 2024.

Source: Optimization Constants in Mathematics #6; Wikipedia: Union-closed sets conjecture; Gilmer 2022 (https://teorth.github.io/optimizationproblems ; https://en.wikipedia.org/wiki/Union-closed_sets_conjecture)

## Checker

Kind: `proof`. Lean 4 + Mathlib against formal-conjectures @9097e2f9 (local clone) OptimizationConstants/6a.lean and Wikipedia/UnionClosed.lean

## Success test

A proof of a constant above 0.38271, Lean-checked against the FC statement or refereed; or full conjecture.

## Why no lab is needed

Entropy-method optimization and formal proof are pure compute.

## Notes

Famous (Frankl 1979). The entropy method appears stuck near 0.382; a new idea is needed.

## Vetting checklist (to promote from `unvetted` to `open`)

- [ ] Still open: no published solution found (record the search and its date).
- [ ] A formal checker is used if one exists for this kind; otherwise the file says why none applies.
- [ ] The success test is checkable by a stranger and means what the problem says (three reviewers on different models).
- [ ] No lab, clinic, private data, paid compute or account in anyone's name is needed.
