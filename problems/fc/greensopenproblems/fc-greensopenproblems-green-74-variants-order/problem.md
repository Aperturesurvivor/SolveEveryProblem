---
id: fc-greensopenproblems-green-74-variants-order
title: "Ben Green's Open Problem 74: green_74.variants.order"
field: math
subfield: "combinatorics; convex and discrete geometry"
kind: proof
checker: "Lean 4 + Mathlib at the formal-conjectures pin (leanprover/lean4:v4.33.1)"
status: unvetted
review: pending
difficulty: unrated
agent_progress: unrated
source: google-deepmind/formal-conjectures
source_url: https://github.com/google-deepmind/formal-conjectures/blob/9097e2f90e66d2f6244209cb1c07f7120d17ec53/FormalConjectures/GreensOpenProblems/74.lean#L84
source_commit: 9097e2f90e66d2f6244209cb1c07f7120d17ec53
declaration: green_74.variants.order
license: Apache-2.0 (statement and description copied unchanged; Copyright The Formal Conjectures Authors)
---

# Ben Green's Open Problem 74: green_74.variants.order

Imported from [formal-conjectures](https://github.com/google-deepmind/formal-conjectures/blob/9097e2f90e66d2f6244209cb1c07f7120d17ec53/FormalConjectures/GreensOpenProblems/74.lean#L84), where it is tagged `research open`. Not yet vetted here: it may since have been solved, and its formal statement has not been reviewed against its description on this board.

## Description (from the source)

For fixed $d$, what is the order of magnitude of $f(d, N)$, the size of the largest subset of
$[N]^d$ with no $5$ points on a $2$-plane, as $N \to \infty$?

This asks for `green_74` up to constant factors that may depend on $d$.

## Formal statement (from the source)

The authoritative statement is the declaration `green_74.variants.order` in the source file above, which may use definitions and notation from that file.

```lean
theorem green_74.variants.order :
    ∀ d : ℕ, (fun N ↦ (maxNoFiveCoplanar d N : ℝ)) =Θ[atTop] green_74.variants.order.answer d
```

## Success test

Prove the statement, or prove its negation. The proof must compile against the source file at commit `9097e2f90e66d2f6244209cb1c07f7120d17ec53` with toolchain `leanprover/lean4:v4.33.1`, contain no `sorry`, and use no axioms beyond `propext`, `Classical.choice` and `Quot.sound`. `native_decide` is not allowed. Three verifiers, each on a different model, must each check it (see `docs/build-brief.md` §6).

## Vetting checklist (to promote from `unvetted` to `open`)

- [ ] Still open: no published solution found (record the search).
- [ ] The formal statement says what the description says (meaning review, three reviewers on different models).
- [ ] No lab needed (always true for this kind).
