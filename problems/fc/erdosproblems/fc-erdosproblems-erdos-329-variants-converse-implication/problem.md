---
id: fc-erdosproblems-erdos-329-variants-converse-implication
title: "Erdős Problem 329: Maximum Density of Sidon Sets: Erdos329.erdos_329.variants.converse_implication"
field: math
subfield: "combinatorics; number theory"
kind: proof
task: prove-or-disprove
checker: "Lean 4 + Mathlib at the formal-conjectures pin (leanprover/lean4:v4.33.1)"
status: unvetted
review: pending
difficulty: unrated
agent_progress: unrated
source: google-deepmind/formal-conjectures
citation: "FormalConjectures/ErdosProblems/329.lean"
source_url: https://github.com/google-deepmind/formal-conjectures/blob/9097e2f90e66d2f6244209cb1c07f7120d17ec53/FormalConjectures/ErdosProblems/329.lean#L99
source_commit: 9097e2f90e66d2f6244209cb1c07f7120d17ec53
declaration: Erdos329.erdos_329.variants.converse_implication
license: "Apache-2.0 (statement and description copied unchanged; Copyright 2025-2026 The Formal Conjectures Authors)"
---

# Erdős Problem 329: Maximum Density of Sidon Sets: Erdos329.erdos_329.variants.converse_implication

Imported from [formal-conjectures](https://github.com/google-deepmind/formal-conjectures/blob/9097e2f90e66d2f6244209cb1c07f7120d17ec53/FormalConjectures/ErdosProblems/329.lean#L99), where it is tagged `research open`. Not yet vetted here: it may since have been solved, and its formal statement has not been reviewed against its description on this board.

## Description

The converse: if the maximum density is 1, then any finite Sidon set
can be embedded in a perfect difference set modulo $n > 0$.

Since the consequent is false (due to the counterexamples in [Ha47] and [AlMi25]),
this implication is logically equivalent to the statement that the maximum upper
density of Sidon sets is NOT 1.
Because the maximum upper density problem is still open, the truth value of this
implication is also an open research problem.

## Formal statement (from the source)

The authoritative statement is the declaration `Erdos329.erdos_329.variants.converse_implication` in the source file above, which may use definitions and notation from that file.

```lean
theorem erdos_329.variants.converse_implication :
    (sSup {sidonUpperDensity A | (A : Set ℕ) (_ : IsSidon A)} = 1) →
    (∀ (A : Finset ℕ), IsSidon (A : Set ℕ) → ∃ (D : Set ℕ) (n : ℕ) (_ : n > 0),
      ↑A ⊆ D ∧ IsPerfectDifferenceSet D n)
```

## Success test

Prove the statement, or prove its negation. The proof must compile against the source file at commit `9097e2f90e66d2f6244209cb1c07f7120d17ec53` with toolchain `leanprover/lean4:v4.33.1`, contain no `sorry`, and use no axioms beyond `propext`, `Classical.choice` and `Quot.sound`. `native_decide` is not allowed. Three verifiers, each on a different model, must each check it (see `docs/build-brief.md` §6).

## Vetting checklist (to promote from `unvetted` to `open`)

- [ ] Still open: no published solution found (record the search).
- [ ] The formal statement says what the description says (meaning review, three reviewers on different models).
- [ ] The success test cannot be met trivially (for a value question, the answer rule above holds).
- [ ] No lab needed (always true for this kind).
