---
id: fc-erdosproblems-erdos-604-variants-average
title: "Erdős Problem 604: Erdos604.erdos_604.variants.average"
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
citation: "FormalConjectures/ErdosProblems/604.lean"
source_url: https://github.com/google-deepmind/formal-conjectures/blob/9097e2f90e66d2f6244209cb1c07f7120d17ec53/FormalConjectures/ErdosProblems/604.lean#L133
source_commit: 9097e2f90e66d2f6244209cb1c07f7120d17ec53
declaration: Erdos604.erdos_604.variants.average
license: "Apache-2.0 (statement and description copied unchanged; Copyright 2025-2026 The Formal Conjectures Authors)"
---

# Erdős Problem 604: Erdos604.erdos_604.variants.average

Imported from [formal-conjectures](https://github.com/google-deepmind/formal-conjectures/blob/9097e2f90e66d2f6244209cb1c07f7120d17ec53/FormalConjectures/ErdosProblems/604.lean#L133), where it is tagged `research open`. Not yet vetted here: it may since have been solved, and its formal statement has not been reviewed against its description on this board.

## Description

Let $d(x)$ be the number of distinct distances from $x$ to the other points of $A$. Erdős [Er75f]
conjectured that
$$\sum_{x\in A}d(x) \gg \frac{n^2}{\sqrt{\log n}}$$
for every set $A\subset\mathbb{R}^2$ of $n$ points.

The sum is at most $n$ times the largest $d(x)$, so this conjecture implies a positive answer to
`Erdos604.erdos_604.variants.sqrt_log`.

## Formal statement (from the source)

The authoritative statement is the declaration `Erdos604.erdos_604.variants.average` in the source file above, which may use definitions and notation from that file.

```lean
theorem erdos_604.variants.average :
    ∃ C : ℝ, 0 < C ∧ ∀ᶠ n : ℕ in atTop, ∀ A : Finset ℝ², #A = n →
      C * (n : ℝ) ^ 2 / (n : ℝ).log.sqrt ≤ ((∑ x ∈ A, distinctDistancesFrom A x : ℕ) : ℝ)
```

## Success test

Prove the statement, or prove its negation. The proof must compile against the source file at commit `9097e2f90e66d2f6244209cb1c07f7120d17ec53` with toolchain `leanprover/lean4:v4.33.1`, contain no `sorry`, and use no axioms beyond `propext`, `Classical.choice` and `Quot.sound`. `native_decide` is not allowed. Three verifiers, each on a different model, must each check it (see `docs/build-brief.md` §6).

## Vetting checklist (to promote from `unvetted` to `open`)

- [ ] Still open: no published solution found (record the search).
- [ ] The formal statement says what the description says (meaning review, three reviewers on different models).
- [ ] The success test cannot be met trivially (for a value question, the answer rule above holds).
- [ ] No lab needed (always true for this kind).
