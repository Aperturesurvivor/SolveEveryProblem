---
id: fc-greensopenproblems-green-86
title: "Ben Green's Open Problem 86: Green86.green_86"
field: math
subfield: "number theory"
kind: proof
task: prove-or-disprove
checker: "Lean 4 + Mathlib at the formal-conjectures pin (leanprover/lean4:v4.33.1)"
status: unvetted
review: pending
difficulty: unrated
agent_progress: unrated
source: google-deepmind/formal-conjectures
citation: "FormalConjectures/GreensOpenProblems/86.lean"
source_url: https://github.com/google-deepmind/formal-conjectures/blob/9097e2f90e66d2f6244209cb1c07f7120d17ec53/FormalConjectures/GreensOpenProblems/86.lean#L68
source_commit: 9097e2f90e66d2f6244209cb1c07f7120d17ec53
declaration: Green86.green_86
license: "Apache-2.0 (statement and description copied unchanged; Copyright 2025-2026 The Formal Conjectures Authors)"
---

# Ben Green's Open Problem 86: Green86.green_86

Imported from [formal-conjectures](https://github.com/google-deepmind/formal-conjectures/blob/9097e2f90e66d2f6244209cb1c07f7120d17ec53/FormalConjectures/GreensOpenProblems/86.lean#L68), where it is tagged `research open`. Not yet vetted here: it may since have been solved, and its formal statement has not been reviewed against its description on this board.

## Description

Let $c > 0$. Let $A$ be a set of $n$ (distinct) integers. Does there exist $\theta$ such that
no interval of length $\frac{1}{n}$ in $\mathbb{R}/\mathbb{Z}$ contains more than $n^c$ of the
numbers $\theta a \pmod 1$, $a \in A$?

We read the question for every $c > 0$ and all $n \ge n_0(c)$. For small $n$ it can fail: for
$A = \{0, 1, 3\}$ and $3^c < 2$, three points with at most one in each interval of length
$1/3$ must be equally spaced, which is impossible. Intervals are half-open; for the question
over all $c > 0$ this does not matter, since a closed interval of length $1/n$ is covered by two
half-open ones. [Gr24] reports that the answer is yes for $c > 1/3$ [KRS00], and that
[Mo94, Problem 17 (4)] attributes the problem to Komlós and Ruzsa.

## Formal statement (from the source)

The authoritative statement is the declaration `Green86.green_86` in the source file above, which may use definitions and notation from that file.

```lean
theorem green_86 :
    ∀ c : ℝ, 0 < c → ∃ n₀ : ℕ, ∀ A : Finset ℤ, n₀ ≤ #A →
      ∃ θ : ℝ, ∀ t : ℝ, (numInInterval A θ t : ℝ) ≤ (#A : ℝ) ^ c
```

## Success test

Prove the statement, or prove its negation. The proof must compile against the source file at commit `9097e2f90e66d2f6244209cb1c07f7120d17ec53` with toolchain `leanprover/lean4:v4.33.1`, contain no `sorry`, and use no axioms beyond `propext`, `Classical.choice` and `Quot.sound`. `native_decide` is not allowed. Three verifiers, each on a different model, must each check it (see `docs/build-brief.md` §6).

## Vetting checklist (to promote from `unvetted` to `open`)

- [ ] Still open: no published solution found (record the search).
- [ ] The formal statement says what the description says (meaning review, three reviewers on different models).
- [ ] The success test cannot be met trivially (for a value question, the answer rule above holds).
- [ ] No lab needed (always true for this kind).
