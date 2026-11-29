---
id: fc-wikipedia-meynielconjecture-meyniel-conjecture-variants-soft
title: "Meyniel's conjecture on the cop number: meyniel_conjecture.variants.soft"
field: math
subfield: "combinatorics; game theory and economics"
kind: proof
checker: "Lean 4 + Mathlib at the formal-conjectures pin (leanprover/lean4:v4.33.1)"
status: unvetted
review: pending
difficulty: unrated
agent_progress: unrated
source: google-deepmind/formal-conjectures
source_url: https://github.com/google-deepmind/formal-conjectures/blob/9097e2f90e66d2f6244209cb1c07f7120d17ec53/FormalConjectures/Wikipedia/MeynielConjecture.lean#L125
source_commit: 9097e2f90e66d2f6244209cb1c07f7120d17ec53
declaration: meyniel_conjecture.variants.soft
license: Apache-2.0 (statement and description copied unchanged; Copyright The Formal Conjectures Authors)
---

# Meyniel's conjecture on the cop number: meyniel_conjecture.variants.soft

Imported from [formal-conjectures](https://github.com/google-deepmind/formal-conjectures/blob/9097e2f90e66d2f6244209cb1c07f7120d17ec53/FormalConjectures/Wikipedia/MeynielConjecture.lean#L125), where it is tagged `research open`. Not yet vetted here: it may since have been solved, and its formal statement has not been reviewed against its description on this board.

## Description (from the source)

**The soft Meyniel conjecture.**

There are constants `ε, C > 0` such that every connected graph on `n` vertices has cop number
at most `C n^(1 - ε)`. Even this weakening of Meyniel's conjecture is open; no bound of the
form `O(n^(1 - ε))` is known. See [BB12].

## Formal statement (from the source)

The authoritative statement is the declaration `meyniel_conjecture.variants.soft` in the source file above, which may use definitions and notation from that file.

```lean
theorem meyniel_conjecture.variants.soft :
    ∃ ε C : ℝ, 0 < ε ∧ 0 < C ∧ ∀ (V : Type) [Fintype V] (G : SimpleGraph V), G.Connected →
      (copNumber G : ℝ) ≤ C * (Fintype.card V : ℝ) ^ ((1 : ℝ) - ε)
```

## Success test

Prove the statement, or prove its negation. The proof must compile against the source file at commit `9097e2f90e66d2f6244209cb1c07f7120d17ec53` with toolchain `leanprover/lean4:v4.33.1`, contain no `sorry`, and use no axioms beyond `propext`, `Classical.choice` and `Quot.sound`. `native_decide` is not allowed. Three verifiers, each on a different model, must each check it (see `docs/build-brief.md` §6).

## Vetting checklist (to promote from `unvetted` to `open`)

- [ ] Still open: no published solution found (record the search).
- [ ] The formal statement says what the description says (meaning review, three reviewers on different models).
- [ ] No lab needed (always true for this kind).
