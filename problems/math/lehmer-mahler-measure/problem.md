---
id: lehmer-mahler-measure
title: "Lehmer's Mahler measure problem"
field: math
subfield: "number theory"
kind: construction
checker: "pinned verifier (certified root isolation, e.g. Arb, computing the Mahler measure); Lean 4 + Mathlib against formal-conjectures @9097e2f9 (local clone) Wikipedia/LehmerMahlerMeasureProblem.lean"
status: unvetted
review: pending
difficulty: 5
agent_progress: low
source: curated
citation: "Optimization Constants in Mathematics #40a; Lehmer 1933; Borwein-Dobrowolski-Mossinghoff 2007"
source_url: https://teorth.github.io/optimizationproblems/constants/40a.html
source_urls: "https://teorth.github.io/optimizationproblems/constants/40a.html"
license: Apache-2.0 (text written for this repo; the cited source keeps its own terms)
---

# Lehmer's Mahler measure problem

Compiled for this board from public sources. Not yet vetted: it may since have been solved, and its success test has not had the board's three-reviewer check.

## Problem

Is there an integer polynomial with Mahler measure strictly between 1 and 1.176280818 (Lehmer's polynomial)?

## Why it is open

Page lists 1 <= L <= 1.176280 with no recent entry; no smaller measure found.

Source: Optimization Constants in Mathematics #40a; Lehmer 1933; Borwein-Dobrowolski-Mossinghoff 2007 (https://teorth.github.io/optimizationproblems/constants/40a.html)

## Checker

Kind: `construction`. pinned verifier (certified root isolation, e.g. Arb, computing the Mahler measure); Lean 4 + Mathlib against formal-conjectures @9097e2f9 (local clone) Wikipedia/LehmerMahlerMeasureProblem.lean

## Success test

An explicit integer polynomial, not a product of cyclotomics, with certified Mahler measure in (1, 1.176280818); or a proof that none exists.

## Why no lab is needed

Polynomial search and certified root finding are pure compute.

## Notes

Famous (1933). Exhaustive search to a new degree bound is a benchmark tier only.

## Vetting checklist (to promote from `unvetted` to `open`)

- [ ] Still open: no published solution found (record the search and its date).
- [ ] A formal checker is used if one exists for this kind; otherwise the file says why none applies.
- [ ] The success test is checkable by a stranger and means what the problem says (three reviewers on different models).
- [ ] No lab, clinic, private data, paid compute or account in anyone's name is needed.
