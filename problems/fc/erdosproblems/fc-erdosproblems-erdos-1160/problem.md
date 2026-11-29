---
id: fc-erdosproblems-erdos-1160
title: "Erdős Problem 1160: Erdos1160.erdos_1160"
field: math
subfield: "group theory"
kind: proof
task: prove-or-disprove
checker: "Lean 4 + Mathlib at the formal-conjectures pin (leanprover/lean4:v4.33.1)"
status: unvetted
review: pending
difficulty: unrated
agent_progress: unrated
source: google-deepmind/formal-conjectures
citation: "FormalConjectures/ErdosProblems/1160.lean"
source_url: https://github.com/google-deepmind/formal-conjectures/blob/9097e2f90e66d2f6244209cb1c07f7120d17ec53/FormalConjectures/ErdosProblems/1160.lean#L72
source_commit: 9097e2f90e66d2f6244209cb1c07f7120d17ec53
declaration: Erdos1160.erdos_1160
license: "Apache-2.0 (statement and description copied unchanged; Copyright 2025-2026 The Formal Conjectures Authors)"
---

# Erdős Problem 1160: Erdos1160.erdos_1160

Imported from [formal-conjectures](https://github.com/google-deepmind/formal-conjectures/blob/9097e2f90e66d2f6244209cb1c07f7120d17ec53/FormalConjectures/ErdosProblems/1160.lean#L72), where it is tagged `research open`. Not yet vetted here: it may since have been solved, and its formal statement has not been reviewed against its description on this board.

## Description

Let $g(n)$ denote the number of groups of order $n$. If $n\leq 2^m$ then
$g(n)\leq g(2^m)$.

This is [Va99, 5.71] and an open problem (Question 22.16) in [BNV07], where its origin could not
be traced. It has been attributed to Erdős, Higman and others. Pantelidakis [Pa03] proved it for
odd $n$ and $m\geq 3619$.

It is a conjecture, not a question. We take $n\geq 1$; for $n=0$ it holds trivially, since
$g(0)=0$.

## Formal statement (from the source)

The authoritative statement is the declaration `Erdos1160.erdos_1160` in the source file above, which may use definitions and notation from that file.

```lean
theorem erdos_1160 : ∀ n m : ℕ, 0 < n → n ≤ 2 ^ m → g n ≤ g (2 ^ m)
```

## Success test

Prove the statement, or prove its negation. The proof must compile against the source file at commit `9097e2f90e66d2f6244209cb1c07f7120d17ec53` with toolchain `leanprover/lean4:v4.33.1`, contain no `sorry`, and use no axioms beyond `propext`, `Classical.choice` and `Quot.sound`. `native_decide` is not allowed. Three verifiers, each on a different model, must each check it (see `docs/build-brief.md` §6).

## Vetting checklist (to promote from `unvetted` to `open`)

- [ ] Still open: no published solution found (record the search).
- [ ] The formal statement says what the description says (meaning review, three reviewers on different models).
- [ ] The success test cannot be met trivially (for a value question, the answer rule above holds).
- [ ] No lab needed (always true for this kind).
