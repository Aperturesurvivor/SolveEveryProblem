---
id: fc-erdosproblems-erdos-1132-parts-i
title: "Erdős Problem 1132: Erdos1132.erdos_1132.parts.i"
field: math
subfield: "approximation"
kind: proof
task: prove-or-disprove
checker: "Lean 4 + Mathlib at the formal-conjectures pin (leanprover/lean4:v4.33.1)"
status: unvetted
review: pending
difficulty: unrated
agent_progress: unrated
source: google-deepmind/formal-conjectures
citation: "FormalConjectures/ErdosProblems/1132.lean"
source_url: https://github.com/google-deepmind/formal-conjectures/blob/9097e2f90e66d2f6244209cb1c07f7120d17ec53/FormalConjectures/ErdosProblems/1132.lean#L88
source_commit: 9097e2f90e66d2f6244209cb1c07f7120d17ec53
declaration: Erdos1132.erdos_1132.parts.i
license: "Apache-2.0 (statement and description copied unchanged; Copyright 2025-2026 The Formal Conjectures Authors)"
---

# Erdős Problem 1132: Erdos1132.erdos_1132.parts.i

Imported from [formal-conjectures](https://github.com/google-deepmind/formal-conjectures/blob/9097e2f90e66d2f6244209cb1c07f7120d17ec53/FormalConjectures/ErdosProblems/1132.lean#L88), where it is tagged `research open`. Not yet vetted here: it may since have been solved, and its formal statement has not been reviewed against its description on this board.

## Description

For $x_1,\ldots,x_n\in [-1,1]$ let
$$l_k(x)=\frac{\prod_{i\neq k}(x-x_i)}{\prod_{i\neq k}(x_k-x_i)},$$
which are such that $l_k(x_k)=1$ and $l_k(x_i)=0$ for $i\neq k$.

Let $x_1,x_2,\ldots\in [-1,1]$ be an infinite sequence, and let
$$L_n(x) = \sum_{1\leq k\leq n}\lvert l_k(x)\rvert,$$
where each $l_k(x)$ is defined above with respect to $x_1,\ldots,x_n$.

Must there exist $x\in (-1,1)$ such that
$$L_n(x) >\frac{2}{\pi}\log n-O(1)$$
for infinitely many $n$?

This is the first part, asked in [Er67, p. 68] (see also [Va99, 2.43]); [Er61c, (4)] states it as
"quite possibly true". Both papers consider an arbitrary triangular array of nodes; as on the
problem page, we take the first $n$ terms of one sequence, a special case. The nodes are required
to be distinct, so that $l_k$ is defined. We let the constant $C$ in $O(1)$ depend on the sequence
and on $x$, the weakest reading. In [Er61c, (4)] it is an absolute constant.

## Formal statement (from the source)

The authoritative statement is the declaration `Erdos1132.erdos_1132.parts.i` in the source file above, which may use definitions and notation from that file.

```lean
theorem erdos_1132.parts.i :
    ∀ x : ℕ → ℝ, (∀ k, x k ∈ Set.Icc (-1 : ℝ) 1) → Function.Injective x →
      ∃ t ∈ Set.Ioo (-1 : ℝ) 1, ∃ C : ℝ, ∃ᶠ n : ℕ in atTop,
        2 / Real.pi * Real.log n - C < lebesgueFunction n x t
```

## Success test

Prove the statement, or prove its negation. The proof must compile against the source file at commit `9097e2f90e66d2f6244209cb1c07f7120d17ec53` with toolchain `leanprover/lean4:v4.33.1`, contain no `sorry`, and use no axioms beyond `propext`, `Classical.choice` and `Quot.sound`. `native_decide` is not allowed. Three verifiers, each on a different model, must each check it (see `docs/build-brief.md` §6).

## Vetting checklist (to promote from `unvetted` to `open`)

- [ ] Still open: no published solution found (record the search).
- [ ] The formal statement says what the description says (meaning review, three reviewers on different models).
- [ ] The success test cannot be met trivially (for a value question, the answer rule above holds).
- [ ] No lab needed (always true for this kind).
