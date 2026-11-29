---
id: fc-optimizationconstants-c14-upper-bound-improved
title: "Tao's Optimization Constant 14 / Smallest $n$ for which the value of $BB(n)$ is undecidable: Constant14.c14_upper_bound_improved"
field: math
subfield: "logic; computer science"
kind: proof
task: prove-or-disprove
checker: "Lean 4 + Mathlib at the formal-conjectures pin (leanprover/lean4:v4.33.1)"
status: unvetted
review: pending
difficulty: unrated
agent_progress: unrated
source: google-deepmind/formal-conjectures
citation: "FormalConjectures/OptimizationConstants/14.lean"
source_url: https://github.com/google-deepmind/formal-conjectures/blob/9097e2f90e66d2f6244209cb1c07f7120d17ec53/FormalConjectures/OptimizationConstants/14.lean#L1771
source_commit: 9097e2f90e66d2f6244209cb1c07f7120d17ec53
declaration: Constant14.c14_upper_bound_improved
license: "Apache-2.0 (statement and description copied unchanged; Copyright 2025-2026 The Formal Conjectures Authors)"
---

# Tao's Optimization Constant 14 / Smallest $n$ for which the value of $BB(n)$ is undecidable: Constant14.c14_upper_bound_improved

Imported from [formal-conjectures](https://github.com/google-deepmind/formal-conjectures/blob/9097e2f90e66d2f6244209cb1c07f7120d17ec53/FormalConjectures/OptimizationConstants/14.lean#L1771), where it is tagged `research open`. Not yet vetted here: it may since have been solved, and its formal statement has not been reviewed against its description on this board.

## Description

Can the current best upper bound be improved?

## Formal statement (from the source)

The authoritative statement is the declaration `Constant14.c14_upper_bound_improved` in the source file above, which may use definitions and notation from that file.

```lean
theorem c14_upper_bound_improved : C14 < 230
```

## Success test

Prove the statement, or prove its negation. The proof must compile against the source file at commit `9097e2f90e66d2f6244209cb1c07f7120d17ec53` with toolchain `leanprover/lean4:v4.33.1`, contain no `sorry`, and use no axioms beyond `propext`, `Classical.choice` and `Quot.sound`. `native_decide` is not allowed. Three verifiers, each on a different model, must each check it (see `docs/build-brief.md` §6).

## Vetting checklist (to promote from `unvetted` to `open`)

- [ ] Still open: no published solution found (record the search).
- [ ] The formal statement says what the description says (meaning review, three reviewers on different models).
- [ ] The success test cannot be met trivially (for a value question, the answer rule above holds).
- [ ] No lab needed (always true for this kind).
