---
id: fc-openquantumproblems-13-mutuallyunbiasedbases-dim15
title: "Open Quantum Problem 13: Mutually unbiased bases: OpenQuantumProblem13.mutuallyUnbiasedBases_dim15"
field: math
subfield: "combinatorics; linear algebra; quantum theory; information and communication"
kind: proof
task: determine-value
checker: "Lean 4 + Mathlib at the formal-conjectures pin (leanprover/lean4:v4.33.1)"
status: unvetted
review: pending
difficulty: unrated
agent_progress: unrated
source: google-deepmind/formal-conjectures
citation: "FormalConjectures/OpenQuantumProblems/13.lean"
source_url: https://github.com/google-deepmind/formal-conjectures/blob/9097e2f90e66d2f6244209cb1c07f7120d17ec53/FormalConjectures/OpenQuantumProblems/13.lean#L592
source_commit: 9097e2f90e66d2f6244209cb1c07f7120d17ec53
declaration: OpenQuantumProblem13.mutuallyUnbiasedBases_dim15
license: "Apache-2.0 (statement and description copied unchanged; Copyright 2025-2026 The Formal Conjectures Authors)"
---

# Open Quantum Problem 13: Mutually unbiased bases: OpenQuantumProblem13.mutuallyUnbiasedBases_dim15

Imported from [formal-conjectures](https://github.com/google-deepmind/formal-conjectures/blob/9097e2f90e66d2f6244209cb1c07f7120d17ec53/FormalConjectures/OpenQuantumProblems/13.lean#L592), where it is tagged `research open`. Not yet vetted here: it may since have been solved, and its formal statement has not been reviewed against its description on this board.

## Description

Special case in dimension $15$ (not a prime power): determine the maximal number of
mutually unbiased orthonormal bases in $\mathbb{C}^{15}$.

## Formal statement (from the source)

The authoritative statement is the declaration `OpenQuantumProblem13.mutuallyUnbiasedBases_dim15` in the source file above, which may use definitions and notation from that file.

```lean
theorem mutuallyUnbiasedBases_dim15 :
    IsMaxMUBCount 15 (mutuallyUnbiasedBases_dim15.answer)
```

## Success test

Determine the value. Replace the `sorry` in the answer definition `OpenQuantumProblem13.mutuallyUnbiasedBases_dim15.answer` with an explicit term, and prove the statement with that definition. The term must be self-contained: it adds no new definitions and refers to no definition or theorem from the source file. It is a numeral, `some`/`none` of one, a rational or other explicit literal, or, where the answer's type is a function, set or predicate, an explicit formula built from these with ordinary arithmetic, logic and standard named functions. It must not use `sSup`, `sInf`, `iSup`, `iInf`, `Finset.sup`, `Finset.inf`, `Finset.max'`, `Finset.min'`, `Nat.find`, `Nat.findGreatest`, `Nat.count`, `Set.ncard`, `Set.encard`, `Classical.choose`, `Classical.some`, `Classical.epsilon`, `Exists.choose`, a search run by `decide`, or an `if` or `dite` whose condition is the statement or part of it. A term that is not a numeral counts only if all three verifiers agree that it is in closed form. Without this rule the statement could be closed by defining the answer as the quantity itself. The proof must compile against the source file at commit `9097e2f90e66d2f6244209cb1c07f7120d17ec53` with toolchain `leanprover/lean4:v4.33.1`, contain no `sorry`, and use no axioms beyond `propext`, `Classical.choice` and `Quot.sound`. `native_decide` is not allowed. Three verifiers, each on a different model, must each check it (see `docs/build-brief.md` §6).

## Vetting checklist (to promote from `unvetted` to `open`)

- [ ] Still open: no published solution found (record the search).
- [ ] The formal statement says what the description says (meaning review, three reviewers on different models).
- [ ] The success test cannot be met trivially (for a value question, the answer rule above holds).
- [ ] No lab needed (always true for this kind).
