---
id: fc-arxiv-tensorrank-ismaxrank-cube
title: "Generic and maximal rank of 3-tensors"
field: math
subfield: "linear algebra"
kind: proof
checker: "Lean 4 + Mathlib at the formal-conjectures pin (leanprover/lean4:v4.33.1)"
status: unvetted
review: pending
difficulty: unrated
agent_progress: unrated
source: google-deepmind/formal-conjectures
source_url: https://github.com/google-deepmind/formal-conjectures/blob/9097e2f90e66d2f6244209cb1c07f7120d17ec53/FormalConjectures/Arxiv/0805.3777/TensorRank.lean#L360
source_commit: 9097e2f90e66d2f6244209cb1c07f7120d17ec53
declaration: isMaxRank_cube
license: Apache-2.0 (statement and description copied unchanged; Copyright The Formal Conjectures Authors)
---

# Generic and maximal rank of 3-tensors

Imported from [formal-conjectures](https://github.com/google-deepmind/formal-conjectures/blob/9097e2f90e66d2f6244209cb1c07f7120d17ec53/FormalConjectures/Arxiv/0805.3777/TensorRank.lean#L360), where it is tagged `research open`. Not yet vetted here: it may since have been solved, and its formal statement has not been reviewed against its description on this board.

## Description (from the source)

**Open problem.** Determine the maximal rank of a complex $n \times n \times n$ tensor. No formula
is known: for $n = 1, 2, 3$ the values are `1`, `3` and `5`, while for $4 \leq n \leq 7$ only
the bounds in `isMaxRank_cube_bounds`, such as $7 \leq \operatorname{mrank}(4,4,4) \leq 10$,
are available [BFZ24, (4.25)-(4.28)].

## Formal statement (from the source)

The authoritative statement is the declaration `isMaxRank_cube` in the source file above, which may use definitions and notation from that file.

```lean
theorem isMaxRank_cube {n : ℕ} (hn : 1 ≤ n) :
    IsMaxRank [n, n, n] (isMaxRank_cube.answer n)
```

## Success test

Prove the statement, or prove its negation. The proof must compile against the source file at commit `9097e2f90e66d2f6244209cb1c07f7120d17ec53` with toolchain `leanprover/lean4:v4.33.1`, contain no `sorry`, and use no axioms beyond `propext`, `Classical.choice` and `Quot.sound`. `native_decide` is not allowed. Three verifiers, each on a different model, must each check it (see `docs/build-brief.md` §6).

## Vetting checklist (to promote from `unvetted` to `open`)

- [ ] Still open: no published solution found (record the search).
- [ ] The formal statement says what the description says (meaning review, three reviewers on different models).
- [ ] No lab needed (always true for this kind).
