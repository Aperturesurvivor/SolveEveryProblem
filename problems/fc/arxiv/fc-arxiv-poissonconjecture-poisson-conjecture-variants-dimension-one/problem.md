---
id: fc-arxiv-poissonconjecture-poisson-conjecture-variants-dimension-one
title: "The Poisson Conjecture: Arxiv.«math.0608009».poisson_conjecture.variants.dimension_one"
field: math
subfield: "algebraic geometry; nonassociative rings"
kind: proof
task: prove-or-disprove
checker: "Lean 4 + Mathlib at the formal-conjectures pin (leanprover/lean4:v4.33.1)"
status: unvetted
review: pending
difficulty: unrated
agent_progress: unrated
source: google-deepmind/formal-conjectures
citation: "FormalConjectures/Arxiv/math.0608009/PoissonConjecture.lean"
source_url: https://github.com/google-deepmind/formal-conjectures/blob/9097e2f90e66d2f6244209cb1c07f7120d17ec53/FormalConjectures/Arxiv/math.0608009/PoissonConjecture.lean#L134
source_commit: 9097e2f90e66d2f6244209cb1c07f7120d17ec53
declaration: Arxiv.«math.0608009».poisson_conjecture.variants.dimension_one
license: "Apache-2.0 (statement and description copied unchanged; Copyright 2025-2026 The Formal Conjectures Authors)"
---

# The Poisson Conjecture: Arxiv.«math.0608009».poisson_conjecture.variants.dimension_one

Imported from [formal-conjectures](https://github.com/google-deepmind/formal-conjectures/blob/9097e2f90e66d2f6244209cb1c07f7120d17ec53/FormalConjectures/Arxiv/math.0608009/PoissonConjecture.lean#L134), where it is tagged `research open`. Not yet vetted here: it may since have been solved, and its formal statement has not been reviewed against its description on this board.

## Description

The Poisson Conjecture in dimension $1$ ($PC_1$) is open. By [AvdE07], Theorem 7, it is
implied by the Jacobian conjecture in dimension $2$ (Keller's original problem, open) and
implies the Dixmier conjecture for the first Weyl algebra (Problem 1 of Dixmier (1968),
open).

## Formal statement (from the source)

The authoritative statement is the declaration `Arxiv.«math.0608009».poisson_conjecture.variants.dimension_one` in the source file above, which may use definitions and notation from that file.

```lean
theorem poisson_conjecture.variants.dimension_one : PoissonConjectureFor K 1
```

## Success test

Prove the statement, or prove its negation. The proof must compile against the source file at commit `9097e2f90e66d2f6244209cb1c07f7120d17ec53` with toolchain `leanprover/lean4:v4.33.1`, contain no `sorry`, and use no axioms beyond `propext`, `Classical.choice` and `Quot.sound`. `native_decide` is not allowed. Three verifiers, each on a different model, must each check it (see `docs/build-brief.md` §6).

## Vetting checklist (to promote from `unvetted` to `open`)

- [ ] Still open: no published solution found (record the search).
- [ ] The formal statement says what the description says (meaning review, three reviewers on different models).
- [ ] The success test cannot be met trivially (for a value question, the answer rule above holds).
- [ ] No lab needed (always true for this kind).
