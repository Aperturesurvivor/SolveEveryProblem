---
id: fc-greensopenproblems-green-74
title: "Ben Green's Open Problem 74"
field: math
subfield: "combinatorics; convex and discrete geometry"
kind: proof
checker: "Lean 4 + Mathlib at the formal-conjectures pin (leanprover/lean4:v4.33.1)"
status: unvetted
review: pending
difficulty: unrated
agent_progress: unrated
source: google-deepmind/formal-conjectures
source_url: https://github.com/google-deepmind/formal-conjectures/blob/9097e2f90e66d2f6244209cb1c07f7120d17ec53/FormalConjectures/GreensOpenProblems/74.lean#L72
source_commit: 9097e2f90e66d2f6244209cb1c07f7120d17ec53
declaration: green_74
license: Apache-2.0 (statement and description copied unchanged; Copyright The Formal Conjectures Authors)
---

# Ben Green's Open Problem 74

Imported from [formal-conjectures](https://github.com/google-deepmind/formal-conjectures/blob/9097e2f90e66d2f6244209cb1c07f7120d17ec53/FormalConjectures/GreensOpenProblems/74.lean#L72), where it is tagged `research open`. Not yet vetted here: it may since have been solved, and its formal statement has not been reviewed against its description on this board.

## Description (from the source)

What is the largest subset of $[N]^d$ with no $5$ points on a $2$-plane?

Here $[N] = \{1, \dots, N\}$ as in [Gr24], and a $2$-plane is a $2$-dimensional affine subspace of
$\mathbb{R}^d$. We ask for the size $f(d, N)$ of a largest such subset (`maxNoFiveCoplanar`) as a
function of $d$ and $N$; for its order of growth in $N$ see `green_74.variants.order`. For
$d \le 2$ any $5$ points are coplanar, so then $f(d, N) \le 4$.

## Formal statement (from the source)

The authoritative statement is the declaration `green_74` in the source file above, which may use definitions and notation from that file.

```lean
theorem green_74 : ∀ d N : ℕ, maxNoFiveCoplanar d N = green_74.answer d N
```

## Success test

Prove the statement, or prove its negation. The proof must compile against the source file at commit `9097e2f90e66d2f6244209cb1c07f7120d17ec53` with toolchain `leanprover/lean4:v4.33.1`, contain no `sorry`, and use no axioms beyond `propext`, `Classical.choice` and `Quot.sound`. `native_decide` is not allowed. Three verifiers, each on a different model, must each check it (see `docs/build-brief.md` §6).

## Vetting checklist (to promote from `unvetted` to `open`)

- [ ] Still open: no published solution found (record the search).
- [ ] The formal statement says what the description says (meaning review, three reviewers on different models).
- [ ] No lab needed (always true for this kind).
