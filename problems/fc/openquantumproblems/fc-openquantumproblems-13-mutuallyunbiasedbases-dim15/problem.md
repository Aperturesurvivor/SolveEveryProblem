---
id: fc-openquantumproblems-13-mutuallyunbiasedbases-dim15
title: "Open Quantum Problem 13: Mutually unbiased bases"
field: math
subfield: "combinatorics; linear algebra; quantum theory; information and communication"
kind: proof
checker: "Lean 4 + Mathlib at the formal-conjectures pin (leanprover/lean4:v4.33.1)"
status: unvetted
review: pending
difficulty: unrated
agent_progress: unrated
source: google-deepmind/formal-conjectures
source_url: https://github.com/google-deepmind/formal-conjectures/blob/9097e2f90e66d2f6244209cb1c07f7120d17ec53/FormalConjectures/OpenQuantumProblems/13.lean#L591
source_commit: 9097e2f90e66d2f6244209cb1c07f7120d17ec53
declaration: mutuallyUnbiasedBases_dim15
license: Apache-2.0 (statement and description copied unchanged; Copyright The Formal Conjectures Authors)
---

# Open Quantum Problem 13: Mutually unbiased bases

Imported from [formal-conjectures](https://github.com/google-deepmind/formal-conjectures/blob/9097e2f90e66d2f6244209cb1c07f7120d17ec53/FormalConjectures/OpenQuantumProblems/13.lean#L591), where it is tagged `research open`. Not yet vetted here: it may since have been solved, and its formal statement has not been reviewed against its description on this board.

## Description (from the source)

Special case in dimension $15$ (not a prime power): determine the maximal number of
mutually unbiased orthonormal bases in $\mathbb{C}^{15}$.

## Formal statement (from the source)

The authoritative statement is the declaration `mutuallyUnbiasedBases_dim15` in the source file above, which may use definitions and notation from that file.

```lean
theorem mutuallyUnbiasedBases_dim15 :
    IsMaxMUBCount 15 (mutuallyUnbiasedBases_dim15.answer)
```

## Success test

Prove the statement, or prove its negation. The proof must compile against the source file at commit `9097e2f90e66d2f6244209cb1c07f7120d17ec53` with toolchain `leanprover/lean4:v4.33.1`, contain no `sorry`, and use no axioms beyond `propext`, `Classical.choice` and `Quot.sound`. `native_decide` is not allowed. Three verifiers, each on a different model, must each check it (see `docs/build-brief.md` §6).

## Vetting checklist (to promote from `unvetted` to `open`)

- [ ] Still open: no published solution found (record the search).
- [ ] The formal statement says what the description says (meaning review, three reviewers on different models).
- [ ] No lab needed (always true for this kind).
