---
id: fc-wikipedia-ellipticcurverank-rank-height-count-asymptotic
title: "Some conjectures about ranks of elliptic curves over ℚ"
field: math
subfield: "number theory; algebraic geometry"
kind: proof
checker: "Lean 4 + Mathlib at the formal-conjectures pin (leanprover/lean4:v4.33.1)"
status: unvetted
review: pending
difficulty: unrated
agent_progress: unrated
source: google-deepmind/formal-conjectures
source_url: https://github.com/google-deepmind/formal-conjectures/blob/9097e2f90e66d2f6244209cb1c07f7120d17ec53/FormalConjectures/Wikipedia/EllipticCurveRank.lean#L255
source_commit: 9097e2f90e66d2f6244209cb1c07f7120d17ec53
declaration: rank_height_count_asymptotic
license: Apache-2.0 (statement and description copied unchanged; Copyright The Formal Conjectures Authors)
---

# Some conjectures about ranks of elliptic curves over ℚ

Imported from [formal-conjectures](https://github.com/google-deepmind/formal-conjectures/blob/9097e2f90e66d2f6244209cb1c07f7120d17ec53/FormalConjectures/Wikipedia/EllipticCurveRank.lean#L255), where it is tagged `research open`. Not yet vetted here: it may since have been solved, and its formal statement has not been reviewed against its description on this board.

## Description (from the source)

[PPVW2016] 8.2(b): for 1 ≤ r ≤ 20, the number of elliptic curves over ℚ with rank at least
`r` and naïve height at most `H` is asymptotically `H ^ ((21 - r) / 24 + o(1))`.
Note: ℰ_H in 8.2(b) should be ℰ_{≤H}, see the statement of Theorem 7.3.3.
When `r = 1`, the exponent is `20 / 24 = 5 / 6`, which agrees with the exponent in
`card_heightLE_div_pow_five_div_six_tensto` and is consistent with
`half_rank_zero_and_half_rank_one`.
The equality is asserted only for large `H`, matching the `o(1)` above: it cannot hold
at small `H`, because `heightLE H` is empty for `H ≤ 3` (`naiveHeight E ≤ 3` forces
`A = B = 0`, which both `Δ_ne_zero` and `reduced` exclude) and consists only of the two
rank-zero curves `y² = x³ ± x` for `4 ≤ H ≤ 26`, while the right hand side is
`Real.rpow` and hence strictly positive.

## Formal statement (from the source)

The authoritative statement is the declaration `rank_height_count_asymptotic` in the source file above, which may use definitions and notation from that file.

```lean
theorem rank_height_count_asymptotic (r : ℕ) (h₁ : 1 ≤ r) (h₂ : r ≤ 20) :
    ∃ f : ℕ → ℝ, atTop.Tendsto f (𝓝 0) ∧
      ∀ᶠ H : ℕ in atTop,
        {E ∈ heightLE H | r ≤ E.rank}.ncard = (H : ℝ) ^ ((21 - r) / 24 + f H)
```

## Success test

Prove the statement, or prove its negation. The proof must compile against the source file at commit `9097e2f90e66d2f6244209cb1c07f7120d17ec53` with toolchain `leanprover/lean4:v4.33.1`, contain no `sorry`, and use no axioms beyond `propext`, `Classical.choice` and `Quot.sound`. `native_decide` is not allowed. Three verifiers, each on a different model, must each check it (see `docs/build-brief.md` §6).

## Vetting checklist (to promote from `unvetted` to `open`)

- [ ] Still open: no published solution found (record the search).
- [ ] The formal statement says what the description says (meaning review, three reviewers on different models).
- [ ] No lab needed (always true for this kind).
