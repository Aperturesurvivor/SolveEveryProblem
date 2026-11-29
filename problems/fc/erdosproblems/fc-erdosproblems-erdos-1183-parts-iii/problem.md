---
id: fc-erdosproblems-erdos-1183-parts-iii
title: "Erdős Problem 1183: Erdos1183.erdos_1183.parts.iii"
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
citation: "FormalConjectures/ErdosProblems/1183.lean"
source_url: https://github.com/google-deepmind/formal-conjectures/blob/9097e2f90e66d2f6244209cb1c07f7120d17ec53/FormalConjectures/ErdosProblems/1183.lean#L110
source_commit: 9097e2f90e66d2f6244209cb1c07f7120d17ec53
declaration: Erdos1183.erdos_1183.parts.iii
license: "Apache-2.0 (statement and description copied unchanged; Copyright 2025-2026 The Formal Conjectures Authors)"
---

# Erdős Problem 1183: Erdos1183.erdos_1183.parts.iii

Imported from [formal-conjectures](https://github.com/google-deepmind/formal-conjectures/blob/9097e2f90e66d2f6244209cb1c07f7120d17ec53/FormalConjectures/ErdosProblems/1183.lean#L110), where it is tagged `research open`. Not yet vetted here: it may since have been solved, and its formal statement has not been reviewed against its description on this board.

## Description

Let $f(n)$ be maximal such that in any $2$-colouring of the subsets of $\{1,\ldots,n\}$ there is
always a monochromatic family of at least $f(n)$ sets which is closed under taking unions and
intersections. Estimate $f(n)$.

Let $F(n)$ be defined similarly, except that we only require the family be closed under taking
unions. Estimate $F(n)$. In particular, is it true that $F(n)\geq n^{\omega(n)}$ for some
$\omega(n)\to \infty$ as $n\to \infty$, and $F(n)<(1+o(1))^n$?

This is the third part, the "in particular" question: both conjuncts must hold. We state it as
printed in [Er78, p. 39]: $F(n) > n^c$ for every $c$ if $n > n_0(c)$, and
$F(n) < (1+\varepsilon)^n$ for every $\varepsilon > 0$ if $n > n_0(\varepsilon)$.

## Formal statement (from the source)

The authoritative statement is the declaration `Erdos1183.erdos_1183.parts.iii` in the source file above, which may use definitions and notation from that file.

```lean
theorem erdos_1183.parts.iii :
    (∀ c : ℝ, ∀ᶠ n : ℕ in atTop, (n : ℝ) ^ c < (F n : ℝ)) ∧
      ∀ ε : ℝ, 0 < ε → ∀ᶠ n : ℕ in atTop, (F n : ℝ) < (1 + ε) ^ n
```

## Success test

Prove the statement, or prove its negation. The proof must compile against the source file at commit `9097e2f90e66d2f6244209cb1c07f7120d17ec53` with toolchain `leanprover/lean4:v4.33.1`, contain no `sorry`, and use no axioms beyond `propext`, `Classical.choice` and `Quot.sound`. `native_decide` is not allowed. Three verifiers, each on a different model, must each check it (see `docs/build-brief.md` §6).

## Vetting checklist (to promote from `unvetted` to `open`)

- [ ] Still open: no published solution found (record the search).
- [ ] The formal statement says what the description says (meaning review, three reviewers on different models).
- [ ] The success test cannot be met trivially (for a value question, the answer rule above holds).
- [ ] No lab needed (always true for this kind).
