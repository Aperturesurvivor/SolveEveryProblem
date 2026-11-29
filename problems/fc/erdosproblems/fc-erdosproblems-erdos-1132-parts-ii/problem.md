---
id: fc-erdosproblems-erdos-1132-parts-ii
title: "Erdős Problem 1132: Erdos1132.erdos_1132.parts.ii"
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
source_url: https://github.com/google-deepmind/formal-conjectures/blob/9097e2f90e66d2f6244209cb1c07f7120d17ec53/FormalConjectures/ErdosProblems/1132.lean#L119
source_commit: 9097e2f90e66d2f6244209cb1c07f7120d17ec53
declaration: Erdos1132.erdos_1132.parts.ii
license: "Apache-2.0 (statement and description copied unchanged; Copyright 2025-2026 The Formal Conjectures Authors)"
---

# Erdős Problem 1132: Erdos1132.erdos_1132.parts.ii

Imported from [formal-conjectures](https://github.com/google-deepmind/formal-conjectures/blob/9097e2f90e66d2f6244209cb1c07f7120d17ec53/FormalConjectures/ErdosProblems/1132.lean#L119), where it is tagged `research open`. Not yet vetted here: it may since have been solved, and its formal statement has not been reviewed against its description on this board.

## Description

For $x_1,\ldots,x_n\in [-1,1]$ let
$$l_k(x)=\frac{\prod_{i\neq k}(x-x_i)}{\prod_{i\neq k}(x_k-x_i)},$$
which are such that $l_k(x_k)=1$ and $l_k(x_i)=0$ for $i\neq k$.

Let $x_1,x_2,\ldots\in [-1,1]$ be an infinite sequence, and let
$$L_n(x) = \sum_{1\leq k\leq n}\lvert l_k(x)\rvert,$$
where each $l_k(x)$ is defined above with respect to $x_1,\ldots,x_n$.

Is it true that
$$\limsup_{n\to \infty}\frac{L_n(x)}{\log n}\geq \frac{2}{\pi}$$
for almost all $x\in (-1,1)$?

This is the second part, asked in [Er67, p. 68] ("Perhaps (7) holds for almost all $x_0$"), again
for triangular arrays. The nodes are required to be distinct. We write the $\limsup$ condition as:
for every $\varepsilon>0$, there are infinitely many $n$ with
$$L_n(x)\geq\left(\frac{2}{\pi}-\varepsilon\right)\log n.$$
This is equivalent, and avoids the junk value of a real `limsup` of an unbounded sequence.

The problem page says that a result of Bernstein [Be31] implies that the set of such $x$ is
everywhere dense. In [Er67, p. 68] Erdős derives this from his own unpublished bound (6), which
sharpens a result of Bernstein. It also follows from `erdos_1132.variants.tao` with
$\omega(n)=\log\log n$.

## Formal statement (from the source)

The authoritative statement is the declaration `Erdos1132.erdos_1132.parts.ii` in the source file above, which may use definitions and notation from that file.

```lean
theorem erdos_1132.parts.ii :
    ∀ x : ℕ → ℝ, (∀ k, x k ∈ Set.Icc (-1 : ℝ) 1) → Function.Injective x →
      ∀ᵐ t ∂(volume.restrict (Set.Ioo (-1 : ℝ) 1)),
        ∀ ε > (0 : ℝ), ∃ᶠ n : ℕ in atTop,
          (2 / Real.pi - ε) * Real.log n ≤ lebesgueFunction n x t
```

## Success test

Prove the statement, or prove its negation. The proof must compile against the source file at commit `9097e2f90e66d2f6244209cb1c07f7120d17ec53` with toolchain `leanprover/lean4:v4.33.1`, contain no `sorry`, and use no axioms beyond `propext`, `Classical.choice` and `Quot.sound`. `native_decide` is not allowed. Three verifiers, each on a different model, must each check it (see `docs/build-brief.md` §6).

## Vetting checklist (to promote from `unvetted` to `open`)

- [ ] Still open: no published solution found (record the search).
- [ ] The formal statement says what the description says (meaning review, three reviewers on different models).
- [ ] The success test cannot be met trivially (for a value question, the answer rule above holds).
- [ ] No lab needed (always true for this kind).
