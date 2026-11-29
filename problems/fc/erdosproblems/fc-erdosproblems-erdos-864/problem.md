---
id: fc-erdosproblems-erdos-864
title: "Erdős Problem 864: Erdos864.erdos_864"
field: math
subfield: "combinatorics; number theory"
kind: proof
task: prove-or-disprove
checker: "Lean 4 + Mathlib at the formal-conjectures pin (leanprover/lean4:v4.33.1)"
status: unvetted
review: pending
difficulty: unrated
agent_progress: unrated
source: google-deepmind/formal-conjectures
citation: "FormalConjectures/ErdosProblems/864.lean"
source_url: https://github.com/google-deepmind/formal-conjectures/blob/9097e2f90e66d2f6244209cb1c07f7120d17ec53/FormalConjectures/ErdosProblems/864.lean#L65
source_commit: 9097e2f90e66d2f6244209cb1c07f7120d17ec53
declaration: Erdos864.erdos_864
license: "Apache-2.0 (statement and description copied unchanged; Copyright 2025-2026 The Formal Conjectures Authors)"
---

# Erdős Problem 864: Erdos864.erdos_864

Imported from [formal-conjectures](https://github.com/google-deepmind/formal-conjectures/blob/9097e2f90e66d2f6244209cb1c07f7120d17ec53/FormalConjectures/ErdosProblems/864.lean#L65), where it is tagged `research open`. Not yet vetted here: it may since have been solved, and its formal statement has not been reviewed against its description on this board.

## Description

Let $A\subseteq \{1,\ldots,N\}$ be a set such that there exists at most one $n$ with more than one
solution to $n=a+b$ (with $a\leq b\in A$). Estimate the maximal possible size of $|A|$. In
particular, is it true that
$$|A| \leq (1+o(1))\frac{2}{\sqrt{3}} N^{1/2}?$$

A problem of Erdős and Freud [ErFr91] [Er92c]. For the analogous question with $n=a-b$ they prove
that $\lvert A\rvert\sim N^{1/2}$. This is a weaker form of Erdős Problem 840.

The condition on $A$ is `HasAtMostOneRepeatedSum`. We state the question as follows: for every
$\varepsilon > 0$ and all large $N$, every such set $A$ satisfies
$|A| \leq (1+\varepsilon)\frac{2}{\sqrt{3}} N^{1/2}$.

## Formal statement (from the source)

The authoritative statement is the declaration `Erdos864.erdos_864` in the source file above, which may use definitions and notation from that file.

```lean
theorem erdos_864 :
    ∀ ε : ℝ, 0 < ε → ∀ᶠ N : ℕ in atTop, ∀ A ⊆ Finset.Icc 1 N,
      HasAtMostOneRepeatedSum A →
        (#A : ℝ) ≤ (1 + ε) * (2 / Real.sqrt 3) * Real.sqrt (N : ℝ)
```

## Success test

Prove the statement, or prove its negation. The proof must compile against the source file at commit `9097e2f90e66d2f6244209cb1c07f7120d17ec53` with toolchain `leanprover/lean4:v4.33.1`, contain no `sorry`, and use no axioms beyond `propext`, `Classical.choice` and `Quot.sound`. `native_decide` is not allowed. Three verifiers, each on a different model, must each check it (see `docs/build-brief.md` §6).

## Vetting checklist (to promote from `unvetted` to `open`)

- [ ] Still open: no published solution found (record the search).
- [ ] The formal statement says what the description says (meaning review, three reviewers on different models).
- [ ] The success test cannot be met trivially (for a value question, the answer rule above holds).
- [ ] No lab needed (always true for this kind).
