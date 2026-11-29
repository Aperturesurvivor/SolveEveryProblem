---
id: fc-erdosproblems-erdos-951-variants-beurling
title: "Erdős Problem 951: Erdos951.erdos_951.variants.beurling"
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
citation: "FormalConjectures/ErdosProblems/951.lean"
source_url: https://github.com/google-deepmind/formal-conjectures/blob/9097e2f90e66d2f6244209cb1c07f7120d17ec53/FormalConjectures/ErdosProblems/951.lean#L74
source_commit: 9097e2f90e66d2f6244209cb1c07f7120d17ec53
declaration: Erdos951.erdos_951.variants.beurling
license: "Apache-2.0 (statement and description copied unchanged; Copyright 2025-2026 The Formal Conjectures Authors)"
---

# Erdős Problem 951: Erdos951.erdos_951.variants.beurling

Imported from [formal-conjectures](https://github.com/google-deepmind/formal-conjectures/blob/9097e2f90e66d2f6244209cb1c07f7120d17ec53/FormalConjectures/ErdosProblems/951.lean#L74), where it is tagged `research open`. Not yet vetted here: it may since have been solved, and its formal statement has not been reviewed against its description on this board.

## Description

Beurling conjectured that if $1 < a_0 < a_1 < \cdots$ is a sequence of Beurling primes and
the number of generalised integers $\prod_i a_i^{k_i} \le x$ (counted with multiplicity) is
$x + o(\log x)$, then $a$ must be the sequence of primes. Counting with multiplicity is needed
because without it $a_n = n + 2$ is a counterexample (its set of generalised integers is
$\mathbb{N}_{\ge 1}$, giving count $\lfloor x \rfloor = x + O(1)$).

## Formal statement (from the source)

The authoritative statement is the declaration `Erdos951.erdos_951.variants.beurling` in the source file above, which may use definitions and notation from that file.

```lean
theorem erdos_951.variants.beurling :
    ∀ a : ℕ → ℝ, IsBeurlingPrimes a →
      ((fun x => ({k : ℕ →₀ ℕ | beurlingInteger a k ≤ x}.ncard : ℝ) - x) =o[atTop] Real.log) →
      a = Nat.cast ∘ Nat.nth Nat.Prime
```

## Success test

Prove the statement, or prove its negation. The proof must compile against the source file at commit `9097e2f90e66d2f6244209cb1c07f7120d17ec53` with toolchain `leanprover/lean4:v4.33.1`, contain no `sorry`, and use no axioms beyond `propext`, `Classical.choice` and `Quot.sound`. `native_decide` is not allowed. Three verifiers, each on a different model, must each check it (see `docs/build-brief.md` §6).

## Vetting checklist (to promote from `unvetted` to `open`)

- [ ] Still open: no published solution found (record the search).
- [ ] The formal statement says what the description says (meaning review, three reviewers on different models).
- [ ] The success test cannot be met trivially (for a value question, the answer rule above holds).
- [ ] No lab needed (always true for this kind).
