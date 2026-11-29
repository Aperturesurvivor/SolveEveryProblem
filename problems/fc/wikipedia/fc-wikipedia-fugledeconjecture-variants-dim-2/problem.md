---
id: fc-wikipedia-fugledeconjecture-variants-dim-2
title: "Fuglede's conjecture in dimensions 1 and 2: FugledeConjecture.variants.dim_2"
field: math
subfield: "harmonic analysis; functional analysis; operator theory"
kind: proof
checker: "Lean 4 + Mathlib at the formal-conjectures pin (leanprover/lean4:v4.33.1)"
status: unvetted
review: pending
difficulty: unrated
agent_progress: unrated
source: google-deepmind/formal-conjectures
source_url: https://github.com/google-deepmind/formal-conjectures/blob/9097e2f90e66d2f6244209cb1c07f7120d17ec53/FormalConjectures/Wikipedia/Fuglede.lean#L58
source_commit: 9097e2f90e66d2f6244209cb1c07f7120d17ec53
declaration: FugledeConjecture.variants.dim_2
license: Apache-2.0 (statement and description copied unchanged; Copyright The Formal Conjectures Authors)
---

# Fuglede's conjecture in dimensions 1 and 2: FugledeConjecture.variants.dim_2

Imported from [formal-conjectures](https://github.com/google-deepmind/formal-conjectures/blob/9097e2f90e66d2f6244209cb1c07f7120d17ec53/FormalConjectures/Wikipedia/Fuglede.lean#L58), where it is tagged `research open`. Not yet vetted here: it may since have been solved, and its formal statement has not been reviewed against its description on this board.

## Description (from the source)

**Fuglede's conjecture** in two dimensions: A bounded subset of ℝ^2 with positive Lebesgue measure is spectral iff it tiles ℝ^2 by translation.

[Zh26], a July 2026 preprint, announces a negative answer in both directions, from two
explicit $60$-point subsets of $\mathbb{Z}_{60} \times \mathbb{Z}_{12}$ lifted to finite
unions of unit squares in $\mathbb{R}^2$. It is not yet published.

## Formal statement (from the source)

The authoritative statement is the declaration `FugledeConjecture.variants.dim_2` in the source file above, which may use definitions and notation from that file.

```lean
theorem FugledeConjecture.variants.dim_2 :
    FugledeConjectureFor 2
```

## Success test

Prove the statement, or prove its negation. The proof must compile against the source file at commit `9097e2f90e66d2f6244209cb1c07f7120d17ec53` with toolchain `leanprover/lean4:v4.33.1`, contain no `sorry`, and use no axioms beyond `propext`, `Classical.choice` and `Quot.sound`. `native_decide` is not allowed. Three verifiers, each on a different model, must each check it (see `docs/build-brief.md` §6).

## Vetting checklist (to promote from `unvetted` to `open`)

- [ ] Still open: no published solution found (record the search).
- [ ] The formal statement says what the description says (meaning review, three reviewers on different models).
- [ ] No lab needed (always true for this kind).
