---
id: fc-erdosproblems-erdos-483
title: "Erdős Problem 483: Erdos483.erdos_483"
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
citation: "FormalConjectures/ErdosProblems/483.lean"
source_url: https://github.com/google-deepmind/formal-conjectures/blob/9097e2f90e66d2f6244209cb1c07f7120d17ec53/FormalConjectures/ErdosProblems/483.lean#L64
source_commit: 9097e2f90e66d2f6244209cb1c07f7120d17ec53
declaration: Erdos483.erdos_483
license: "Apache-2.0 (statement and description copied unchanged; Copyright 2025-2026 The Formal Conjectures Authors)"
---

# Erdős Problem 483: Erdos483.erdos_483

Imported from [formal-conjectures](https://github.com/google-deepmind/formal-conjectures/blob/9097e2f90e66d2f6244209cb1c07f7120d17ec53/FormalConjectures/ErdosProblems/483.lean#L64), where it is tagged `research open`. Not yet vetted here: it may since have been solved, and its formal statement has not been reviewed against its description on this board.

## Description

Let $f(k)$ be the minimal $N$ such that if $\{1,\ldots,N\}$ is $k$-coloured then
there is a monochromatic solution to $a+b=c$. Estimate $f(k)$. In particular, is it true
that $f(k) < c^k$ for some constant $c>0$?

The exponential bound is stated directly: for every positive number of colours, there is
a forcing interval of length strictly below $c^k$. This is equivalent to the bound on the
least forcing threshold and avoids choosing a default value for that threshold.

## Formal statement (from the source)

The authoritative statement is the declaration `Erdos483.erdos_483` in the source file above, which may use definitions and notation from that file.

```lean
theorem erdos_483 :
    ∃ C : ℝ, 0 < C ∧ ∀ k : ℕ, 0 < k →
      ∃ N : ℕ, (N : ℝ) < C ^ k ∧ Forces k N
```

## Success test

Prove the statement, or prove its negation. The proof must compile against the source file at commit `9097e2f90e66d2f6244209cb1c07f7120d17ec53` with toolchain `leanprover/lean4:v4.33.1`, contain no `sorry`, and use no axioms beyond `propext`, `Classical.choice` and `Quot.sound`. `native_decide` is not allowed. Three verifiers, each on a different model, must each check it (see `docs/build-brief.md` §6).

## Vetting checklist (to promote from `unvetted` to `open`)

- [ ] Still open: no published solution found (record the search).
- [ ] The formal statement says what the description says (meaning review, three reviewers on different models).
- [ ] The success test cannot be met trivially (for a value question, the answer rule above holds).
- [ ] No lab needed (always true for this kind).
