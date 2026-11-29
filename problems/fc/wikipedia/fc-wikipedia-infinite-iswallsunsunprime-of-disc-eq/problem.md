---
id: fc-wikipedia-infinite-iswallsunsunprime-of-disc-eq
title: "Infinitude of Wall–Sun–Sun primes: WallSunSun.infinite_isWallSunSunPrime_of_disc_eq"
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
citation: "FormalConjectures/Wikipedia/WallSunSun.lean"
source_url: https://github.com/google-deepmind/formal-conjectures/blob/9097e2f90e66d2f6244209cb1c07f7120d17ec53/FormalConjectures/Wikipedia/WallSunSun.lean#L214
source_commit: 9097e2f90e66d2f6244209cb1c07f7120d17ec53
declaration: WallSunSun.infinite_isWallSunSunPrime_of_disc_eq
license: "Apache-2.0 (Lean statement only; Copyright 2025-2026 The Formal Conjectures Authors). Description not copied (may quote Wikipedia, CC BY-SA 4.0)"
---

# Infinitude of Wall–Sun–Sun primes: WallSunSun.infinite_isWallSunSunPrime_of_disc_eq

Imported from [formal-conjectures](https://github.com/google-deepmind/formal-conjectures/blob/9097e2f90e66d2f6244209cb1c07f7120d17ec53/FormalConjectures/Wikipedia/WallSunSun.lean#L214), where it is tagged `research open`. Not yet vetted here: it may since have been solved, and its formal statement has not been reviewed against its description on this board.

## Description

Not copied: the description in the source may quote Wikipedia, whose text is CC BY-SA 4.0 (share-alike). Read it in the source file linked above, which also names the Wikipedia article.

## Formal statement (from the source)

The authoritative statement is the declaration `WallSunSun.infinite_isWallSunSunPrime_of_disc_eq` in the source file above, which may use definitions and notation from that file.

```lean
theorem infinite_isWallSunSunPrime_of_disc_eq {K : Type*} [Field K] [NumberField K]
    [IsQuadraticExtension ℚ K] [IsTotallyReal K] {D : ℤ} (hD : discr K = D) :
    {p : ℕ | p.Prime ∧ Odd p ∧ ¬ (p : ℤ) ∣ D ∧ ∀ ε : (𝓞 K)ˣ,
      (p : 𝓞 K) ^ 2 ∣ (ε : 𝓞 K) ^ (if J(D | p) = 1 then p - 1 else 2 * p + 2) - 1}.Infinite
```

## Success test

Prove the statement, or prove its negation. The proof must compile against the source file at commit `9097e2f90e66d2f6244209cb1c07f7120d17ec53` with toolchain `leanprover/lean4:v4.33.1`, contain no `sorry`, and use no axioms beyond `propext`, `Classical.choice` and `Quot.sound`. `native_decide` is not allowed. Three verifiers, each on a different model, must each check it (see `docs/build-brief.md` §6).

## Vetting checklist (to promote from `unvetted` to `open`)

- [ ] Still open: no published solution found (record the search).
- [ ] The formal statement says what the description says (meaning review, three reviewers on different models).
- [ ] The success test cannot be met trivially (for a value question, the answer rule above holds).
- [ ] No lab needed (always true for this kind).
