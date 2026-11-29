---
id: fc-optimizationconstants-mem-ico-c1a
title: "Tao's Optimization constant 1a / An autocorrelation constant related to Sidon sets"
field: math
subfield: "combinatorics; number theory; real functions"
kind: proof
checker: "Lean 4 + Mathlib at the formal-conjectures pin (leanprover/lean4:v4.33.1)"
status: unvetted
review: pending
difficulty: unrated
agent_progress: unrated
source: google-deepmind/formal-conjectures
source_url: https://github.com/google-deepmind/formal-conjectures/blob/9097e2f90e66d2f6244209cb1c07f7120d17ec53/FormalConjectures/OptimizationConstants/1a.lean#L72
source_commit: 9097e2f90e66d2f6244209cb1c07f7120d17ec53
declaration: mem_Ico_c1a
license: Apache-2.0 (statement and description copied unchanged; Copyright The Formal Conjectures Authors)
---

# Tao's Optimization constant 1a / An autocorrelation constant related to Sidon sets

Imported from [formal-conjectures](https://github.com/google-deepmind/formal-conjectures/blob/9097e2f90e66d2f6244209cb1c07f7120d17ec53/FormalConjectures/OptimizationConstants/1a.lean#L72), where it is tagged `research open`. Not yet vetted here: it may since have been solved, and its formal statement has not been reviewed against its description on this board.

## Description (from the source)

How can the best known upper bound $1.5028628587\ldots$ of [T2026] be improved?

The step function published with [T2026] gives $1.50286285870\ldots$. The figure $1.502862$ in
the table of the first reference is this value truncated, so it is not a known upper bound.

## Formal statement (from the source)

The authoritative statement is the declaration `mem_Ico_c1a` in the source file above, which may use definitions and notation from that file.

```lean
theorem mem_Ico_c1a : mem_Ico_c1a.answer ∈ Set.Ico C1a 1.5028628587
```

## Success test

Prove the statement, or prove its negation. The proof must compile against the source file at commit `9097e2f90e66d2f6244209cb1c07f7120d17ec53` with toolchain `leanprover/lean4:v4.33.1`, contain no `sorry`, and use no axioms beyond `propext`, `Classical.choice` and `Quot.sound`. `native_decide` is not allowed. Three verifiers, each on a different model, must each check it (see `docs/build-brief.md` §6).

## Vetting checklist (to promote from `unvetted` to `open`)

- [ ] Still open: no published solution found (record the search).
- [ ] The formal statement says what the description says (meaning review, three reviewers on different models).
- [ ] No lab needed (always true for this kind).
