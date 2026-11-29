---
id: fc-paper-cardinalmk-le-continuum-of-weaklyfirstcountable-of-countablesouslinnumber
title: "Conjectures about Weakly First Countable spaces: WeaklyFirstCountable.cardinalMk_le_continuum_of_weaklyFirstCountable_of_countableSouslinNumber"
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
citation: "FormalConjectures/Paper/WeaklyFirstCountable.lean"
source_url: https://github.com/google-deepmind/formal-conjectures/blob/9097e2f90e66d2f6244209cb1c07f7120d17ec53/FormalConjectures/Paper/WeaklyFirstCountable.lean#L144
source_commit: 9097e2f90e66d2f6244209cb1c07f7120d17ec53
declaration: WeaklyFirstCountable.cardinalMk_le_continuum_of_weaklyFirstCountable_of_countableSouslinNumber
license: "Apache-2.0 (statement and description copied unchanged; Copyright 2025-2026 The Formal Conjectures Authors)"
---

# Conjectures about Weakly First Countable spaces: WeaklyFirstCountable.cardinalMk_le_continuum_of_weaklyFirstCountable_of_countableSouslinNumber

Imported from [formal-conjectures](https://github.com/google-deepmind/formal-conjectures/blob/9097e2f90e66d2f6244209cb1c07f7120d17ec53/FormalConjectures/Paper/WeaklyFirstCountable.lean#L144), where it is tagged `research open`. Not yet vetted here: it may since have been solved, and its formal statement has not been reviewed against its description on this board.

## Description

Problem 4 in [Ar2013]: If a Tychonoff weakly first-countable space has countable
Souslin number, then does its cardinality not exceed the continuum?

## Formal statement (from the source)

The authoritative statement is the declaration `WeaklyFirstCountable.cardinalMk_le_continuum_of_weaklyFirstCountable_of_countableSouslinNumber` in the source file above, which may use definitions and notation from that file.

```lean
theorem cardinalMk_le_continuum_of_weaklyFirstCountable_of_countableSouslinNumber :
    ∀ (X : Type) (_ : TopologicalSpace X), T35Space X →
      WeaklyFirstCountableTopology X → HasCountableSouslinNumber X → #X ≤ 𝔠
```

## Success test

Prove the statement, or prove its negation. The proof must compile against the source file at commit `9097e2f90e66d2f6244209cb1c07f7120d17ec53` with toolchain `leanprover/lean4:v4.33.1`, contain no `sorry`, and use no axioms beyond `propext`, `Classical.choice` and `Quot.sound`. `native_decide` is not allowed. Three verifiers, each on a different model, must each check it (see `docs/build-brief.md` §6).

## Vetting checklist (to promote from `unvetted` to `open`)

- [ ] Still open: no published solution found (record the search).
- [ ] The formal statement says what the description says (meaning review, three reviewers on different models).
- [ ] The success test cannot be met trivially (for a value question, the answer rule above holds).
- [ ] No lab needed (always true for this kind).
