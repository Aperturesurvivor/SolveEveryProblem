---
id: fc-paper-homogenous-monolithicspace-exists-nhds-generated-countable
title: "Conjectures around homogeneous topological spaces: Homogeneous.monolithicSpace_exists_nhds_generated_countable"
field: math
subfield: "general topology"
kind: proof
task: prove-or-disprove
checker: "Lean 4 + Mathlib at the formal-conjectures pin (leanprover/lean4:v4.33.1)"
status: unvetted
review: pending
difficulty: unrated
agent_progress: unrated
source: google-deepmind/formal-conjectures
citation: "FormalConjectures/Paper/Homogenous.lean"
source_url: https://github.com/google-deepmind/formal-conjectures/blob/9097e2f90e66d2f6244209cb1c07f7120d17ec53/FormalConjectures/Paper/Homogenous.lean#L152
source_commit: 9097e2f90e66d2f6244209cb1c07f7120d17ec53
declaration: Homogeneous.monolithicSpace_exists_nhds_generated_countable
license: "Apache-2.0 (statement and description copied unchanged; Copyright 2025-2026 The Formal Conjectures Authors)"
---

# Conjectures around homogeneous topological spaces: Homogeneous.monolithicSpace_exists_nhds_generated_countable

Imported from [formal-conjectures](https://github.com/google-deepmind/formal-conjectures/blob/9097e2f90e66d2f6244209cb1c07f7120d17ec53/FormalConjectures/Paper/Homogenous.lean#L152), where it is tagged `research open`. Not yet vetted here: it may since have been solved, and its formal statement has not been reviewed against its description on this board.

## Description

Problem 17 in [Ar2013]:
Is it true that every nonempty monolithic compact hausdorff space contains a point with a
first countable neighborhood basis?

Note: `Nonempty X` is required since the conclusion asserts the existence of a point.

## Formal statement (from the source)

The authoritative statement is the declaration `Homogeneous.monolithicSpace_exists_nhds_generated_countable` in the source file above, which may use definitions and notation from that file.

```lean
theorem monolithicSpace_exists_nhds_generated_countable :
    ∀ (X : Type) (_ : TopologicalSpace X), T2Space X → CompactSpace X →
      Nonempty X → MonolithicSpace X → ∃ x : X, (𝓝 x).IsCountablyGenerated
```

## Success test

Prove the statement, or prove its negation. The proof must compile against the source file at commit `9097e2f90e66d2f6244209cb1c07f7120d17ec53` with toolchain `leanprover/lean4:v4.33.1`, contain no `sorry`, and use no axioms beyond `propext`, `Classical.choice` and `Quot.sound`. `native_decide` is not allowed. Three verifiers, each on a different model, must each check it (see `docs/build-brief.md` §6).

## Vetting checklist (to promote from `unvetted` to `open`)

- [ ] Still open: no published solution found (record the search).
- [ ] The formal statement says what the description says (meaning review, three reviewers on different models).
- [ ] The success test cannot be met trivially (for a value question, the answer rule above holds).
- [ ] No lab needed (always true for this kind).
