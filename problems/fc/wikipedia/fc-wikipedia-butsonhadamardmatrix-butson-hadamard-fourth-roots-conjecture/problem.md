---
id: fc-wikipedia-butsonhadamardmatrix-butson-hadamard-fourth-roots-conjecture
title: "Butson-type Hadamard matrices"
field: math
subfield: "combinatorics; linear algebra"
kind: proof
checker: "Lean 4 + Mathlib at the formal-conjectures pin (leanprover/lean4:v4.33.1)"
status: unvetted
review: pending
difficulty: unrated
agent_progress: unrated
source: google-deepmind/formal-conjectures
source_url: https://github.com/google-deepmind/formal-conjectures/blob/9097e2f90e66d2f6244209cb1c07f7120d17ec53/FormalConjectures/Wikipedia/ButsonHadamardMatrix.lean#L130
source_commit: 9097e2f90e66d2f6244209cb1c07f7120d17ec53
declaration: butson_hadamard_fourth_roots_conjecture
license: Apache-2.0 (statement and description copied unchanged; Copyright The Formal Conjectures Authors)
---

# Butson-type Hadamard matrices

Imported from [formal-conjectures](https://github.com/google-deepmind/formal-conjectures/blob/9097e2f90e66d2f6244209cb1c07f7120d17ec53/FormalConjectures/Wikipedia/ButsonHadamardMatrix.lean#L130), where it is tagged `research open`. Not yet vetted here: it may since have been solved, and its formal statement has not been reviewed against its description on this board.

## Description (from the source)

**Complex Hadamard conjecture for fourth roots of unity** [Tu70, dLF11]: for every integer
$m \ge 1$, there exists a $2m \times 2m$ Butson-type Hadamard matrix $H(4, 2m)$ with entries in
$\{1, -1, i, -i\}$.

This quaternary conjecture comes from [Tu70, dLF11] (rather than the Wikipedia page above). By
Turyn's doubling construction [Tu70], an $H(4, 2m)$ matrix yields a real Hadamard matrix
$H(2, 4m)$, so this conjecture implies Hadamard's conjecture.

## Formal statement (from the source)

The authoritative statement is the declaration `butson_hadamard_fourth_roots_conjecture` in the source file above, which may use definitions and notation from that file.

```lean
theorem butson_hadamard_fourth_roots_conjecture (m : ℕ) (hm : 1 ≤ m) :
    ∃ M, IsButsonHadamard (n := 2 * m) 4 M
```

## Success test

Prove the statement, or prove its negation. The proof must compile against the source file at commit `9097e2f90e66d2f6244209cb1c07f7120d17ec53` with toolchain `leanprover/lean4:v4.33.1`, contain no `sorry`, and use no axioms beyond `propext`, `Classical.choice` and `Quot.sound`. `native_decide` is not allowed. Three verifiers, each on a different model, must each check it (see `docs/build-brief.md` §6).

## Vetting checklist (to promote from `unvetted` to `open`)

- [ ] Still open: no published solution found (record the search).
- [ ] The formal statement says what the description says (meaning review, three reviewers on different models).
- [ ] No lab needed (always true for this kind).
