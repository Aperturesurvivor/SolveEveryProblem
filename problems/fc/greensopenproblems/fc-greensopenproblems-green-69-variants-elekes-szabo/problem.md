---
id: fc-greensopenproblems-green-69-variants-elekes-szabo
title: "Ben Green's Open Problem 69: Green69.green_69.variants.elekes_szabo"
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
source_url: https://github.com/google-deepmind/formal-conjectures/blob/9097e2f90e66d2f6244209cb1c07f7120d17ec53/FormalConjectures/GreensOpenProblems/69.lean#L105
source_commit: 9097e2f90e66d2f6244209cb1c07f7120d17ec53
declaration: Green69.green_69.variants.elekes_szabo
license: "Apache-2.0 (statement and description copied unchanged; Copyright 2025-2026 The Formal Conjectures Authors)"
---

# Ben Green's Open Problem 69: Green69.green_69.variants.elekes_szabo

Imported from [formal-conjectures](https://github.com/google-deepmind/formal-conjectures/blob/9097e2f90e66d2f6244209cb1c07f7120d17ec53/FormalConjectures/GreensOpenProblems/69.lean#L105), where it is tagged `research open`. Not yet vetted here: it may since have been solved, and its formal statement has not been reviewed against its description on this board.

## Description

**Elekes–Szabó conjecture.** If a set $H$ of points in the plane has at least $c|H|^2$ triple
lines (lines containing at least three points of $H$), then ten or more points of $H$ lie on a
(possibly degenerate) cubic, provided that $|H| > n_0(c)$ [ES13, Conjecture 2.1].

[Gr24] states it with $cn^2$ collinear triples in place of triple lines, and notes that it is much
weaker than `green_69` but should hold without the assumption of no more than $k$ points on a
line. The two forms are equivalent: $10$ collinear points lie on a cubic, and otherwise each
triple line contains at most $\binom{9}{3}$ collinear triples. The bound $n_0(c)$ is needed, since
a set of fewer than $10$ points can have $c|H|^2$ triple lines for small $c$. For points on an
irreducible curve of bounded degree, see [ES13, Theorem 2.2].

## Formal statement (from the source)

The authoritative statement is the declaration `Green69.green_69.variants.elekes_szabo` in the source file above, which may use definitions and notation from that file.

```lean
theorem green_69.variants.elekes_szabo :
    ∀ c : ℝ, 0 < c → ∃ n₀ : ℕ, ∀ A : Finset (ℝ × ℝ), n₀ < #A →
      c * (#A : ℝ) ^ 2 ≤ (tripleLines A).ncard → ∃ S ⊆ A, #S = 10 ∧ OnCubic S
```

## Success test

Prove the statement, or prove its negation. The proof must compile against the source file at commit `9097e2f90e66d2f6244209cb1c07f7120d17ec53` with toolchain `leanprover/lean4:v4.33.1`, contain no `sorry`, and use no axioms beyond `propext`, `Classical.choice` and `Quot.sound`. `native_decide` is not allowed. Three verifiers, each on a different model, must each check it (see `docs/build-brief.md` §6).

## Vetting checklist (to promote from `unvetted` to `open`)

- [ ] Still open: no published solution found (record the search).
- [ ] The formal statement says what the description says (meaning review, three reviewers on different models).
- [ ] The success test cannot be met trivially (for a value question, the answer rule above holds).
- [ ] No lab needed (always true for this kind).
