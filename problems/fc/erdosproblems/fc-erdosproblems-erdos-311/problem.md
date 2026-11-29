---
id: fc-erdosproblems-erdos-311
title: "Erdős Problem 311: Erdos311.erdos_311"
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
citation: "FormalConjectures/ErdosProblems/311.lean"
source_url: https://github.com/google-deepmind/formal-conjectures/blob/9097e2f90e66d2f6244209cb1c07f7120d17ec53/FormalConjectures/ErdosProblems/311.lean#L55
source_commit: 9097e2f90e66d2f6244209cb1c07f7120d17ec53
declaration: Erdos311.erdos_311
license: "Apache-2.0 (statement and description copied unchanged; Copyright 2025-2026 The Formal Conjectures Authors)"
---

# Erdős Problem 311: Erdos311.erdos_311

Imported from [formal-conjectures](https://github.com/google-deepmind/formal-conjectures/blob/9097e2f90e66d2f6244209cb1c07f7120d17ec53/FormalConjectures/ErdosProblems/311.lean#L55), where it is tagged `research open`. Not yet vetted here: it may since have been solved, and its formal statement has not been reviewed against its description on this board.

## Description

Let $\delta(N)$ be the minimal non-zero value of $\lvert 1-\sum_{n\in A}\frac{1}{n}\rvert$ as $A$
ranges over all subsets of $\{1,\ldots,N\}$. Is it true that
$$\delta(N)=e^{-(c+o(1))N}$$
for some constant $c\in (0,1)$?

The formulation in [ErGr80] has the additional condition that $A$ contains no $S$ with
$\sum_{n\in S}\frac{1}{n}=1$; Kovac (in the comments on the problem page) showed that the
formulation above is equivalent. We state $\delta(N)=e^{-(c+o(1))N}$ as
$-\log \delta(N) / N \to c$.

## Formal statement (from the source)

The authoritative statement is the declaration `Erdos311.erdos_311` in the source file above, which may use definitions and notation from that file.

```lean
theorem erdos_311 :
    ∃ c ∈ Set.Ioo (0 : ℝ) 1,
      Tendsto (fun N : ℕ => -Real.log (delta N) / N) atTop (𝓝 c)
```

## Success test

Prove the statement, or prove its negation. The proof must compile against the source file at commit `9097e2f90e66d2f6244209cb1c07f7120d17ec53` with toolchain `leanprover/lean4:v4.33.1`, contain no `sorry`, and use no axioms beyond `propext`, `Classical.choice` and `Quot.sound`. `native_decide` is not allowed. Three verifiers, each on a different model, must each check it (see `docs/build-brief.md` §6).

## Vetting checklist (to promote from `unvetted` to `open`)

- [ ] Still open: no published solution found (record the search).
- [ ] The formal statement says what the description says (meaning review, three reviewers on different models).
- [ ] The success test cannot be met trivially (for a value question, the answer rule above holds).
- [ ] No lab needed (always true for this kind).
