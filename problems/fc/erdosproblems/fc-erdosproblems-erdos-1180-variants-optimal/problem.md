---
id: fc-erdosproblems-erdos-1180-variants-optimal
title: "Erdős Problem 1180: Erdos1180.erdos_1180.variants.optimal"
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
citation: "FormalConjectures/ErdosProblems/1180.lean"
source_url: https://github.com/google-deepmind/formal-conjectures/blob/9097e2f90e66d2f6244209cb1c07f7120d17ec53/FormalConjectures/ErdosProblems/1180.lean#L116
source_commit: 9097e2f90e66d2f6244209cb1c07f7120d17ec53
declaration: Erdos1180.erdos_1180.variants.optimal
license: "Apache-2.0 (statement and description copied unchanged; Copyright 2025-2026 The Formal Conjectures Authors)"
---

# Erdős Problem 1180: Erdos1180.erdos_1180.variants.optimal

Imported from [formal-conjectures](https://github.com/google-deepmind/formal-conjectures/blob/9097e2f90e66d2f6244209cb1c07f7120d17ec53/FormalConjectures/ErdosProblems/1180.lean#L116), where it is tagged `research open`. Not yet vetted here: it may since have been solved, and its formal statement has not been reviewed against its description on this board.

## Description

Is $C_\epsilon\leq \epsilon^{-1-o(1)}$? Here $C_\epsilon$ is the number of summands needed for
every sufficiently large prime, as in `erdos_1180.variants.shparlinski` and
`erdos_1180.variants.glibichuk`. For all primes no such bound holds, since when $p^\epsilon < 2$
the only admissible denominator is $1$.

## Formal statement (from the source)

The authoritative statement is the declaration `Erdos1180.erdos_1180.variants.optimal` in the source file above, which may use definitions and notation from that file.

```lean
theorem erdos_1180.variants.optimal : ∀ δ : ℝ, 0 < δ →
    ∀ᶠ ε : ℝ in nhdsWithin 0 (Set.Ioi 0), ∃ P : ℕ, ∀ p : ℕ, P ≤ p → p.Prime → ∀ a : ZMod p,
      ∃ s : Multiset ℕ, (s.card : ℝ) ≤ ε⁻¹ ^ (1 + δ) ∧ Represents ε p a s
```

## Success test

Prove the statement, or prove its negation. The proof must compile against the source file at commit `9097e2f90e66d2f6244209cb1c07f7120d17ec53` with toolchain `leanprover/lean4:v4.33.1`, contain no `sorry`, and use no axioms beyond `propext`, `Classical.choice` and `Quot.sound`. `native_decide` is not allowed. Three verifiers, each on a different model, must each check it (see `docs/build-brief.md` §6).

## Vetting checklist (to promote from `unvetted` to `open`)

- [ ] Still open: no published solution found (record the search).
- [ ] The formal statement says what the description says (meaning review, three reviewers on different models).
- [ ] The success test cannot be met trivially (for a value question, the answer rule above holds).
- [ ] No lab needed (always true for this kind).
