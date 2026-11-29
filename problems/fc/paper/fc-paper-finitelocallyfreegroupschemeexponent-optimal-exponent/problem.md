---
id: fc-paper-finitelocallyfreegroupschemeexponent-optimal-exponent
title: "Is a finite locally free group scheme killed by its order?"
field: math
subfield: "algebraic geometry; rings"
kind: proof
checker: "Lean 4 + Mathlib at the formal-conjectures pin (leanprover/lean4:v4.33.1)"
status: unvetted
review: pending
difficulty: unrated
agent_progress: unrated
source: google-deepmind/formal-conjectures
source_url: https://github.com/google-deepmind/formal-conjectures/blob/9097e2f90e66d2f6244209cb1c07f7120d17ec53/FormalConjectures/Paper/FiniteLocallyFreeGroupSchemeExponent.lean#L208
source_commit: 9097e2f90e66d2f6244209cb1c07f7120d17ec53
declaration: optimal_exponent
license: Apache-2.0 (statement and description copied unchanged; Copyright The Formal Conjectures Authors)
---

# Is a finite locally free group scheme killed by its order?

Imported from [formal-conjectures](https://github.com/google-deepmind/formal-conjectures/blob/9097e2f90e66d2f6244209cb1c07f7120d17ec53/FormalConjectures/Paper/FiniteLocallyFreeGroupSchemeExponent.lean#L208), where it is tagged `research open`. Not yet vetted here: it may since have been solved, and its formal statement has not been reviewed against its description on this board.

## Description (from the source)

Determine the function assigning to each positive integer $n$ the least positive integer $m$
such that every finite locally free group scheme of rank $n$, over every commutative ring, is
killed by $m$. The value is $0$ if there is no such $m$, since `sInf ∅ = 0` in `ℕ`. As in
`killed_by_rank`, the rings and algebras are in `Type`.

Grothendieck asked whether this least exponent is $n$ itself. It is not, already for $n = 4$.
If some positive exponent kills every group scheme of rank $n$, then these exponents are the
multiples of the least one, so minimality for $\le$ agrees with minimality for divisibility.

## Formal statement (from the source)

The authoritative statement is the declaration `optimal_exponent` in the source file above, which may use definitions and notation from that file.

```lean
theorem optimal_exponent :
    ∀ n, sInf ((↑) '' {m | IsUniversalKillingExponent.{0, 0} n m} : Set ℕ) = optimal_exponent.answer
      n
```

## Success test

Prove the statement, or prove its negation. The proof must compile against the source file at commit `9097e2f90e66d2f6244209cb1c07f7120d17ec53` with toolchain `leanprover/lean4:v4.33.1`, contain no `sorry`, and use no axioms beyond `propext`, `Classical.choice` and `Quot.sound`. `native_decide` is not allowed. Three verifiers, each on a different model, must each check it (see `docs/build-brief.md` §6).

## Vetting checklist (to promote from `unvetted` to `open`)

- [ ] Still open: no published solution found (record the search).
- [ ] The formal statement says what the description says (meaning review, three reviewers on different models).
- [ ] No lab needed (always true for this kind).
