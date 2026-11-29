---
id: fc-other-vcdimconvex-hasaddvcndimatmost-two-two-of-convex-r3
title: "VCₙ dimension of convex sets in ℝⁿ, ℝⁿ⁺¹, ℝⁿ⁺²: VCDimConvex.hasAddVCNDimAtMost_two_two_of_convex_r3"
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
citation: "FormalConjectures/Other/VCDimConvex.lean"
source_url: https://github.com/google-deepmind/formal-conjectures/blob/9097e2f90e66d2f6244209cb1c07f7120d17ec53/FormalConjectures/Other/VCDimConvex.lean#L71
source_commit: 9097e2f90e66d2f6244209cb1c07f7120d17ec53
declaration: VCDimConvex.hasAddVCNDimAtMost_two_two_of_convex_r3
license: "Apache-2.0 (statement and description copied unchanged; Copyright 2025-2026 The Formal Conjectures Authors)"
---

# VCₙ dimension of convex sets in ℝⁿ, ℝⁿ⁺¹, ℝⁿ⁺²: VCDimConvex.hasAddVCNDimAtMost_two_two_of_convex_r3

Imported from [formal-conjectures](https://github.com/google-deepmind/formal-conjectures/blob/9097e2f90e66d2f6244209cb1c07f7120d17ec53/FormalConjectures/Other/VCDimConvex.lean#L71), where it is tagged `research open`. Not yet vetted here: it may since have been solved, and its formal statement has not been reviewed against its description on this board.

## Description

Every convex set in $\mathbb R^3$ has $\mathrm{VC}_2$ dimension at most 2.

## Formal statement (from the source)

The authoritative statement is the declaration `VCDimConvex.hasAddVCNDimAtMost_two_two_of_convex_r3` in the source file above, which may use definitions and notation from that file.

```lean
lemma hasAddVCNDimAtMost_two_two_of_convex_r3 {C : Set ℝ³} (hC : Convex ℝ C) :
    HasAddVCNDimAtMost C 2 2
```

## Success test

Prove the statement, or prove its negation. The proof must compile against the source file at commit `9097e2f90e66d2f6244209cb1c07f7120d17ec53` with toolchain `leanprover/lean4:v4.33.1`, contain no `sorry`, and use no axioms beyond `propext`, `Classical.choice` and `Quot.sound`. `native_decide` is not allowed. Three verifiers, each on a different model, must each check it (see `docs/build-brief.md` §6).

## Vetting checklist (to promote from `unvetted` to `open`)

- [ ] Still open: no published solution found (record the search).
- [ ] The formal statement says what the description says (meaning review, three reviewers on different models).
- [ ] The success test cannot be met trivially (for a value question, the answer rule above holds).
- [ ] No lab needed (always true for this kind).
