---
id: fc-wikipedia-cramerconjecture-cramer-conjecture-variants-granville
title: "Cramér's Conjecture on Prime Gaps: cramer_conjecture.variants.granville"
field: math
subfield: "number theory"
kind: proof
checker: "Lean 4 + Mathlib at the formal-conjectures pin (leanprover/lean4:v4.33.1)"
status: unvetted
review: pending
difficulty: unrated
agent_progress: unrated
source: google-deepmind/formal-conjectures
source_url: https://github.com/google-deepmind/formal-conjectures/blob/9097e2f90e66d2f6244209cb1c07f7120d17ec53/FormalConjectures/Wikipedia/CramerConjecture.lean#L120
source_commit: 9097e2f90e66d2f6244209cb1c07f7120d17ec53
declaration: cramer_conjecture.variants.granville
license: Apache-2.0 (statement and description copied unchanged; Copyright The Formal Conjectures Authors)
---

# Cramér's Conjecture on Prime Gaps: cramer_conjecture.variants.granville

Imported from [formal-conjectures](https://github.com/google-deepmind/formal-conjectures/blob/9097e2f90e66d2f6244209cb1c07f7120d17ec53/FormalConjectures/Wikipedia/CramerConjecture.lean#L120), where it is tagged `research open`. Not yet vetted here: it may since have been solved, and its formal statement has not been reviewed against its description on this board.

## Description (from the source)

**Cramér–Granville Conjecture** [Gr95]: $\limsup_{n \to \infty} g_n / (\log p_n)^2 \ge
2 e^{-\gamma}$, stated without conditional `ℝ`-suprema as infinitely many $n$ satisfying
$\operatorname{cramerRatio}(n) \ge c$ for each $c < 2 e^{-\gamma}$ (contradicting
`limsup_eq_one` and `strict_bound`).

## Formal statement (from the source)

The authoritative statement is the declaration `cramer_conjecture.variants.granville` in the source file above, which may use definitions and notation from that file.

```lean
theorem cramer_conjecture.variants.granville (c : ℝ)
    (hc : c < 2 * Real.exp (-Real.eulerMascheroniConstant)) :
    ∃ᶠ n : ℕ in Filter.atTop, c ≤ cramerRatio n
```

## Success test

Prove the statement, or prove its negation. The proof must compile against the source file at commit `9097e2f90e66d2f6244209cb1c07f7120d17ec53` with toolchain `leanprover/lean4:v4.33.1`, contain no `sorry`, and use no axioms beyond `propext`, `Classical.choice` and `Quot.sound`. `native_decide` is not allowed. Three verifiers, each on a different model, must each check it (see `docs/build-brief.md` §6).

## Vetting checklist (to promote from `unvetted` to `open`)

- [ ] Still open: no published solution found (record the search).
- [ ] The formal statement says what the description says (meaning review, three reviewers on different models).
- [ ] No lab needed (always true for this kind).
