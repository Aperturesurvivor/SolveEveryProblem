---
id: fc-wikipedia-ellipticcurverank-goldfeld-conjecture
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
source_url: https://github.com/google-deepmind/formal-conjectures/blob/9097e2f90e66d2f6244209cb1c07f7120d17ec53/FormalConjectures/Wikipedia/EllipticCurveRank.lean#L192
source_commit: 9097e2f90e66d2f6244209cb1c07f7120d17ec53
declaration: goldfeld_conjecture
license: Apache-2.0 (statement and description copied unchanged; Copyright The Formal Conjectures Authors)
---

# Some conjectures about ranks of elliptic curves over ℚ

Imported from [formal-conjectures](https://github.com/google-deepmind/formal-conjectures/blob/9097e2f90e66d2f6244209cb1c07f7120d17ec53/FormalConjectures/Wikipedia/EllipticCurveRank.lean#L192), where it is tagged `research open`. Not yet vetted here: it may since have been solved, and its formal statement has not been reviewed against its description on this board.

## Description (from the source)

**Goldfeld's conjecture** ([Goldfeld1979], Conjecture B), in the form stated in the
introduction of [Smith2025]: when the quadratic twists $E^d$ of an elliptic curve $E$ over
$\mathbb{Q}$ are ordered by $|d|$, 50% of them have rank $0$ and 50% have rank $1$. See
`goldfeld_conjecture.variants.two_le` for the remaining case $2 \leq r$.

Goldfeld states the conjecture for the analytic rank of $E^d$, which the Birch and
Swinnerton-Dyer conjecture predicts is equal to the Mordell–Weil rank used here. Corollary 1.2
of [Smith2025] proves that the Birch and Swinnerton-Dyer conjecture for the quadratic twist
family of $E$ implies Goldfeld's conjecture for $E$.

## Formal statement (from the source)

The authoritative statement is the declaration `goldfeld_conjecture` in the source file above, which may use definitions and notation from that file.

```lean
theorem goldfeld_conjecture (E : RatEllipticCurve) (r : ℕ) (hr : r = 0 ∨ r = 1) :
    atTop.Tendsto
      (fun H ↦ ({d ∈ twistIndexLE H | E.twistRank d = r}.ncard / (twistIndexLE H).ncard : ℝ))
      (𝓝 (1 / 2))
```

## Success test

Prove the statement, or prove its negation. The proof must compile against the source file at commit `9097e2f90e66d2f6244209cb1c07f7120d17ec53` with toolchain `leanprover/lean4:v4.33.1`, contain no `sorry`, and use no axioms beyond `propext`, `Classical.choice` and `Quot.sound`. `native_decide` is not allowed. Three verifiers, each on a different model, must each check it (see `docs/build-brief.md` §6).

## Vetting checklist (to promote from `unvetted` to `open`)

- [ ] Still open: no published solution found (record the search).
- [ ] The formal statement says what the description says (meaning review, three reviewers on different models).
- [ ] No lab needed (always true for this kind).
