---
id: fc-greensopenproblems-green-21-variants-fox-kleitman-modular
title: "Ben Green's Open Problem 21: Green21.green_21.variants.fox_kleitman_modular"
field: math
subfield: "combinatorics; number theory"
kind: proof
task: prove-or-disprove
checker: "Lean 4 + Mathlib at the formal-conjectures pin (leanprover/lean4:v4.33.1)"
status: unvetted
review: pending
difficulty: unrated
agent_progress: unrated
source: google-deepmind/formal-conjectures
citation: "FormalConjectures/GreensOpenProblems/21.lean"
source_url: https://github.com/google-deepmind/formal-conjectures/blob/9097e2f90e66d2f6244209cb1c07f7120d17ec53/FormalConjectures/GreensOpenProblems/21.lean#L121
source_commit: 9097e2f90e66d2f6244209cb1c07f7120d17ec53
declaration: Green21.green_21.variants.fox_kleitman_modular
license: "Apache-2.0 (statement and description copied unchanged; Copyright 2025-2026 The Formal Conjectures Authors)"
---

# Ben Green's Open Problem 21: Green21.green_21.variants.fox_kleitman_modular

Imported from [formal-conjectures](https://github.com/google-deepmind/formal-conjectures/blob/9097e2f90e66d2f6244209cb1c07f7120d17ec53/FormalConjectures/GreensOpenProblems/21.lean#L121), where it is tagged `research open`. Not yet vetted here: it may since have been solved, and its formal statement has not been reviewed against its description on this board.

## Description

A question [FoKl06, Conjecture 5] of Fox and Kleitman, which they call a 'modular analogue' of
Rado's Boundedness Conjecture. Let $k > 0$, let $p$ be a prime, and suppose that
$a_1, \dots, a_k$ are integers with $\sum_{i \in I} a_i \equiv 0 \pmod p$ only when
$I = \emptyset$. Does there exist
an $f(k)$-colouring of $(\mathbb{Z}/p\mathbb{Z})^*$ with no monochromatic solution to
$a_1x_1 + \cdots + a_kx_k = 0$? This seems to be open even when $k = 3$; Green [Gr24] suspects
the answer may be negative.

The point of the question is that the number of colours $f(k)$ must not depend on $p$.

The arity $k$ is required to be positive, as in [FoKl06]: for $k = 0$ the empty tuple is a
monochromatic solution with sum $0$ for every colouring, so no $f(0)$ could work.

## Formal statement (from the source)

The authoritative statement is the declaration `Green21.green_21.variants.fox_kleitman_modular` in the source file above, which may use definitions and notation from that file.

```lean
theorem green_21.variants.fox_kleitman_modular : ∃ f : ℕ → ℕ,
    ∀ (k p : ℕ), 0 < k → p.Prime → ∀ a : Fin k → ℤ,
      (∀ I : Finset (Fin k), (p : ℤ) ∣ ∑ i ∈ I, a i → I = ∅) →
      ∃ col : (ZMod p)ˣ → Fin (f k), ∀ x : Fin k → (ZMod p)ˣ,
        (∀ i j, col (x i) = col (x j)) → ∑ i, (a i : ZMod p) * (x i : ZMod p) ≠ 0
```

## Success test

Prove the statement, or prove its negation. The proof must compile against the source file at commit `9097e2f90e66d2f6244209cb1c07f7120d17ec53` with toolchain `leanprover/lean4:v4.33.1`, contain no `sorry`, and use no axioms beyond `propext`, `Classical.choice` and `Quot.sound`. `native_decide` is not allowed. Three verifiers, each on a different model, must each check it (see `docs/build-brief.md` §6).

## Vetting checklist (to promote from `unvetted` to `open`)

- [ ] Still open: no published solution found (record the search).
- [ ] The formal statement says what the description says (meaning review, three reviewers on different models).
- [ ] The success test cannot be met trivially (for a value question, the answer rule above holds).
- [ ] No lab needed (always true for this kind).
