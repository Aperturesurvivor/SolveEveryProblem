---
id: fc-erdosproblems-erdos-1182-variants-brandt-expects
title: "Erdős Problem 1182: Erdos1182.erdos_1182.variants.brandt_expects"
field: math
subfield: "combinatorics"
kind: proof
task: prove-or-disprove
checker: "Lean 4 + Mathlib at the formal-conjectures pin (leanprover/lean4:v4.33.1)"
status: unvetted
review: pending
difficulty: unrated
agent_progress: unrated
source: google-deepmind/formal-conjectures
citation: "FormalConjectures/ErdosProblems/1182.lean"
source_url: https://github.com/google-deepmind/formal-conjectures/blob/9097e2f90e66d2f6244209cb1c07f7120d17ec53/FormalConjectures/ErdosProblems/1182.lean#L234
source_commit: 9097e2f90e66d2f6244209cb1c07f7120d17ec53
declaration: Erdos1182.erdos_1182.variants.brandt_expects
license: "Apache-2.0 (statement and description copied unchanged; Copyright 2025-2026 The Formal Conjectures Authors)"
---

# Erdős Problem 1182: Erdos1182.erdos_1182.variants.brandt_expects

Imported from [formal-conjectures](https://github.com/google-deepmind/formal-conjectures/blob/9097e2f90e66d2f6244209cb1c07f7120d17ec53/FormalConjectures/ErdosProblems/1182.lean#L234), where it is tagged `research open`. Not yet vetted here: it may since have been solved, and its formal statement has not been reviewed against its description on this board.

## Description

Brandt [Br96] expects that for all large $n$ we have $2n<F(n)<6n$ (as recorded on the problem
page).

## Formal statement (from the source)

The authoritative statement is the declaration `Erdos1182.erdos_1182.variants.brandt_expects` in the source file above, which may use definitions and notation from that file.

```lean
theorem erdos_1182.variants.brandt_expects :
    ∀ᶠ n : ℕ in atTop, 2 * n < F n ∧ F n < 6 * n
```

## Success test

Prove the statement, or prove its negation. The proof must compile against the source file at commit `9097e2f90e66d2f6244209cb1c07f7120d17ec53` with toolchain `leanprover/lean4:v4.33.1`, contain no `sorry`, and use no axioms beyond `propext`, `Classical.choice` and `Quot.sound`. `native_decide` is not allowed. Three verifiers, each on a different model, must each check it (see `docs/build-brief.md` §6).

## Vetting checklist (to promote from `unvetted` to `open`)

- [ ] Still open: no published solution found (record the search).
- [ ] The formal statement says what the description says (meaning review, three reviewers on different models).
- [ ] The success test cannot be met trivially (for a value question, the answer rule above holds).
- [ ] No lab needed (always true for this kind).
