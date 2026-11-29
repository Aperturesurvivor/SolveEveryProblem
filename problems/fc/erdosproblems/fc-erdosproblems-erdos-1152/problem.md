---
id: fc-erdosproblems-erdos-1152
title: "Erdős Problem 1152: Erdos1152.erdos_1152"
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
citation: "FormalConjectures/ErdosProblems/1152.lean"
source_url: https://github.com/google-deepmind/formal-conjectures/blob/9097e2f90e66d2f6244209cb1c07f7120d17ec53/FormalConjectures/ErdosProblems/1152.lean#L61
source_commit: 9097e2f90e66d2f6244209cb1c07f7120d17ec53
declaration: Erdos1152.erdos_1152
license: "Apache-2.0 (statement and description copied unchanged; Copyright 2025-2026 The Formal Conjectures Authors)"
---

# Erdős Problem 1152: Erdos1152.erdos_1152

Imported from [formal-conjectures](https://github.com/google-deepmind/formal-conjectures/blob/9097e2f90e66d2f6244209cb1c07f7120d17ec53/FormalConjectures/ErdosProblems/1152.lean#L61), where it is tagged `research open`. Not yet vetted here: it may since have been solved, and its formal statement has not been reviewed against its description on this board.

## Description

For $n\geq 1$ fix some sequence of $n$ distinct numbers $x_{1n},\ldots,x_{nn}\in [-1,1]$. Let
$\epsilon=\epsilon(n)\to 0$.

Does there always exist a continuous function $f:[-1,1]\to \mathbb{R}$ such that if $p_n$ is a
sequence of polynomials, with degrees $\deg p_n<(1+\epsilon(n))n$, such that
$p_n(x_{kn})=f(x_{kn})$ for all $1\leq k\leq n$, then $p_n(x)\not\to f(x)$ for almost all
$x\in [-1,1]$?

This is Problem 2.42 in [Va99]. The $n$ nodes of the $n$-th row form the finite set `nodes n`.
We take $\epsilon(n)>0$. A smaller $\epsilon$ only shrinks the class of $p_n$, so this is
equivalent to allowing any real $\epsilon(n)\to 0$. We impose the degree bound only for
$n\geq 1$, since for $n=0$ the bound `natDegree < 0` can never hold. We read
"$p_n(x)\not\to f(x)$ for almost all $x$" as: for almost every $x$, the sequence $p_n(x)$ does
not converge to $f(x)$.

For $\deg p_n<n$ the interpolating polynomial is unique (the Lagrange polynomial). Erdős, Kroó
and Szabados [EKS89, pp. 232-233] give necessary and sufficient conditions on the nodes under
which, for every continuous $f$ and every fixed $\epsilon>0$, there are interpolating polynomials
of degree at most $\lfloor n(1+\epsilon)\rfloor$ approximating $f$ at the rate of the best
uniform approximation (in particular converging uniformly to $f$).

## Formal statement (from the source)

The authoritative statement is the declaration `Erdos1152.erdos_1152` in the source file above, which may use definitions and notation from that file.

```lean
theorem erdos_1152 :
    ∀ nodes : ℕ → Finset ℝ, (∀ n, (nodes n).card = n) →
      (∀ n, ∀ x ∈ nodes n, x ∈ Set.Icc (-1 : ℝ) 1) →
      ∀ ε : ℕ → ℝ, (∀ n, 0 < ε n) → Tendsto ε atTop (𝓝 0) →
        ∃ f : ℝ → ℝ, ContinuousOn f (Set.Icc (-1 : ℝ) 1) ∧
          ∀ p : ℕ → ℝ[X],
            (∀ n : ℕ, 1 ≤ n → ((p n).natDegree : ℝ) < (1 + ε n) * n) →
            (∀ n, ∀ x ∈ nodes n, (p n).eval x = f x) →
              ∀ᵐ t ∂(volume.restrict (Set.Icc (-1 : ℝ) 1)),
                ¬ Tendsto (fun n => (p n).eval t) atTop (𝓝 (f t))
```

## Success test

Prove the statement, or prove its negation. The proof must compile against the source file at commit `9097e2f90e66d2f6244209cb1c07f7120d17ec53` with toolchain `leanprover/lean4:v4.33.1`, contain no `sorry`, and use no axioms beyond `propext`, `Classical.choice` and `Quot.sound`. `native_decide` is not allowed. Three verifiers, each on a different model, must each check it (see `docs/build-brief.md` §6).

## Vetting checklist (to promote from `unvetted` to `open`)

- [ ] Still open: no published solution found (record the search).
- [ ] The formal statement says what the description says (meaning review, three reviewers on different models).
- [ ] The success test cannot be met trivially (for a value question, the answer rule above holds).
- [ ] No lab needed (always true for this kind).
