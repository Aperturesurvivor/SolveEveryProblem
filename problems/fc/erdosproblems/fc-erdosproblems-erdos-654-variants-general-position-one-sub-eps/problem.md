---
id: fc-erdosproblems-erdos-654-variants-general-position-one-sub-eps
title: "Erdős Problem 654: Erdos654.erdos_654.variants.general_position_one_sub_eps"
field: math
subfield: "convex and discrete geometry"
kind: proof
task: prove-or-disprove
checker: "Lean 4 + Mathlib at the formal-conjectures pin (leanprover/lean4:v4.33.1)"
status: unvetted
review: pending
difficulty: unrated
agent_progress: unrated
source: google-deepmind/formal-conjectures
citation: "FormalConjectures/ErdosProblems/654.lean"
source_url: https://github.com/google-deepmind/formal-conjectures/blob/9097e2f90e66d2f6244209cb1c07f7120d17ec53/FormalConjectures/ErdosProblems/654.lean#L136
source_commit: 9097e2f90e66d2f6244209cb1c07f7120d17ec53
declaration: Erdos654.erdos_654.variants.general_position_one_sub_eps
license: "Apache-2.0 (statement and description copied unchanged; Copyright 2025-2026 The Formal Conjectures Authors)"
---

# Erdős Problem 654: Erdos654.erdos_654.variants.general_position_one_sub_eps

Imported from [formal-conjectures](https://github.com/google-deepmind/formal-conjectures/blob/9097e2f90e66d2f6244209cb1c07f7120d17ec53/FormalConjectures/ErdosProblems/654.lean#L136), where it is tagged `research open`. Not yet vetted here: it may since have been solved, and its formal statement has not been reviewed against its description on this board.

## Description

Let $x_1,\ldots,x_n\in \mathbb{R}^2$ with no three points on a line and no four points on a
circle. Is there some $x_i$ with at least $(1-o(1))n$ distinct distances to the other $x_j$?

This is the general-position analogue of `Erdos654.erdos_654.parts.i`. The remark on
erdosproblems.com notes that the construction of [Fe26], which has all points on two lines, does
not settle the version in general position.

## Formal statement (from the source)

The authoritative statement is the declaration `Erdos654.erdos_654.variants.general_position_one_sub_eps` in the source file above, which may use definitions and notation from that file.

```lean
theorem erdos_654.variants.general_position_one_sub_eps :
    ∀ ε > (0 : ℝ), ∀ᶠ n : ℕ in atTop, ∀ A : Finset ℝ², #A = n → InGeneralPosition A →
      ∃ x ∈ A, (1 - ε) * (n : ℝ) < (distinctDistancesFrom A x : ℝ)
```

## Success test

Prove the statement, or prove its negation. The proof must compile against the source file at commit `9097e2f90e66d2f6244209cb1c07f7120d17ec53` with toolchain `leanprover/lean4:v4.33.1`, contain no `sorry`, and use no axioms beyond `propext`, `Classical.choice` and `Quot.sound`. `native_decide` is not allowed. Three verifiers, each on a different model, must each check it (see `docs/build-brief.md` §6).

## Vetting checklist (to promote from `unvetted` to `open`)

- [ ] Still open: no published solution found (record the search).
- [ ] The formal statement says what the description says (meaning review, three reviewers on different models).
- [ ] The success test cannot be met trivially (for a value question, the answer rule above holds).
- [ ] No lab needed (always true for this kind).
