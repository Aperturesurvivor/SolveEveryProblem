---
id: fc-arxiv-finitegenerationofcohomology-cohomology-finite
title: "Finite generation of the cohomology of finite-dimensional Hopf algebras: HopfAlgebraCohomology.cohomology_finite"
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
source_url: https://github.com/google-deepmind/formal-conjectures/blob/9097e2f90e66d2f6244209cb1c07f7120d17ec53/FormalConjectures/Arxiv/math.0301027/FiniteGenerationOfCohomology.lean#L104
source_commit: 9097e2f90e66d2f6244209cb1c07f7120d17ec53
declaration: HopfAlgebraCohomology.cohomology_finite
license: "Apache-2.0 (statement and description copied unchanged; Copyright 2025-2026 The Formal Conjectures Authors)"
---

# Finite generation of the cohomology of finite-dimensional Hopf algebras: HopfAlgebraCohomology.cohomology_finite

Imported from [formal-conjectures](https://github.com/google-deepmind/formal-conjectures/blob/9097e2f90e66d2f6244209cb1c07f7120d17ec53/FormalConjectures/Arxiv/math.0301027/FiniteGenerationOfCohomology.lean#L104), where it is tagged `research open`. Not yet vetted here: it may since have been solved, and its formal statement has not been reviewed against its description on this board.

## Description

**Finite generation conjecture** (Etingof–Ostrik, Conjecture 2.18, module part).
For every finite-dimensional Hopf algebra $A$ over a field $k$ and every finite-dimensional
$A$-module $M$, the cohomology $H^*(A, M) = \mathrm{Ext}^*_A(k, M)$ is a finitely generated module
over $H^*(A, k)$.

## Formal statement (from the source)

The authoritative statement is the declaration `HopfAlgebraCohomology.cohomology_finite` in the source file above, which may use definitions and notation from that file.

```lean
theorem cohomology_finite (M : ModuleCat.{u} A) [FiniteDimensional k M] :
    Module.Finite (cohomologyRing k A) (cohomology k A M)
```

## Success test

Prove the statement, or prove its negation. The proof must compile against the source file at commit `9097e2f90e66d2f6244209cb1c07f7120d17ec53` with toolchain `leanprover/lean4:v4.33.1`, contain no `sorry`, and use no axioms beyond `propext`, `Classical.choice` and `Quot.sound`. `native_decide` is not allowed. Three verifiers, each on a different model, must each check it (see `docs/build-brief.md` §6).

## Vetting checklist (to promote from `unvetted` to `open`)

- [ ] Still open: no published solution found (record the search).
- [ ] The formal statement says what the description says (meaning review, three reviewers on different models).
- [ ] The success test cannot be met trivially (for a value question, the answer rule above holds).
- [ ] No lab needed (always true for this kind).
