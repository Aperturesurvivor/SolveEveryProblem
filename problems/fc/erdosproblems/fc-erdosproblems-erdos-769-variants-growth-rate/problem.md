---
id: fc-erdosproblems-erdos-769-variants-growth-rate
title: "Erdős Problem 769: Erdos769.erdos_769.variants.growth_rate"
field: math
subfield: "convex and discrete geometry"
kind: proof
task: prove-or-disprove
checker: "Lean 4 + Mathlib at the formal-conjectures pin (leanprover/lean4:v4.33.1)"
status: unvetted
review: pending
difficulty: unrated
agent_progress: unrated
source: google-deepmind/formal-conjectures
citation: "FormalConjectures/ErdosProblems/769.lean"
source_url: https://github.com/google-deepmind/formal-conjectures/blob/9097e2f90e66d2f6244209cb1c07f7120d17ec53/FormalConjectures/ErdosProblems/769.lean#L97
source_commit: 9097e2f90e66d2f6244209cb1c07f7120d17ec53
declaration: Erdos769.erdos_769.variants.growth_rate
license: "Apache-2.0 (statement and description copied unchanged; Copyright 2025-2026 The Formal Conjectures Authors)"
---

# Erdős Problem 769: Erdos769.erdos_769.variants.growth_rate

Imported from [formal-conjectures](https://github.com/google-deepmind/formal-conjectures/blob/9097e2f90e66d2f6244209cb1c07f7120d17ec53/FormalConjectures/ErdosProblems/769.lean#L97), where it is tagged `research open`. Not yet vetted here: it may since have been solved, and its formal statement has not been reviewed against its description on this board.

## Description

What refuting $c(n)\gg n^n$ leaves open: give good bounds for $c(n)$. Asked here on the
scale the problem itself sets, $n^n$: does $c$ have a well-defined order
$$\lim_{n\to\infty}\frac{\log c(n)}{n\log n}?$$
The refuted conjecture would have forced this limit to be at least $1$.
The cutoff condition is restricted to positive dimensions: in dimension zero,
exact coverage permits only one tile, so no cutoff exists.

## Formal statement (from the source)

The authoritative statement is the declaration `Erdos769.erdos_769.variants.growth_rate` in the source file above, which may use definitions and notation from that file.

```lean
theorem erdos_769.variants.growth_rate :
    ∃ c : ℕ → ℕ, (∀ n, 0 < n → IsCutoff n (c n)) ∧
      ∃ γ : ℝ, Tendsto (fun n : ℕ => Real.log (c n) / (n * Real.log n)) atTop (𝓝 γ)
```

## Success test

Prove the statement, or prove its negation. The proof must compile against the source file at commit `9097e2f90e66d2f6244209cb1c07f7120d17ec53` with toolchain `leanprover/lean4:v4.33.1`, contain no `sorry`, and use no axioms beyond `propext`, `Classical.choice` and `Quot.sound`. `native_decide` is not allowed. Three verifiers, each on a different model, must each check it (see `docs/build-brief.md` §6).

## Vetting checklist (to promote from `unvetted` to `open`)

- [ ] Still open: no published solution found (record the search).
- [ ] The formal statement says what the description says (meaning review, three reviewers on different models).
- [ ] The success test cannot be met trivially (for a value question, the answer rule above holds).
- [ ] No lab needed (always true for this kind).
