---
id: fc-other-symbollengthmilnorktheory-symbol-length-problem
title: "The symbol length of $K^M_n(\\mathbb{C}(x_1, \\dots, x_m))/p$: SymbolLengthMilnorKTheory.symbol_length_problem"
field: math
subfield: "field theory; K-theory"
kind: proof
task: determine-value
checker: "Lean 4 + Mathlib at the formal-conjectures pin (leanprover/lean4:v4.33.1)"
status: unvetted
review: pending
difficulty: unrated
agent_progress: unrated
source: google-deepmind/formal-conjectures
citation: "FormalConjectures/Other/SymbolLengthMilnorKTheory.lean"
source_url: https://github.com/google-deepmind/formal-conjectures/blob/9097e2f90e66d2f6244209cb1c07f7120d17ec53/FormalConjectures/Other/SymbolLengthMilnorKTheory.lean#L122
source_commit: 9097e2f90e66d2f6244209cb1c07f7120d17ec53
declaration: SymbolLengthMilnorKTheory.symbol_length_problem
license: "Apache-2.0 (statement and description copied unchanged; Copyright 2025-2026 The Formal Conjectures Authors)"
---

# The symbol length of $K^M_n(\mathbb{C}(x_1, \dots, x_m))/p$: SymbolLengthMilnorKTheory.symbol_length_problem

Imported from [formal-conjectures](https://github.com/google-deepmind/formal-conjectures/blob/9097e2f90e66d2f6244209cb1c07f7120d17ec53/FormalConjectures/Other/SymbolLengthMilnorKTheory.lean#L122), where it is tagged `research open`. Not yet vetted here: it may since have been solved, and its formal statement has not been reviewed against its description on this board.

## Description

**The symbol length problem** for complex rational function fields [Krashen2024, Problem 2.1.3.12
and §2.1.3.4]: determine, as a function of $m$, $n$ and the prime $p$, the symbol length of
$K^M_n(\mathbb{C}(x_1, \dots, x_m))/p$, that is the least $k$ such that every class is a sum of at
most $k$ symbols, or $\infty$ if there is no such $k$. The answer `sl m n p : ℕ∞` is
characterised by: `k` is such a bound if and only if `sl m n p ≤ k`.

## Formal statement (from the source)

The authoritative statement is the declaration `SymbolLengthMilnorKTheory.symbol_length_problem` in the source file above, which may use definitions and notation from that file.

```lean
theorem symbol_length_problem :
    ∀ m n p : ℕ, p.Prime → ∀ k : ℕ,
      k ∈ symbolLengthBounds (MvRatFunc (Fin m) ℂ) p n ↔ symbol_length_problem.answer m n p ≤ k
```

## Success test

Determine the value. Replace the `sorry` in the answer definition `SymbolLengthMilnorKTheory.symbol_length_problem.answer` with an explicit term, and prove the statement with that definition. The term must be self-contained: it adds no new definitions and refers to no definition or theorem from the source file. It is a numeral, `some`/`none` of one, a rational or other explicit literal, or, where the answer's type is a function, set or predicate, an explicit formula built from these with ordinary arithmetic, logic and standard named functions. It must not use `sSup`, `sInf`, `iSup`, `iInf`, `Finset.sup`, `Finset.inf`, `Finset.max'`, `Finset.min'`, `Nat.find`, `Nat.findGreatest`, `Nat.count`, `Set.ncard`, `Set.encard`, `Classical.choose`, `Classical.some`, `Classical.epsilon`, `Exists.choose`, a search run by `decide`, or an `if` or `dite` whose condition is the statement or part of it. A term that is not a numeral counts only if all three verifiers agree that it is in closed form. Without this rule the statement could be closed by defining the answer as the quantity itself. The proof must compile against the source file at commit `9097e2f90e66d2f6244209cb1c07f7120d17ec53` with toolchain `leanprover/lean4:v4.33.1`, contain no `sorry`, and use no axioms beyond `propext`, `Classical.choice` and `Quot.sound`. `native_decide` is not allowed. Three verifiers, each on a different model, must each check it (see `docs/build-brief.md` §6).

## Vetting checklist (to promote from `unvetted` to `open`)

- [ ] Still open: no published solution found (record the search).
- [ ] The formal statement says what the description says (meaning review, three reviewers on different models).
- [ ] The success test cannot be met trivially (for a value question, the answer rule above holds).
- [ ] No lab needed (always true for this kind).
