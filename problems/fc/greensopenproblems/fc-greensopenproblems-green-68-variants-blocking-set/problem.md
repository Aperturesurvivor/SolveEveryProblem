---
id: fc-greensopenproblems-green-68-variants-blocking-set
title: "Ben Green's Open Problem 68: Green68.green_68.variants.blocking_set"
field: math
subfield: "combinatorics; geometry"
kind: proof
task: prove-or-disprove
checker: "Lean 4 + Mathlib at the formal-conjectures pin (leanprover/lean4:v4.33.1)"
status: unvetted
review: pending
difficulty: unrated
agent_progress: unrated
source: google-deepmind/formal-conjectures
citation: "FormalConjectures/GreensOpenProblems/68.lean"
source_url: https://github.com/google-deepmind/formal-conjectures/blob/9097e2f90e66d2f6244209cb1c07f7120d17ec53/FormalConjectures/GreensOpenProblems/68.lean#L166
source_commit: 9097e2f90e66d2f6244209cb1c07f7120d17ec53
declaration: Green68.green_68.variants.blocking_set
license: "Apache-2.0 (statement and description copied unchanged; Copyright 2025-2026 The Formal Conjectures Authors)"
---

# Ben Green's Open Problem 68: Green68.green_68.variants.blocking_set

Imported from [formal-conjectures](https://github.com/google-deepmind/formal-conjectures/blob/9097e2f90e66d2f6244209cb1c07f7120d17ec53/FormalConjectures/GreensOpenProblems/68.lean#L166), where it is tagged `research open`. Not yet vetted here: it may since have been solved, and its formal statement has not been reviewed against its description on this board.

## Description

Let $\mathrm{PG}(2, q)$ be the projective plane over $\mathbb{F}_q$. Is there a set $B \subset
\mathrm{PG}(2, q)$ (a "blocking set") meeting every line in at least 1, but at most 1000, points?

A question of this kind goes back to Erdős (see [Gr24]). For $q$ not prime such sets exist in many
cases [Gr24]. As $q$ ranges over sufficiently large primes, it is speculated that no such set
exists [Gr24]. We state this speculation. Points of $\mathrm{PG}(2, p)$ are the one-dimensional
subspaces of $\mathbb{F}_p^3$ (`Projectivization`), and lines are the two-dimensional subspaces.

## Formal statement (from the source)

The authoritative statement is the declaration `Green68.green_68.variants.blocking_set` in the source file above, which may use definitions and notation from that file.

```lean
theorem green_68.variants.blocking_set :
    ∃ p₀ : ℕ, ∀ (p : ℕ) [Fact p.Prime], p₀ ≤ p →
      ¬ ∃ B : Set (Projectivization (ZMod p) (Fin 3 → ZMod p)),
        ∀ W : Submodule (ZMod p) (Fin 3 → ZMod p), Module.finrank (ZMod p) W = 2 →
          1 ≤ Set.ncard {x ∈ B | x.submodule ≤ W} ∧ Set.ncard {x ∈ B | x.submodule ≤ W} ≤ 1000
```

## Success test

Prove the statement, or prove its negation. The proof must compile against the source file at commit `9097e2f90e66d2f6244209cb1c07f7120d17ec53` with toolchain `leanprover/lean4:v4.33.1`, contain no `sorry`, and use no axioms beyond `propext`, `Classical.choice` and `Quot.sound`. `native_decide` is not allowed. Three verifiers, each on a different model, must each check it (see `docs/build-brief.md` §6).

## Vetting checklist (to promote from `unvetted` to `open`)

- [ ] Still open: no published solution found (record the search).
- [ ] The formal statement says what the description says (meaning review, three reviewers on different models).
- [ ] The success test cannot be met trivially (for a value question, the answer rule above holds).
- [ ] No lab needed (always true for this kind).
