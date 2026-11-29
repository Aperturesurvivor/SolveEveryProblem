---
id: fc-wikipedia-primorialprime-infinitely-many-primorial-primes-variants-composite
title: "Infinitude of primorial primes: infinitely_many_primorial_primes.variants.composite"
field: math
subfield: "number theory"
kind: proof
checker: "Lean 4 + Mathlib at the formal-conjectures pin (leanprover/lean4:v4.33.1)"
status: unvetted
review: pending
difficulty: unrated
agent_progress: unrated
source: google-deepmind/formal-conjectures
source_url: https://github.com/google-deepmind/formal-conjectures/blob/9097e2f90e66d2f6244209cb1c07f7120d17ec53/FormalConjectures/Wikipedia/PrimorialPrime.lean#L133
source_commit: 9097e2f90e66d2f6244209cb1c07f7120d17ec53
declaration: infinitely_many_primorial_primes.variants.composite
license: Apache-2.0 (statement and description copied unchanged; Copyright The Formal Conjectures Authors)
---

# Infinitude of primorial primes: infinitely_many_primorial_primes.variants.composite

Imported from [formal-conjectures](https://github.com/google-deepmind/formal-conjectures/blob/9097e2f90e66d2f6244209cb1c07f7120d17ec53/FormalConjectures/Wikipedia/PrimorialPrime.lean#L133), where it is tagged `research open`. Not yet vetted here: it may since have been solved, and its formal statement has not been reviewed against its description on this board.

## Description (from the source)

Are infinitely many integers of the form $p_n\# \pm 1$ composite? This statement takes the
union over both signs ($m = p_n\# + 1$ or $m = p_n\# - 1$).

## Formal statement (from the source)

The authoritative statement is the declaration `infinitely_many_primorial_primes.variants.composite` in the source file above, which may use definitions and notation from that file.

```lean
theorem infinitely_many_primorial_primes.variants.composite :
    {m : ℕ | m.Composite ∧
      ∃ n : ℕ, m = EuclidNumbers.Euclid n ∨ m + 1 = Nat.kthPrimorial n}.Infinite
```

## Success test

Prove the statement, or prove its negation. The proof must compile against the source file at commit `9097e2f90e66d2f6244209cb1c07f7120d17ec53` with toolchain `leanprover/lean4:v4.33.1`, contain no `sorry`, and use no axioms beyond `propext`, `Classical.choice` and `Quot.sound`. `native_decide` is not allowed. Three verifiers, each on a different model, must each check it (see `docs/build-brief.md` §6).

## Vetting checklist (to promote from `unvetted` to `open`)

- [ ] Still open: no published solution found (record the search).
- [ ] The formal statement says what the description says (meaning review, three reviewers on different models).
- [ ] No lab needed (always true for this kind).
