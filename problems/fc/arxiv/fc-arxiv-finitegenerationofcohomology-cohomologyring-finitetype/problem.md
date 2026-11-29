---
id: fc-arxiv-finitegenerationofcohomology-cohomologyring-finitetype
title: "Finite generation of the cohomology of finite-dimensional Hopf algebras: HopfAlgebraCohomology.cohomologyRing_finiteType"
field: math
subfield: "rings; category theory"
kind: proof
task: prove-or-disprove
checker: "Lean 4 + Mathlib at the formal-conjectures pin (leanprover/lean4:v4.33.1)"
status: unvetted
review: pending
difficulty: unrated
agent_progress: unrated
source: google-deepmind/formal-conjectures
citation: "FormalConjectures/Arxiv/math.0301027/FiniteGenerationOfCohomology.lean"
source_url: https://github.com/google-deepmind/formal-conjectures/blob/9097e2f90e66d2f6244209cb1c07f7120d17ec53/FormalConjectures/Arxiv/math.0301027/FiniteGenerationOfCohomology.lean#L96
source_commit: 9097e2f90e66d2f6244209cb1c07f7120d17ec53
declaration: HopfAlgebraCohomology.cohomologyRing_finiteType
license: "Apache-2.0 (statement and description copied unchanged; Copyright 2025-2026 The Formal Conjectures Authors)"
---

# Finite generation of the cohomology of finite-dimensional Hopf algebras: HopfAlgebraCohomology.cohomologyRing_finiteType

Imported from [formal-conjectures](https://github.com/google-deepmind/formal-conjectures/blob/9097e2f90e66d2f6244209cb1c07f7120d17ec53/FormalConjectures/Arxiv/math.0301027/FiniteGenerationOfCohomology.lean#L96), where it is tagged `research open`. Not yet vetted here: it may since have been solved, and its formal statement has not been reviewed against its description on this board.

## Description

**Finite generation conjecture** (Etingof–Ostrik, Conjecture 2.18, algebra part).
For every finite-dimensional Hopf algebra $A$ over a field $k$, the cohomology ring
$H^*(A, k) = \mathrm{Ext}^*_A(k, k)$ is a finitely generated $k$-algebra.

## Formal statement (from the source)

The authoritative statement is the declaration `HopfAlgebraCohomology.cohomologyRing_finiteType` in the source file above, which may use definitions and notation from that file.

```lean
theorem cohomologyRing_finiteType : Algebra.FiniteType k (cohomologyRing k A)
```

## Success test

Prove the statement, or prove its negation. The proof must compile against the source file at commit `9097e2f90e66d2f6244209cb1c07f7120d17ec53` with toolchain `leanprover/lean4:v4.33.1`, contain no `sorry`, and use no axioms beyond `propext`, `Classical.choice` and `Quot.sound`. `native_decide` is not allowed. Three verifiers, each on a different model, must each check it (see `docs/build-brief.md` §6).

## Vetting checklist (to promote from `unvetted` to `open`)

- [ ] Still open: no published solution found (record the search).
- [ ] The formal statement says what the description says (meaning review, three reviewers on different models).
- [ ] The success test cannot be met trivially (for a value question, the answer rule above holds).
- [ ] No lab needed (always true for this kind).
