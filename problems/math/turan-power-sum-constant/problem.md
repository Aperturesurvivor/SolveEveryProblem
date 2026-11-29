---
id: turan-power-sum-constant
title: "Turán's pure power sum constant"
field: math
subfield: "analysis"
kind: construction
checker: "pinned interval-arithmetic verifier (Arb) of the limiting inequality, plus a checked asymptotic reduction"
status: unvetted
review: pending
difficulty: 3
agent_progress: high
source: curated
citation: "Optimization Constants in Mathematics #42; Biró 2000; 2026 upper bounds (Vatopoulos 4 Nov 2026, replayed)"
source_url: https://teorth.github.io/optimizationproblems/constants/42a.html
source_urls: "https://teorth.github.io/optimizationproblems/constants/42a.html"
license: Apache-2.0 (text written for this repo; the cited source keeps its own terms)
---

# Turán's pure power sum constant

Compiled for this board from public sources. Not yet vetted: it may since have been solved, and its success test has not had the board's three-reviewer check.

## Problem

Narrow 1/2+2^-4096 <= C <= 0.686360751 for limsup of min over unit-max complex z_i of max over k <= n of |sum z_i^k|.

## Why it is open

Upper bound improved six times Sep-Nov 2026, several with AI help; page notes no human has checked the recent arguments.

Source: Optimization Constants in Mathematics #42; Biró 2000; 2026 upper bounds (Vatopoulos 4 Nov 2026, replayed) (https://teorth.github.io/optimizationproblems/constants/42a.html)

## Checker

Kind: `construction`. pinned interval-arithmetic verifier (Arb) of the limiting inequality, plus a checked asymptotic reduction

## Success test

A phase-profile certificate giving an upper bound below 0.686360751, replayed by an independent Arb checker, with the asymptotic reduction written up; or a proved lower bound with a clear margin above 1/2.

## Why no lab is needed

Construction and interval verification are pure compute.

## Notes

A human-checkable proof of the reduction step is a needed curation tier.

## Vetting checklist (to promote from `unvetted` to `open`)

- [ ] Still open: no published solution found (record the search and its date).
- [ ] A formal checker is used if one exists for this kind; otherwise the file says why none applies.
- [ ] The success test is checkable by a stranger and means what the problem says (three reviewers on different models).
- [ ] No lab, clinic, private data, paid compute or account in anyone's name is needed.
