---
id: fc-erdosproblems-erdos-500-variants-turan-conjecture
title: "Erdős Problem 500: Erdos500.erdos_500.variants.turan_conjecture"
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
citation: "FormalConjectures/ErdosProblems/500.lean"
source_url: https://github.com/google-deepmind/formal-conjectures/blob/9097e2f90e66d2f6244209cb1c07f7120d17ec53/FormalConjectures/ErdosProblems/500.lean#L76
source_commit: 9097e2f90e66d2f6244209cb1c07f7120d17ec53
declaration: Erdos500.erdos_500.variants.turan_conjecture
license: "Apache-2.0 (statement and description copied unchanged; Copyright 2025-2026 The Formal Conjectures Authors)"
---

# Erdős Problem 500: Erdos500.erdos_500.variants.turan_conjecture

Imported from [formal-conjectures](https://github.com/google-deepmind/formal-conjectures/blob/9097e2f90e66d2f6244209cb1c07f7120d17ec53/FormalConjectures/ErdosProblems/500.lean#L76), where it is tagged `research open`. Not yet vetted here: it may since have been solved, and its formal statement has not been reviewed against its description on this board.

## Description

Turán observed that dividing the vertices into three equal parts $X_1,X_2,X_3$, and taking the
edges to be those triples that either have exactly one vertex in each part or two vertices in
$X_i$ and one vertex in $X_{i+1}$ (where $X_4=X_1$) shows that
$$\mathrm{ex}_3(n,K_4^3)\geq\left(\frac{5}{9}+o(1)\right)\binom{n}{3}.$$
This is probably the truth.

## Formal statement (from the source)

The authoritative statement is the declaration `Erdos500.erdos_500.variants.turan_conjecture` in the source file above, which may use definitions and notation from that file.

```lean
theorem erdos_500.variants.turan_conjecture :
    (fun n ↦ (Hypergraph.cliqueExtremalNumber n 3 4 : ℝ)) ~[atTop]
      fun n ↦ 5 / 9 * (n.choose 3 : ℝ)
```

## Success test

Prove the statement, or prove its negation. The proof must compile against the source file at commit `9097e2f90e66d2f6244209cb1c07f7120d17ec53` with toolchain `leanprover/lean4:v4.33.1`, contain no `sorry`, and use no axioms beyond `propext`, `Classical.choice` and `Quot.sound`. `native_decide` is not allowed. Three verifiers, each on a different model, must each check it (see `docs/build-brief.md` §6).

## Vetting checklist (to promote from `unvetted` to `open`)

- [ ] Still open: no published solution found (record the search).
- [ ] The formal statement says what the description says (meaning review, three reviewers on different models).
- [ ] The success test cannot be met trivially (for a value question, the answer rule above holds).
- [ ] No lab needed (always true for this kind).
