---
id: fc-wikipedia-goodmanconjecture-goodman-conjecture
title: "Goodman's conjecture on coefficients of $p$-valent functions"
field: math
subfield: "complex analysis"
kind: proof
checker: "Lean 4 + Mathlib at the formal-conjectures pin (leanprover/lean4:v4.33.1)"
status: unvetted
review: pending
difficulty: unrated
agent_progress: unrated
source: google-deepmind/formal-conjectures
source_url: https://github.com/google-deepmind/formal-conjectures/blob/9097e2f90e66d2f6244209cb1c07f7120d17ec53/FormalConjectures/Wikipedia/GoodmanConjecture.lean#L98
source_commit: 9097e2f90e66d2f6244209cb1c07f7120d17ec53
declaration: goodman_conjecture
license: Apache-2.0 (statement and description copied unchanged; Copyright The Formal Conjectures Authors)
---

# Goodman's conjecture on coefficients of $p$-valent functions

Imported from [formal-conjectures](https://github.com/google-deepmind/formal-conjectures/blob/9097e2f90e66d2f6244209cb1c07f7120d17ec53/FormalConjectures/Wikipedia/GoodmanConjecture.lean#L98), where it is tagged `research open`. Not yet vetted here: it may since have been solved, and its formal statement has not been reviewed against its description on this board.

## Description (from the source)

**Goodman's conjecture.** For every $p$-valent normalised function $f$ on the unit disk and every
$n > p$, the $n$-th coefficient is bounded by the Goodman bound:
$$|b_n| \le \sum_{k=1}^{p} \frac{2k (n+p)!}{(p-k)!\,(p+k)!\,(n-p-1)!\,(n^2-k^2)} |b_k|.$$

## Formal statement (from the source)

The authoritative statement is the declaration `goodman_conjecture` in the source file above, which may use definitions and notation from that file.

```lean
theorem goodman_conjecture (f : ℂ → ℂ) (p n : ℕ) (hf : IsPValent f p)
    (hf' : IsNormalized f) (hn : p < n) :
    ‖coeff f n‖ ≤ goodmanBound f p n
```

## Success test

Prove the statement, or prove its negation. The proof must compile against the source file at commit `9097e2f90e66d2f6244209cb1c07f7120d17ec53` with toolchain `leanprover/lean4:v4.33.1`, contain no `sorry`, and use no axioms beyond `propext`, `Classical.choice` and `Quot.sound`. `native_decide` is not allowed. Three verifiers, each on a different model, must each check it (see `docs/build-brief.md` §6).

## Vetting checklist (to promote from `unvetted` to `open`)

- [ ] Still open: no published solution found (record the search).
- [ ] The formal statement says what the description says (meaning review, three reviewers on different models).
- [ ] No lab needed (always true for this kind).
