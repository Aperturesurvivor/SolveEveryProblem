---
id: fc-wikipedia-almostperfectnumbers-exists-almost-perfect-not-power-of-two
title: "Non-Power-of-2 Almost Perfect Numbers Conjecture"
field: math
subfield: "number theory"
kind: proof
checker: "Lean 4 + Mathlib at the formal-conjectures pin (leanprover/lean4:v4.33.1)"
status: unvetted
review: pending
difficulty: unrated
agent_progress: unrated
source: google-deepmind/formal-conjectures
source_url: https://github.com/google-deepmind/formal-conjectures/blob/9097e2f90e66d2f6244209cb1c07f7120d17ec53/FormalConjectures/Wikipedia/AlmostPerfectNumbers.lean#L47
source_commit: 9097e2f90e66d2f6244209cb1c07f7120d17ec53
declaration: exists_almost_perfect_not_power_of_two
license: Apache-2.0 (statement and description copied unchanged; Copyright The Formal Conjectures Authors)
---

# Non-Power-of-2 Almost Perfect Numbers Conjecture

Imported from [formal-conjectures](https://github.com/google-deepmind/formal-conjectures/blob/9097e2f90e66d2f6244209cb1c07f7120d17ec53/FormalConjectures/Wikipedia/AlmostPerfectNumbers.lean#L47), where it is tagged `research open`. Not yet vetted here: it may since have been solved, and its formal statement has not been reviewed against its description on this board.

## Description (from the source)

**Non-Power-of-2 Almost Perfect Numbers Conjecture.**
Does there exist an almost perfect number that is not a power of 2?

## Formal statement (from the source)

The authoritative statement is the declaration `exists_almost_perfect_not_power_of_two` in the source file above, which may use definitions and notation from that file.

```lean
theorem exists_almost_perfect_not_power_of_two :
    ∃ n : ℕ, AlmostPerfect n ∧ ¬ ∃ k : ℕ, n = 2^k
```

## Success test

Prove the statement, or prove its negation. The proof must compile against the source file at commit `9097e2f90e66d2f6244209cb1c07f7120d17ec53` with toolchain `leanprover/lean4:v4.33.1`, contain no `sorry`, and use no axioms beyond `propext`, `Classical.choice` and `Quot.sound`. `native_decide` is not allowed. Three verifiers, each on a different model, must each check it (see `docs/build-brief.md` §6).

## Vetting checklist (to promote from `unvetted` to `open`)

- [ ] Still open: no published solution found (record the search).
- [ ] The formal statement says what the description says (meaning review, three reviewers on different models).
- [ ] No lab needed (always true for this kind).
