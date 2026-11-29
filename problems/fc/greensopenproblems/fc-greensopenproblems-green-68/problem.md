---
id: fc-greensopenproblems-green-68
title: "Ben Green's Open Problem 68: Green68.green_68"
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
source_url: https://github.com/google-deepmind/formal-conjectures/blob/9097e2f90e66d2f6244209cb1c07f7120d17ec53/FormalConjectures/GreensOpenProblems/68.lean#L89
source_commit: 9097e2f90e66d2f6244209cb1c07f7120d17ec53
declaration: Green68.green_68
license: "Apache-2.0 (statement and description copied unchanged; Copyright 2025-2026 The Formal Conjectures Authors)"
---

# Ben Green's Open Problem 68: Green68.green_68

Imported from [formal-conjectures](https://github.com/google-deepmind/formal-conjectures/blob/9097e2f90e66d2f6244209cb1c07f7120d17ec53/FormalConjectures/GreensOpenProblems/68.lean#L89), where it is tagged `research open`. Not yet vetted here: it may since have been solved, and its formal statement has not been reviewed against its description on this board.

## Description

Suppose that $A \subset \mathbb{F}_p^2$ is a set meeting every line in at most 2 points. Is it true
that all except $o(p)$ points of $A$ lie on a cubic curve?

Such sets are called arcs. We read "cubic curve" as the zero set of a nonzero polynomial of total
degree at most $3$ in two variables over $\mathbb{F}_p$. This includes conics and lines, and unions
of these. The $o(p)$ is uniform in $A$: for every $\varepsilon > 0$ and every large prime $p$, every
arc $A$ has all but at most $\varepsilon p$ of its points on one such curve. Green asked a
projective form of this question in [Gr14, Section 4.4]. [Gr24] notes that the question is more
natural in projective space, and that the analogue over $\mathbb{F}_q$ with $q = p^2$ is false,
because of Hermitian quadrics.

## Formal statement (from the source)

The authoritative statement is the declaration `Green68.green_68` in the source file above, which may use definitions and notation from that file.

```lean
theorem green_68 :
    ∀ ε : ℝ, 0 < ε → ∃ p₀ : ℕ, ∀ (p : ℕ) [Fact p.Prime], p₀ ≤ p →
      ∀ A : Finset (Fin 2 → ZMod p), MeetsLinesInAtMost 2 A →
        ∃ F : MvPolynomial (Fin 2) (ZMod p), F ≠ 0 ∧ F.totalDegree ≤ 3 ∧
          (numOffCurve F A : ℝ) ≤ ε * p
```

## Success test

Prove the statement, or prove its negation. The proof must compile against the source file at commit `9097e2f90e66d2f6244209cb1c07f7120d17ec53` with toolchain `leanprover/lean4:v4.33.1`, contain no `sorry`, and use no axioms beyond `propext`, `Classical.choice` and `Quot.sound`. `native_decide` is not allowed. Three verifiers, each on a different model, must each check it (see `docs/build-brief.md` §6).

## Vetting checklist (to promote from `unvetted` to `open`)

- [ ] Still open: no published solution found (record the search).
- [ ] The formal statement says what the description says (meaning review, three reviewers on different models).
- [ ] The success test cannot be met trivially (for a value question, the answer rule above holds).
- [ ] No lab needed (always true for this kind).
