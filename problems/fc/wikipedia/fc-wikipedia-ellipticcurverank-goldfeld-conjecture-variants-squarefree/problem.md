---
id: fc-wikipedia-ellipticcurverank-goldfeld-conjecture-variants-squarefree
title: "Some conjectures about ranks of elliptic curves over ℚ: goldfeld_conjecture.variants.squarefree"
field: math
subfield: "number theory; algebraic geometry"
kind: proof
checker: "Lean 4 + Mathlib at the formal-conjectures pin (leanprover/lean4:v4.33.1)"
status: unvetted
review: pending
difficulty: unrated
agent_progress: unrated
source: google-deepmind/formal-conjectures
source_url: https://github.com/google-deepmind/formal-conjectures/blob/9097e2f90e66d2f6244209cb1c07f7120d17ec53/FormalConjectures/Wikipedia/EllipticCurveRank.lean#L220
source_commit: 9097e2f90e66d2f6244209cb1c07f7120d17ec53
declaration: goldfeld_conjecture.variants.squarefree
license: Apache-2.0 (statement and description copied unchanged; Copyright The Formal Conjectures Authors)
---

# Some conjectures about ranks of elliptic curves over ℚ: goldfeld_conjecture.variants.squarefree

Imported from [formal-conjectures](https://github.com/google-deepmind/formal-conjectures/blob/9097e2f90e66d2f6244209cb1c07f7120d17ec53/FormalConjectures/Wikipedia/EllipticCurveRank.lean#L220), where it is tagged `research open`. Not yet vetted here: it may since have been solved, and its formal statement has not been reviewed against its description on this board.

## Description (from the source)

Goldfeld's conjecture with $d$ restricted to squarefree integers, which is how it is usually
stated informally: 50% of the quadratic twists of $E$ have rank $0$ and 50% have rank $1$. The
twist $E^d$ only depends on the class of $d$ modulo nonzero rational squares, and the squarefree
integers are a system of representatives of these classes. (They need not give pairwise
non-isomorphic curves: if $B = 0$ then $E^{-d} = E^d$.)

## Formal statement (from the source)

The authoritative statement is the declaration `goldfeld_conjecture.variants.squarefree` in the source file above, which may use definitions and notation from that file.

```lean
theorem goldfeld_conjecture.variants.squarefree (E : RatEllipticCurve) (r : ℕ)
    (hr : r = 0 ∨ r = 1) :
    atTop.Tendsto
      (fun H ↦ ({d ∈ twistIndexLE H | Squarefree d ∧ E.twistRank d = r}.ncard /
        {d ∈ twistIndexLE H | Squarefree d}.ncard : ℝ))
      (𝓝 (1 / 2))
```

## Success test

Prove the statement, or prove its negation. The proof must compile against the source file at commit `9097e2f90e66d2f6244209cb1c07f7120d17ec53` with toolchain `leanprover/lean4:v4.33.1`, contain no `sorry`, and use no axioms beyond `propext`, `Classical.choice` and `Quot.sound`. `native_decide` is not allowed. Three verifiers, each on a different model, must each check it (see `docs/build-brief.md` §6).

## Vetting checklist (to promote from `unvetted` to `open`)

- [ ] Still open: no published solution found (record the search).
- [ ] The formal statement says what the description says (meaning review, three reviewers on different models).
- [ ] No lab needed (always true for this kind).
