---
id: fc-other-symbollengthmilnorktheory-symbol-length-problem-variants-bounded
title: "The symbol length of $K^M_n(\\mathbb{C}(x_1, \\dots, x_m))/p$: SymbolLengthMilnorKTheory.symbol_length_problem.variants.bounded"
field: math
subfield: "field theory; K-theory"
kind: proof
task: prove-or-disprove
checker: "Lean 4 + Mathlib at the formal-conjectures pin (leanprover/lean4:v4.33.1)"
status: unvetted
review: pending
difficulty: unrated
agent_progress: unrated
source: google-deepmind/formal-conjectures
citation: "FormalConjectures/Other/SymbolLengthMilnorKTheory.lean"
source_url: https://github.com/google-deepmind/formal-conjectures/blob/9097e2f90e66d2f6244209cb1c07f7120d17ec53/FormalConjectures/Other/SymbolLengthMilnorKTheory.lean#L134
source_commit: 9097e2f90e66d2f6244209cb1c07f7120d17ec53
declaration: SymbolLengthMilnorKTheory.symbol_length_problem.variants.bounded
license: "Apache-2.0 (statement and description copied unchanged; Copyright 2025-2026 The Formal Conjectures Authors)"
---

# The symbol length of $K^M_n(\mathbb{C}(x_1, \dots, x_m))/p$: SymbolLengthMilnorKTheory.symbol_length_problem.variants.bounded

Imported from [formal-conjectures](https://github.com/google-deepmind/formal-conjectures/blob/9097e2f90e66d2f6244209cb1c07f7120d17ec53/FormalConjectures/Other/SymbolLengthMilnorKTheory.lean#L134), where it is tagged `research open`. Not yet vetted here: it may since have been solved, and its formal statement has not been reviewed against its description on this board.

## Description

The symbol length problem in the form of [Krashen2024, Problem 2.1.3.12]: is there, for every
$m$, $n$ and prime $p$, a bound $k$ such that every class in $K^M_n(\mathbb{C}(x_1, \dots, x_m))/p$
is a sum of at most $k$ symbols?

## Formal statement (from the source)

The authoritative statement is the declaration `SymbolLengthMilnorKTheory.symbol_length_problem.variants.bounded` in the source file above, which may use definitions and notation from that file.

```lean
theorem symbol_length_problem.variants.bounded :
    ∀ m n p : ℕ, p.Prime →
      (symbolLengthBounds (MvRatFunc (Fin m) ℂ) p n).Nonempty
```

## Success test

Prove the statement, or prove its negation. The proof must compile against the source file at commit `9097e2f90e66d2f6244209cb1c07f7120d17ec53` with toolchain `leanprover/lean4:v4.33.1`, contain no `sorry`, and use no axioms beyond `propext`, `Classical.choice` and `Quot.sound`. `native_decide` is not allowed. Three verifiers, each on a different model, must each check it (see `docs/build-brief.md` §6).

## Vetting checklist (to promote from `unvetted` to `open`)

- [ ] Still open: no published solution found (record the search).
- [ ] The formal statement says what the description says (meaning review, three reviewers on different models).
- [ ] The success test cannot be met trivially (for a value question, the answer rule above holds).
- [ ] No lab needed (always true for this kind).
