---
id: fc-oeis-262403-conjecture-4
title: "Additive decompositions of $\\pi(T(n))$: OeisA262403.conjecture_4"
field: math
subfield: "number theory"
kind: proof
task: prove-or-disprove
checker: "Lean 4 + Mathlib at the formal-conjectures pin (leanprover/lean4:v4.33.1)"
status: unvetted
review: pending
difficulty: unrated
agent_progress: unrated
source: google-deepmind/formal-conjectures
citation: "FormalConjectures/OEIS/262403.lean"
source_url: https://github.com/google-deepmind/formal-conjectures/blob/9097e2f90e66d2f6244209cb1c07f7120d17ec53/FormalConjectures/OEIS/262403.lean#L102
source_commit: 9097e2f90e66d2f6244209cb1c07f7120d17ec53
declaration: OeisA262403.conjecture_4
license: "Apache-2.0 (Lean statement only; Copyright 2025-2026 The Formal Conjectures Authors). Description not copied (OEIS, CC BY-SA 4.0)"
---

# Additive decompositions of $\pi(T(n))$: OeisA262403.conjecture_4

Imported from [formal-conjectures](https://github.com/google-deepmind/formal-conjectures/blob/9097e2f90e66d2f6244209cb1c07f7120d17ec53/FormalConjectures/OEIS/262403.lean#L102), where it is tagged `research open`. Not yet vetted here: it may since have been solved, and its formal statement has not been reviewed against its description on this board.

## Description

Not copied: the description in the source quotes OEIS, whose text is CC BY-SA 4.0 (share-alike). Read it in the source file linked above, or at [OEIS](https://oeis.org/A262403).

## Formal statement (from the source)

The authoritative statement is the declaration `OeisA262403.conjecture_4` in the source file above, which may use definitions and notation from that file.

```lean
theorem conjecture_4 (j k s t : ℕ) (hj : 1 < j) (hjk : j ≤ k) (hjs : j ≤ s)
    (hst : s ≤ t) (hne : (j, k) ≠ (s, t))
    (h : Int.fract (∑ i ∈ Finset.Icc j k, (primeCountTriangular i : ℚ)⁻¹) =
         Int.fract (∑ r ∈ Finset.Icc s t, (primeCountTriangular r : ℚ)⁻¹)) :
    j = 2 ∧ k = 5 ∧ s = 4 ∧ t = 4
```

## Success test

Prove the statement, or prove its negation. The proof must compile against the source file at commit `9097e2f90e66d2f6244209cb1c07f7120d17ec53` with toolchain `leanprover/lean4:v4.33.1`, contain no `sorry`, and use no axioms beyond `propext`, `Classical.choice` and `Quot.sound`. `native_decide` is not allowed. Three verifiers, each on a different model, must each check it (see `docs/build-brief.md` §6).

## Vetting checklist (to promote from `unvetted` to `open`)

- [ ] Still open: no published solution found (record the search).
- [ ] The formal statement says what the description says (meaning review, three reviewers on different models).
- [ ] The success test cannot be met trivially (for a value question, the answer rule above holds).
- [ ] No lab needed (always true for this kind).
