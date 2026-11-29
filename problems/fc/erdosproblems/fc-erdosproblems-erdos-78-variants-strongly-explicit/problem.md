---
id: fc-erdosproblems-erdos-78-variants-strongly-explicit
title: "Erdős Problem 78: Erdos78.erdos_78.variants.strongly_explicit"
field: math
subfield: "combinatorics; computer science"
kind: proof
task: prove-or-disprove
checker: "Lean 4 + Mathlib at the formal-conjectures pin (leanprover/lean4:v4.33.1)"
status: unvetted
review: pending
difficulty: unrated
agent_progress: unrated
source: google-deepmind/formal-conjectures
citation: "FormalConjectures/ErdosProblems/78.lean"
source_url: https://github.com/google-deepmind/formal-conjectures/blob/9097e2f90e66d2f6244209cb1c07f7120d17ec53/FormalConjectures/ErdosProblems/78.lean#L149
source_commit: 9097e2f90e66d2f6244209cb1c07f7120d17ec53
declaration: Erdos78.erdos_78.variants.strongly_explicit
license: "Apache-2.0 (statement and description copied unchanged; Copyright 2025-2026 The Formal Conjectures Authors)"
---

# Erdős Problem 78: Erdos78.erdos_78.variants.strongly_explicit

Imported from [formal-conjectures](https://github.com/google-deepmind/formal-conjectures/blob/9097e2f90e66d2f6244209cb1c07f7120d17ec53/FormalConjectures/ErdosProblems/78.lean#L149), where it is tagged `research open`. Not yet vetted here: it may since have been solved, and its formal statement has not been reviewed against its description on this board.

## Description

The strongly explicit version of `erdos_78`: an explicit family of graphs on $n$ vertices with no
clique and no independent set of size $\geq c \log n$, where each adjacency query is answered in
time polynomial in $\log n$ (see `stronglyExplicitGraph`).

## Formal statement (from the source)

The authoritative statement is the declaration `Erdos78.erdos_78.variants.strongly_explicit` in the source file above, which may use definitions and notation from that file.

```lean
theorem erdos_78.variants.strongly_explicit :
    ∃ c > (0 : ℝ), ∃ adj : ℕ × ℕ × ℕ → Bool, IsPolyTime adj ∧
      ∀ᶠ n in atTop, NoHomogeneousSet (stronglyExplicitGraph adj n) ⌈c * log n⌉₊
```

## Success test

Prove the statement, or prove its negation. The proof must compile against the source file at commit `9097e2f90e66d2f6244209cb1c07f7120d17ec53` with toolchain `leanprover/lean4:v4.33.1`, contain no `sorry`, and use no axioms beyond `propext`, `Classical.choice` and `Quot.sound`. `native_decide` is not allowed. Three verifiers, each on a different model, must each check it (see `docs/build-brief.md` §6).

## Vetting checklist (to promote from `unvetted` to `open`)

- [ ] Still open: no published solution found (record the search).
- [ ] The formal statement says what the description says (meaning review, three reviewers on different models).
- [ ] The success test cannot be met trivially (for a value question, the answer rule above holds).
- [ ] No lab needed (always true for this kind).
