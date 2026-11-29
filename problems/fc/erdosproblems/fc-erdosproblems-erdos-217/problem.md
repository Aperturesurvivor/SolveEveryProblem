---
id: fc-erdosproblems-erdos-217
title: "Erdős Problem 217"
field: math
subfield: "combinatorics; convex and discrete geometry"
kind: proof
checker: "Lean 4 + Mathlib at the formal-conjectures pin (leanprover/lean4:v4.33.1)"
status: unvetted
review: pending
difficulty: unrated
agent_progress: unrated
source: google-deepmind/formal-conjectures
source_url: https://github.com/google-deepmind/formal-conjectures/blob/9097e2f90e66d2f6244209cb1c07f7120d17ec53/FormalConjectures/ErdosProblems/217.lean#L39
source_commit: 9097e2f90e66d2f6244209cb1c07f7120d17ec53
declaration: erdos_217
license: Apache-2.0 (statement and description copied unchanged; Copyright The Formal Conjectures Authors)
---

# Erdős Problem 217

Imported from [formal-conjectures](https://github.com/google-deepmind/formal-conjectures/blob/9097e2f90e66d2f6244209cb1c07f7120d17ec53/FormalConjectures/ErdosProblems/217.lean#L39), where it is tagged `research open`. Not yet vetted here: it may since have been solved, and its formal statement has not been reviewed against its description on this board.

## Description (from the source)

For which $n$ do there exist $n$ points in $\mathbb{R}^2$, no three on a line and no four on
a circle, that determine $n-1$ distinct distances whose multiplicities are
$1,2,\ldots,n-1$? The condition $n>0$ excludes the empty configuration, since the
requested number $n-1$ of distances is nonnegative.

## Formal statement (from the source)

The authoritative statement is the declaration `erdos_217` in the source file above, which may use definitions and notation from that file.

```lean
theorem erdos_217 : erdos_217.answer = {n : ℕ | 0 < n ∧ ∃ P : Finset ℝ²,
    P.card = n ∧ InGeneralPosition (P : Set ℝ²) ∧
      (distanceSet P).card = n - 1 ∧
      (distanceSet P).image (distanceMultiplicity P) = Finset.Icc 1 (n - 1)}
```

## Success test

Prove the statement, or prove its negation. The proof must compile against the source file at commit `9097e2f90e66d2f6244209cb1c07f7120d17ec53` with toolchain `leanprover/lean4:v4.33.1`, contain no `sorry`, and use no axioms beyond `propext`, `Classical.choice` and `Quot.sound`. `native_decide` is not allowed. Three verifiers, each on a different model, must each check it (see `docs/build-brief.md` §6).

## Vetting checklist (to promote from `unvetted` to `open`)

- [ ] Still open: no published solution found (record the search).
- [ ] The formal statement says what the description says (meaning review, three reviewers on different models).
- [ ] No lab needed (always true for this kind).
