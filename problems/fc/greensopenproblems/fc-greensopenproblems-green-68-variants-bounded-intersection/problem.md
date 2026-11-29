---
id: fc-greensopenproblems-green-68-variants-bounded-intersection
title: "Ben Green's Open Problem 68: Green68.green_68.variants.bounded_intersection"
field: math
subfield: "combinatorics; algebraic geometry; geometry"
kind: proof
task: prove-or-disprove
checker: "Lean 4 + Mathlib at the formal-conjectures pin (leanprover/lean4:v4.33.1)"
status: unvetted
review: pending
difficulty: unrated
agent_progress: unrated
source: google-deepmind/formal-conjectures
citation: "FormalConjectures/GreensOpenProblems/68.lean"
source_url: https://github.com/google-deepmind/formal-conjectures/blob/9097e2f90e66d2f6244209cb1c07f7120d17ec53/FormalConjectures/GreensOpenProblems/68.lean#L123
source_commit: 9097e2f90e66d2f6244209cb1c07f7120d17ec53
declaration: Green68.green_68.variants.bounded_intersection
license: "Apache-2.0 (statement and description copied unchanged; Copyright 2025-2026 The Formal Conjectures Authors)"
---

# Ben Green's Open Problem 68: Green68.green_68.variants.bounded_intersection

Imported from [formal-conjectures](https://github.com/google-deepmind/formal-conjectures/blob/9097e2f90e66d2f6244209cb1c07f7120d17ec53/FormalConjectures/GreensOpenProblems/68.lean#L123), where it is tagged `research open`. Not yet vetted here: it may since have been solved, and its formal statement has not been reviewed against its description on this board.

## Description

More generally than in `green_68`, one may conjecture that if $A \subset \mathbb{F}_p^2$ meets
every line in $O(1)$ points, then all but $o(p)$ points of $A$ lie on a curve of degree $O(1)$
[Gr24]. We read this as: for every $k$ there is a degree bound $d$ such that, for every
$\varepsilon > 0$ and every large prime $p$, every set meeting each line in at most $k$ points has
all but at most $\varepsilon p$ points on the zero set of a nonzero polynomial of total degree at
most $d$. The degree $d$ depends on $k$, not on $p$ or $\varepsilon$.

## Formal statement (from the source)

The authoritative statement is the declaration `Green68.green_68.variants.bounded_intersection` in the source file above, which may use definitions and notation from that file.

```lean
theorem green_68.variants.bounded_intersection :
    ∀ k : ℕ, ∃ d : ℕ, ∀ ε : ℝ, 0 < ε → ∃ p₀ : ℕ, ∀ (p : ℕ) [Fact p.Prime], p₀ ≤ p →
      ∀ A : Finset (Fin 2 → ZMod p), MeetsLinesInAtMost k A →
        ∃ F : MvPolynomial (Fin 2) (ZMod p), F ≠ 0 ∧ F.totalDegree ≤ d ∧
          (numOffCurve F A : ℝ) ≤ ε * p
```

## Success test

Prove the statement, or prove its negation. The proof must compile against the source file at commit `9097e2f90e66d2f6244209cb1c07f7120d17ec53` with toolchain `leanprover/lean4:v4.33.1`, contain no `sorry`, and use no axioms beyond `propext`, `Classical.choice` and `Quot.sound`. `native_decide` is not allowed. Three verifiers, each on a different model, must each check it (see `docs/build-brief.md` §6).

## Vetting checklist (to promote from `unvetted` to `open`)

- [ ] Still open: no published solution found (record the search).
- [ ] The formal statement says what the description says (meaning review, three reviewers on different models).
- [ ] The success test cannot be met trivially (for a value question, the answer rule above holds).
- [ ] No lab needed (always true for this kind).
