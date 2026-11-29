---
id: fc-erdosproblems-erdos-790-parts-i
title: "Erdős Problem 790: erdos_790.parts.i"
field: math
subfield: "combinatorics; number theory"
kind: proof
checker: "Lean 4 + Mathlib at the formal-conjectures pin (leanprover/lean4:v4.33.1)"
status: unvetted
review: pending
difficulty: unrated
agent_progress: unrated
source: google-deepmind/formal-conjectures
source_url: https://github.com/google-deepmind/formal-conjectures/blob/9097e2f90e66d2f6244209cb1c07f7120d17ec53/FormalConjectures/ErdosProblems/790.lean#L66
source_commit: 9097e2f90e66d2f6244209cb1c07f7120d17ec53
declaration: erdos_790.parts.i
license: Apache-2.0 (statement and description copied unchanged; Copyright The Formal Conjectures Authors)
---

# Erdős Problem 790: erdos_790.parts.i

Imported from [formal-conjectures](https://github.com/google-deepmind/formal-conjectures/blob/9097e2f90e66d2f6244209cb1c07f7120d17ec53/FormalConjectures/ErdosProblems/790.lean#L66), where it is tagged `research open`. Not yet vetted here: it may since have been solved, and its formal statement has not been reviewed against its description on this board.

## Description (from the source)

Let $l(n)$ be maximal such that if $A\subset\mathbb{Z}$ with $\lvert A\rvert=n$
then there exists a sum-free $B\subseteq A$ with $\lvert B\rvert \geq l(n)$ - that is,
$B$ is such that there are no solutions to $a_1=a_2+\cdots+a_r$
with $a_i\in B$ all distinct.
Estimate $l(n)$.

This is interpreted as asking for the order of growth of $l(n)$.

## Formal statement (from the source)

The authoritative statement is the declaration `erdos_790.parts.i` in the source file above, which may use definitions and notation from that file.

```lean
theorem erdos_790.parts.i :
    (fun n ↦ (l n : ℝ)) =Θ[atTop] erdos_790.parts.i.answer
```

## Success test

Prove the statement, or prove its negation. The proof must compile against the source file at commit `9097e2f90e66d2f6244209cb1c07f7120d17ec53` with toolchain `leanprover/lean4:v4.33.1`, contain no `sorry`, and use no axioms beyond `propext`, `Classical.choice` and `Quot.sound`. `native_decide` is not allowed. Three verifiers, each on a different model, must each check it (see `docs/build-brief.md` §6).

## Vetting checklist (to promote from `unvetted` to `open`)

- [ ] Still open: no published solution found (record the search).
- [ ] The formal statement says what the description says (meaning review, three reviewers on different models).
- [ ] No lab needed (always true for this kind).
