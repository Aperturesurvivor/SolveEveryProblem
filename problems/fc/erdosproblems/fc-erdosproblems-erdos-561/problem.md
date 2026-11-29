---
id: fc-erdosproblems-erdos-561
title: "Erdős Problem 561: Erdos561.erdos_561"
field: math
subfield: "combinatorics"
kind: proof
task: prove-or-disprove
checker: "Lean 4 + Mathlib at the formal-conjectures pin (leanprover/lean4:v4.33.1)"
status: unvetted
review: pending
difficulty: unrated
agent_progress: unrated
source: google-deepmind/formal-conjectures
citation: "FormalConjectures/ErdosProblems/561.lean"
source_url: https://github.com/google-deepmind/formal-conjectures/blob/9097e2f90e66d2f6244209cb1c07f7120d17ec53/FormalConjectures/ErdosProblems/561.lean#L58
source_commit: 9097e2f90e66d2f6244209cb1c07f7120d17ec53
declaration: Erdos561.erdos_561
license: "Apache-2.0 (statement and description copied unchanged; Copyright 2025-2026 The Formal Conjectures Authors)"
---

# Erdős Problem 561: Erdos561.erdos_561

Imported from [formal-conjectures](https://github.com/google-deepmind/formal-conjectures/blob/9097e2f90e66d2f6244209cb1c07f7120d17ec53/FormalConjectures/ErdosProblems/561.lean#L58), where it is tagged `research open`. Not yet vetted here: it may since have been solved, and its formal statement has not been reviewed against its description on this board.

## Description

Let $\hat{R}(G)$ denote the size Ramsey number, the minimal number of edges $m$ such that there
is a graph $H$ with $m$ edges such that in any $2$-colouring of the edges of $H$ there is a
monochromatic copy of $G$.

Let $F_1$ and $F_2$ be the union of stars. More precisely, let
$F_1=\cup_{i\leq s}K_{1,n_i}$ and $F_2=\cup_{j\leq t}K_{1,m_j}$ with
$n_1\geq\cdots\geq n_s\geq1$ and $m_1\geq\cdots\geq m_t\geq1$. Prove that
$$\hat{R}(F_1,F_2)=\sum_{2\leq k\leq s+t}l_k$$
where
$$l_k=\max\{n_i+m_j-1:i+j=k\}.$$

The unions are vertex-disjoint, and $s,t\geq1$. Lean indices start at zero, so the condition
$i+j=k$ is represented by $(i+1)+(j+1)=k$.

## Formal statement (from the source)

The authoritative statement is the declaration `Erdos561.erdos_561` in the source file above, which may use definitions and notation from that file.

```lean
theorem erdos_561 :
    ∀ (s t : ℕ), 1 ≤ s → 1 ≤ t →
    ∀ (n : Fin s → ℕ) (m : Fin t → ℕ),
      Antitone n → Antitone m → (∀ i, 1 ≤ n i) → (∀ j, 1 ≤ m j) →
      sizeRamsey F(s, n) F(t, m) =
        ∑ k ∈ Finset.Icc 2 (s + t),
          ((Finset.univ : Finset (Fin s × Fin t)).filter
            (fun p ↦ (p.1.val + 1) + (p.2.val + 1) = k)).sup
              (fun p ↦ n p.1 + m p.2 - 1)
```

## Success test

Prove the statement, or prove its negation. The proof must compile against the source file at commit `9097e2f90e66d2f6244209cb1c07f7120d17ec53` with toolchain `leanprover/lean4:v4.33.1`, contain no `sorry`, and use no axioms beyond `propext`, `Classical.choice` and `Quot.sound`. `native_decide` is not allowed. Three verifiers, each on a different model, must each check it (see `docs/build-brief.md` §6).

## Vetting checklist (to promote from `unvetted` to `open`)

- [ ] Still open: no published solution found (record the search).
- [ ] The formal statement says what the description says (meaning review, three reviewers on different models).
- [ ] The success test cannot be met trivially (for a value question, the answer rule above holds).
- [ ] No lab needed (always true for this kind).
