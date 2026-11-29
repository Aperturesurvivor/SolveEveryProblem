---
id: fc-wikipedia-cramerconjecture-cramer-conjecture-variants-limsup-eq-one
title: "Cramér's Conjecture on Prime Gaps: cramer_conjecture.variants.limsup_eq_one"
field: math
subfield: "number theory"
kind: proof
checker: "Lean 4 + Mathlib at the formal-conjectures pin (leanprover/lean4:v4.33.1)"
status: unvetted
review: pending
difficulty: unrated
agent_progress: unrated
source: google-deepmind/formal-conjectures
source_url: https://github.com/google-deepmind/formal-conjectures/blob/9097e2f90e66d2f6244209cb1c07f7120d17ec53/FormalConjectures/Wikipedia/CramerConjecture.lean#L101
source_commit: 9097e2f90e66d2f6244209cb1c07f7120d17ec53
declaration: cramer_conjecture.variants.limsup_eq_one
license: Apache-2.0 (statement and description copied unchanged; Copyright The Formal Conjectures Authors)
---

# Cramér's Conjecture on Prime Gaps: cramer_conjecture.variants.limsup_eq_one

Imported from [formal-conjectures](https://github.com/google-deepmind/formal-conjectures/blob/9097e2f90e66d2f6244209cb1c07f7120d17ec53/FormalConjectures/Wikipedia/CramerConjecture.lean#L101), where it is tagged `research open`. Not yet vetted here: it may since have been solved, and its formal statement has not been reviewed against its description on this board.

## Description (from the source)

**Cramér's Heuristic Limit-Superior Prediction**: $\limsup_{n \to \infty} g_n / (\log p_n)^2 =
1$. Rather than an explicit conjecture in [Cr36], this stronger statement comes from Cramér's
probabilistic prime model and contradicts `cramer_conjecture.variants.granville`
($2 e^{-\gamma} > 1$).

## Formal statement (from the source)

The authoritative statement is the declaration `cramer_conjecture.variants.limsup_eq_one` in the source file above, which may use definitions and notation from that file.

```lean
theorem cramer_conjecture.variants.limsup_eq_one :
    (∀ ε : ℝ, 0 < ε → ∀ᶠ n in Filter.atTop, cramerRatio n ≤ 1 + ε) ∧
      (∀ ε : ℝ, 0 < ε → ∃ᶠ n in Filter.atTop, 1 - ε ≤ cramerRatio n)
```

## Success test

Prove the statement, or prove its negation. The proof must compile against the source file at commit `9097e2f90e66d2f6244209cb1c07f7120d17ec53` with toolchain `leanprover/lean4:v4.33.1`, contain no `sorry`, and use no axioms beyond `propext`, `Classical.choice` and `Quot.sound`. `native_decide` is not allowed. Three verifiers, each on a different model, must each check it (see `docs/build-brief.md` §6).

## Vetting checklist (to promote from `unvetted` to `open`)

- [ ] Still open: no published solution found (record the search).
- [ ] The formal statement says what the description says (meaning review, three reviewers on different models).
- [ ] No lab needed (always true for this kind).
