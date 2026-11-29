---
id: fc-greensopenproblems-green-74-variants-large
title: "Ben Green's Open Problem 74: Green74.green_74.variants.large"
field: math
subfield: "combinatorics; convex and discrete geometry"
kind: proof
task: prove-or-disprove
checker: "Lean 4 + Mathlib at the formal-conjectures pin (leanprover/lean4:v4.33.1)"
status: unvetted
review: pending
difficulty: unrated
agent_progress: unrated
source: google-deepmind/formal-conjectures
citation: "FormalConjectures/GreensOpenProblems/74.lean"
source_url: https://github.com/google-deepmind/formal-conjectures/blob/9097e2f90e66d2f6244209cb1c07f7120d17ec53/FormalConjectures/GreensOpenProblems/74.lean#L99
source_commit: 9097e2f90e66d2f6244209cb1c07f7120d17ec53
declaration: Green74.green_74.variants.large
license: "Apache-2.0 (statement and description copied unchanged; Copyright 2025-2026 The Formal Conjectures Authors)"
---

# Ben Green's Open Problem 74: Green74.green_74.variants.large

Imported from [formal-conjectures](https://github.com/google-deepmind/formal-conjectures/blob/9097e2f90e66d2f6244209cb1c07f7120d17ec53/FormalConjectures/GreensOpenProblems/74.lean#L99), where it is tagged `research open`. Not yet vetted here: it may since have been solved, and its formal statement has not been reviewed against its description on this board.

## Description

[Gr24] writes: "I do not know if there can be such a set of size $N^{d-100}$." We read this as
the question whether, for every $d$, $f(d, N) \ge N^{d - 100}$ for all sufficiently large $N$.

The exponent uses truncated subtraction, so the case $d \le 100$ is trivial. For $d \ge 2$,
$[N]^d$ is covered by $N^{d-2}$ parallel coordinate $2$-planes, so $f(d, N) \le 4N^{d-2}$; the
question is whether the loss in the exponent can be kept at $100$ for every $d$ (Green's $100$
presumably stands for an absolute constant).

## Formal statement (from the source)

The authoritative statement is the declaration `Green74.green_74.variants.large` in the source file above, which may use definitions and notation from that file.

```lean
theorem green_74.variants.large :
    ∀ d : ℕ, ∀ᶠ N in atTop, N ^ (d - 100) ≤ maxNoFiveCoplanar d N
```

## Success test

Prove the statement, or prove its negation. The proof must compile against the source file at commit `9097e2f90e66d2f6244209cb1c07f7120d17ec53` with toolchain `leanprover/lean4:v4.33.1`, contain no `sorry`, and use no axioms beyond `propext`, `Classical.choice` and `Quot.sound`. `native_decide` is not allowed. Three verifiers, each on a different model, must each check it (see `docs/build-brief.md` §6).

## Vetting checklist (to promote from `unvetted` to `open`)

- [ ] Still open: no published solution found (record the search).
- [ ] The formal statement says what the description says (meaning review, three reviewers on different models).
- [ ] The success test cannot be met trivially (for a value question, the answer rule above holds).
- [ ] No lab needed (always true for this kind).
