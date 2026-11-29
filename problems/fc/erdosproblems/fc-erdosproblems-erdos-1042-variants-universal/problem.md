---
id: fc-erdosproblems-erdos-1042-variants-universal
title: "Erdős Problem 1042: Erdos1042.erdos_1042.variants.universal"
field: math
subfield: "complex analysis"
kind: proof
task: prove-or-disprove
checker: "Lean 4 + Mathlib at the formal-conjectures pin (leanprover/lean4:v4.33.1)"
status: unvetted
review: pending
difficulty: unrated
agent_progress: unrated
source: google-deepmind/formal-conjectures
citation: "FormalConjectures/ErdosProblems/1042.lean"
source_url: https://github.com/google-deepmind/formal-conjectures/blob/9097e2f90e66d2f6244209cb1c07f7120d17ec53/FormalConjectures/ErdosProblems/1042.lean#L118
source_commit: 9097e2f90e66d2f6244209cb1c07f7120d17ec53
declaration: Erdos1042.erdos_1042.variants.universal
license: "Apache-2.0 (statement and description copied unchanged; Copyright 2025-2026 The Formal Conjectures Authors)"
---

# Erdős Problem 1042: Erdos1042.erdos_1042.variants.universal

Imported from [formal-conjectures](https://github.com/google-deepmind/formal-conjectures/blob/9097e2f90e66d2f6244209cb1c07f7120d17ec53/FormalConjectures/ErdosProblems/1042.lean#L118), where it is tagged `research open`. Not yet vetted here: it may since have been solved, and its formal statement has not been reviewed against its description on this board.

## Description

The first question of [EHP58, p. 139, Problem 6] read universally: for every closed $F$ of
transfinite diameter $1$ which is not contained in any closed disc of radius $1$, are there
infinitely many $n$ for which some $f$ with all roots in $F$ gives $n$ components?

This is not settled by [GhRa24], who prove it for closed lemniscates [GhRa24, Proposition 2.3]
and conjecture the weaker statement $\limsup_n C_n(F)/n=1$ for every compact $F$ of capacity $1$
[GhRa24, §2.1.1]. "Some $n$" instead of infinitely many would be trivial ($n=1$).

## Formal statement (from the source)

The authoritative statement is the declaration `Erdos1042.erdos_1042.variants.universal` in the source file above, which may use definitions and notation from that file.

```lean
theorem erdos_1042.variants.universal :
    ∀ F : Set ℂ, IsClosed F → transfiniteDiameter F = 1 →
      (∀ c : ℂ, ¬ F ⊆ Metric.closedBall c 1) →
      ∃ᶠ n : ℕ in atTop, ∃ f : ℂ[X], MonicWithRootsIn F n f ∧ numComponents f = n
```

## Success test

Prove the statement, or prove its negation. The proof must compile against the source file at commit `9097e2f90e66d2f6244209cb1c07f7120d17ec53` with toolchain `leanprover/lean4:v4.33.1`, contain no `sorry`, and use no axioms beyond `propext`, `Classical.choice` and `Quot.sound`. `native_decide` is not allowed. Three verifiers, each on a different model, must each check it (see `docs/build-brief.md` §6).

## Vetting checklist (to promote from `unvetted` to `open`)

- [ ] Still open: no published solution found (record the search).
- [ ] The formal statement says what the description says (meaning review, three reviewers on different models).
- [ ] The success test cannot be met trivially (for a value question, the answer rule above holds).
- [ ] No lab needed (always true for this kind).
