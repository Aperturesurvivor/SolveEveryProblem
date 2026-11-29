---
id: fc-openquantumproblems-35-ame-10-10-open
title: "Open Quantum Problem 35: existence of absolutely maximally entangled pure states: OpenQuantumProblem35.ame_10_10_open"
field: math
subfield: "combinatorics; linear algebra; quantum theory; information and communication"
kind: proof
task: prove-or-disprove
checker: "Lean 4 + Mathlib at the formal-conjectures pin (leanprover/lean4:v4.33.1)"
status: unvetted
review: pending
difficulty: unrated
agent_progress: unrated
source: google-deepmind/formal-conjectures
citation: "FormalConjectures/OpenQuantumProblems/35.lean"
source_url: https://github.com/google-deepmind/formal-conjectures/blob/9097e2f90e66d2f6244209cb1c07f7120d17ec53/FormalConjectures/OpenQuantumProblems/35.lean#L846
source_commit: 9097e2f90e66d2f6244209cb1c07f7120d17ec53
declaration: OpenQuantumProblem35.ame_10_10_open
license: "Apache-2.0 (statement and description copied unchanged; Copyright 2025-2026 The Formal Conjectures Authors)"
---

# Open Quantum Problem 35: existence of absolutely maximally entangled pure states: OpenQuantumProblem35.ame_10_10_open

Imported from [formal-conjectures](https://github.com/google-deepmind/formal-conjectures/blob/9097e2f90e66d2f6244209cb1c07f7120d17ec53/FormalConjectures/OpenQuantumProblems/35.lean#L846), where it is tagged `research open`. Not yet vetted here: it may since have been solved, and its formal statement has not been reviewed against its description on this board.

## Description

Open benchmark statement: does an $\mathrm{AME}(10,10)$ state exist?

## Formal statement (from the source)

The authoritative statement is the declaration `OpenQuantumProblem35.ame_10_10_open` in the source file above, which may use definitions and notation from that file.

```lean
theorem ame_10_10_open :
    ExistsAME 10 10
```

## Success test

Prove the statement, or prove its negation. The proof must compile against the source file at commit `9097e2f90e66d2f6244209cb1c07f7120d17ec53` with toolchain `leanprover/lean4:v4.33.1`, contain no `sorry`, and use no axioms beyond `propext`, `Classical.choice` and `Quot.sound`. `native_decide` is not allowed. Three verifiers, each on a different model, must each check it (see `docs/build-brief.md` §6).

## Vetting checklist (to promote from `unvetted` to `open`)

- [ ] Still open: no published solution found (record the search).
- [ ] The formal statement says what the description says (meaning review, three reviewers on different models).
- [ ] The success test cannot be met trivially (for a value question, the answer rule above holds).
- [ ] No lab needed (always true for this kind).
