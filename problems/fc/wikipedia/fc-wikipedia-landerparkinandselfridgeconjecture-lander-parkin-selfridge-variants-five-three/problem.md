---
id: fc-wikipedia-landerparkinandselfridgeconjecture-lander-parkin-selfridge-variants-five-three
title: "Lander, Parkin, and Selfridge Conjecture: lander_parkin_selfridge.variants.five_three"
field: math
subfield: "number theory"
kind: proof
checker: "Lean 4 + Mathlib at the formal-conjectures pin (leanprover/lean4:v4.33.1)"
status: unvetted
review: pending
difficulty: unrated
agent_progress: unrated
source: google-deepmind/formal-conjectures
source_url: https://github.com/google-deepmind/formal-conjectures/blob/9097e2f90e66d2f6244209cb1c07f7120d17ec53/FormalConjectures/Wikipedia/LanderParkinAndSelfridgeConjecture.lean#L56
source_commit: 9097e2f90e66d2f6244209cb1c07f7120d17ec53
declaration: lander_parkin_selfridge.variants.five_three
license: Apache-2.0 (statement and description copied unchanged; Copyright The Formal Conjectures Authors)
---

# Lander, Parkin, and Selfridge Conjecture: lander_parkin_selfridge.variants.five_three

Imported from [formal-conjectures](https://github.com/google-deepmind/formal-conjectures/blob/9097e2f90e66d2f6244209cb1c07f7120d17ec53/FormalConjectures/Wikipedia/LanderParkinAndSelfridgeConjecture.lean#L56), where it is tagged `research open`. Not yet vetted here: it may since have been solved, and its formal statement has not been reviewed against its description on this board.

## Description (from the source)

Special case of the Lander–Parkin–Selfridge conjecture: there is no solution in positive
integers to
$$x_1^5 + x_2^5 + x_3^5 = y^5.$$
That is, for all $x_1, x_2, x_3, y \in \mathbb{N}$ with $x_1, x_2, x_3, y > 0$,
$$x_1^5 + x_2^5 + x_3^5 \neq y^5.$$
This corresponds to the case $k = 5$, $n = 3$, $m = 1$ of the general conjecture,
where $n + m = 4 < 5 = k$ would be required to yield a counterexample.

## Formal statement (from the source)

The authoritative statement is the declaration `lander_parkin_selfridge.variants.five_three` in the source file above, which may use definitions and notation from that file.

```lean
theorem lander_parkin_selfridge.variants.five_three :
    ∀ x₁ x₂ x₃ y : ℕ,
      0 < x₁ → 0 < x₂ → 0 < x₃ → 0 < y →
      x₁ ^ 5 + x₂ ^ 5 + x₃ ^ 5 ≠ y ^ 5
```

## Success test

Prove the statement, or prove its negation. The proof must compile against the source file at commit `9097e2f90e66d2f6244209cb1c07f7120d17ec53` with toolchain `leanprover/lean4:v4.33.1`, contain no `sorry`, and use no axioms beyond `propext`, `Classical.choice` and `Quot.sound`. `native_decide` is not allowed. Three verifiers, each on a different model, must each check it (see `docs/build-brief.md` §6).

## Vetting checklist (to promote from `unvetted` to `open`)

- [ ] Still open: no published solution found (record the search).
- [ ] The formal statement says what the description says (meaning review, three reviewers on different models).
- [ ] No lab needed (always true for this kind).
