---
id: fc-paper-pfisterpythagorasnumber-pfister-problem-variants-eq-two-pow
title: "Pfister's problem on the Pythagoras number of $\\mathbb{R}(X_1, \\dots, X_n)$: PfisterPythagorasNumber.pfister_problem.variants.eq_two_pow"
field: math
subfield: "number theory; field theory; algebraic geometry"
kind: proof
task: prove-or-disprove
checker: "Lean 4 + Mathlib at the formal-conjectures pin (leanprover/lean4:v4.33.1)"
status: unvetted
review: pending
difficulty: unrated
agent_progress: unrated
source: google-deepmind/formal-conjectures
citation: "FormalConjectures/Paper/PfisterPythagorasNumber.lean"
source_url: https://github.com/google-deepmind/formal-conjectures/blob/9097e2f90e66d2f6244209cb1c07f7120d17ec53/FormalConjectures/Paper/PfisterPythagorasNumber.lean#L100
source_commit: 9097e2f90e66d2f6244209cb1c07f7120d17ec53
declaration: PfisterPythagorasNumber.pfister_problem.variants.eq_two_pow
license: "Apache-2.0 (statement and description copied unchanged; Copyright 2025-2026 The Formal Conjectures Authors)"
---

# Pfister's problem on the Pythagoras number of $\mathbb{R}(X_1, \dots, X_n)$: PfisterPythagorasNumber.pfister_problem.variants.eq_two_pow

Imported from [formal-conjectures](https://github.com/google-deepmind/formal-conjectures/blob/9097e2f90e66d2f6244209cb1c07f7120d17ec53/FormalConjectures/Paper/PfisterPythagorasNumber.lean#L100), where it is tagged `research open`. Not yet vetted here: it may since have been solved, and its formal statement has not been reviewed against its description on this board.

## Description

Pfister's problem in its common yes/no form (e.g. Question 0.2 of [Benoist2017]): is
$p(\mathbb{R}(X_1, \dots, X_n)) = 2^n$ for every $n$, i.e. is Pfister's bound optimal? This
holds for $n \le 2$ and is open for every $n \ge 3$.

## Formal statement (from the source)

The authoritative statement is the declaration `PfisterPythagorasNumber.pfister_problem.variants.eq_two_pow` in the source file above, which may use definitions and notation from that file.

```lean
theorem pfister_problem.variants.eq_two_pow :
    ∀ n : ℕ, IsLeast (pythagorasBounds (MvRatFunc (Fin n) ℝ)) (2 ^ n)
```

## Success test

Prove the statement, or prove its negation. The proof must compile against the source file at commit `9097e2f90e66d2f6244209cb1c07f7120d17ec53` with toolchain `leanprover/lean4:v4.33.1`, contain no `sorry`, and use no axioms beyond `propext`, `Classical.choice` and `Quot.sound`. `native_decide` is not allowed. Three verifiers, each on a different model, must each check it (see `docs/build-brief.md` §6).

## Vetting checklist (to promote from `unvetted` to `open`)

- [ ] Still open: no published solution found (record the search).
- [ ] The formal statement says what the description says (meaning review, three reviewers on different models).
- [ ] The success test cannot be met trivially (for a value question, the answer rule above holds).
- [ ] No lab needed (always true for this kind).
