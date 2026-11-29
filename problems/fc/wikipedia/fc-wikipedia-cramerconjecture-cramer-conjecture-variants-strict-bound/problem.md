---
id: fc-wikipedia-cramerconjecture-cramer-conjecture-variants-strict-bound
title: "Cramér's Conjecture on Prime Gaps: cramer_conjecture.variants.strict_bound"
field: math
subfield: "number theory"
kind: proof
checker: "Lean 4 + Mathlib at the formal-conjectures pin (leanprover/lean4:v4.33.1)"
status: unvetted
review: pending
difficulty: unrated
agent_progress: unrated
source: google-deepmind/formal-conjectures
source_url: https://github.com/google-deepmind/formal-conjectures/blob/9097e2f90e66d2f6244209cb1c07f7120d17ec53/FormalConjectures/Wikipedia/CramerConjecture.lean#L111
source_commit: 9097e2f90e66d2f6244209cb1c07f7120d17ec53
declaration: cramer_conjecture.variants.strict_bound
license: Apache-2.0 (statement and description copied unchanged; Copyright The Formal Conjectures Authors)
---

# Cramér's Conjecture on Prime Gaps: cramer_conjecture.variants.strict_bound

Imported from [formal-conjectures](https://github.com/google-deepmind/formal-conjectures/blob/9097e2f90e66d2f6244209cb1c07f7120d17ec53/FormalConjectures/Wikipedia/CramerConjecture.lean#L111), where it is tagged `research open`. Not yet vetted here: it may since have been solved, and its formal statement has not been reviewed against its description on this board.

## Description (from the source)

**Strong Numerical Cramér Inequality**: for every $n \ge 4$ ($p_n \ge 11$),
$p_{n+1} - p_n < (\log p_n)^2$ (indices $n \in \{0, 1, 3\}$ fail; see
`cramerRatio_small_index_bounds`, and compare `Firoozbakht.firoozbakht_conjecture_consequence` for
the stronger bound $p_{n+1} - p_n < (\log p_n)^2 - \log p_n$ on the same range).

## Formal statement (from the source)

The authoritative statement is the declaration `cramer_conjecture.variants.strict_bound` in the source file above, which may use definitions and notation from that file.

```lean
theorem cramer_conjecture.variants.strict_bound (n : ℕ) (hn : 4 ≤ n) :
    cramerRatio n < 1
```

## Success test

Prove the statement, or prove its negation. The proof must compile against the source file at commit `9097e2f90e66d2f6244209cb1c07f7120d17ec53` with toolchain `leanprover/lean4:v4.33.1`, contain no `sorry`, and use no axioms beyond `propext`, `Classical.choice` and `Quot.sound`. `native_decide` is not allowed. Three verifiers, each on a different model, must each check it (see `docs/build-brief.md` §6).

## Vetting checklist (to promote from `unvetted` to `open`)

- [ ] Still open: no published solution found (record the search).
- [ ] The formal statement says what the description says (meaning review, three reviewers on different models).
- [ ] No lab needed (always true for this kind).
