---
id: fc-greensopenproblems-green-68-variants-f-four-little-o
title: "Ben Green's Open Problem 68: Green68.green_68.variants.f_four_little_o"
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
source_url: https://github.com/google-deepmind/formal-conjectures/blob/9097e2f90e66d2f6244209cb1c07f7120d17ec53/FormalConjectures/GreensOpenProblems/68.lean#L139
source_commit: 9097e2f90e66d2f6244209cb1c07f7120d17ec53
declaration: Green68.green_68.variants.f_four_little_o
license: "Apache-2.0 (statement and description copied unchanged; Copyright 2025-2026 The Formal Conjectures Authors)"
---

# Ben Green's Open Problem 68: Green68.green_68.variants.f_four_little_o

Imported from [formal-conjectures](https://github.com/google-deepmind/formal-conjectures/blob/9097e2f90e66d2f6244209cb1c07f7120d17ec53/FormalConjectures/GreensOpenProblems/68.lean#L139), where it is tagged `research open`. Not yet vetted here: it may since have been solved, and its formal statement has not been reviewed against its description on this board.

## Description

Denote by $f_d(p)$ the size of the largest no-three-in-a-line set in $\mathbb{F}_p^d$. Is
$f_4(p) = o(p^3)$?

[Gr24] reports that $f_2(p) \sim p$ and $f_3(p) \sim p^2$, and that the best known upper bound is
$f_4(p) \le (1 - c)p^3$ for a constant $c > 0$, due to Nagy and Szőnyi, a slight improvement of
the trivial bound.

## Formal statement (from the source)

The authoritative statement is the declaration `Green68.green_68.variants.f_four_little_o` in the source file above, which may use definitions and notation from that file.

```lean
theorem green_68.variants.f_four_little_o :
    ∀ ε : ℝ, 0 < ε → ∃ p₀ : ℕ, ∀ (p : ℕ) [Fact p.Prime], p₀ ≤ p →
      (maxNoThreeCollinear 4 p : ℝ) ≤ ε * (p : ℝ) ^ 3
```

## Success test

Prove the statement, or prove its negation. The proof must compile against the source file at commit `9097e2f90e66d2f6244209cb1c07f7120d17ec53` with toolchain `leanprover/lean4:v4.33.1`, contain no `sorry`, and use no axioms beyond `propext`, `Classical.choice` and `Quot.sound`. `native_decide` is not allowed. Three verifiers, each on a different model, must each check it (see `docs/build-brief.md` §6).

## Vetting checklist (to promote from `unvetted` to `open`)

- [ ] Still open: no published solution found (record the search).
- [ ] The formal statement says what the description says (meaning review, three reviewers on different models).
- [ ] The success test cannot be met trivially (for a value question, the answer rule above holds).
- [ ] No lab needed (always true for this kind).
