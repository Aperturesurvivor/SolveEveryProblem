---
id: fc-erdosproblems-erdos-838-parts-i
title: "Erdős Problem 838: erdos_838.parts.i"
field: math
subfield: "convex and discrete geometry"
kind: proof
checker: "Lean 4 + Mathlib at the formal-conjectures pin (leanprover/lean4:v4.33.1)"
status: unvetted
review: pending
difficulty: unrated
agent_progress: unrated
source: google-deepmind/formal-conjectures
source_url: https://github.com/google-deepmind/formal-conjectures/blob/9097e2f90e66d2f6244209cb1c07f7120d17ec53/FormalConjectures/ErdosProblems/838.lean#L67
source_commit: 9097e2f90e66d2f6244209cb1c07f7120d17ec53
declaration: erdos_838.parts.i
license: Apache-2.0 (statement and description copied unchanged; Copyright The Formal Conjectures Authors)
---

# Erdős Problem 838: erdos_838.parts.i

Imported from [formal-conjectures](https://github.com/google-deepmind/formal-conjectures/blob/9097e2f90e66d2f6244209cb1c07f7120d17ec53/FormalConjectures/ErdosProblems/838.lean#L67), where it is tagged `research open`. Not yet vetted here: it may since have been solved, and its formal statement has not been reviewed against its description on this board.

## Description (from the source)

Let $f(n)$ be maximal such that any $n$ points in $\mathbb{R}^2$, with no three on a line,
determine at least $f(n)$ different convex subsets. Estimate $f(n)$ - in particular, does there
exist a constant $c$ such that
$$\lim \frac{\log f(n)}{(\log n)^2}=c?$$

A question of Erdős and Hammer [Er78c, pp. 52-53]. This is the first part. We read "estimate" as
asking for an asymptotic formula for $\log f(n)$.

## Formal statement (from the source)

The authoritative statement is the declaration `erdos_838.parts.i` in the source file above, which may use definitions and notation from that file.

```lean
theorem erdos_838.parts.i :
    (fun n : ℕ ↦ Real.log (f n)) ~[atTop] erdos_838.parts.i.answer
```

## Success test

Prove the statement, or prove its negation. The proof must compile against the source file at commit `9097e2f90e66d2f6244209cb1c07f7120d17ec53` with toolchain `leanprover/lean4:v4.33.1`, contain no `sorry`, and use no axioms beyond `propext`, `Classical.choice` and `Quot.sound`. `native_decide` is not allowed. Three verifiers, each on a different model, must each check it (see `docs/build-brief.md` §6).

## Vetting checklist (to promote from `unvetted` to `open`)

- [ ] Still open: no published solution found (record the search).
- [ ] The formal statement says what the description says (meaning review, three reviewers on different models).
- [ ] No lab needed (always true for this kind).
