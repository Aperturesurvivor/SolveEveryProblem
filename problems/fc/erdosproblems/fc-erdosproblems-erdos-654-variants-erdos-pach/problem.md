---
id: fc-erdosproblems-erdos-654-variants-erdos-pach
title: "Erdős Problem 654: Erdos654.erdos_654.variants.erdos_pach"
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
source_url: https://github.com/google-deepmind/formal-conjectures/blob/9097e2f90e66d2f6244209cb1c07f7120d17ec53/FormalConjectures/ErdosProblems/654.lean#L154
source_commit: 9097e2f90e66d2f6244209cb1c07f7120d17ec53
declaration: Erdos654.erdos_654.variants.erdos_pach
license: "Apache-2.0 (statement and description copied unchanged; Copyright 2025-2026 The Formal Conjectures Authors)"
---

# Erdős Problem 654: Erdos654.erdos_654.variants.erdos_pach

Imported from [formal-conjectures](https://github.com/google-deepmind/formal-conjectures/blob/9097e2f90e66d2f6244209cb1c07f7120d17ec53/FormalConjectures/ErdosProblems/654.lean#L154), where it is tagged `research open`. Not yet vetted here: it may since have been solved, and its formal statement has not been reviewed against its description on this board.

## Description

Erdős and Pach [ErPa90] suggest that the bound $(1-o(1))n$ holds under the assumption that every
circle centred at a point $x_i$ contains at most $2$ other points $x_j$. We state this for points
in general position (no three on a line and no four on a circle [Er87b, p. 167]), the setting in
which [Er87b] and [ErPa90] ask the weaker question. Without the assumption of no three points on a
line the statement is false: the sets of [Fe26] satisfy the circle condition.

## Formal statement (from the source)

The authoritative statement is the declaration `Erdos654.erdos_654.variants.erdos_pach` in the source file above, which may use definitions and notation from that file.

```lean
theorem erdos_654.variants.erdos_pach :
    ∀ ε > (0 : ℝ), ∀ᶠ n : ℕ in atTop, ∀ A : Finset ℝ², #A = n → InGeneralPosition A →
      AtMostTwoPerCircle A → ∃ x ∈ A, (1 - ε) * (n : ℝ) < (distinctDistancesFrom A x : ℝ)
```

## Success test

Prove the statement, or prove its negation. The proof must compile against the source file at commit `9097e2f90e66d2f6244209cb1c07f7120d17ec53` with toolchain `leanprover/lean4:v4.33.1`, contain no `sorry`, and use no axioms beyond `propext`, `Classical.choice` and `Quot.sound`. `native_decide` is not allowed. Three verifiers, each on a different model, must each check it (see `docs/build-brief.md` §6).

## Vetting checklist (to promote from `unvetted` to `open`)

- [ ] Still open: no published solution found (record the search).
- [ ] The formal statement says what the description says (meaning review, three reviewers on different models).
- [ ] The success test cannot be met trivially (for a value question, the answer rule above holds).
- [ ] No lab needed (always true for this kind).
