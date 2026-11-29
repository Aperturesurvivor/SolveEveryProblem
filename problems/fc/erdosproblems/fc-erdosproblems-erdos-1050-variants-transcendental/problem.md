---
id: fc-erdosproblems-erdos-1050-variants-transcendental
title: "Erdős Problem 1050: Erdos1050.erdos_1050.variants.transcendental"
field: math
subfield: "number theory"
kind: proof
task: prove-or-disprove
checker: "Lean 4 + Mathlib at the formal-conjectures pin (leanprover/lean4:v4.33.1)"
status: unvetted
review: pending
difficulty: unrated
agent_progress: unrated
source: google-deepmind/formal-conjectures
citation: "FormalConjectures/ErdosProblems/1050.lean"
source_url: https://github.com/google-deepmind/formal-conjectures/blob/9097e2f90e66d2f6244209cb1c07f7120d17ec53/FormalConjectures/ErdosProblems/1050.lean#L87
source_commit: 9097e2f90e66d2f6244209cb1c07f7120d17ec53
declaration: Erdos1050.erdos_1050.variants.transcendental
license: "Apache-2.0 (statement and description copied unchanged; Copyright 2025-2026 The Formal Conjectures Authors)"
---

# Erdős Problem 1050: Erdos1050.erdos_1050.variants.transcendental

Imported from [formal-conjectures](https://github.com/google-deepmind/formal-conjectures/blob/9097e2f90e66d2f6244209cb1c07f7120d17ec53/FormalConjectures/ErdosProblems/1050.lean#L87), where it is tagged `research open`. Not yet vetted here: it may since have been solved, and its formal statement has not been reviewed against its description on this board.

## Description

**Erdős Problem 1050, variant [Er88c] (open).** Erdős conjectured that
$\sum_{n=1}^\infty \frac{1}{2^n + t}$ is *transcendental* for every integer $t \ne 0$ — strictly
stronger than the irrationality established by Borwein [Bo91]. This remains open.

Two exclusions make the series well-posed and the claim non-vacuous, exactly as in Borwein's theorem:
$t \ne -2^n$ for all $n \ge 1$ (so no denominator vanishes), and $t \ne 0$ (at $t = 0$ the series is
the rational $\sum_{n \ge 1} 2^{-n} = 1$, hence not transcendental).

## Formal statement (from the source)

The authoritative statement is the declaration `Erdos1050.erdos_1050.variants.transcendental` in the source file above, which may use definitions and notation from that file.

```lean
theorem erdos_1050.variants.transcendental :
    ∀ t : ℤ, t ≠ 0 → (∀ n : ℕ, 1 ≤ n → t ≠ -(2 : ℤ) ^ n) →
      Transcendental ℚ (∑' n : ℕ, (1 : ℝ) / ((2 : ℝ) ^ (n + 1) + (t : ℝ)))
```

## Success test

Prove the statement, or prove its negation. The proof must compile against the source file at commit `9097e2f90e66d2f6244209cb1c07f7120d17ec53` with toolchain `leanprover/lean4:v4.33.1`, contain no `sorry`, and use no axioms beyond `propext`, `Classical.choice` and `Quot.sound`. `native_decide` is not allowed. Three verifiers, each on a different model, must each check it (see `docs/build-brief.md` §6).

## Vetting checklist (to promote from `unvetted` to `open`)

- [ ] Still open: no published solution found (record the search).
- [ ] The formal statement says what the description says (meaning review, three reviewers on different models).
- [ ] The success test cannot be met trivially (for a value question, the answer rule above holds).
- [ ] No lab needed (always true for this kind).
