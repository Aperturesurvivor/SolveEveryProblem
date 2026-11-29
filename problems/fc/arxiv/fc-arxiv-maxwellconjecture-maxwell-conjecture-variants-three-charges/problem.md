---
id: fc-arxiv-maxwellconjecture-maxwell-conjecture-variants-three-charges
title: "The Maxwell conjecture: Arxiv.«2607.27197».maxwell_conjecture.variants.three_charges"
field: math
subfield: "potential theory; AMS 78"
kind: proof
task: prove-or-disprove
checker: "Lean 4 + Mathlib at the formal-conjectures pin (leanprover/lean4:v4.33.1)"
status: unvetted
review: pending
difficulty: unrated
agent_progress: unrated
source: google-deepmind/formal-conjectures
citation: "FormalConjectures/Arxiv/2607.27197/MaxwellConjecture.lean"
source_url: https://github.com/google-deepmind/formal-conjectures/blob/9097e2f90e66d2f6244209cb1c07f7120d17ec53/FormalConjectures/Arxiv/2607.27197/MaxwellConjecture.lean#L244
source_commit: 9097e2f90e66d2f6244209cb1c07f7120d17ec53
declaration: Arxiv.«2607.27197».maxwell_conjecture.variants.three_charges
license: "Apache-2.0 (statement and description copied unchanged; Copyright 2025-2026 The Formal Conjectures Authors)"
---

# The Maxwell conjecture: Arxiv.«2607.27197».maxwell_conjecture.variants.three_charges

Imported from [formal-conjectures](https://github.com/google-deepmind/formal-conjectures/blob/9097e2f90e66d2f6244209cb1c07f7120d17ec53/FormalConjectures/Arxiv/2607.27197/MaxwellConjecture.lean#L244), where it is tagged `research open`. Not yet vetted here: it may since have been solved, and its formal statement has not been reviewed against its description on this board.

## Description

Maxwell's conjecture for three point charges of arbitrary strengths: if all critical points of
the potential of three point charges are non-degenerate, then there are at most $(3-1)^2 = 4$ of
them. This remains open.

*Reference:* [arXiv:2607.27197](https://arxiv.org/abs/2607.27197)

## Formal statement (from the source)

The authoritative statement is the declaration `Arxiv.«2607.27197».maxwell_conjecture.variants.three_charges` in the source file above, which may use definitions and notation from that file.

```lean
theorem maxwell_conjecture.variants.three_charges :
    ∀ (q : Fin 3 → ℝ) (a : Fin 3 → EuclideanSpace ℝ (Fin 3)), Function.Injective a →
      (∀ j, q j ≠ 0) →
      (∀ x ∈ equilibria q a, HasNondegenerateHessianAt (potential q a) x) →
      (equilibria q a).encard ≤ 4
```

## Success test

Prove the statement, or prove its negation. The proof must compile against the source file at commit `9097e2f90e66d2f6244209cb1c07f7120d17ec53` with toolchain `leanprover/lean4:v4.33.1`, contain no `sorry`, and use no axioms beyond `propext`, `Classical.choice` and `Quot.sound`. `native_decide` is not allowed. Three verifiers, each on a different model, must each check it (see `docs/build-brief.md` §6).

## Vetting checklist (to promote from `unvetted` to `open`)

- [ ] Still open: no published solution found (record the search).
- [ ] The formal statement says what the description says (meaning review, three reviewers on different models).
- [ ] The success test cannot be met trivially (for a value question, the answer rule above holds).
- [ ] No lab needed (always true for this kind).
