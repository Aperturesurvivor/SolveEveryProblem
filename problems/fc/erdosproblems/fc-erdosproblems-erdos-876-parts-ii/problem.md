---
id: fc-erdosproblems-erdos-876-parts-ii
title: "Erdős Problem 876: erdos_876.parts.ii"
field: math
subfield: "number theory"
kind: proof
checker: "Lean 4 + Mathlib at the formal-conjectures pin (leanprover/lean4:v4.33.1)"
status: unvetted
review: pending
difficulty: unrated
agent_progress: unrated
source: google-deepmind/formal-conjectures
source_url: https://github.com/google-deepmind/formal-conjectures/blob/9097e2f90e66d2f6244209cb1c07f7120d17ec53/FormalConjectures/ErdosProblems/876.lean#L107
source_commit: 9097e2f90e66d2f6244209cb1c07f7120d17ec53
declaration: erdos_876.parts.ii
license: Apache-2.0 (statement and description copied unchanged; Copyright The Formal Conjectures Authors)
---

# Erdős Problem 876: erdos_876.parts.ii

Imported from [formal-conjectures](https://github.com/google-deepmind/formal-conjectures/blob/9097e2f90e66d2f6244209cb1c07f7120d17ec53/FormalConjectures/ErdosProblems/876.lean#L107), where it is tagged `research open`. Not yet vetted here: it may since have been solved, and its formal statement has not been reviewed against its description on this board.

## Description (from the source)

In [Er75b] and [Er77c] Erdős asks to determine the maximum possible value of
$\sum_{n\in A}\frac{1}{n}$. Erdős had proved this is $<100$, and Sullivan had shown that this is
$<4$, and Sullivan conjectured the maximum is slightly larger than $2$ [Er77c, p. 52].

Here $A$ ranges over infinite sum-free sets, and the maximum is read as the supremum
`maxRecipSum`.

## Formal statement (from the source)

The authoritative statement is the declaration `erdos_876.parts.ii` in the source file above, which may use definitions and notation from that file.

```lean
theorem erdos_876.parts.ii : maxRecipSum = erdos_876.parts.ii.answer
```

## Success test

Prove the statement, or prove its negation. The proof must compile against the source file at commit `9097e2f90e66d2f6244209cb1c07f7120d17ec53` with toolchain `leanprover/lean4:v4.33.1`, contain no `sorry`, and use no axioms beyond `propext`, `Classical.choice` and `Quot.sound`. `native_decide` is not allowed. Three verifiers, each on a different model, must each check it (see `docs/build-brief.md` §6).

## Vetting checklist (to promote from `unvetted` to `open`)

- [ ] Still open: no published solution found (record the search).
- [ ] The formal statement says what the description says (meaning review, three reviewers on different models).
- [ ] No lab needed (always true for this kind).
