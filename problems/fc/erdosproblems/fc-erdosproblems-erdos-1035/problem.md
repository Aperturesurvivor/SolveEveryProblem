---
id: fc-erdosproblems-erdos-1035
title: "Erdős Problem 1035: Erdos1035.erdos_1035"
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
citation: "FormalConjectures/ErdosProblems/1035.lean"
source_url: https://github.com/google-deepmind/formal-conjectures/blob/9097e2f90e66d2f6244209cb1c07f7120d17ec53/FormalConjectures/ErdosProblems/1035.lean#L42
source_commit: 9097e2f90e66d2f6244209cb1c07f7120d17ec53
declaration: Erdos1035.erdos_1035
license: "Apache-2.0 (statement and description copied unchanged; Copyright 2025-2026 The Formal Conjectures Authors)"
---

# Erdős Problem 1035: Erdos1035.erdos_1035

Imported from [formal-conjectures](https://github.com/google-deepmind/formal-conjectures/blob/9097e2f90e66d2f6244209cb1c07f7120d17ec53/FormalConjectures/ErdosProblems/1035.lean#L42), where it is tagged `research open`. Not yet vetted here: it may since have been solved, and its formal statement has not been reviewed against its description on this board.

## Description

Is there a constant $c > 0$ such that every graph on $2^n$ vertices with minimum degree
$> (1-c) \cdot 2^n$ contains the $n$-dimensional hypercube $Q_n$?

This is Erdős's question [Er93, p. 345].

See also [576] for the extremal number of edges that guarantee a $Q_n$.

## Formal statement (from the source)

The authoritative statement is the declaration `Erdos1035.erdos_1035` in the source file above, which may use definitions and notation from that file.

```lean
theorem erdos_1035 :
    ∃ c > 0, ∀ n : ℕ, ∀ (G : SimpleGraph (Fin (2 ^ n))) [DecidableRel G.Adj],
      (∀ v, (G.degree v : ℝ) > (1 - c) * 2 ^ n) →
        (SimpleGraph.hypercube n).IsContained G
```

## Success test

Prove the statement, or prove its negation. The proof must compile against the source file at commit `9097e2f90e66d2f6244209cb1c07f7120d17ec53` with toolchain `leanprover/lean4:v4.33.1`, contain no `sorry`, and use no axioms beyond `propext`, `Classical.choice` and `Quot.sound`. `native_decide` is not allowed. Three verifiers, each on a different model, must each check it (see `docs/build-brief.md` §6).

## Vetting checklist (to promote from `unvetted` to `open`)

- [ ] Still open: no published solution found (record the search).
- [ ] The formal statement says what the description says (meaning review, three reviewers on different models).
- [ ] The success test cannot be met trivially (for a value question, the answer rule above holds).
- [ ] No lab needed (always true for this kind).
