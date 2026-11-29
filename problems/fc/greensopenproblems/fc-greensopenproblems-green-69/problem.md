---
id: fc-greensopenproblems-green-69
title: "Ben Green's Open Problem 69: Green69.green_69"
field: math
subfield: "combinatorics; algebraic geometry; convex and discrete geometry"
kind: proof
task: prove-or-disprove
checker: "Lean 4 + Mathlib at the formal-conjectures pin (leanprover/lean4:v4.33.1)"
status: unvetted
review: pending
difficulty: unrated
agent_progress: unrated
source: google-deepmind/formal-conjectures
citation: "FormalConjectures/GreensOpenProblems/69.lean"
source_url: https://github.com/google-deepmind/formal-conjectures/blob/9097e2f90e66d2f6244209cb1c07f7120d17ec53/FormalConjectures/GreensOpenProblems/69.lean#L87
source_commit: 9097e2f90e66d2f6244209cb1c07f7120d17ec53
declaration: Green69.green_69
license: "Apache-2.0 (statement and description copied unchanged; Copyright 2025-2026 The Formal Conjectures Authors)"
---

# Ben Green's Open Problem 69: Green69.green_69

Imported from [formal-conjectures](https://github.com/google-deepmind/formal-conjectures/blob/9097e2f90e66d2f6244209cb1c07f7120d17ec53/FormalConjectures/GreensOpenProblems/69.lean#L87), where it is tagged `research open`. Not yet vetted here: it may since have been solved, and its formal statement has not been reviewed against its description on this board.

## Description

Fix a number $k$. Let $A \subset \mathbb{R}^2$ be a set of $n$ points, with no more than $k$ on
any line. Suppose that, for at least $\delta n^2$ pairs of points $(x, y) \in A \times A$, the
line $xy$ contains a third point of $A$. Is there some cubic curve containing at least $cn$
points of $A$, for some $c = c(k, \delta) > 0$?

We count ordered pairs of distinct points (`numPairsWithThird`), and a cubic curve is the zero set
of any nonzero real polynomial of degree at most $3$ (`OnCubic`), reducible ones included. The
constant $c$ depends only on $k$ and $\delta$. Small $n$ are harmless, since any $9$ points lie on
a cubic curve. [Gr24] notes that very little is known, except when $\delta = 1 - O(1/n)$, where the
statement follows from the main results of [GT13].

## Formal statement (from the source)

The authoritative statement is the declaration `Green69.green_69` in the source file above, which may use definitions and notation from that file.

```lean
theorem green_69 :
    ∀ k : ℕ, ∀ δ : ℝ, 0 < δ → ∃ c : ℝ, 0 < c ∧ ∀ A : Finset (ℝ × ℝ), AtMostOnLine k A →
      δ * (#A : ℝ) ^ 2 ≤ numPairsWithThird A → ∃ S ⊆ A, c * #A ≤ #S ∧ OnCubic S
```

## Success test

Prove the statement, or prove its negation. The proof must compile against the source file at commit `9097e2f90e66d2f6244209cb1c07f7120d17ec53` with toolchain `leanprover/lean4:v4.33.1`, contain no `sorry`, and use no axioms beyond `propext`, `Classical.choice` and `Quot.sound`. `native_decide` is not allowed. Three verifiers, each on a different model, must each check it (see `docs/build-brief.md` §6).

## Vetting checklist (to promote from `unvetted` to `open`)

- [ ] Still open: no published solution found (record the search).
- [ ] The formal statement says what the description says (meaning review, three reviewers on different models).
- [ ] The success test cannot be met trivially (for a value question, the answer rule above holds).
- [ ] No lab needed (always true for this kind).
