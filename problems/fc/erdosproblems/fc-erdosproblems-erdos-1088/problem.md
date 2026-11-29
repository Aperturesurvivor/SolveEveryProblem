---
id: fc-erdosproblems-erdos-1088
title: "Erdős Problem 1088: Erdos1088.erdos_1088"
field: math
subfield: "geometry"
kind: proof
task: prove-or-disprove
checker: "Lean 4 + Mathlib at the formal-conjectures pin (leanprover/lean4:v4.33.1)"
status: unvetted
review: pending
difficulty: unrated
agent_progress: unrated
source: google-deepmind/formal-conjectures
citation: "FormalConjectures/ErdosProblems/1088.lean"
source_url: https://github.com/google-deepmind/formal-conjectures/blob/9097e2f90e66d2f6244209cb1c07f7120d17ec53/FormalConjectures/ErdosProblems/1088.lean#L73
source_commit: 9097e2f90e66d2f6244209cb1c07f7120d17ec53
declaration: Erdos1088.erdos_1088
license: "Apache-2.0 (statement and description copied unchanged; Copyright 2025-2026 The Formal Conjectures Authors)"
---

# Erdős Problem 1088: Erdos1088.erdos_1088

Imported from [formal-conjectures](https://github.com/google-deepmind/formal-conjectures/blob/9097e2f90e66d2f6244209cb1c07f7120d17ec53/FormalConjectures/ErdosProblems/1088.lean#L73), where it is tagged `research open`. Not yet vetted here: it may since have been solved, and its formal statement has not been reviewed against its description on this board.

## Description

Let $f_d(n)$ be the minimal $m$ such that any set of $m$ points in $\mathbb{R}^d$ contains a set of
$n$ points for which any two determined distances are distinct. Erdős Problem 1088 asks to
estimate $f_d(n)$. In particular, is it true that, for every fixed $n \geq 3$,
$$
f_d(n) = 2^{o(d)}
$$
as $d \to \infty$?

The little-$o$ condition is stated after taking the base-$2$ logarithm.

## Formal statement (from the source)

The authoritative statement is the declaration `Erdos1088.erdos_1088` in the source file above, which may use definitions and notation from that file.

```lean
theorem erdos_1088 :
    ∀ n ≥ 3,
      (fun d : ℕ ↦ Real.logb 2 (f d n : ℝ)) =o[atTop] (fun d : ℕ ↦ (d : ℝ))
```

## Success test

Prove the statement, or prove its negation. The proof must compile against the source file at commit `9097e2f90e66d2f6244209cb1c07f7120d17ec53` with toolchain `leanprover/lean4:v4.33.1`, contain no `sorry`, and use no axioms beyond `propext`, `Classical.choice` and `Quot.sound`. `native_decide` is not allowed. Three verifiers, each on a different model, must each check it (see `docs/build-brief.md` §6).

## Vetting checklist (to promote from `unvetted` to `open`)

- [ ] Still open: no published solution found (record the search).
- [ ] The formal statement says what the description says (meaning review, three reviewers on different models).
- [ ] The success test cannot be met trivially (for a value question, the answer rule above holds).
- [ ] No lab needed (always true for this kind).
