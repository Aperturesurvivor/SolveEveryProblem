---
id: fc-wikipedia-transcendental-pi-pow-pi-pow-pi-pow-pi-not-integer
title: "Open questions on transcendence of numbers"
field: math
subfield: "number theory; special functions"
kind: proof
checker: "Lean 4 + Mathlib at the formal-conjectures pin (leanprover/lean4:v4.33.1)"
status: unvetted
review: pending
difficulty: unrated
agent_progress: unrated
source: google-deepmind/formal-conjectures
source_url: https://github.com/google-deepmind/formal-conjectures/blob/9097e2f90e66d2f6244209cb1c07f7120d17ec53/FormalConjectures/Wikipedia/Transcendental.lean#L104
source_commit: 9097e2f90e66d2f6244209cb1c07f7120d17ec53
declaration: pi_pow_pi_pow_pi_pow_pi_not_integer
license: Apache-2.0 (statement and description copied unchanged; Copyright The Formal Conjectures Authors)
---

# Open questions on transcendence of numbers

Imported from [formal-conjectures](https://github.com/google-deepmind/formal-conjectures/blob/9097e2f90e66d2f6244209cb1c07f7120d17ec53/FormalConjectures/Wikipedia/Transcendental.lean#L104), where it is tagged `research open`. Not yet vetted here: it may since have been solved, and its formal statement has not been reviewed against its description on this board.

## Description (from the source)

$\pi^{\pi^{\pi^\pi}}$ is not an integer.

This would follow from $\pi^{\pi^{\pi^\pi}}$ being transcendental,
but this formulation is of interest in its own right,
as it could in principle be proven by direct computation.

*Reference:* [YouTube](https://www.youtube.com/watch?v=BdHFLfv-ThQ)

## Formal statement (from the source)

The authoritative statement is the declaration `pi_pow_pi_pow_pi_pow_pi_not_integer` in the source file above, which may use definitions and notation from that file.

```lean
theorem pi_pow_pi_pow_pi_pow_pi_not_integer : ¬ ∃ (n : ℤ), π ^ π ^ π ^ π = n
```

## Success test

Prove the statement, or prove its negation. The proof must compile against the source file at commit `9097e2f90e66d2f6244209cb1c07f7120d17ec53` with toolchain `leanprover/lean4:v4.33.1`, contain no `sorry`, and use no axioms beyond `propext`, `Classical.choice` and `Quot.sound`. `native_decide` is not allowed. Three verifiers, each on a different model, must each check it (see `docs/build-brief.md` §6).

## Vetting checklist (to promote from `unvetted` to `open`)

- [ ] Still open: no published solution found (record the search).
- [ ] The formal statement says what the description says (meaning review, three reviewers on different models).
- [ ] No lab needed (always true for this kind).
