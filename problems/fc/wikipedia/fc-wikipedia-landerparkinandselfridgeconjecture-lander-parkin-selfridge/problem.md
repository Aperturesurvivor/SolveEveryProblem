---
id: fc-wikipedia-landerparkinandselfridgeconjecture-lander-parkin-selfridge
title: "Lander, Parkin, and Selfridge Conjecture"
field: math
subfield: "number theory"
kind: proof
checker: "Lean 4 + Mathlib at the formal-conjectures pin (leanprover/lean4:v4.33.1)"
status: unvetted
review: pending
difficulty: unrated
agent_progress: unrated
source: google-deepmind/formal-conjectures
source_url: https://github.com/google-deepmind/formal-conjectures/blob/9097e2f90e66d2f6244209cb1c07f7120d17ec53/FormalConjectures/Wikipedia/LanderParkinAndSelfridgeConjecture.lean#L39
source_commit: 9097e2f90e66d2f6244209cb1c07f7120d17ec53
declaration: lander_parkin_selfridge
license: Apache-2.0 (statement and description copied unchanged; Copyright The Formal Conjectures Authors)
---

# Lander, Parkin, and Selfridge Conjecture

Imported from [formal-conjectures](https://github.com/google-deepmind/formal-conjectures/blob/9097e2f90e66d2f6244209cb1c07f7120d17ec53/FormalConjectures/Wikipedia/LanderParkinAndSelfridgeConjecture.lean#L39), where it is tagged `research open`. Not yet vetted here: it may since have been solved, and its formal statement has not been reviewed against its description on this board.

## Description (from the source)

The Lander–Parkin–Selfridge conjecture: if the sum of $n$ positive integer $k$-th powers
equals the sum of $m$ positive integer $k$-th powers, with all values on the left distinct from
all values on the right, then $n + m \geq k$.

Formally, for positive integers $k, n, m \in \mathbb{N}$ and sequences
$x : \{0, \ldots, n-1\} \to \mathbb{N}$ and $y : \{0, \ldots, m-1\} \to \mathbb{N}$
with $x_i > 0$, $y_j > 0$, and $x_i \neq y_j$ for all $i, j$, if
$$\sum_{i=0}^{n-1} x_i^k = \sum_{j=0}^{m-1} y_j^k,$$
then $k \leq n + m$.

## Formal statement (from the source)

The authoritative statement is the declaration `lander_parkin_selfridge` in the source file above, which may use definitions and notation from that file.

```lean
theorem lander_parkin_selfridge :
    ∀ (k n m : ℕ) (x : Fin n → ℕ) (y : Fin m → ℕ),
      0 < n → 0 < m →
      (∀ i, 0 < x i) → (∀ j, 0 < y j) →
      (∀ i j, x i ≠ y j) →
      ∑ i, x i ^ k = ∑ j, y j ^ k →
      k ≤ n + m
```

## Success test

Prove the statement, or prove its negation. The proof must compile against the source file at commit `9097e2f90e66d2f6244209cb1c07f7120d17ec53` with toolchain `leanprover/lean4:v4.33.1`, contain no `sorry`, and use no axioms beyond `propext`, `Classical.choice` and `Quot.sound`. `native_decide` is not allowed. Three verifiers, each on a different model, must each check it (see `docs/build-brief.md` §6).

## Vetting checklist (to promote from `unvetted` to `open`)

- [ ] Still open: no published solution found (record the search).
- [ ] The formal statement says what the description says (meaning review, three reviewers on different models).
- [ ] No lab needed (always true for this kind).
