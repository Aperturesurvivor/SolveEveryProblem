---
id: fc-books-problem10-61-problem-10-61
title: "Bugeaud Collection of Conjectures and Open Questions: Pisot orbits on the Cantor set: Bugeaud61.problem_10_61"
field: math
subfield: "number theory; dynamical systems"
kind: proof
task: prove-or-disprove
checker: "Lean 4 + Mathlib at the formal-conjectures pin (leanprover/lean4:v4.33.1)"
status: unvetted
review: pending
difficulty: unrated
agent_progress: unrated
source: google-deepmind/formal-conjectures
citation: "FormalConjectures/Books/BugeaudDistributionModuloOne/Problem10_61.lean"
source_url: https://github.com/google-deepmind/formal-conjectures/blob/9097e2f90e66d2f6244209cb1c07f7120d17ec53/FormalConjectures/Books/BugeaudDistributionModuloOne/Problem10_61.lean#L89
source_commit: 9097e2f90e66d2f6244209cb1c07f7120d17ec53
declaration: Bugeaud61.problem_10_61
license: "Apache-2.0 (statement and description copied unchanged; Copyright 2025-2026 The Formal Conjectures Authors)"
---

# Bugeaud Collection of Conjectures and Open Questions: Pisot orbits on the Cantor set: Bugeaud61.problem_10_61

Imported from [formal-conjectures](https://github.com/google-deepmind/formal-conjectures/blob/9097e2f90e66d2f6244209cb1c07f7120d17ec53/FormalConjectures/Books/BugeaudDistributionModuloOne/Problem10_61.lean#L89), where it is tagged `research open`. Not yet vetted here: it may since have been solved, and its formal statement has not been reviewed against its description on this board.

## Description

Problem 10.61. Let $\alpha > 2$ be a Pisot number. For every $\xi \in C(\alpha)$ the
sequence $(\xi \alpha^n)_{n \ge 1}$ is not uniformly distributed modulo one.

## Formal statement (from the source)

The authoritative statement is the declaration `Bugeaud61.problem_10_61` in the source file above, which may use definitions and notation from that file.

```lean
theorem problem_10_61 (α : ℝ) (hα : IsPisot α) (hα2 : 2 < α) :
    ∀ ξ ∈ pisotCantorSet α, ¬ IsEquidistributedModuloOne fun n : ℕ => ξ * α ^ (n + 1)
```

## Success test

Prove the statement, or prove its negation. The proof must compile against the source file at commit `9097e2f90e66d2f6244209cb1c07f7120d17ec53` with toolchain `leanprover/lean4:v4.33.1`, contain no `sorry`, and use no axioms beyond `propext`, `Classical.choice` and `Quot.sound`. `native_decide` is not allowed. Three verifiers, each on a different model, must each check it (see `docs/build-brief.md` §6).

## Vetting checklist (to promote from `unvetted` to `open`)

- [ ] Still open: no published solution found (record the search).
- [ ] The formal statement says what the description says (meaning review, three reviewers on different models).
- [ ] The success test cannot be met trivially (for a value question, the answer rule above holds).
- [ ] No lab needed (always true for this kind).
